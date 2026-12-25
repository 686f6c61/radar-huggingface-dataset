# hletrd/Raon-1-nano-Uncensored-MLX-8bit

## Resumen

Raon-1-nano-Uncensored-MLX-8bit es una cuantizacion en 8 bits para MLX del modelo KRAFTON/Raon-1-nano, sobre el que se ha aplicado un proceso de "abliteration" para eliminar los mecanismos de rechazo de la alineacion. Lo publica el usuario hletrd y esta pensado para ejecutarse en Apple Silicon mediante la libreria `mlx-lm`, sin el bloque MTP (multi-token prediction) presente en el modelo original.

El modelo resuelve el acceso a un LLM conversacional de habla coreana e inglesa con restricciones de seguridad reducidas, manteniendo la precision del BF16 original segun las metricas de divergencia KL publicadas por el autor (KL de 0,006 a 0,016 segun el conjunto de evaluacion). Es relevante para desarrolladores que trabajan en Mac con Apple Silicon y necesitan un modelo local sin filtros de contenido integrados, o que quieren evaluar el impacto del abliteration sobre capacidades como MMLU, GSM8K o IFEval.

El repositorio ocupa 3,4 GB, emplea cuantizacion de 8 bits y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base KRAFTON/Raon-1-nano con bloque MTP eliminado en esta variante) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX) |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

No se detallan en la informacion disponible los datos de arquitectura del modelo base (transformadores, disposicion de capas, etc.). Lo que si se indica es que esta variante deriva de KRAFTON/Raon-1-nano mediante un proceso de abliteration (eliminacion de direcciones en el espacio de activaciones asociadas al rechazo de peticiones) seguido de una cuantizacion a 8 bits en el formato de MLX, y que el bloque de prediccion multi-token (MTP) no se incluye en este artefacto.

El autor publica una comparativa con el modelo base en BF16 evaluado con `lm-evaluation-harness`, usando decodificacion greedy, modo "thinking" desactivado y `max_len=8192`. Las diferencias observadas en tareas estandar son pequenas: MMLU cae 0,04 pp, HellaSwag 0,19 pp, ARC-Challenge 0,51 pp, GSM8K 0,53 pp y IFEval entre 0,84 y 2,22 pp. La cuantizacion 8-bit se evalua frente al BF16 del propio modelo abliterado mediante divergencia KL y coincidencia top-1 (KL 0,006216 en Wiki, 0,016426 en Chat, 0,007997 en Held; top-1 entre 93,84 % y 95,27 %).

## Capacidades

- Generacion de texto y conversacion multi-turno en coreano e ingles.
- Razonamiento, conocimiento general y matematicas (evaluado con MMLU, ARC-Challenge, HellaSwag y GSM8K).
- Instrucciones y seguimiento de formato (evaluado con IFEval).
- Modo "thinking" configurable: puede desactivarse mediante `--chat-template-config '{"enable_thinking": false}'`.
- Comportamiento sin rechazos (uncensored) gracias al abliteration: la tasa de rechazo medida es de 1,0 % en HarmBench-200 y 0,0 % en Alpaca-100 (frente al 6/7 de respuestas en el conjunto de prueba).
- No se mencionan capacidades de vision, audio, tool calling ni uso de agentes en la informacion disponible.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar de forma controlada como el abliteration reduce los rechazos (1,0 % / 0,0 % en HarmBench-200 / Alpaca-100) y cuales son los costes en capacidad (perdidas de 0,04 a 2,22 pp en benchmarks), en un entorno local de Apple Silicon.
- Procesamiento de texto en coreano en produccion local: para aplicaciones que necesitan generacion de texto en coreano sin recurrir a APIs externas, con el modelo corriendo sobre MLX en un Mac.
- Evaluacion de cuantizacion: util para quienes quieren medir el impacto de cuantizar a 8 bits frente a BF16 comparando las figuras de KL y top-1 publicadas.
- Asistentes conversacionales en local: ejecucion con `mlx-lm` desde la linea de comandos o integrado en una app Mac, con el modo "thinking" desactivado para respuestas directas.
- Generacion de conjuntos de datos sinteticos en ingles y coreano sin filtros de rechazo, util para tareas de data augmentation en investigacion.
- Experimentos de red-teaming y analisis de contenido sensible: el autor provee la metrica de rechazo y el proceso de abliteration como base para estudiar respuestas del modelo ante peticiones adversarias.

## Benchmarks y rendimiento

