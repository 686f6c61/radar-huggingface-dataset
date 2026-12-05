# arvedo/Voxtral-4B-TTS-2603-NVFP4-BF16Acoustic

## Resumen

Voxtral-4B-TTS-2603-NVFP4-BF16Acoustic es una cuantizacion NVFP4 (W4A4) del modelo de sintesis de voz mistralai/Voxtral-4B-TTS-2603, publicada por el usuario arvedo. El modelo base, desarrollado por Mistral AI, es un sistema text-to-speech de 4.000 millones de parametros que combina un transformer autorregresivo de lenguaje con un transformer acustico de flow-matching basado en ODE de Euler de 7 pasos. Esta edicion concreta reduce el peso en disco de 7,55 GB a 3,66 GB manteniendo el transformer acustico (3 capas) en BF16 sin cuantizar, mientras que el modelo de lenguaje (26 capas) se comprime a 4 bits NVFP4.

La relevancia de esta ficha radica en que demuestra la viabilidad de ejecutar TTS de calidad casi sin perdida en GPUs de consumo con arquitectura NVIDIA Blackwell (sm_120 y sm_121a), concretamente la RTX 5090 y la DGX Spark GB10. Frente a la referencia BF16 sin cuantizar, que genera a 1,42x tiempo real, esta edicion alcanza 2,42x en modo secuencial y 7,02x con concurrencia c=4, con un SNR latente ODE de 14,90 dB (practicamente identico a la referencia).

