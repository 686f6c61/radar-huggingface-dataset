# goodmai/Qwen3.8-27B-GSQ-RCO-IQ3_S-Basalt-Native

## Resumen

Qwen3.8-27B-GSQ-RCO-IQ3_S-Basalt-Native es una cuantización de precisión mixta del modelo base Qwen/Qwen3.8-27B, publicada por el usuario goodmai dentro del ecosistema Basalt. Se distribuye como safetensors fragmentados en tres shards y está pensada para ejecución nativa en Apple Silicon mediante el runtime Basalt, que habla MLX/Metal sin necesidad de Python. El esquema de cuantización combina superbloques IQ3_S con GSQ-RCO, un formato no uniforme orientado a preservar la calidad del modelo original con un peso en disco de 11,76 GB.

El problema que resuelve es doble: por un lado, permite ejecutar un modelo de aproximadamente 11.700 millones de parámetros en equipos Apple con 24 GB de memoria unificada; por otro, evita la recuantización al convertir desde GGUF a safetensors, manteniendo los superbloques originales para que los kernels Metal los consuman directamente. Es relevante ahora porque el ecosistema de inferencia local en macOS está migrando de pipelines Python a runtimes nativos en Swift, y este tipo de conversiones preservan la fidelidad numérica del formato cuantizado.

