# jgchaparro/Llama-Leonida-1

## Resumen

Leonida es un modelo de traduccion automatica bilingue entre griego moderno y tsaconio, una lengua helenica en grave peligro de extincion hablada en el Peloponeso y descendiente en gran medida del dorico laconic. Lo desarrolla el autor jgchaparro dentro del proyecto Tsakonian Digital y se distribuye como un ajuste fino de `ilsp/Llama-Krikri-8B-Instruct-v1.5`, un Llama 3.1 8B adaptado al griego por el ILSP (Athena Research Center) con vocabulario griego ampliado.

El modelo resuelve un problema de recursos muy bajos: traduce en ambas direcciones (griego a tsaconio y tsaconio a griego) con un unico modelo de 8.202.227.712 parametros, entrenado en dos fases (supervised fine-tuning sobre 19.004 pares de frases y GRPO sobre 2.132 pares adicionales). Su relevancia radica en que hace viable la traduccion de una lengua sin apenas corpus digital con hardware de consumo, y en que documenta una metodologia reproducible de ajuste fino y RL para lenguas de bajos recursos.

Esta ficha corresponde a la version 1 (un checkpoint temprano, actualizacion GRPO 350 de una ejecucion anterior). El autor indica que la version descrita en su articulo es `jgchaparro/Llama-Leonida`, con chrF++ 84,80 en TDB, disponible tambien como adaptador LoRA y en GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B, ajustado sobre `ilsp/Llama-Krikri-8B-Instruct-v1.5`) |
| Parametros totales | 8.202.227.712 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (longitud maxima de secuencia en entrenamiento: 768 tokens) |
| Tipos de cuantizacion | 16-bit (bf16) en este repositorio; GGUF Q8_0, Q5_K_M y Q4_K_M en `jgchaparro/Llama-Leonida-1-GGUF` |
| Idiomas soportados | griego moderno y tsaconio (`el` en metadatos); el tsaconio se escribe en ortografia Kostakis con diacriticos combinantes |
| Licencia | llama3.1 |
| Formato de pesos | safetensors (transformers); GGUF en el repositorio hermano |

## Arquitectura y entrenamiento

El modelo parte de `ilsp/Llama-Krikri-8B-Instruct-v1.5`, un Llama 3.1 8B adaptado al griego por el ILSP con entrenamiento adicional en griego y un vocabulario griego extendido. Sobre esa base se aplico un ajuste fino supervisado con Unsloth: LoRA en bf16 con rango 64 y alpha 64 sobre las capas de atencion y MLP, learning rate 0,0002 con decaimiento coseno y 3 % de warmup, AdamW de 8 bits, batch efectivo de 16, longitud maxima de secuencia de 768 tokens y hasta 3 epocas (7.128 pasos). La perdida se calcula solo sobre la respuesta del modelo. Cada 750 pasos se evaluaba el adaptador sobre 400 ejemplos de validacion (200 pares retenidos por direccion, decodificacion greedy) con chrF++; el mejor checkpoint alcanzo chrF++ 80,78 en validacion.

La segunda fase aplica Group Relative Policy Optimization (perdida Dr. GRPO, sin termino KL) continuando el adaptador de la fase 1. Por cada prompt se muestreaban 8 traducciones con temperatura 0,9, recompensadas contra la referencia con mitad chrF++ de frase y mitad (1 − TER), mas un bonus por coincidencia exacta y penalizaciones automaticas por errores de puntuacion, numeros, mayusculas y diacriticos que la referencia no comparte; las salidas vacias, copias de la fuente, traducciones de longitud muy distinta o truncadas puntuan 0. Se realizaron 400 actualizaciones de 16 prompts con learning rate 0,00001, y el adaptador publicado corresponde a la actualizacion 350 (chrF++ 81,30 en validacion).

Los datos de la fase 1 son 19.004 pares tsaconio-griego usados en ambas direcciones (38.008 ejemplos), procedentes de fuentes abiertas, principalmente el sitio de Panos Marneris `tsakonika.online`. La fase de RL uso 2.132 pares adicionales (4.045 prompts en ambas direcciones) retenidos de la primera fase; los pares de validacion y de benchmark pertenecen a particiones separadas y no se usaron en ninguna de las dos fases. El lado tsaconio de cada par esta en ortografia Kostakis; los textos en otras ortografias se convirtieron y revisaron.

## Capacidades