El modelo conserva las 20 voces predefinidas nativas y los 9 idiomas oficiales del modelo original (aleman, ingles, frances, espanol, italiano, neerlandes, portugues, arabe e hindi), y se distribuye bajo licencia Apache 2.0. Esta pensado para despliegue en produccion mediante vLLM y su extension vllm-omni, con un footprint de contenedor de 10,48 GiB de RAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo (26 capas, LM) + transformer acustico flow-matching ODE de Euler de 7 pasos (3 capas); cuantizacion NVFP4 W4A4 en el LM, BF16 sin cuantizar en el acustico |
| Parametros totales | 4.000 millones (modelo base Voxtral-4B-TTS-2603) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A4) para el LM; BF16 para el transformer acustico; calibrado con NVIDIA ModelOpt |
| Idiomas soportados | de, en, fr, es, it, nl, pt, ar, hi (9 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | vLLM (libreria vllm); tamanio de repo 6,1 GB; peso en disco reportado 3,66 GB |
| Voces | 20 voces predefinidas nativas |
| Hardware objetivo | NVIDIA Blackwell sm_120 y sm_121a (RTX 5090, DGX Spark GB10) |
| RAM de contenedor | 10,48 GiB |

## Arquitectura y entrenamiento

El modelo base Voxtral-4B-TTS-2603 sigue una arquitectura de dos etapas: un modelo de lenguaje autorregresivo de 26 capas y 4.000 millones de parametros que predice representaciones latentes a partir del texto de entrada, y un transformer acustico de 3 capas que convierte esas representaciones en audio mediante flow-matching con un solver ODE de Euler de 7 pasos. Esta separacion permite cuantizar agresivamente el LM sin degradar la etapa acustica, que es la que determina la fidelidad perceptual de la senal generada.

Esta edicion concreta no reentrena el modelo, sino que aplica cuantizacion post-entrenamiento con NVIDIA ModelOpt: el LM se calibra y convierte a NVFP4 (pesos y activaciones a 4 bits), mientras que el transformer acustico se mantiene integramente en BF16. El resultado es un SNR latente ODE de 14,90 dB, frente a los 14,91 dB de la edicion FP8 Acoustic y los 14,67 dB de la edicion Full-NVFP4, lo que indica una perdida acustica practicamente nula respecto a la referencia. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens, ni si hubo fases de RLHF o DPO.

## Capacidades

- Sintesis de voz (text-to-speech) de alta calidad en 9 idiomas: aleman, ingles, frances, espanol, italiano, neerlandes, portugues, arabe e hindi.
- 20 voces predefinidas nativas, con variantes masculinas y femeninas (por ejemplo, neutral_female, de_female, de_male, en_male).
- Generacion de audio en tiempo real o mas rapido que tiempo real (RTF = 0,4137 en modo secuencial).
- Escalado con concurrencia: hasta 7,02x tiempo real con c=4 en vLLM.
- Integracion con vLLM y vllm-omni para servir el modelo como endpoint de produccion.
- Soporte de cuantizacion de hardware Blackwell mediante kernels NVFP4 nativos.
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada; el modelo es exclusivamente text-to-speech.

## Casos de uso

- Narracion de audiolibros y contenido largo: el modelo puede generar voz sintetica natural en varios idiomas y con distintas voces, lo que permite asignar timbres diferentes a personajes o secciones sin cambiar de modelo.
- Asistentes de voz en tiempo real: con un RTF de 0,4137 en secuencial y 7,02x con concurrencia c=4, es adecuado para respuestas habladas de baja latencia en aplicaciones conversacionales desplegadas en RTX 5090 o DGX Spark.
- Localizacion de contenido audiovisual: al cubrir 9 idiomas, permite doblar o generar pistas de voz para videos, cursos y materiales formativos sin depender de servicios en la nube.
- Sistemas de accesibilidad: conversion de texto a voz para lectores de pantalla, interfaces para personas con discapacidad visual o comunicadores aumentativos, ejecutandose en hardware local.
- Generacion de avisos y notificaciones personalizadas: integracion en pipelines de vLLM para producir mensajes de voz dinamicos en aplicaciones de logistica, banca o telemedicina, con la ventaja de un footprint de 10,48 GiB de RAM.
- Prototipado e investigacion en TTS: al ser una cuantizacion reproducible con ModelOpt y Apache 2.0, sirve como base para estudiar el impacto de NVFP4 en calidad acustica y para experimentar con las otras ediciones (FP8 Acoustic y Full-NVFP4) del mismo autor.
- Despliegue en edge con DGX Spark GB10: el modelo cabe en un dispositivo compacto con 10,48 GiB de RAM de contenedor, lo que habilita TTS en entornos sin GPU de datacenter.

## Benchmarks y rendimiento

Los datos disponibles en la model card son mediciones de velocidad y fidelidad acustica, no benchmarks academicos estandar (MMLU, HumanEval, etc.).

| Metrica | BF16 referencia | Esta edicion (BF16 Acoustic) | FP8 Acoustic | Full-NVFP4 |
|---|---|---|---|---|
| Velocidad secuencial (x tiempo real) | 1,42x | 2,42x | 3,10x | 4,14x |
| Velocidad con c=4 (x tiempo real) | no disponible | 7,02x | 9,96x | 12,20x |
| SNR latente ODE | referencia | 14,90 dB | 14,91 dB | 14,67 dB |
| Peso en disco | 7,55 GB | 3,66 GB | 3,31 GB | 3,15 GB |
| RAM de contenedor | no disponible | 10,48 GiB | 10,00 GiB | 9,84 GiB |
| CER | no disponible | no disponible | 7,30% | no disponible |
| Throughput (chars/s) | no disponible | no disponible | no disponible | 152,3 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, WER/CER comparativos completos) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 10,48 GiB de RAM de contenedor para esta edicion; peso en disco de 3,66 GB.
- GPU objetivo: NVIDIA Blackwell con sm_120 (RTX 5090) o sm_121a (DGX Spark GB10). Los kernels NVFP4 requieren esta generacion; no se garantiza funcionamiento en arquitecturas anteriores (Ampere, Hopper) sin recompilacion o fallback.
- Cabe en GPU de consumo: si, en RTX 5090; tambien en DGX Spark GB10 como dispositivo compacto.
- Opciones de despliegue: vLLM con la extension vllm-omni; la model card cita explicitamente esta ruta. No se documentan llama.cpp, Ollama ni TGI para este formato NVFP4.
- Latencia y throughput: RTF = 0,4137 (2,42x tiempo real) en secuencial; 7,02x tiempo real con concurrencia c=4. La edicion Full-NVFP4 del mismo autor alcanza 152,3 chars/s, pero no se reporta la cifra equivalente para esta edicion.
- Infraestructura de referencia: el autor agradece a cDemy la provision de hardware GPU y la financiacion de la ingenieria de kernels.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Velocidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Voxtral-4B-TTS-2603-NVFP4-BF16Acoustic (esta ficha) | 4B | no disponible | 2,42x RT secuencial; 7,02x c=4 | Apache 2.0 | Hugging Face, vLLM |
| Voxtral-4B-TTS-2603-NVFP4-FP8Acoustic | 4B | no disponible | 3,10x RT secuencial; 9,96x c=4 | Apache 2.0 | Hugging Face, vLLM |
| Voxtral-4B-TTS-2603-NVFP4-NVFP4Acoustic | 4B | no disponible | 4,14x RT secuencial; 12,20x c=4 | Apache 2.0 | Hugging Face, vLLM |
| mistralai/Voxtral-4B-TTS-2603 (BF16 referencia) | 4B | no disponible | 1,42x RT secuencial | Apache 2.0 | Hugging Face |

