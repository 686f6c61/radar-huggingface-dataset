# Jakevin/Qwen4-35B-A3B-SpeedD3-Fast-MLX

## Resumen

Qwen4-35B-A3B-SpeedD3-Fast-MLX es una cuantizacion mixta en formato MLX del modelo Qwen4-35B-A3B, publicada por el usuario Jakevin. No se trata de un modelo entrenado desde cero, sino de una conversion de los pesos oficiales en BF16 a un esquema de precision mixta optimizado para ancho de banda de memoria, pensado para ejecucion local en hardware Apple Silicon mediante la libreria mlx-lm. El objetivo declarado es reducir el tamano en disco y el consumo de memoria por token manteniendo una perplejidad cercana a la referencia cuantizada Q8_0.

El modelo base pertenece a la familia Qwen4 con arquitectura MoE (mezcla de expertos) y un total de 55.518.002.048 parametros reales segun los safetensors, aunque el nombre comercial indica 35B-A3B (aproximadamente 3 mil millones de parametros activos por token). La receta Speed-D3 combina capas de 4, 6 y 8 bits segun la sensibilidad de cada modulo, e incluye una tabla PLE de n-gramas de 20B en 2 bits que domina buena parte del ahorro de espacio.

Es relevante ahora porque demuestra una via practica para desplegar modelos MoE grandes en equipos de consumo con memoria unificada, con metricas medidas de rendimiento y fidelidad respecto al original. La licencia Apache-2.0 heredada del modelo base facilita su uso comercial, aunque la model card no documenta evaluaciones de capacidad mas alla de perplejidad y KL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con Gated DeltaNet, QSA y Hyper-Connections |
| Parametros totales | 55.518.002.048 (segun safetensors) |
| Parametros activos | Aproximadamente 3B (denominacion A3B; no confirmado en la model card) |
| Longitud de contexto | No disponible (la prueba de humo verifica decodificacion con presupuesto QSA >2048) |
| Tipos de cuantizacion | Mixta: 4 bits (expertos enrutados, shared experts, DeltaNet, QSA), 6 bits (lm_head), 8 bits (hc_*, in_proj_a/b, embed_tokens), 2 bits (tabla PLE de n-gramas de 20B), BF16/F32 (routers, norms, conv1d, indexador QSA) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con modulos adicionales que la model card de la cuantizacion identifica explicitamente: capas Gated DeltaNet (con proyecciones in_proj_qkv, in_proj_z, in_proj_a/b y out_proj), atencion QSA (q/k/v/o_proj e indexador propio) y Hyper-Connections (hc_*). Esta cuantizacion es solo de texto: excluye el modulo MTP y la torre de vision presentes en el modelo original. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica de esta publicacion es la receta de cuantizacion Speed-D3, orientada a ancho de banda: asigna 4 bits a los expertos enrutados y a los modulos de atencion, eleva a 6 bits la lm_head y a 8 bits las conexiones residuales y los embeddings, y comprime la tabla PLE de n-gramas de 20B a 2 bits (6,40 GB frente a 11,52 GB en 4 bits). Los routers, normalizaciones, convoluciones 1D y el indexador QSA se mantienen en BF16/F32 para preservar la estabilidad del enrutamiento. El resultado son 26,726 GB en disco y 2232,6 MB de bytes activos por token.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline text-generation y los tags conversational.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4 (no evaluados en esta cuantizacion).
- Capacidades multilingues limitadas a ingles y chino.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision: excluidas explicitamente (sin torre de vision).
- Modo thinking: no disponible en la informacion proporcionada.
- Capacidad de contexto largo: la prueba de humo verifica decodificacion con presupuesto QSA superior a 2048 tokens.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo ocupa 26,73 GB en disco y alcanza 27,73 GB de memoria MLX pico, por lo que encaja en equipos con memoria unificada de 32 GB o superior, permitiendo ejecutar un MoE de 55B sin GPU dedicada.
- Prototipado de asistentes conversacionales en ingles o chino: la ventana de contexto verificada (>2048 tokens) permite mantener dialogos multi-turno en local antes de escalar a infraestructura.
- Evaluacion de tecnicas de cuantizacion: la publicacion incluye perplejidad, KL medio, porcentaje de top-1 coincidente y throughput, lo que la convierte en una referencia util para comparar recetas de precision mixta sobre el mismo modelo base.
- Generacion de codigo en flujos de desarrollo offline: al ejecutarse integramente en local sin llamadas a API, es adecuada para entornos con requisitos de privacidad, siempre que se valide la calidad tras la cuantizacion.
- Procesamiento de documentos en chino e ingles: el soporte bilingue del modelo base permite tareas de resumen y extraccion en ambos idiomas en un portatil Apple.
- Despliegue de bajo coste para pruebas A/B: con 46,90 tok/s de decodificacion en un M4 Pro, sirve para validar prompts y flujos antes de migrar a un despliegue en servidor con los pesos completos.
- Investigacion sobre arquitecturas hibridas: al conservar en BF16/F32 los routers y el indexador QSA, es util para estudiar el comportamiento del enrutamiento MoE bajo cuantizacion agresiva de los expertos.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en Apple M4 Pro con mlx-lm estandar, sobre WikiText-2 (chunks 0-19, c=512, 5100 tokens evaluados) frente a la referencia Q8_0 GGUF (ppl_ref = 7,2608):

