# BobClawblaw/Qwen3.8-27B-EXL3-4bpw

## Resumen

Qwen3.8-27B-EXL3-4bpw es una cuantizacion EXL3 de 4.00 bits por peso del modelo multimodal Qwen/Qwen3.8-27B, publicada por el usuario BobClawblaw mediante su propia herramienta TensorFold, un cuantizador nativo de EXL3 para Apple Silicon Metal. El checkpoint reduce los aproximadamente 52 GiB de pesos BF16 del modelo original a 15,72 GiB en disco, manteniendo 2.426 tensores bit-compatibles con el formato estandar de ExLlamaV3 (coincidencia 1 a 1 con turboderp/Qwen3.8-27B-exl3).

La relevancia de esta publicacion es practica: permite ejecutar un modelo de 27.000 millones de parametros (8.430.253.296 parametros en los pesos publicados) con vision y tool calling en hardware de consumo y en Apple Silicon, con una perdida de calidad medida muy pequena frente al BF16 original (perplejidad en WikiText-2 de 6,9770 frente a 6,9380, un +0,562%, y una tasa de acuerdo top-1 del 95,24%). Ademas, es compatible con decodificacion especulativa externa mediante DFlash2, lo que multiplica el throughput por casi 5x en CUDA.

El modelo base pertenece a la familia Qwen3.5/Qwen3.8 con arquitectura hibrida (Gated DeltaNet y atencion completa) y torre de vision de 27 capas, bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 64 capas (48 Gated DeltaNet + 16 Full Attention + 1 MTP), con torre de vision de 27 capas |
| Parametros totales | 27B en el modelo base; 8.430.253.296 parametros en los pesos publicados del checkpoint cuantizado |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 4.00 bpw (codebook `mul1`) en proyecciones lineales; LM head en EXL3 6.00 bpw; proyecciones pequenas GDN en FP16; embeddings, norms y torre de vision en BF16/F32 sin perdida |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3, compatible con ExLlamaV3) |

## Arquitectura y entrenamiento

El checkpoint no es un entrenamiento nuevo, sino una cuantizacion del modelo oficial Qwen/Qwen3.8-27B (revision `37561816e66b`). El modelo base emplea una arquitectura hibrida de 64 capas: 48 capas de Gated DeltaNet (un mecanismo de estado lineal) combinadas con 16 capas de atencion completa, mas una capa MTP (multi-token prediction). Incluye una torre de vision de 27 capas, lo que lo convierte en un modelo image-text-to-text multimodal. El LM head tiene dimensiones 248.320 x 5.120, coherente con un vocabulario amplio.

