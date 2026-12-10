# Insometic/Bloom-Calcium-12B-v1.0-GGUF

## Resumen

Bloom Calcium 12B v1.0 es un ajuste fino (fine-tune) del modelo denso Google Gemma 4 12B Instruct (`google/gemma-4-12b-it`), desarrollado bajo el sello `/nsometic` por el autor Insometic. Se distribuye exclusivamente en formato GGUF cuantizado Q4_K_M para su uso con llama.cpp, y está diseñado con un objetivo explícito de "local-first": funcionar en GPU de consumo con un pico de VRAM de aproximadamente 10,0-11,5 GB manteniendo una ventana de contexto completa de 32.768 tokens. El modelo resuelve el problema de desplegar un LLM de 12B parámetros con contexto largo en hardware asequible sin renunciar a capacidades de razonamiento e instrucción.

La propuesta del autor no es solo un checkpoint de pesos, sino un ecosistema denominado `/nsometic` que acompaña al modelo: un embedder multilingüe ONNX-INT8 sin dependencia de PyTorch, memoria a largo plazo con ChromaDB, RAG de espacio de trabajo y un enrutador de razonamiento de tres niveles (Standard, Medium, Heavy). El modelo base aporta la arquitectura transformer densa de Gemma 4, y el ajuste se orienta a conversación, seguimiento de instrucciones y matemáticas con verificación multi-paso.

Es relevante ahora porque demuestra un patrón de empaquetado práctico para investigación y desarrollo local: cuantización agresiva de KV-cache (`q4_0` en K y V) combinada con contexto de 32k, más un pipeline de verificación que eleva los resultados de matemáticas sin herramientas externas. Conviene señalar que el propio autor ha publicado una versión v1.1 que sustituye a esta, por lo que v1.0 se conserva principalmente con fines de archivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Gemma 4 12B) |
| Parametros totales | 11.907.350.576 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q4_K_M (GGUF publicado); KV-cache en q4_0 |
| Idiomas soportados | aleman (de), ingles (en), frances (fr), espanol (es) |
| Licencia | Gemma Terms of Use (license: gemma) |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repositorio | 14,8 GB |
| Modelo base | google/gemma-4-12b-it |
| Pipeline | text-generation |
| Descargas | 749 |
| Fecha de creacion | 2026-11-24 |
| Ultima actualizacion | 2026-12-09 |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 11.907.350.576 parámetros construido sobre la arquitectura Gemma 4 de Google, partiendo del checkpoint instruct `google/gemma-4-12b-it`. No se trata de una arquitectura MoE ni híbrida SSM: es un modelo denso convencional, por lo que todos los parámetros se activan en cada paso de inferencia. El autor no detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset de ajuste ni si se emplearon técnicas de RLHF o DPO; únicamente se indica que es un "custom-tuned" orientado a uso local.

La innovación técnica destacable no reside en el entrenamiento sino en el empaquetado de inferencia y en el ecosistema de acompañamiento. El despliegue recomendado usa llama.cpp con KV-cache cuantizada a `q4_0` tanto en claves como en valores, lo que permite sostener 32.768 tokens de contexto dentro del presupuesto de VRAM objetivo. El pipeline `/nsometic` añade un enrutador de razonamiento de tres niveles y un mecanismo de verificación multi-paso (Deep-Path + Cryo-Verify) que, según el autor, mejora los resultados de matemáticas; el propio autor advierte que ejecutar el GGUF en modo de un solo paso produce un comportamiento estándar de un solo turno. Los parámetros de muestreo sugeridos son temperatura 0,30, min-p 0,05 y repeat-penalty 1,02.

## Capacidades

- Generación de texto conversacional multi-turno en alemán, inglés, francés y español.
- Razonamiento matemático con verificación multi-paso cuando se ejecuta dentro del pipeline `/nsometic` (Deep-Path + Cryo-Verify).
- Seguimiento de instrucciones estrictas (evaluado con IFEval en modos Prompt-Strict e Instruction-Strict).
- Capacidades de razonamiento por niveles mediante el enrutador de tres tiers (Standard, Medium, Heavy).
- Recuperación aumentada (RAG) de espacio de trabajo y memoria a largo plazo vía ChromaDB, como parte del ecosistema complementario.
- Embeddings multilingües mediante el embedder ONNX-INT8 incluido en el ecosistema.
- Compatibilidad con endpoints (tag `endpoints_compatible`) para despliegue como servicio de generación de texto.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada (el modelo base es de texto según los tags).

## Casos de uso

