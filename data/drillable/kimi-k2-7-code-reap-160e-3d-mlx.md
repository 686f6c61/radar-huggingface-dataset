# drillable/Kimi-K2.7-Code-REAP-160E-3D-MLX

## Resumen

Kimi-K2.7-Code-REAP-160E-3D-MLX es una conversión a MLX para Apple Silicon del checkpoint Kimi-K2.7-Code del desarrollador Moonshot AI, publicada por el usuario drillable. Se trata de una poda estructurada (REAP) del modelo original de 384 expertos a 160 expertos, seguida de una cuantización mixta de 3 y 4 bits diseñada específicamente para ejecutarse en Mac Studios de 256 GB y 512 GB con la librería estándar mlx-lm. El resultado ocupa 198,14 GiB frente a los 554,3 GiB del modelo padre, una reducción del 64,8 %.

El modelo base es un transformer MoE de tipo DeepSeek-V3 con atención MLA (Multi-head Latent Attention) y 61 capas, orientado a tareas de código y resolución de issues reales (SWE-bench). La poda REAP conserva el 91,93 % de la masa de routing con 160 expertos, umbral por debajo del cual el autor documenta un colapso severo de rendimiento (la variante de 128 expertos cayó a 11/40 en SWE-bench_Verified).

La relevancia de esta ficha radica en que demuestra que un modelo de 434.000 millones de parámetros totales puede ejecutarse en hardware de consumo profesional (Mac Studio) manteniendo un 62,5 % de resolución en SWE-bench_Verified, estadísticamente equivalente al modelo padre según el test aplicado (p = 0,375). Es una pieza relevante para quienes investigan técnicas de compresión, poda de MoE y despliegue local de modelos de código de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención MLA (familia DeepSeek-V3 / kimi_k25) |
| Parametros totales | 434.411.700.608 (aprox. 434,4 mil millones) |
| Parametros activos | no disponible (el modelo padre es MoE; el número de parámetros activos no se especifica en la información proporcionada) |
| Longitud de contexto | no disponible explícitamente; la model card menciona caché KV MLA de 2,15 GiB a 32K de contexto, lo que sugiere soporte de al menos 32K |
| Tipos de cuantizacion | Mixta: 4-bit g=32 nativo en 16 capas MoE (L1-L8 y L53-L60); 3-bit g=64 afín en 44 capas MoE intermedias (L9-L52); 4-bit g=64 afín en atención MLA, expertos compartidos, capa densa L0, embeddings y lm_head; routers y RMSNorms en BF16/FP32 |
| Idiomas soportados | no disponible |
| Licencia | modified-mit (heredada de moonshotai/Kimi-K2.7-Code; etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (MLX), cuantización afín de MLX; requiere mlx-lm |

## Arquitectura y entrenamiento

El modelo es una versión podada y cuantizada del Kimi-K2.7-Code de Moonshot AI, que a su vez sigue la arquitectura DeepSeek-V3: transformer con mezcla de expertos (MoE), atención MLA y 61 capas. La poda REAP reduce el número de expertos de 384 a 160, seleccionados para retener el 91,93 % de la masa de routing. El autor documenta una ablación con 40 issues reales de Django y SymPy en SWE-bench_Verified: con 160 expertos se obtienen 25/40 (62,5 %), mientras que con 128 expertos el rendimiento cae a 11/40 (27,5 %, p = 0,0005), lo que justifica el umbral elegido.

La innovación técnica principal es la estrategia "Drillable-3D" de precisión mixta con protección de suelo (floor-protected). Las capas MoE de los extremos (L1-L8 y L53-L60) conservan la cuantización 4-bit g=32 nativa del checkpoint INT4 original, con sesgos ajustados como `-8 * scales`; las capas intermedias (L9-L52) usan 3-bit g=64 afín de MLX en SwitchGLU; la atención MLA, los expertos compartidos, la capa densa L0, los embeddings y el lm_head usan 4-bit g=64; y los routers y RMSNorms se mantienen en BF16/FP32 para preservar la estabilidad del routing. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento con trazas de razonamiento (la model card menciona etiquetas think y advierte de bucles con decodificación greedy).
- Generación y reparación de código: el modelo está especializado en tareas de ingeniería de software, resolución de issues y parches sobre repositorios reales.
- Razonamiento multi-paso orientado a agentes de código (la evaluación SWE-bench implica aplicar parches y validar tests).
- Soporte de tool calling / function calling: no confirmado explícitamente en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Capacidades de visión o audio: no disponibles.
- Ejecución local en Apple Silicon mediante mlx-lm estándar, sin modificaciones del código de la librería.

## Casos de uso

- Resolución automática de issues en repositorios Python: el modelo puede recibir un issue y el contexto del repositorio, generar un parche y validarlo contra la suite de tests, como demuestra su evaluación en SWE-bench_Verified con 25/40 resueltos.
- Asistente de código en local para equipos con Mac Studio: al caber en 198 GiB, permite desplegar un modelo de 434 mil millones de parámetros en hardware de escritorio sin depender de la nube, útil para código propietario que no puede salir de la organización.
- Revisión de pull requests y detección de bugs: con contexto de hasta 32K y atención MLA de bajo coste de caché (2,15 GiB), puede analizar diffs grandes y múltiples archivos en una sola pasada.
- Generación de tests unitarios y parches de corrección: el modelo está entrenado y evaluado en tareas de aplicar parches que pasan tests, lo que lo hace adecuado para pipelines de CI que proponen correcciones automáticas.
- Investigación en compresión de modelos: sirve como caso de estudio reproducible de poda REAP y cuantización mixta sobre un MoE de gran escala, con ablaciones documentadas (160E frente a 128E).
- Migración y refactorización de código legacy: su capacidad de razonamiento multi-paso y contexto largo permite abordar tareas de refactorización sobre bases de código extensas.
- Despliegue en entornos con requisitos de soberanía de datos: al ejecutarse íntegramente en local con mlx-lm, evita el envío de código a APIs externas.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor y se refieren a SWE-bench_Verified con 40 issues reales de Django y SymPy.

| Modelo | Disco / memoria | Hardware | SWE-bench_Verified (40) |
|---|---:|---|---:|
| moonshotai/Kimi-K2.7-Code (384E × 61L, padre) | 554,30 GiB | 8× H200 (oficial) | 28/40 (70,0 %) |
| drillable/Kimi-K2.7-Code-REAP-160E-INT4 (origen de esta build) | 244,02 GiB | 2× H200 (vLLM estándar) | 25/40 (62,5 %, p=0,375 vs padre) |
| Este repo (160E × 61L, 3/4-bit MLX) | 198,14 GiB | Mac Studio 256/512 GB (mlx-lm) | Cuantizado desde el INT4 de 25/40; verificado strict=True |
| DeepSeek-V3.2 (671B) | ~671 GiB | 8× H200 | 24/40 (60,0 %) |
| Qwen/Qwen3.8-27B-FP8 (denso) | 28,75 GiB | 1× H100 | 21/40 (52,5 %) |
| Kimi-K2.7-Code REAP-128E × 61L (ablación descartada) | 199,69 GiB | 2× H200 | 11/40 (27,5 %, p=0,0005) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM / memoria unificada estimada: 198,14 GiB en disco; requiere un Mac Studio con 256 GB o 512 GB de memoria unificada para cargar el modelo completo.
- GPU recomendadas: Apple Silicon de gama alta (Mac Studio M-Ultra con 256 GB o 512 GB). No está pensado para GPUs NVIDIA; para esas plataformas existe el checkpoint INT4 de origen.
- ¿Cabe en GPU de consumo? No en GPUs de consumo convencionales (RTX 4090 con 24 GB, etc.). Solo cabe en Apple Silicon con memoria unificada de al menos 256 GB.
- Opciones de despliegue: mlx-lm estándar (verificado con strict=True), mediante `mlx_lm.generate` o la API de generación de mlx-lm. No se mencionan vLLM, llama.cpp ni Ollama para esta build MLX.
- Latencia y throughput: no se proporcionan cifras para esta build MLX. Como referencia, el checkpoint INT4 de origen reporta 50,9 t/s a B=1 y 24K de contexto en 2× H200, y la ablación de 128E reporta 51,1 t/s en el mismo hardware.
- Muestreo recomendado: temperatura 1,0 y top-p 0,95 (muestreo oficial de Moonshot); la decodificación greedy (temperatura 0,0) provoca bucles en las trazas de razonamiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SWE-bench_Verified | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Kimi-K2.7-Code REAP-160E-3D-MLX) | 434,4 mil millones (MoE, 160E) | al menos 32K (según caché KV) | 25/40 (62,5 %) | modified-mit | Hugging Face, MLX |
| Kimi-K2.7-Code (padre) | 384E × 61L (MoE) | no disponible | 28/40 (70,0 %) | modified-mit | Hugging Face, pesos completos |
| DeepSeek-V3.2 | 671 mil millones (MoE) | no disponible | 24/40 (60,0 %) | no disponible | Hugging Face |
| Qwen3.8-27B-FP8 | 27 mil millones (denso) | no disponible | 21/40 (52,5 %) | no disponible | Hugging Face |

