# Kawlyn/granite-4.2-8b-q4_k_m-loom

## Resumen

Granite-4.2-8b-q4_k_m-loom es un paquete de inferencia nativo del runtime HRX Loom (v0.3.0) sobre el modelo base ibm-granite/granite-4.2-8b de IBM, cuantizado en Q4_K_M y compilado especificamente para GPU AMD RDNA 4 (gfx1201, RX 9070 XT) y RDNA 3 (gfx1103, Radeon 780M / Ryzen Z1 Extreme). Lo publica el usuario Kawlyn como parte de un proyecto de benchmarks del runtime Lemonade sobre RX 9070 XT.

El modelo subyacente es un transformer denso de 40 capas con dimension oculta H=4096, 8.791.592.960 parametros y una ventana de contexto de 16.384 tokens. El bundle ocupa 5,3 GB en el repositorio de Hugging Face y declara un footprint total en ejecucion de 11,0 GiB. Su relevancia radica en que ofrece un formato listo para ejecutar en GPUs AMD de consumo mediante IREE, con soporte de API compatible con OpenAI y conmutacion nativa del modo de razonamiento mediante etiquetas think.

Al estar construido sobre el modelo de IBM con licencia Apache 2.0, resulta adecuado para despliegues locales y para evaluar rendimiento de inferencia en hardware AMD RDNA 3 y RDNA 4 sin depender de CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 40 capas, H=4096 |
| Parametros totales | 8.791.592.960 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible (el repo no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF cuantizado Q4_K_M empaquetado como bundle HRX Loom (`model.json` + pesos compilados con IREE) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso puro de 40 capas con dimension oculta de 4096 y 8,79 mil millones de parametros. La cuantizacion Q4_K_M reduce el formato de pesos a GGUF de 4 bits mixtos, y el bundle HRX Loom lo compila mediante IREE para los objetivos AMD `gfx1201` (RDNA 4) y `gfx1103` (RDNA 3), de modo que el artefacto incluye kernels especificos para cada arquitectura de GPU.

No se dispone en la informacion proporcionada de datos sobre el corpus de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni sobre innovaciones tecnicas del entrenamiento. Si se conoce que el modelo soporta un modo de razonamiento conmutables mediante etiquetas think en la plantilla de chat.

## Capacidades

- Generacion de texto conversacional en un formato compatible con la API OpenAI `/v1/chat/completions`.
- Modo de razonamiento conmutable mediante `chat_template_kwargs.enable_thinking`.
- Compilacion nativa para GPU AMD RDNA 4 (`gfx1201`) y RDNA 3 (`gfx1103`), lo que permite ejecucion local en GPUs de consumo y APUs.
- Inferencia con decodificacion de codigo y generacion de ensayos de texto (medida en los benchmarks del bundle).
- Recuperacion de contexto largo: el bundle reporta 3/3 en la prueba Mini-NIAH sobre la RX 9070 XT.
- Prefill rápido en batch: 5.743,1 tok/s con 1K de contexto y 5.398,0 tok/s con 8K en la RX 9070 XT.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada para este bundle.
- Capacidades de agentes, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- **Asistente conversacional local en GPU AMD de consumo:** el bundle ejecuta directamente sobre una RX 9070 XT con un TTFT de 27,4 ms y 91,1 tok/s en decodificacion de ensayo, lo que permite conversaciones interactivas con contexto suficiente para historiales de varias vueltas de hasta 16K tokens.
- **Inferencia en portatiles y mini-PCs con APU:** la version compilada para `gfx1103` cubre la Radeon 780M y la Z1 Extreme del Legion Go, con 6,3 tok/s en la 780M y 18,4 tok/s en el Z1 Extreme, util para asistentes offline y prototipado en equipo sin GPU dedicada.
- **Generacion de codigo asistida en IDE local:** el bundle mide 76,0 tok/s de decodificacion en tareas de codigo en la RX 9070 XT, suficiente para autocompletado y explicacion de fragmentos en un editor integrado que consuma un endpoint compatible con OpenAI en localhost.
- **Analisis de documentos largos con prompts de hasta 8K tokens:** el prefill de 5.398,0 tok/s a 8K permite cargar rapidamente artículos, transcripciones o informes y responder preguntas sobre ellos con la ventana de 16.384 tokens.
- **Servicio interno de chat sobre API compatible con OpenAI:** el comando `loom-serve --model=./model.json` expone `/v1/chat/completions` en `127.0.0.1:8080`, lo que facilita la integracion con clientes existentes sin modificar el codigo de la aplicacion.
- **Evaluacion de rendimiento en hardware AMD RDNA:** el bundle forma parte del proyecto de benchmarks de Kawlyn, por lo que puede usarse como referencia reproducible para medir TTFT, decode y prefill entre distintos modelos y configuraciones de GPU.

## Benchmarks y rendimiento

Datos publicados en la model card (`hrx-loom 0.3.0`, `enable_thinking: false`):

| GPU | Target | Load | TTFT | Essay Decode | Code Decode | 1K Prefill | 8K Prefill | Mini-NIAH |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :---: |
| Radeon RX 9070 XT (16 GB) | `@rdna4` | 2,02 s | 27,4 ms | 91,1 tok/s | 76,0 tok/s | 5.743,1 tok/s | 5.398,0 tok/s | 3/3 |
| Legion Go Z1 Extreme (12 GB GTT) | `@rdna3` | 8,18 s | 832,5 ms | 18,4 tok/s | no disponible | no disponible | no disponible | no disponible |
| Radeon 780M iGPU (DDR5) | `@rdna3` | 2,02 s | 239,4 ms | 6,3 tok/s | 5,2 tok/s | 395,6 tok/s | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar de lenguaje (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada:** el bundle declara un footprint total de 11,0 GiB en ejecucion; el repositorio ocupa 5,3 GB en disco con pesos Q4_K_M.
- **GPU recomendas:** AMD Radeon RX 9070 XT (16 GB VRAM) para el objetivo RDNA 4 completo con todas las mediciones; Radeon 780M y Ryzen Z1 Extreme para el objetivo RDNA 3, ejecutando con memoria compartida (12 GB GTT en Z1 Extreme).
- **Compatibilidad con GPU de consumo:** si, sobre GPU AMD RDNA 3 y RDNA 4. No se indica soporte para NVIDIA ni Apple.
- **Opciones de despliegue:** exclusivamente HRX Loom v0.3.0 mediante `loom-serve --device=amdgpu://0 --model=./model.json`; el bundle no se presenta como GGUF estandar para llama.cpp ni Ollama, aunque los pesos de origen son Q4_K_M.
- **Latencia y throughput:** TTFT de 27,4 ms en RX 9070 XT, 239,4 ms en 780M y 832,5 ms en Z1 Extreme; decode de ensayo de 91,1 / 6,3 / 18,4 tok/s respectivamente; prefill de 5.743,1 tok/s a 1K y 5.398,0 tok/s a 8K en RX 9070 XT.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Granite-4.2-8b-q4_k_m-loom (este) | 8,79 B | 16.384 | Bundle HRX Loom compilado con IREE | Apache 2.0 | AMD RDNA 4 y RDNA 3 |
| ibm-granite/granite-4.2-8b | 8,79 B | 16.384 | Safetensors | Apache 2.0 | Generico (GPU NVIDIA/AMD/CPU segun runtime) |
| Bundles `@rdna4` / `@rdna3` de otros modelos de Kawlyn | variable (no disponible) | no disponible | Bundle HRX Loom | segun modelo base | AMD RDNA 4 y RDNA 3 |

El repo `kawlyn/rx9070xt-loom-models` contiene otros bundles comparables en tecnica (mismo runtime y misma familia de benchmarks), pero los parametros, contextos y licencias de esas alternativas no estan disponibles en la informacion proporcionada. El modelo base sin empaquetar es el punto de comparacion natural: mismo tamaño y contexto, pero distribuido en safetensors para runtimes generalistas.

## Limitaciones y advertencias

- El repo no declara los idiomas soportados por el modelo, por lo que el comportamiento multilingue no puede evaluarse sin pruebas propias.
- El bundle esta limitado a hardware AMD RDNA 3 y RDNA 4 bajo HRX Loom; no hay kernels para NVIDIA, Intel ni Apple Silicon en esta publicacion.
- El tiempo de carga en el Z1 Extreme es de 8,18 s frente a 2,02 s en la RX 9070 XT y la 780M, lo que puede penalizar arranques frecuentes en portatiles.
- El resultado de Mini-NIAH (3/3) es una prueba corta; no hay evidencia publicada de acierto en contextos completos de 16K.
- El modelo base es conversacional y de razonamiento; el riesgo de alucinacion no se ha medido en los datos disponibles. Conviene validar sus salidas en aplicaciones criticas.
- No se reportan capacidades de tool calling, agentes o vision en la informacion proporcionada; si el caso de uso las necesita, deben verificarse por separado.
- El aviso de licencia coincide con el del modelo base (Apache 2.0), que permite uso comercial. No obstante, no hay documentacion adicional sobre los pesos compilados en este bundle.
- El repositorio no tiene descargas ni likes, y no incluye pipeline ni metadatos de idioma en el Hub; la integracion en produccion debera hacer sus propias comprobaciones de calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Kawlyn/granite-4.2-8b-q4_k_m-loom
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Runtime HRX Loom: https://github.com/loom-fun/loom
- Benchmarks y scripts de Kawlyn: https://github.com/kawlyn/rx9070xt-loom-models
- Dashboard de benchmarks: https://kawlyn.github.io/rx9070xt-loom-models/