Las tres ediciones cuantizadas comparten el mismo modelo base y licencia; difieren en el equilibrio entre velocidad, footprint y fidelidad acustica. No se dispone de comparacion con modelos TTS de otros fabricantes (por ejemplo, XTTS, Bark, VALL-E) en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia estricta de hardware Blackwell (sm_120/sm_121a): los kernels NVFP4 no funcionan en GPUs anteriores sin adaptacion, lo que limita el despliegue a RTX 5090, DGX Spark GB10 y equivalentes.
- El modelo es exclusivamente text-to-speech: no admite entrada de audio, tool calling, agentes ni vision, pese a que la ficha del modelo base pueda sugerir un perfil multimodal mas amplio.
- No se documenta la longitud de contexto ni el limite maximo de texto de entrada; conviene validar empiricamente el comportamiento con parrafos largos.
- La cuantizacion NVFP4 puede introducir artefactos acusticos en voces o idiomas poco representados; la model card solo reporta SNR agregado y muestras comparativas, no una evaluacion WER/CER completa por idioma.
- El SNR latente ODE (14,90 dB) es una metrica interna del proceso de flow-matching, no una medida perceptual subjetiva (MOS); la calidad final debe evaluarse con oyentes.
- Riesgo de alucinacion o prosodia incorrecta en textos con abreviaturas, numeros, siglas o code-switching entre idiomas, comun en sistemas TTS.
- Sesgos de voz y acento: las 20 voces predefinidas no cubren toda la variabilidad dialectal de los 9 idiomas; puede haber sesgos de genero o de registro.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar las condiciones del modelo base mistralai/Voxtral-4B-TTS-2603 y de las dependencias (vLLM, ModelOpt).
- Modelo con muy poca traccion (9 descargas, 0 likes en el momento de la consulta) y publicado por un autor individual, no por Mistral AI; conviene auditar los pesos y el proceso de cuantizacion antes de usarlo en produccion.
- No se dispone de informacion sobre el dataset de entrenamiento original ni sobre posibles sesgos heredados de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arvedo/Voxtral-4B-TTS-2603-NVFP4-BF16Acoustic
- Modelo base: https://huggingface.co/mistralai/Voxtral-4B-TTS-2603
- Edicion FP8 Acoustic: https://huggingface.co/arvedo/Voxtral-4B-TTS-2603-NVFP4-FP8Acoustic
- Edicion Full-NVFP4: https://huggingface.co/arvedo/Voxtral-4B-TTS-2603-NVFP4-NVFP4Acoustic
- Patrocinador del hardware y la ingenieria de kernels: https://cdemy.de/
- Muestras de audio comparativas: https://huggingface.co/arvedo/Voxtral-4B-TTS-2603-NVFP4-BF16Acoustic/resolve/main/audio_samples/sample_1_en_female/01_lossless_acoustic_bf16.wav
- No se han encontrado papers, blogs o repositorios adicionales en la informacion disponible.