La cuantizacion se realizo en 44,8 minutos sobre Apple Silicon mediante calibracion Hessiana secuencial con propagacion de error, usando el corpus estandar de ExLlamaV3 (250 x 2048 tokens) con mezcla de c4, code, multilingual, technical, wiki, tiny y random, acumulando H = X^T X en FP64. Se aplico EXL3 4.00 bpw con codebook `mul1` a las 408 matrices lineales del decoder y MTP, EXL3 6.00 bpw al LM head (SNR de 32,24 dB) y se mantuvieron en precision original las proyecciones pequenas de GDN (`in_proj_a`, `in_proj_b`), los embeddings, las RMSNorms y toda la torre de vision. El checkpoint es compatible con decodificacion especulativa DFlash2 mediante el drafter z-lab/Qwen3.8-27B-DFlash2.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno.
- Comprension multimodal de imagenes: entrada de PNG, JPEG y WebP, conteo de objetos, razonamiento espacial, lectura de graficos de barras y multiples imagenes en una misma peticion.
- Tool calling y function calling con el esquema OpenAI: modo automatico, sin llamada, llamada obligatoria, llamada con nombre forzado, llamadas en paralelo, multi-turno y streaming.
- Salidas estructuradas con restricciones de gramatica: `json_schema`, `json_object`, regex y eleccion entre opciones.
- Modo de razonamiento conmutable (thinking toggle).
- Compatibilidad con la API Anthropic `/v1/messages` con `tool_use`.
- Servido concurrente (`--parallel 2`) y cache de prompt en caliente.
- Penalizaciones de presencia y frecuencia.
- Decodificacion especulativa externa con DFlash2 (hasta 4,96x de aceleracion en NVIDIA GB10 CUDA).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente multimodal en local para Apple Silicon: el checkpoint pesa 15,72 GiB y esta cuantizado nativamente para Metal, por lo que puede servirse en un Mac con GPU unificada (por ejemplo, M5 Ultra) con TTFT de 0,05 s y 36-37,5 tok/s en decodificacion, sin depender de la nube.
- Analisis de documentos e imagenes en escritorio: la torre de vision se conserva en BF16 sin perdida, de modo que tareas de conteo de objetos, lectura de graficos de barras y razonamiento espacial mantienen la fidelidad del modelo original.
- Agentes con tool calling en produccion: el modelo pasa los 7 checks de tool calling de OpenAI (auto, no-call, required, named, parallel, multi-turn, streaming) y soporta la API Anthropic `/v1/messages` con `tool_use`, lo que permite integrarlo en orquestadores de agentes existentes sin adaptadores adicionales.
- Pipelines de extraccion de datos estructurados: con restricciones de gramatica (`json_schema`, `json_object`, regex, choice) se puede forzar la salida a un esquema valido, util para extraccion de campos desde texto o imagenes en procesos ETL.
- Servicio de chat concurrente de bajo coste: con `--parallel 2`, cache de prompt en caliente y penalizaciones de presencia/frecuencia, es adecuado para atender varias conversaciones simultaneas en una sola GPU de consumo o en un equipo Apple Silicon.
- Aceleracion de inferencia con decodificacion especulativa: combinado con el drafter z-lab/Qwen3.8-27B-DFlash2, el modelo alcanza 77,9 tok/s en NVIDIA GB10 CUDA (frente a 15,71 tok/s en modo plano) con paridad exacta 29/29 respecto al modo sin especulacion, util para generacion de codigo o respuestas largas con baja latencia.
- Evaluacion comparativa de cuantizaciones: al ser bit-compatible con turboderp/Qwen3.8-27B-exl3, sirve como referencia para medir el impacto de distintas herramientas de cuantizacion sobre el mismo modelo base.

## Benchmarks y rendimiento

Calidad medida sobre WikiText-2 (32 x 2048 = 65.504 tokens puntuados):

| Checkpoint | Cuantizador | Tamano | PPL WikiText-2 | vs BF16 | KLD vs BF16 (nats/tok) | Acuerdo top-1 vs BF16 |
|---|---|---:|---:|---:|---:|---:|
| Qwen/Qwen3.8-27B | BF16 referencia | 52 GiB | 6,9380 | baseline | 0,00000 | 100,00% |
| turboderp/Qwen3.8-27B-exl3 | ExLlamaV3 CUDA | 15,70 GiB | 6,9745 | +0,526% | 0,01320 | 95,31% |
| BobClawblaw/Qwen3.8-27B-EXL3-4bpw | TensorFold Metal | 15,70 GiB | 6,9770 | +0,562% | 0,01363 | 95,24% |

Rendimiento de servido y pruebas funcionales (29 tests funcionales y de paridad):

| Plataforma | Checkpoint | Modo | Suite | Paridad plano == DFlash2 | Decodificacion 256 tok / aceptacion DFlash2 |
|---|---|---|---|---|---|
| NVIDIA GB10 CUDA (sm_121) | TensorFold Metal EXL3 | Plano | 29/29 | baseline | 15,71 tok/s (16,30 s) |
| NVIDIA GB10 CUDA (sm_121) | TensorFold Metal EXL3 | DFlash2 | 29/29 | 29/29 exacta | 77,9 tok/s decodificacion (75,76 tok/s wall, 4,96x, 6,24 tok/ronda) |
| NVIDIA GB10 CUDA (sm_121) | turboderp CUDA EXL3 | Plano | 29/29 | baseline | 15,65 tok/s (16,36 s) |
| NVIDIA GB10 CUDA (sm_121) | turboderp CUDA EXL3 | DFlash2 | 29/29 | 29/29 exacta | 68,9 tok/s decodificacion (67,24 tok/s wall, 4,39x, 5,69 tok/ronda) |
| Apple Silicon Metal 4 NAX (M5 Ultra) | TensorFold Metal EXL3 | Plano | 29/29 + 6/6 gate | baseline | 36,1-37,5 tok/s decodificacion (0,05 s TTFT) |

La model card menciona ademas una prueba de logica de 10 preguntas con resultado 6/6 PASS en Metal 4 NAX y un benchmark greedy de 256 tokens con un algoritmo de Dijkstra en Python.

## Requisitos de hardware