| Metrica | Valor |
|---|---|
| Tamano en disco | 26,726 GB (26.726.497.768 bytes) |
| Bytes activos por token | 2232,6 MB |
| Memoria MLX pico | 27,73 GB |
| Tiempo de primera carga | 7,74 s |
| Perplejidad (PPL) | 7,6974 |
| KL medio vs referencia | 0,176089 |
| Top-1 coincidente | 84,29 % |
| Prefill (512 tokens) | 658,69 tok/s |
| Decodificacion (128 tokens) | 46,90 tok/s |
| Prueba de contexto largo | Superada (decodificacion verificada con presupuesto QSA >2048) |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada: 27,73 GB pico medidos en MLX; se recomienda un equipo con al menos 32 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria suficiente (las mediciones se realizaron en un M4 Pro). No hay datos para A100, H100 ni RTX 4090, ya que el formato MLX esta orientado a Apple Silicon.
- Cabe en GPU de consumo: si, en equipos Apple con 32 GB o mas de memoria unificada; no es compatible de forma nativa con GPU NVIDIA por el formato MLX.
- Opciones de despliegue: mlx-lm (libreria declarada). Otras opciones como vLLM, llama.cpp, Ollama o TGI no estan soportadas para este formato.
- Latencia y throughput: 658,69 tok/s en prefill de 512 tokens y 46,90 tok/s en decodificacion de 128 tokens en M4 Pro; primera carga en 7,74 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-SpeedD3-Fast-MLX (este) | 55,5B totales, ~3B activos | No disponible (>2048 verificado) | MLX safetensors, 26,73 GB | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 55,5B totales, ~3B activos | No disponible | BF16 safetensors | Apache-2.0 | Hugging Face |
| Referencia Q8_0 GGUF del autor | 55,5B totales, ~3B activos | No disponible | GGUF Q8_0 | Apache-2.0 | Uso interno como referencia (ppl 7,2608) |

No se dispone de datos de benchmarks de capacidad para comparar el rendimiento funcional con alternativas de la misma categoria; la comparativa se limita a formato, tamano y licencia.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad: perplejidad de 7,6974 frente a 7,2608 de la referencia y solo 84,29 % de coincidencia en top-1, lo que puede degradar tareas sensibles como razonamiento o codigo.
- La tabla PLE de n-gramas de 20B se comprime a 2 bits, el nivel mas agresivo de la receta; su impacto en la calidad no se desglosa en la model card.
- Modelo solo de texto: no incluye torre de vision ni modulo MTP del modelo base.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- El formato MLX restringe el despliegue a hardware Apple Silicon; no es portable a GPU NVIDIA ni a servidores x86 convencionales.
- Riesgo de alucinacion y sesgos del modelo base no evaluados en esta publicacion; no hay analisis de seguridad ni de sesgo.
- Publicacion con 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de las metricas declaradas.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B antes de desplegar en produccion.
- No se documentan resultados de benchmarks de capacidad, por lo que la idoneidad para tareas concretas debe validarse empiricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Fast-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Libreria MLX: no disponible en la informacion proporcionada (referencia implicita a mlx-lm)
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada
