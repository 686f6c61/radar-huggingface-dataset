# goodmai/gemma-4-12b-it-PHOTON-16x-MACaQ-3bit-MLX

## Resumen

`gemma-4-12b-it-PHOTON-16x-MACaQ-3bit-MLX` es un checkpoint cuantizado en formato MLX del modelo jerárquico PHOTONForCausalLM, derivado de `google/gemma-4-12b-it` (donante) y destilado a partir de `google/gemma-4-31B-it` (profesor). Lo publica el usuario `goodmai` como parte del proyecto Basalt, un stack de inferencia nativo para Apple Silicon escrito en Swift 6.4 sobre MLX. Se trata de una vista previa de la "Fase 7" centrada en velocidad, formato y validación del loader nativo de PHOTON.

El checkpoint aplica el pipeline MACaQ del propio Basalt: cuantización afín de 3 bits con tamaño de grupo 64 calibrada por Hessiano sobre 382 capas lineales, manteniendo embeddings, chunkers y `lm_head` en 6 bits afín, y conservando en BF16 denso los `Conv1d` 3D y las normas. El resultado pesa 6,91 GB en dos shards y cabe en 24 GB de memoria unificada con contextos de hasta 35K tokens (8,49 GB de pico en GPU).

Es relevante porque demuestra una arquitectura recursiva de chunking (`16x`, con partición `[4, 4]`) ejecutándose de forma nativa en Metal con kernels propios, sin fallbacks y con métricas de serving publicadas. No obstante, es un checkpoint de fase temprana: con solo 46M tokens vistos en destilación (frente a los 400M previstos) y `val_ppl = 92.39`, presenta repetición de chunks de 4 tokens en generación libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PHOTONForCausalLM (jerárquica con chunking recursivo 16x, partición `[4, 4]`, capas lineales y `Conv1d` 3D) |
| Parametros totales | No disponible (el recuento de parámetros del repo está sin verificar; no se infiere del tamaño de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 35K tokens validados en pruebas (32K objetivo, 35.117 tokens reales) |
| Tipos de cuantizacion | MACaQ afín 3 bits (grupo 64) en 382 capas lineales; 6 bits afín en embeddings, chunkers y `lm_head`; BF16 denso en `Conv1d` 3D y normas |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas; hay pruebas con prompts en inglés y ruso) |
| Licencia | Gemma (términos de licencia de Google Gemma) |
| Formato de pesos | MLX safetensors (2 shards, 6,91 GB) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12b-it` como donante y de `google/gemma-4-31B-it` como profesor, y se convierte a la arquitectura PHOTON del proyecto Basalt: un transformer jerárquico con chunking recursivo de factor 16 y partición `[4, 4]`, que incluye capas lineales, chunkers lineales, `Conv1d` 3D en los conversores por nivel y embeddings de encoder y decoder con `lm_head` atado (`262.144 × 3.840`). La destilación se realizó sobre 46M tokens vistos en el commit `3a36228aae8b` de la Fase 7, con un plan de 400M tokens aún en curso. No se detallan en la información disponible la composición del dataset, el uso de RLHF/DPO ni detalles del objetivo de destilación.

La innovación técnica principal es el pipeline de cuantización MACaQ con calibración por Hessiano: 382 módulos lineales cuantizados a 3 bits afín con grupo 64 y 142.232.637 bit flips registrados, mientras que los componentes sensibles (embeddings, chunkers y `lm_head`) se mantienen en 6 bits y los `Conv1d` 3D y normas en BF16. El modelo se ejecuta con kernels Metal nativos de Basalt (`basalt serve`), con el 100% de kernels nativos, 0 fallbacks y 0 estados no finitos reportados. La conversión completa en un M4 Pro de 24 GB tardó 11 minutos 17 segundos tras el paso base de 6 bits.

## Capacidades

- Generación de texto conversacional en inglés y ruso (probado con prompts en ambos idiomas).
- Razonamiento de contexto largo: validado hasta 35.117 tokens de prompt con presión de memoria normal.
- Ejecución local en Apple Silicon mediante MLX y Basalt, con API compatible con OpenAI (`/v1/*`), Anthropic (`/v1/messages`) y MCP.
- Serving con telemetría SLO: modo `memory_bound`, 68,3% de utilización de ancho de banda de memoria, `itl_p50` de 5,88 ms.
- Capacidad de decodificación rápida: hasta 139,4 tok/s en prompts cortos a temperatura 0 y 96,8 tok/s con 35K de contexto.
- No se documentan en la información disponible capacidades de visión, audio, tool calling explícito, modo thinking ni agentes multi-paso; el soporte MCP existe en el servidor Basalt, no como capacidad declarada del modelo.

## Casos de uso

- Servicio de chat local en Mac con contexto largo: el modelo mantiene 35K tokens de contexto con solo 8,49 GB de pico de memoria en un M4 Pro de 24 GB, lo que permite conversaciones multi-turno extensas sin salir del equipo.
- Validación de kernels Metal y del loader PHOTON: el checkpoint está pensado explícitamente para verificar el loader nativo y el rendimiento en Apple Silicon (100% kernels nativos, 0 fallbacks).
- Benchmarking de cuantización 3 bits: sirve para evaluar la degradación de calidad de MACaQ afín 3 bits frente al checkpoint BF16 de origen (`27,79 GB` frente a `6,91 GB`).
- Pruebas de escalado de memoria (memory-ladder): útil para medir el consumo de VRAM unificada entre 512 y 35K tokens en distintas configuraciones de hardware Apple.
- Integración en pipelines con API compatible OpenAI/Anthropic: el servidor Basalt expone `/v1/*` y `/v1/messages`, lo que permite sustituir un endpoint remoto por uno local en herramientas ya existentes.
- Investigación sobre arquitecturas jerárquicas con chunking recursivo: el checkpoint permite reproducir la partición `[4, 4]` y estudiar el efecto de la destilación parcial (46M de 400M tokens) en la calidad de generación.
- Prototipado de agentes locales vía MCP: usando `basalt serve --mcp`, se puede conectar el modelo a herramientas locales, aunque la calidad en generación libre está limitada por la fase temprana del entrenamiento.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en Apple M4 Pro (24 GB, 273 GB/s), con `basalt serve --no-model-probe`, `max_tokens = 96`, `cached = 0`:

| Metrica / Prompt | Prompt Tok | TTFT | Decode (tok/s) |
|---|---:|---:|---:|
| Carga en frío del modelo | — | 3,20 s | — |
| `en_t0.0` (T=0.0) | 27 | 0,158 s | 139,4 |
| `en_t0.7` (T=0.7) | 24 | 0,143 s | 122,9 |
| `ru_t0.7` (T=0.7) | 29 | 0,130 s | 127,1 |

Escalera de contexto vectorizada (prefijos fríos únicos, `cached = 0`, `max_tokens = 64`, `T = 0.0`):

| Contexto objetivo | Prompt Tok real | TTFT | Prefill (tok/s) | Decode (tok/s) | VRAM pico GPU | Presión |
|---:|---:|---:|---:|---:|---:|---|
| 512 | 602 | 0,40 s | 1.503 | 125,9 | 7,15 GB | normal |
| 2K | 2.199 | 1,02 s | 2.146 | 131,8 | 7,44 GB | normal |
| 4K | 4.371 | 1,73 s | 2.534 | 130,4 | 7,50 GB | normal |
| 8K | 8.758 | 3,24 s | 2.704 | 116,5 | 7,74 GB | normal |
| 16K | 17.569 | 6,26 s | 2.807 | 113,0 | 8,10 GB | normal |
| 32K | 35.117 | 12,63 s | 2.781 | 96,8 | 8,49 GB | normal (0 avisos) |

Telemetría de serving: `memory_bound`, 68,3% de utilización de ancho de banda (186,3 / 273 GB/s), `decode_tps` medio de 117,3 (`p50 = 129,7 tok/s`), `itl_p50 = 5,88 ms`. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible; el único dato de calidad es `val_ppl = 92.39` en el checkpoint de origen.

## Requisitos de hardware

- VRAM/memoria unificada: 6,91 GB de pesos en disco (2 shards, 7.111 MB en RAM); pico medido de 7,15 GB a 512 tokens de contexto y 8,49 GB a 35K tokens.
- GPU recomendadas: Apple Silicon con memoria unificada; el autor midió en un M4 Pro de 24 GB (273 GB/s). No hay datos para A100, H100 ni RTX 4090 porque el formato MLX está orientado a Apple Silicon.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con 16 GB o más de memoria unificada según el pico medido (8,49 GB a 35K); no aplica a GPUs NVIDIA con el runtime MLX.
- Opciones de despliegue: `basalt serve` (v0.20.0+, con kernels Metal nativos, API OpenAI/Anthropic y MCP). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 0,130-0,158 s en prompts cortos y de 12,63 s a 35K tokens; decodificación entre 96,8 y 139,4 tok/s según contexto y temperatura; prefill entre 1.503 y 2.807 tok/s; carga en frío de 3,20 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `goodmai/gemma-4-12b-it-PHOTON-16x-MACaQ-3bit-MLX` (este) | No disponible (repo sin verificar) | Hasta 35K validados | `val_ppl = 92,39`; 96,8-139,4 tok/s en M4 Pro | Gemma | Hugging Face, formato MLX |
| `goodmai/gemma-4-12b-it-PHOTON-16x-MLX` (base BF16) | No disponible | No disponible | Checkpoint de origen, `val_ppl = 92,39` | Gemma | Hugging Face, 27,79 GB |
| `google/gemma-4-12b-it` (donante) | 12B (según nombre) | No disponible | No disponible | Gemma | Hugging Face |
| `google/gemma-4-31B-it` (profesor) | 31B (según nombre) | No disponible | No disponible | Gemma | Hugging Face |

La comparativa cuantitativa de calidad frente a alternativas no está disponible: la model card no publica benchmarks comparativos y el checkpoint está en fase temprana de destilación.

## Limitaciones y advertencias

- Estado de vista previa (Fase 7): la destilación completa de 400M tokens sigue en curso; con 46M tokens vistos, el modelo presenta repetición de chunks de 4 tokens en generación libre.
- Calidad limitada: `val_ppl = 92.39` en el checkpoint de origen indica una perplejidad alta; no debe usarse en producción para tareas de calidad sin validación adicional.
- Sesgos conocidos: no se documentan en la información disponible; al derivar de Gemma, hereda los sesgos del modelo base y del dataset de destilación, no detallado.
- Riesgo de alucinación: no evaluado; la repetición de chunks y la perplejidad elevada sugieren un riesgo alto en generación libre.
- Limitaciones de idioma: solo hay pruebas en inglés y ruso; no hay lista oficial de idiomas soportados.
- Restricción de licencia: licencia Gemma; el uso comercial está sujeto a los términos de Google Gemma, no es una licencia permisiva tipo Apache o MIT.
- Dependencia de plataforma: formato MLX y servidor Basalt, por lo que no es desplegable en GPUs NVIDIA con los runtimes habituales (vLLM, TGI).
- Recuento de parámetros sin verificar: no se debe inferir el tamaño real del modelo a partir del recuento del repo ni del tamaño de los pesos.
- Sin benchmarks de calidad estándar (MMLU, HumanEval, GSM8K) publicados.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/gemma-4-12b-it-PHOTON-16x-MACaQ-3bit-MLX
- Checkpoint base BF16: https://huggingface.co/goodmai/gemma-4-12b-it-PHOTON-16x-MLX
- Modelo donante: https://huggingface.co/google/gemma-4-12b-it
- Repositorio Basalt: https://github.com/goodmai/basalt
- Basalt v0.23.0: https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Agent Index (`llms.txt`): https://bas-alt.vercel.app/llms.txt
- ModelScope Index: https://www.modelscope.ai/models/goodmai/Basalt
- Lanzador 1-Click: https://goodmai-run-with-basalt.static.hf.space/
