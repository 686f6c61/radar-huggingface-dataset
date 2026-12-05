# Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Fast-MLX

## Resumen

Qwen4-35B-A3B-uncensored-SpeedD3-Fast-MLX es una cuantizacion mixta de precision en formato MLX del modelo Qwen4-35B-A3B, un transformer de tipo mixture of experts (MoE) desarrollado originalmente por el equipo Qwen de Alibaba. Esta version concreta la publica el usuario Jakevin, que parte de su propio modelo base abliterado (Jakevin/Qwen4-35B-A3B-uncensored-MLX) y aplica una receta de cuantizacion optimizada para ancho de banda en Apple Silicon, denominada Speed-D3, con el objetivo de reducir el peso en disco y el consumo de memoria durante la inferencia sin degradar en exceso la calidad.

El modelo resuelve el problema de desplegar un MoE de gran tamano en hardware de consumo Apple: el repo ocupa 26,7 GB y el pico de memoria medido en un M4 Pro es de 27,73 GB, lo que permite ejecutarlo en equipos con 32 GB de memoria unificada. La arquitectura subyacente combina expertos enrutados con capas Gated DeltaNet y QSA (atencion con indexado), ademas de una tabla n-gram PLE de 20B parametros cuantizada a 2 bits para ahorrar espacio.

Es relevante ahora porque demuestra una receta de cuantizacion granular por tipo de tensor (4, 6, 8 y 2 bits segun el modulo) aplicada a un MoE hibrido, con metricas de perplexity y KL publicadas frente a una referencia Q8_0. La licencia es Apache-2.0 y los idiomas declarados son ingles y chino. El modelo esta marcado como abliterated y uncensored, y el propio autor lo restringe a uso de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con Gated DeltaNet y QSA (atencion con indexado) |
| Parametros totales | 55.518.002.048 (55,5B) |
| Parametros activos | 35B (denominacion A3B del modelo base; no disponible el desglose exacto de activos por token) |
| Longitud de contexto | No disponible (smoke test verificado con presupuesto QSA de decodificacion >2048 tokens) |
| Tipos de cuantizacion | Mixta: 4 bits (expertos enrutados, Gated DeltaNet, QSA, expertos compartidos), 6 bits (lm_head), 8 bits (hyper-connections, in_proj_a/b de DeltaNet, embed_tokens), 2 bits (tabla n-gram PLE de 20B), BF16/F32 (routers, norms, conv1d, indexador QSA) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors en formato MLX (libreria mlx), group_size=64, mode=affine |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture of experts con 55,5B parametros totales y una denominacion comercial de 35B-A3B. Incorpora capas Gated DeltaNet (una variante de atencion lineal con estado recurrente) y capas QSA con indexado, ademas de hyper-connections y una tabla n-gram PLE de 20B parametros. La cuantizacion Speed-D3 respeta esta estructura asignando precision diferencial: los expertos enrutados y las proyecciones principales de atencion van a 4 bits con group_size 64, el lm_head a 6 bits, los tensores sensibles (hyper-connections, proyecciones in_proj_a/b y embeddings) a 8 bits, y la tabla PLE a 2 bits, lo que reduce su peso de 11,52 GB a 6,40 GB. Routers, normas, conv1d e indexador QSA se mantienen en BF16/F32.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original. El autor indica que la version uncensored se obtuvo mediante abliteration con alpha=1.5 en la capa L20, aplicada sobre los pesos BF16 oficiales, y que esta cuantizacion se construyo directamente desde esos pesos BF16 sin torre de vision ni MTP. El modelo es text-only.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento multi-turno con contexto extendido (smoke test verificado por encima de 2048 tokens con presupuesto QSA).
- Modo thinking desactivable; las mediciones de rechazo se hicieron con thinking off y decodificacion greedy.
- Reduccion de rechazos ante peticiones potencialmente daninas: 1 de 32 prompts en la comprobacion del autor (3,1%).
- Inferencia optimizada para Apple Silicon mediante mlx-lm.
- No incluye torre de vision ni modulo MTP segun la model card.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.
- No se documenta soporte de agentes multi-paso en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteration comparando la tasa de rechazo (3,1%) frente al modelo original, en un entorno controlado y con fines academicos.
- Despliegue local en estaciones Apple Silicon: con 26,7 GB en disco y 27,73 GB de pico de memoria, encaja en un Mac con 32 GB de memoria unificada para prototipos y demos sin GPU dedicada.
- Generacion de texto en ingles y chino: adecuado para tareas de redaccion, resumen y traduccion bidireccional entre ambos idiomas en entornos de investigacion.
- Experimentacion con cuantizacion mixta: la receta Speed-D3 sirve como referencia para evaluar el impacto de precisiones por tensor (4/6/8/2 bits) en perplexity y KL frente a una referencia Q8_0.
- Analisis de robustez conversacional: util para probar el comportamiento del modelo ante prompts adversarios y medir la consistencia de sus respuestas.
- Evaluacion de rendimiento en MLX: con 657 tok/s de prefill y 47 tok/s de decodificacion medidos en M4 Pro, sirve para comparar backends y recetas de cuantizacion en hardware Apple.