- Asistente conversacional local multilingüe: el modelo gestiona diálogos multi-turno en cuatro idiomas europeos con 32.768 tokens de contexto, adecuado para atención al usuario en entornos con requisitos de privacidad donde los datos no pueden salir del equipo.
- Razonamiento matemático asistido en estación de trabajo: ejecutado dentro del pipeline `/nsometic`, resuelve problemas de MATH-500 con verificación multi-paso sin depender de intérprete de Python ni acceso web, útil para entornos air-gapped.
- Generación y revisión de documentación técnica en varios idiomas: su cobertura de alemán, inglés, francés y español permite mantener corpus documentales coherentes en equipos europeos.
- Prototipado de agentes con RAG local: la combinación del modelo con el embedder ONNX-INT8 y ChromaDB permite construir asistentes sobre documentación interna sin infraestructura cloud.
- Seguimiento de instrucciones en pipelines de automatización: el rendimiento en IFEval lo hace apto para tareas donde se requiere respetar formatos y restricciones de salida de forma estricta.
- Evaluación e investigación de técnicas de cuantización: al publicarse solo en Q4_K_M con KV-cache q4_0, sirve como referencia reproducible para estudiar el impacto de la cuantización en contexto largo sobre un modelo de 12B.
- Despliegue en portátiles con GPU de consumo: el pico de 10,0-11,5 GB de VRAM permite ejecutarlo en tarjetas de 12 GB, habilitando asistentes de desarrollo offline.

## Benchmarks y rendimiento

| Benchmark | Modo / setup | Resultado | Notas |
|---|---|---|---|
| HuggingFaceH4/MATH-500 | Medium (Deep-Path + Cryo-Verify) | 77,4% (387/500) | Sin herramientas externas (ni Python ni web) |
| google/IFEval | Standard (Fast-Path) | 67,3% Prompt-Strict | TTFT inferior a un segundo |
| google/IFEval | Standard (Fast-Path) | 75,8% Instruction-Strict | TTFT inferior a un segundo |

El autor advierte que el 77,4% en MATH-500 se midió dentro del pipeline de verificación multi-paso `/nsometic`; ejecutar el GGUF en modo de un solo paso dará un comportamiento estándar de un solo turno, presumiblemente inferior. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10,0-11,5 GB de pico con contexto completo de 32.768 tokens y KV-cache en q4_0 (dato del autor).
- GPU recomendadas: tarjetas con al menos 12 GB de VRAM. El autor no especifica modelos concretos; por capacidad encajan RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090, A100 y H100, aunque las cifras de rendimiento por GPU no están disponibles.
- Cabe en GPU de consumo: sí, en aquellas con 12 GB o más de VRAM, siempre que se respete la cuantización Q4_K_M y la KV-cache q4_0.
- Opciones de despliegue: llama.cpp (`llama-server`), con flags `-c 32768 --cache-type-k q4_0 --cache-type-v q4_0 -ngl 99`. El tag `endpoints_compatible` sugiere compatibilidad con servidores de endpoints, pero no se detallan integraciones con vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: el autor reporta TTFT inferior a un segundo en modo Fast-Path para IFEval; no se proporcionan cifras de tokens por segundo ni de latencia en generación larga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Bloom Calcium 12B v1.0 | 11,9B (denso) | 32.768 | GGUF Q4_K_M | Gemma Terms of Use | Fine-tune de Gemma 4 12B; MATH-500 77,4% en pipeline; IFEval 67,3%/75,8% |
| google/gemma-4-12b-it (base) | 12B (denso) | no disponible en la informacion | safetensors y otros | Gemma Terms of Use | Checkpoint original sin el ajuste ni el pipeline `/nsometic`; benchmarks del fine-tune no aplicables directamente |
| Bloom Calcium 12B v1.1 | no disponible en la informacion | no disponible | GGUF | Gemma Terms of Use | Version sucesora del mismo autor; 90,9% IFEval (+23,6 pp) y 81,8% MATH-500 (+4,4 pp) segun la model card |

No se dispone de datos de benchmarks comparables de terceros (por ejemplo, otros fine-tunes de Gemma 4 12B o modelos densos de tamaño similar) en la información proporcionada.

## Limitaciones y advertencias

- El autor marca esta versión como obsoleta: existe v1.1, que es 100% autónoma y supera a v1.0 en IFEval y MATH-500; v1.0 se conserva solo con fines de archivo.
- Los resultados de MATH-500 (77,4%) dependen del pipeline externo `/nsometic` (Deep-Path + Cryo-Verify); en modo de un solo paso el rendimiento será inferior y no está cuantificado.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas más allá de la verificación multi-paso en matemáticas.
- Cobertura lingüística limitada a cuatro idiomas (de, en, fr, es); el rendimiento fuera de ellos no está documentado.
- La licencia Gemma Terms of Use y la Prohibited Use Policy imponen restricciones al uso comercial y a determinados casos de uso; es obligatorio revisarlas antes de desplegar en producción.
- No se documentan sesgos conocidos, composición del dataset de ajuste ni procesos de alineación (RLHF/DPO), lo que dificulta evaluar riesgos de sesgo.
- Solo se publica una cuantización (Q4_K_M); no hay variantes de mayor precisión ni safetensors del fine-tune en este repositorio.
- El ecosistema `/nsometic` (embedder, ChromaDB, enrutador) es necesario para reproducir los benchmarks reportados; su disponibilidad y mantenimiento no están garantizados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Insometic/Bloom-Calcium-12B-v1.0-GGUF
- Versión sucesora v1.1: https://huggingface.co/Insometic/Bloom-Calcium-12B-v1.1-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12b-it
- Benchmark MATH-500: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
- Benchmark IFEval: https://huggingface.co/datasets/google/IFEval
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