Los metadatos del Hub indican una arquitectura de la familia Qwen3.5 (tag `qwen3_5`) con 11.729.317.376 parámetros almacenados, licencia Apache 2.0 y pipeline de generación de texto conversacional. No se publican datos sobre longitud de contexto, idiomas soportados ni composición del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5 (tag `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 11.729.317.376 (según metadatos del Hub; el nombre del repo indica 27B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ3_S con superbloques GSQ-RCO (cuantización no uniforme de 3 bits); etiqueta de 8-bit en los tags del Hub |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors fragmentado en 3 shards (11,8 GB de repo); conversión nativa desde GGUF |
| Libreria / runtime | MLX (Basalt, Swift 6.4, Apple Silicon) |
| Modelo base | Qwen/Qwen3.8-27B |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base más allá del tag `qwen3_5`, que sitúa los pesos en la familia Qwen3.5. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. Lo que sí se detalla es el proceso de conversión: Basalt transforma el archivo `Qwen3.8-27B-GSQ-RCO-IQ3_S.gguf` en safetensors nativos mediante el comando `basalt models convert --grid native`, preservando los superbloques IQ3_S/GSQ-RCO sin recuantizar.

La innovación técnica destacable es precisamente esa preservación: en lugar de descomprimir y volver a cuantizar los pesos, los kernels `GGUFLinear` e `IQMetalKernels` consumen los superbloques directamente en Metal. Esto reduce la pérdida de calidad asociada a la doble cuantización y permite que un modelo de 11,7 mil millones de parámetros ocupe 11,76 GB en disco y se ejecute en un Apple M4 Pro con 24 GB de memoria unificada.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Toma de decisiones estructuradas: la model card reporta una puntuación de 300/300 (100,0 %) en una prueba denominada "System One Structured Decisions".
- Ejecución local en Apple Silicon mediante Basalt, con servidor compatible con la API de OpenAI (`/v1/*`), la API de Anthropic (`/v1/messages`) y MCP (`basalt serve --mcp`).
- Capacidades de razonamiento, código, matemáticas, tool calling o visión: no disponibles en la información proporcionada.
- Soporte multilingüe: no disponible.

## Casos de uso

- Asistente conversacional local en macOS: el modelo se sirve con `basalt serve --model ... --rest` y expone un endpoint compatible con OpenAI, de modo que cualquier cliente existente puede apuntar a `localhost` sin modificar el código.
- Automatización de decisiones estructuradas: la puntuación de 300/300 en "System One Structured Decisions" lo hace adecuado para flujos donde el modelo debe elegir entre opciones predefinidas (enrutado de intenciones, clasificación de tickets, selección de herramientas).
- Integración con agentes vía MCP: el flag `--mcp` permite conectar el modelo a servidores Model Context Protocol, útil para asistentes de escritorio que necesitan leer archivos o invocar herramientas locales.
- Sustitución de la API de Anthropic en prototipos: al exponer `/v1/messages`, se puede usar como backend local para clientes escritos contra la API de Claude, reduciendo costes en desarrollo y pruebas.
- Evaluación de cuantizaciones: el repo sirve como referencia reproducible para comparar IQ3_S/GSQ-RCO frente a alternativas de 4 bits (la model card cita un teacher GPTQ de 4 bits con perplejidad 4,130 frente a 4,169 de esta versión).
- Inferencia sin Python en entornos Apple: al ejecutarse con un binario Swift, encaja en equipos donde no se quiere mantener un stack de Python/CUDA, como estaciones de trabajo de desarrollo en macOS.

## Benchmarks y rendimiento

| Metrica | Valor | Referencia |
|---|---|---|
| Perplejidad 16k (`pplMean16k`) | 4,169 | Teacher GPTQ 4-bit: 4,130 (+0,9 %); RTN afín 3-bit: 4,702 |
| System One Structured Decisions | 300/300 (100,0 %) | No disponible |
| Huella en disco | 11,76 GB (3 shards) | Medido en Apple M4 Pro, 24 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 11,76 GB de pesos; con overhead de contexto y KV cache, el autor lo ejecuta en un Apple M4 Pro con 24 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M4 Pro 24 GB verificado por el autor); no hay datos para GPUs NVIDIA o AMD.
- Compatibilidad con GPU de consumo: sí, en Apple Silicon de gama alta con al menos 24 GB de memoria unificada; no disponible para RTX 4090 u otras.
- Opciones de despliegue: Basalt v0.11.0 o superior (runtime nativo Swift/MLX); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI, ya que el formato es safetensors nativo de Basalt y no GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| Qwen3.8-27B-GSQ-RCO-IQ3_S-Basalt-Native | 11,73 B (metadatos) | No disponible | IQ3_S / GSQ-RCO | Apache 2.0 | Basalt (MLX, Apple Silicon) |
| Qwen/Qwen3.8-27B (base) | No disponible | No disponible | Original (sin cuantizar) | Apache 2.0 | No disponible |
| Teacher GPTQ 4-bit (citado en la model card) | No disponible | No disponible | GPTQ 4-bit | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (por ejemplo, otras cuantizaciones de Qwen3.8-27B o modelos de tamaño similar en el ecosistema MLX).

## Limitaciones y advertencias

- La cuantización IQ3_S introduce una pérdida medible de calidad: la perplejidad a 16k es un 0,9 % superior a la del teacher GPTQ de 4 bits.
- No se documentan sesgos conocidos, idiomas soportados ni comportamiento fuera del inglés; la ausencia de datos impide evaluar riesgos multilingües.
- Riesgo de alucinación: inherente al modelo base; no hay evaluaciones publicadas de fidelidad factual.
- Restricción de plataforma: el formato safetensors nativo de Basalt solo es consumible por ese runtime en Apple Silicon; no es portable a CUDA ni a llama.cpp sin reconversión.
- La licencia Apache 2.0 del repo cubre los pesos, pero la model card advierte de que cada repositorio de modelo lleva su propia licencia de pesos.
- El nombre del repo indica 27B mientras que los metadatos del Hub registran 11,73 mil millones de parámetros; conviene verificar el tamaño real antes de planificar despliegues.
- No hay información sobre longitud de contexto máxima, lo que impide garantizar casos de uso con ventanas largas.
- El número de descargas (329) y de likes (0) sugiere un modelo poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/Qwen3.8-27B-GSQ-RCO-IQ3_S-Basalt-Native
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Basalt v0.23.0 (GitHub): https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Basalt v0.11.0 (GitHub): https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Web de Basalt: https://bas-alt.vercel.app
- Agent Index (llms.txt): https://bas-alt.vercel.app/llms.txt
- ModelScope Index: https://www.modelscope.ai/models/goodmai/Basalt
- Lanzador de un clic: https://goodmai-run-with-basalt.static.hf.space/