## Benchmarks y rendimiento

Mediciones del autor en Apple M4 Pro con mlx-lm estandar, sobre WikiText-2 (chunks 0-19, c=512, 5.100 tokens evaluados) frente a la referencia GGUF Q8_0 abliterada (ppl_ref=7,2751):

| Metrica | Valor |
|---|---|
| Tamano en disco | 26,726 GB (26.726.497.768 bytes) |
| Bytes activos por token | 2232,6 MB |
| Pico de memoria MLX | 27,73 GB |
| Tiempo de primera carga | 7,83 s |
| Perplexity (PPL) | 7,7882 |
| KL media frente a referencia | 0,176094 |
| Mismo Top-1 | 83,35% |
| Prefill (512 tokens) | 657,31 tok/s |
| Decodificacion (128 tokens) | 47,02 tok/s |
| Smoke test de contexto largo | Superado (decodificacion verificada con presupuesto QSA >2048) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 27,73 GB de pico medido en MLX; se recomienda un equipo con al menos 32 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (medido en M4 Pro); no aplica a GPU NVIDIA por el formato MLX.
- Cabe en GPU de consumo Apple: si, en equipos con 32 GB o mas de memoria unificada.
- Opciones de despliegue: mlx-lm (libreria declarada); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput medidos en M4 Pro: 657,31 tok/s en prefill de 512 tokens y 47,02 tok/s en decodificacion de 128 tokens; primera carga en 7,83 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-SpeedD3-Fast-MLX (este) | 55,5B totales | No disponible | MLX safetensors (mixto 2-8 bits) | Apache-2.0 | 26,7 GB, PPL 7,7882, 47 tok/s decode en M4 Pro |
| Jakevin/Qwen4-35B-A3B-uncensored-MLX (base) | 55,5B totales | No disponible | MLX safetensors | Apache-2.0 | Mismo overlay de abliteration; cuantizacion previa |
| Qwen/Qwen4-35B-A3B (original) | 55,5B totales | No disponible | Safetensors BF16 | Apache-2.0 | Modelo oficial sin abliterar; pesos BF16 de referencia |

No se dispone de datos de rendimiento comparables de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated y uncensored: la reduccion de rechazos (3,1% en la prueba del autor) implica mayor probabilidad de generar contenido danino, sesgado o inapropiado; el autor lo restringe a uso de investigacion.
- Riesgo de alucinacion no cuantificado; no hay benchmarks de fidelidad factual en la informacion disponible.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- La cuantizacion mixta introduce degradacion medible: PPL 7,7882 frente a 7,2751 de la referencia Q8_0, con solo 83,35% de coincidencia en Top-1.
- Formato MLX: no es portable a ecosistemas CUDA ni a llama.cpp/Ollama sin conversion adicional.
- Sin torre de vision ni MTP: no admite entradas multimodales ni decodificacion especulativa con MTP.
- Aunque la licencia es Apache-2.0, el uso comercial de un modelo abliterated puede conllevar riesgos legales y reputacionales; se recomienda revision juridica antes de produccion.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Fast-MLX
- Modelo base (abliterado MLX): https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-MLX
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