## Limitaciones y advertencias

- La poda REAP a 160 expertos implica una pérdida de rendimiento respecto al padre (62,5 % frente a 70,0 % en SWE-bench_Verified), aunque el autor la considera estadísticamente no significativa con la muestra de 40 issues.
- La cuantización mixta de 3 bits en 44 capas MoE puede degradar tareas fuera del dominio de código evaluado; no se han publicado benchmarks generales (MMLU, matemáticas, multilingüe).
- La decodificación greedy produce bucles en las trazas de razonamiento; es obligatorio usar temperatura 1,0 y top-p 0,95 en producción.
- El modelo está pensado exclusivamente para Apple Silicon con mlx-lm; no es portable directamente a vLLM, TGI o llama.cpp sin reconversión.
- Requiere hardware de gama muy alta (Mac Studio de 256 GB o 512 GB); no cabe en GPUs de consumo.
- Licencia modified-mit heredada del modelo base: conviene revisar los términos exactos del archivo LICENSE antes de uso comercial, ya que la etiqueta de Hugging Face es "other".
- Riesgo de alucinación y sesgos: no se documentan en la información proporcionada; deben asumirse los del modelo base Kimi-K2.7-Code.
- Idiomas soportados no confirmados; el foco declarado es código, principalmente Python según los benchmarks.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica poca validación comunitaria externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/drillable/Kimi-K2.7-Code-REAP-160E-3D-MLX
- Modelo base: https://huggingface.co/moonshotai/Kimi-K2.7-Code
- Checkpoint INT4 de origen: https://huggingface.co/drillable/Kimi-K2.7-Code-REAP-160E-INT4
- Licencia del modelo base: https://huggingface.co/moonshotai/Kimi-K2.7-Code/blob/main/LICENSE
- Librería mlx-lm: no se proporciona enlace en la información disponible.
