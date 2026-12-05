# arvedo/Voxtral-4B-TTS-2603-NVFP4-NVFP4Acoustic

## Resumen

Voxtral-4B-TTS-2603-NVFP4-NVFP4Acoustic es una cuantizacion NVFP4 (W4A4) del modelo de sintesis de voz text-to-speech Voxtral-4B-TTS-2603 de Mistral AI, publicada por el usuario arvedo. El objetivo es reducir el peso del modelo de 7,55 GB a 3,15 GB y acelerar la generacion de audio en GPUs NVIDIA Blackwell (sm_120 y sm_121a, es decir, RTX 5090 y DGX Spark GB10), manteniendo las 20 voces predefinidas nativas en los 9 idiomas oficiales. Se trata de una edicion "UltraFast Full-NVFP4" que cuantiza a 4 bits tanto el modelo de lenguaje autorregresivo como el transformer acustico de flow-matching.

El modelo combina un modelo de lenguaje de 4.000 millones de parametros (26 capas) que predice tokens de audio con un transformer acustico de 3 capas que aplica un ODE de Euler de 7 pasos para generar la forma de onda. La cuantizacion se realizo con NVIDIA ModelOpt y se ejecuta sobre vLLM (vllm-omni). Segun la model card, alcanza un factor de tiempo real (RTF) de 0,2417, lo que equivale a 4,14x tiempo real en modo secuencial y 12,20x con concurrencia 4 (152,3 caracteres por segundo), con un consumo de 9,84 GiB de RAM en contenedor.

Es relevante porque demuestra que es posible ejecutar TTS de calidad cercana a la referencia en hardware de consumo Blackwell con menos de 10 GiB de memoria, un caso practico para despliegues locales y edge. La licencia Apache 2.0 del modelo base facilita su uso comercial, aunque esta ficha describe una cuantizacion de terceros y no el modelo original de Mistral.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje autorregresivo (26 capas) + transformer acustico de flow-matching (3 capas, ODE Euler de 7 pasos) |
| Parametros totales | 4.000 millones (aproximado, segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A4) en modelo de lenguaje y transformer acustico; variantes FP8 y BF16 disponibles en repositorios hermanos |
| Idiomas soportados | de, en, fr, es, it, nl, pt, ar, hi |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (repo de 3,2 GB, libreria vllm; probablemente safetensors cuantizados, no confirmado) |

## Arquitectura y entrenamiento

El modelo base Voxtral-4B-TTS-2603 es un sistema de sintesis de voz de Mistral AI que acopla un modelo de lenguaje autorregresivo de 4.000 millones de parametros y 26 capas con un transformer acustico de 3 capas que genera audio mediante flow-matching con un solver ODE de Euler de 7 pasos. El modelo de lenguaje predice tokens de audio y el transformer acustico los convierte en forma de onda. Esta cuantizacion no modifica la arquitectura, sino que reduce la precision numerica de ambos componentes a NVFP4 mediante calibracion con NVIDIA ModelOpt.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, uso de RLHF o DPO) en la informacion proporcionada. La innovacion tecnica de esta publicacion es la cuantizacion end-to-end a 4 bits de un pipeline TTS con un componente iterativo (el ODE acustico), algo poco habitual, y su integracion con vLLM para servir el modelo con concurrencia. La model card reporta un SNR del ODE latente de 14,67 dB en la edicion NVFP4, frente a 14,90 dB en la edicion con acustico BF16 y 14,91 dB en la edicion FP8, lo que sugiere una degradacion acustica medible pero limitada.

## Capacidades

- Sintesis de voz text-to-speech con 20 voces predefinidas nativas (por ejemplo, neutral_female, de_female, de_male, en_male segun los ejemplos de la model card).
- Soporte de 9 idiomas: aleman, ingles, frances, espanol, italiano, neerlandes, portugues, arabe e hindi.
- Generacion de audio en tiempo real o superior: 4,14x en secuencial y 12,20x con concurrencia 4.
- Ejecucion en vLLM (vllm-omni) con soporte de batching concurrente.
- Cuantizacion NVFP4 optimizada para GPUs Blackwell (sm_120, sm_121a).
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision ni audio de entrada (el pipeline es text-to-speech).

## Casos de uso

- Narracion y locucion automatizada: el modelo puede generar locuciones en 9 idiomas con 20 voces predefinidas, adecuado para audiolibros, podcasts y contenido editorial donde se requiere consistencia de voz y baja latencia.
- Asistentes de voz embebidos en local: con 9,84 GiB de RAM y soporte en RTX 5090 o DGX Spark, permite desplegar TTS en estaciones de trabajo sin depender de la nube, util para privacidad de datos.
- Atencion al cliente con respuesta hablada: la concurrencia 4 y el throughput de 152,3 caracteres por segundo permiten atender varias sesiones simultaneas en un solo servidor vLLM.
- Accesibilidad y lectura de pantalla: conversion de texto a voz en tiempo real para aplicaciones de lectura asistida en varios idiomas, con voces masculinas y femeninas.
- Generacion de contenido multimedia: produccion de pistas de voz para videos, anuncios y demo reels en pipelines de CI/CD que invocan el endpoint de vLLM.
- Prototipado e investigacion en TTS: al ser una cuantizacion NVFP4 con variantes BF16 y FP8 publicadas, sirve para estudiar el impacto de la cuantizacion en la calidad acustica (SNR del ODE, CER) con hardware de consumo.
- Sistemas de megafonia y anuncios dinamicos: generacion bajo demanda de mensajes hablados en multiples idiomas en entornos como aeropuertos o comercios, con latencia inferior al tiempo real.