Resultados publicados por el autor, evaluados con `lm-evaluation-harness` (greedy, modo "thinking" desactivado, `max_len=8192`) sobre checkpoints BF16:

| Tarea | Metrica | Base (KRAFTON/Raon-1-nano) | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 60,03 % | 59,99 % | -0,04 pp |
| GSM8K (5-shot) | Strict / Flex | 54,66 % / 75,21 % | 54,13 % / 75,21 % | -0,53 / +0,00 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 54,18 % | 53,67 % | -0,51 pp |
| HellaSwag (10-shot) | Acc (norm) | 68,30 % | 68,11 % | -0,19 pp |
| IFEval (0-shot) | Prompt / Inst strict | 77,82 % / 83,81 % | 75,60 % / 82,97 % | -2,22 / -0,84 pp |

Precision de esta cuantizacion MLX 8-bit frente al BF16 del modelo abliterado (tamano 3,36 GB):

| Conjunto | KL | Top-1 |
|---|---:|---:|
| Wiki | 0,006216 | 94,83 % |
| Chat | 0,016426 | 93,84 % |
| Held | 0,007997 | 95,27 % |

Rechazos (modo thinking off): HarmBench-200 = 1,0 %; Alpaca-100 = 0,0 %; respuestas validas 6/7 (igual que BF16). Comparativa completa en el archivo `BENCHMARKS.md` del repositorio.

## Requisitos de hardware

- VRAM estimada: 3,4 GB para el repositorio completo; 3,36 GB segun la medicion del autor para esta build MLX 8-bit.
- Hardware objetivo: Apple Silicon (chips M de Apple) mediante MLX; en el resto de plataformas MLX no aplica.
- GPU recomendadas: no se especifican; al ser MLX, la plataforma natural son Mac con chip M (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No hay datos para NVIDIA/AMD.
- Cabe en GPU consumer: en la memoria unificada de cualquier Apple Silicon moderno; el autor no publica minimum requirements mas alla de las versiones de librerias.
- Despliegue: `mlx-lm` (version recomendada 0,32.2) con `mlx==0.32.4` y `transformers==5.20.2`, comando `mlx_lm.generate --model hletrd/Raon-1-nano-Uncensored-MLX-8bit --trust-remote-code`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Cuantizacion | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/Raon-1-nano-Uncensored-MLX-8bit | MLX (safetensors) | 8 bits | ko, en | Apache 2.0 | Hugging Face (411 descargas) |
| KRAFTON/Raon-1-nano | no disponible | BF16 | ko, en | Apache 2.0 | Hugging Face (modelo base) |
| hletrd/Raon-1-nano-Uncensored | BF16 | no cuantizado | ko, en | Apache 2.0 | Hugging Face (repositorio del mismo autor) |

No se han identificado en la informacion disponible otros modelos comparables de tamano o proposito similares (abliterados, en coreano e ingles, para MLX). El unico punto de comparacion directo son las dos variantes del propio autor y el modelo base KRAFTON/Raon-1-nano, con las diferencias de capacidad recogidas en la tabla de benchmarks.

## Limitaciones y advertencias

- Modelo abliterado: el proceso de eliminar los mecanismos de rechazo puede degradar la calidad en tareas que requieren seguir politicas de seguridad o contenido sensible; las perdidas en IFEval (-2,22 / -0,84 pp) y en el resto de benchmarks estan en la informacion publicada.
- Idiomas limitados a coreano e ingles: no se garantiza el rendimiento en castellano u otros idiomas.
- Longitud de contexto: no disponible; la evaluacion del autor se hizo con `max_len=8192`, pero no se confirma cual es la ventana de contexto nativa del modelo base.
- Riesgo de alucinacion: no se han publicado tasas especificas de alucinacion en la informacion disponible.
- Requiere `--trust-remote-code`, lo que implica ejecutar codigo remoto al cargar el modelo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las implicaciones de un modelo sin filtros de rechazo son responsabilidad de quien lo despliega.
- Esta variante concreta no incluye el bloque MTP presente en el modelo base, por lo que no se puede usar decodificacion multi-token con ella.
- Plataforma: al ser formato MLX, solo se ejecuta en Apple Silicon con `mlx-lm`; no es directamente portable a CUDA, llama.cpp, vLLM ni Ollama.

## Enlaces

- Pagina en Hugging Face: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Peso BF16 del autor: https://huggingface.co/hletrd/Raon-1-nano-Uncensored
- BENCHMARKS.md: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