- Traduccion bidireccional griego moderno ↔ tsaconio con un unico modelo, devolviendo solo la traduccion.
- Lectura y escritura de la ortografia Kostakis del tsaconio, con diacriticos combinantes (τσ̑, σ̌, κ̔, ν̇, λ̣, ν̂, α̈).
- Seguimiento de plantilla de chat Llama 3.1 con prompt de sistema y de usuario especificos para indicar direccion de traduccion.
- Generacion determinista recomendada (`do_sample=False`) para traduccion.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Digitalizacion y documentacion de lengua tsaconia: traduccion de material escrito en griego moderno a tsaconio para crear contenidos educativos y recursos en linea, aprovechando que el modelo maneja la ortografia Kostakis de forma nativa.
- Traduccion de textos historicos y etnograficos: conversion de transcripciones en tsaconio a griego moderno para facilitar su estudio por investigadores que no dominan la lengua, con la ventaja de un modelo de 8B ejecutable en local.
- Herramientas de aprendizaje de la lengua: generacion de ejercicios y glosas griego-tsaconio en aplicaciones educativas, usando el modelo con decodificacion greedy para respuestas estables.
- Preservacion digital en archivos y museos: procesamiento por lotes de documentos y etiquetas bilingues donde se requiere una ventana de contexto moderada y bajo coste de inferencia.
- Investigacion en NLP de bajos recursos: punto de partida reproducible (LoRA + GRPO) para experimentar con otras lenguas en peligro, ya que el autor publica adaptador LoRA, modelo fusionado y GGUF.
- Despliegue en portatil o en el borde: la cuantizacion Q4_K_M permite ejecutar la traduccion en un portatil mediante llama.cpp, Ollama o LM Studio, util en trabajo de campo sin conexion.
- Integracion en pipelines de traduccion asistida: el modelo devuelve solo la traduccion y sigue una plantilla de chat fija, lo que simplifica el parseo de salidas en servicios automatizados.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| chrF++ | 83,8 | Bench V2.2 |
| BLEU | 71,3 | Bench V2.2 |
| TER | 16,7 | Bench V2.2 |
| chrF++ (validacion, fase 1) | 80,78 | 400 ejemplos retenidos |
| chrF++ (validacion, actualizacion 350) | 81,30 | 400 ejemplos retenidos |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en estos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia en 16-bit (bf16): aproximadamente 16-17 GB de pesos, por lo que se recomienda GPU de 24 GB o superior (A100 40/80 GB, H100, RTX 3090/4090 con offload).
- Con cuantizacion GGUF Q8_0: en torno a 8-9 GB; Q5_K_M: en torno a 5-6 GB; Q4_K_M: en torno a 4-5 GB.
- Cabe en GPU de consumo con las cuantizaciones GGUF: RTX 3060 12 GB, RTX 4070, RTX 4090; el archivo Q4_K_M puede ejecutarse en un portatil segun el autor.
- Opciones de despliegue: transformers (safetensors), llama.cpp, Ollama y LM Studio (GGUF), y vLLM/TGI para el modelo fusionado en 16-bit.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-Leonida-1 (este) | 8,2 B | no disponible | chrF++ 83,8 / BLEU 71,3 / TER 16,7 (Bench V2.2) | llama3.1 | safetensors, GGUF, LoRA |
| Llama-Leonida (version posterior) | 8,2 B (base) | no disponible | chrF++ 84,80 (TDB) | llama3.1 | safetensors, GGUF, LoRA |
| Llama-Krikri-8B-Instruct-v1.5 (base) | 8 B | no disponible | no disponible | llama3.1 (heredada) | safetensors |
| Modelos de traduccion genericos (p. ej. NLLB) | variable | variable | no disponible para tsaconio | variable | variable |

No se dispone de datos comparativos publicados en la informacion proporcionada para modelos de traduccion alternativos en tsaconio.

## Limitaciones y advertencias

- Es un checkpoint temprano (actualizacion GRPO 350 de una ejecucion anterior); el autor recomienda usar `jgchaparro/Llama-Leonida` para trabajo nuevo.
- Solo cubre griego moderno y tsaconio; no es un modelo multilingue general.
- El tsaconio debe escribirse en ortografia Kostakis; textos en otras ortografias traducen peor.
- El modelo espera una plantilla de chat y un prompt concretos (system y user con direccion de traduccion); desviarse de ellos puede degradar la salida.
- Riesgo de alucinacion inherente a modelos de 8B en lenguas de muy bajos recursos y con corpus limitado (19.004 pares); conviene revisar traducciones en produccion.
- Sesgos: no se documentan sesgos especificos en la informacion disponible, pero los datos provienen principalmente de una unica fuente (`tsakonika.online`), lo que puede sesgar el dominio y el registro.
- Licencia llama3.1: impone condiciones de uso (incluida la licencia de comunidad de Llama 3.1) que deben revisarse antes de uso comercial.
- Longitud de contexto real no documentada; el entrenamiento uso secuencias de hasta 768 tokens, por lo que textos largos pueden requerir segmentacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jgchaparro/Llama-Leonida-1
- GGUF: https://huggingface.co/jgchaparro/Llama-Leonida-1-GGUF
- Adaptador LoRA: https://huggingface.co/jgchaparro/Llama-Leonida-1-lora
- Version posterior: https://huggingface.co/jgchaparro/Llama-Leonida
- Adaptador LoRA de la version posterior: https://huggingface.co/jgchaparro/Llama-Leonida-3-lora
- GGUF de la version posterior: https://huggingface.co/jgchaparro/Llama-Leonida-GGUF
- Modelo base: https://huggingface.co/ilsp/Llama-Krikri-8B-Instruct-v1.5
- Proyecto Tsakonian Digital: https://tsakoniandigital.com
- Fuente de datos: https://tsakonika.online
- Unsloth: https://github.com/unslothai/unsloth