## Benchmarks y rendimiento

Los datos disponibles en la model card son metricas de velocidad y fidelidad acustica, no benchmarks estandar de TTS (como MMLU, HumanEval o GSM8K, que no aplican a este modelo). Se presentan a continuacion los datos reportados:

| Metrica | BF16 referencia | Edicion BF16 acustico | Edicion FP8 acustico | Esta edicion (NVFP4 completo) |
|---|---|---|---|---|
| Velocidad secuencial | 1,42x | 2,42x | 3,10x | 4,14x |
| Throughput a concurrencia 4 | no disponible | 7,02x | 9,96x | 12,20x |
| SNR del ODE latente | referencia | 14,90 dB | 14,91 dB | 14,67 dB |
| CER | no disponible | no disponible | 7,30% | no disponible |
| Tamano en disco | 7,55 GB | 3,66 GB | 3,31 GB | 3,15 GB |
| RAM en contenedor | no disponible | 10,48 GiB | 10,00 GiB | 9,84 GiB |

No se han publicado resultados de benchmarks estandar (por ejemplo, WER o MOS) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 9,84 GiB de RAM en contenedor reportados por el autor; la VRAM necesaria para inferencia es del orden de 3,15 GB de pesos mas memoria de activaciones y cache, no desglosada en la informacion disponible.
- GPU recomendadas: NVIDIA Blackwell con sm_120 (RTX 5090) y sm_121a (DGX Spark GB10). La cuantizacion NVFP4 requiere soporte de FP4 nativo, por lo que no es compatible con arquitecturas anteriores (Ampere, Hopper) sin emulacion, no confirmada.
- Cabe en GPU de consumo: si, en RTX 5090 (Blackwell), segun el autor.
- Opciones de despliegue: vLLM con vllm-omni, segun la libreria declarada. No se documentan llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: RTF de 0,2417 (4,14x tiempo real) en secuencial y 12,20x con concurrencia 4; 152,3 caracteres por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Velocidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Voxtral-4B-TTS-2603-NVFP4-NVFP4Acoustic (esta ficha) | 4.000 M (aprox.) | no disponible | 4,14x RT secuencial | apache-2.0 | Hugging Face |
| Voxtral-4B-TTS-2603-NVFP4-BF16Acoustic | 4.000 M (aprox.) | no disponible | 2,42x RT secuencial | apache-2.0 | Hugging Face |
| Voxtral-4B-TTS-2603-NVFP4-FP8Acoustic | 4.000 M (aprox.) | no disponible | 3,10x RT secuencial | apache-2.0 | Hugging Face |
| mistralai/Voxtral-4B-TTS-2603 (referencia BF16) | 4.000 M (aprox.) | no disponible | 1,42x RT secuencial | apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks estandar ni de comparativas con otros sistemas TTS (por ejemplo, modelos de la familia XTTS o Kokoro) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce una perdida de fidelidad acustica medible: el SNR del ODE latente baja de 14,90 dB (acustico BF16) a 14,67 dB, y la edicion FP8 reporta un CER del 7,30%; no se ha publicado el CER de esta edicion.
- Requiere hardware NVIDIA Blackwell (sm_120 o sm_121a); no funciona en GPUs anteriores sin soporte FP4 nativo.
- Es una cuantizacion de terceros (usuario arvedo), no una publicacion oficial de Mistral AI; la calidad y el mantenimiento dependen del autor.
- La model card esta patrocinada por cDemy y contiene contenido promocional; conviene contrastar las cifras de rendimiento de forma independiente.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos en la informacion disponible; como sistema TTS, el riesgo principal es la pronunciacion incorrecta o la prosodia antinatural en textos complejos.
- La licencia apache-2.0 del modelo base permite uso comercial, pero debe verificarse que la cuantizacion derivative respeta los terminos del modelo original.
- Solo se soportan los 9 idiomas listados; no hay soporte documentado para otros idiomas.
- El numero de descargas (11) y likes (0) indica una adopcion muy temprana; la validacion en produccion es limitada.

## Enlaces

- Repositorio de esta cuantizacion: https://huggingface.co/arvedo/Voxtral-4B-TTS-2603-NVFP4-NVFP4Acoustic
- Modelo base: https://huggingface.co/mistralai/Voxtral-4B-TTS-2603
- Edicion con acustico BF16: https://huggingface.co/arvedo/Voxtral-4B-TTS-2603-NVFP4-BF16Acoustic
- Edicion con acustico FP8: https://huggingface.co/arvedo/Voxtral-4B-TTS-2603-NVFP4-FP8Acoustic
- Patrocinador mencionado en la model card: https://cdemy.de/
- No se han encontrado papers, blogs o demos adicionales en la busqueda web proporcionada.