- VRAM/espacio en disco: 15,72 GiB para los pesos del checkpoint; el modelo BF16 original ocupa aproximadamente 52 GiB. La memoria total necesaria para inferencia depende de la longitud de contexto y del servidor, pero el peso base cabe en GPUs de 16-24 GB.
- GPU recomendadas: NVIDIA GB10 (sm_121) verificado; Apple Silicon con Metal 4 NAX (M5 Ultra) verificado. No se han publicado mediciones para A100, H100 o RTX 4090.
- GPU de consumo: el tamano de 15,72 GiB permite teoricamente ejecutarlo en GPUs de 16 GB o mas, aunque no se han publicado pruebas en RTX 4090 ni en otras consumer GPUs.
- Opciones de despliegue: servidor TensorFold con soporte nativo de EXL3, vision (`--vision`), tool calling, salidas estructuradas, `--parallel 2` y decodificacion especulativa DFlash2; compatible con el formato EXL3 de ExLlamaV3. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 15,71 tok/s en plano y 77,9 tok/s con DFlash2 en NVIDIA GB10 CUDA; 36,1-37,5 tok/s y 0,05 s de TTFT en Apple Silicon M5 Ultra.
- Requisito de decodificacion especulativa: drafter externo z-lab/Qwen3.8-27B-DFlash2.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Cuantizacion | PPL WikiText-2 | Licencia | Disponibilidad |
|---|---|---:|---|---:|---|---|
| Qwen/Qwen3.8-27B | 27B | ~52 GiB | BF16 | 6,9380 | Apache-2.0 | Hugging Face |
| turboderp/Qwen3.8-27B-exl3 | 27B | 15,70 GiB | EXL3 4,00 bpw (CUDA) | 6,9745 | Apache-2.0 | Hugging Face |
| BobClawblaw/Qwen3.8-27B-EXL3-4bpw | 27B | 15,70 GiB | EXL3 4,00 bpw (Metal) | 6,9770 | Apache-2.0 | Hugging Face |

No se dispone de comparativas frente a modelos de otros autores o familias en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce una perdida medible de calidad: +0,562% de perplejidad y 4,76% de desacuerdo top-1 frente al BF16; el KLD de 0,01363 nats/tok indica deriva acumulable en generaciones largas.
- El checkpoint esta atado a la herramienta TensorFold y al formato EXL3; no se ha verificado su carga en otros motores de inferencia distintos de TensorFold/ExLlamaV3.
- Las pruebas de rendimiento solo cubren NVIDIA GB10 CUDA y Apple Silicon Metal 4 NAX; no hay datos para GPUs de datacenter ni para consumer GPUs x86.
- Los resultados de calidad se limitan a WikiText-2 y a una prueba de logica de 10 preguntas; no hay benchmarks estandar (MMLU, HumanEval, GSM8K) publicados.
- Los idiomas soportados no estan documentados en la ficha; la composicion multilingue del corpus de calibracion no implica cobertura verificada de idiomas concretos.
- La licencia Apache-2.0 del modelo base permite uso comercial, pero conviene verificar las condiciones de la herramienta TensorFold y de los repositorios auxiliares antes de desplegar en produccion.
- El checkpoint tiene 61 descargas y 0 likes en el momento de la consulta; es una publicacion reciente y poco validada por la comunidad.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card; son los del modelo base Qwen3.8-27B, no evaluados aqui.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BobClawblaw/Qwen3.8-27B-EXL3-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Checkpoint EXL3 de referencia (CUDA): https://huggingface.co/turboderp/Qwen3.8-27B-exl3
- Drafter DFlash2 compatible: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Receta y guia de servido Metal: https://github.com/BobClawblaw/qwen38-27b-exl3-4bpw-metal
- Motor TensorFold: https://github.com/BobClawblaw/TensorFold/tree/feat/qwen4-metal4-unified
- Script de conversion: https://github.com/BobClawblaw/TensorFold/blob/qwen4-35b-metal-exl3/tools/exl3_quant/convert_qwen35_27b.py
- Telemetria de la ejecucion de pruebas: https://bobclawblaw.github.io/recipe-harness/target/qwen38-27b-exl3-4bpw-m5/20261207-142258-logic/
- Prueba de logica de 10 preguntas: https://bobclawblaw.github.io/recipe-harness/logic/qwen38-27b-exl3-4bpw-m5/
- Mirror de recetas: https://recipes.c21r.com/
