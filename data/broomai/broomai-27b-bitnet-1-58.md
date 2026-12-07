# BroomAI/BroomAI-27B-BitNet-1.58

## Resumen

BroomAI-27B-BitNet-1.58 es una cuantizacion ternaria (1.58 bits por peso) del modelo Qwen/Qwen3.8-27B, publicada por BroomAI, una iniciativa de investigacion en IA para el borde (edge AI) sin animo de lucro con sede en India. El artefacto principal no es un conjunto de pesos en safetensors ni GGUF, sino un binario propietario de 8,2488 GB en formato `.broom` v3, acompanado de un runtime en C++17 con kernels AVX2 que implementan inferencia sin multiplicaciones (multiplication-free) mediante tablas de busqueda y la instruccion `pshufb`.

El objetivo declarado es ejecutar un modelo de 27B parametros en CPU pura, sin GPU, con un consumo de memoria muy reducido gracias a la representacion ternaria de los pesos (valores en {-1, 0, +1}). La model card reporta mediciones en 4 vCPU Intel Xeon con 30 GB de RAM, donde la version v3 alcanza 0,774 tok/s de decodificacion end-to-end, con mejoras de hasta 25,83x en la latencia de la cabeza LM respecto a la version v2.

La relevancia de esta ficha radica en su caracter experimental: propone un pipeline de cuantizacion propio (calibracion bidireccional KL en etapa 2), un formato binario cerrado y un runtime especifico, lo que lo aleja de los ecosistemas estandar (llama.cpp, vLLM, TGI). El modelo conserva la pipeline image-text-to-text del modelo base Qwen3.8-27B, aunque la model card no documenta el comportamiento de la torre visual tras la cuantizacion ternaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.8-27B con cuantizacion ternaria BitNet 1.58-bit y runtime C++17 AVX2 |
| Parametros totales | 27B (heredados del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 1.58-bit ternaria (pesos en {-1, 0, +1}); cabeza LM en q8 (8 bits) |
| Idiomas soportados | en, hi |
| Licencia | Apache-2.0 |
| Formato de pesos | binario propietario `.broom` v3 (8,2488 GB); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Qwen/Qwen3.8-27B, sobre la que BroomAI aplica un pipeline de cuantizacion ternaria a 1.58 bits. Los pesos se representan en tres valores {-1, 0, +1}, lo que permite sustituir las multiplicaciones matriciales por sumas y selecciones mediante tablas de busqueda (`pshufb` en AVX2). La cabeza LM se mantiene en 8 bits (q8head) para preservar la fidelidad de la distribucion de salida. El binario final contiene 1.253 tensores y ocupa 8,2488 GB, con checksum SHA-256 publicado.

El proceso de cuantizacion incluye una "calibracion bidireccional KL en etapa 2" (Stage-2 Bidirectional KL calibration), descrita como autoria de Kushagra Singh (BroomAI). No se detalla en la model card el numero de tokens de calibracion, la composicion del dataset `BroomAI/BroomAI-mixture-of-data` ni si hubo fases de RLHF o DPO posteriores a la cuantizacion. El runtime incorpora decodificacion especulativa mediante un esquema MTP (multi-token prediction) con verificacion por lotes, reportado con 0,000000 de error en las pruebas del autor.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Qwen3.8-27B.
- Procesamiento image-text-to-text segun la pipeline declarada, aunque no se documenta el estado de la torre visual tras la cuantizacion.
- Soporte de los idiomas en (ingles) e hi (hindi), segun los metadatos de la model card.
- Inferencia en CPU sin GPU mediante el runtime `.broom` v3 con kernels AVX2.
- Decodificacion especulativa MTP con verificacion por lotes (T=4 reportado).
- No se documenta soporte de tool calling, function calling, modo thinking ni capacidades de audio.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.

## Casos de uso

- Despliegue en entornos sin GPU: el modelo esta disenado para ejecutarse en CPU con AVX2 y 30 GB de RAM, lo que permite servir inferencia en servidores sin aceleradores o en estaciones de trabajo modestas.
- Prototipado en notebooks de Kaggle: la model card incluye un notebook listo para ejecutar en CPU (30 GB RAM) con descarga del binario y compilacion del runtime, util para evaluar el modelo sin infraestructura propia.
- Investigacion en cuantizacion ternaria: sirve como referencia reproducible para estudiar el impacto de BitNet 1.58-bit sobre un modelo de 27B, con metricas de latencia y error absoluto maximo publicadas.
- Procesamiento de texto en hindi e ingles: adecuado para tareas de generacion y conversacion en esos dos idiomas, con la salvedad de la ausencia de datos de calidad por idioma.
- Experimentos de decodificacion especulativa: el runtime expone un modo `--bench-mtp` que permite medir la eficiencia de verificacion por lotes en hardware concreto.
- Educacion y divulgacion: el codigo C++17 y el binario permiten ilustrar tecnicas de inferencia sin multiplicaciones y de compilacion de kernels SIMD en cursos de sistemas.
- Analisis de imagenes y texto: si la torre visual opera correctamente tras la cuantizacion, podria emplearse para tareas multimodales ligeras, aunque esto no esta verificado en la informacion disponible.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en 4 vCPU Intel Xeon sin GPU:

| Metrica | `.broom` v2 | `.broom` v3 AVX2 |
|---|---|---|
| Tamano del binario | 10,4689 GB | 8,2488 GB |
| Carga zero-copy `mmap` | 1,95 ms | 2,99 ms (1.253 tensores) |
| Latencia cabeza LM (248.320 x 5.120) | 1.631,78 ms/tok | 63,16 ms/tok (25,83x) |
| Capa 1.58-bit (5.120 x 17.408, T=1) | 64,74 ms/capa | 4,92 ms/capa (13,1x) |
| Lote especulativo MTP (T=4) | no disponible | 2,56 ms/tok verificado (1,92x) |
| Prefill de prompt (104 tokens) | 407,25 s | 54,50 s (7,47x) |
| Decodificacion end-to-end | 0,154 tok/s | 0,774+ tok/s (5,02x) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- RAM: aproximadamente 8,25 GB para el binario `.broom` v3, mas overhead del runtime; la model card valida el funcionamiento en una sesion de 30 GB de RAM.
- CPU: se requiere soporte AVX2 (y compilacion con `-march=native -fopenmp`); las mediciones se realizaron en 4 vCPU Intel Xeon.
- GPU: no se requiere GPU; no se documenta soporte para CUDA, ROCm ni Metal.
- GPU de consumo: irrelevante para este artefacto, ya que el objetivo es CPU pura.
- Opciones de despliegue: runtime propio `broom_cli` en C++17; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 0,774+ tok/s de decodificacion end-to-end y 54,50 s de prefill para 104 tokens en el hardware de referencia.
- Latencia por capa: 4,92 ms por capa ternaria de 5.120 x 17.408 con T=1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| BroomAI-27B-BitNet-1.58 | 27B | no disponible | 1.58-bit ternaria + q8head | Apache-2.0 | Runtime `.broom` v3 en CPU AVX2 |
| Qwen/Qwen3.8-27B (modelo base) | 27B | no disponible | Original en precision completa | no disponible en esta ficha | Ecosistema estandar (safetensors) |
| BitNet b1.58 (referencia conceptual de Microsoft) | escalas 700M a 3.9B en publicaciones | no disponible | 1.58-bit ternaria nativa | no disponible en esta ficha | Investigacion |

La comparacion con alternativas de la misma categoria es limitada: no se dispone de datos de calidad ni de contexto para el modelo base en esta ficha, y BitNet b1.58 es una linea de investigacion con modelos de menor tamano. No disponible para una comparativa cuantitativa de rendimiento.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks de calidad; se desconoce la degradacion respecto al modelo base Qwen3.8-27B tras la cuantizacion ternaria.
- El formato `.broom` v3 es propietario y solo se ejecuta con el runtime C++17 del autor, lo que limita la portabilidad y la integracion con herramientas estandar.
- El rendimiento reportado (0,774 tok/s) es muy bajo para uso interactivo en produccion; el prefill de 104 tokens tarda 54,50 s en el hardware de referencia.
- No se documenta la longitud de contexto soportada ni el comportamiento de la torre visual tras la cuantizacion.
- Solo se declaran los idiomas en e hi; no hay evaluacion multilingue publicada.
- Riesgo de alucinacion no cuantificado; la cuantizacion agresiva puede incrementar la perdida de fidelidad en tareas de razonamiento y matematicas.
- La licencia Apache-2.0 permite uso comercial, pero el binario y el runtime dependen de un unico mantenedor y de un pipeline de calibracion no replicado publicamente.
- El modelo se publica como artefacto experimental de una iniciativa sin animo de lucro; no hay garantias de mantenimiento ni de soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BroomAI/BroomAI-27B-BitNet-1.58
- Notebook de Kaggle CPU: https://kaggle.com/kernels/welcome?src=https://huggingface.co/BroomAI/BroomAI-27B-BitNet-1.58/resolve/main/run_broom_kaggle_cpu.ipynb
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de calibracion: https://huggingface.co/datasets/BroomAI/BroomAI-mixture-of-data
