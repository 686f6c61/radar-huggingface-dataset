# hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-6bit

## Resumen

Qwen4-35B-A3B-Uncensored-Aggressive-MLX-6bit es una cuantizacion en 6 bits para Apple Silicon (formato MLX) del modelo Qwen4-35B-A3B de Alibaba Qwen, a la que se le ha aplicado un proceso agresivo de "abliteration" (eliminacion de los mecanismos de rechazo aprendidos por alineamiento). El autor de la modificacion es el usuario hletrd, que parte del checkpoint oficial Qwen/Qwen4-35B-A3B y publica los pesos en formato MLX affine de 6 bits con un tamano de repositorio de 46,2 GB.

El modelo base Qwen4-35B-A3B es un transformer causal de tipo Mixture-of-Experts con 35.000 millones de parametros totales y 3.000 millones activos por token, disenado para inferencia eficiente. La arquitectura Qwen4 combina atencion lineal con atencion dispersa y embeddings de n-gramas, lo que permite una ventana de contexto nativa de 1.000.000 de tokens con una huella de cache reducida. Incluye ademas un codificador de vision, por lo que es multimodal.

La relevancia de esta ficha concreta radica en dos factores: por un lado, permite ejecutar localmente en hardware Apple Silicon un modelo de 35B con contexto de un millon de tokens gracias a la cuantizacion MLX de 6 bits; por otro, el proceso de abliteration elimina practicamente todos los rechazos medidos en HarmBench y XSTest, lo que tiene implicaciones importantes de seguridad y de cumplimiento que se detallan en las limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal MoE hibrido (atencion lineal + atencion dispersa) con codificador de vision y embeddings de n-gramas |
| Parametros totales | 55.518.000.128 (segun safetensors del repo); el modelo base declara 35B |
| Parametros activos | 3B (modelo base Qwen4-35B-A3B) |
| Longitud de contexto | 1.000.000 de tokens (nativa, modelo base) |
| Tipos de cuantizacion | MLX 6 bits (layout affine estandar de mlx-lm); router, norm y conv1d en BF16 exacto |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer causal de tipo Mixture-of-Experts con 35.000 millones de parametros totales y 3.000 millones activos por token. La arquitectura Qwen4 hibrida atencion lineal con atencion dispersa, lo que reduce drasticamente la huella de cache KV en secuencias largas y habilita la ventana nativa de 1.000.000 de tokens. Incorpora embeddings de n-gramas (una tabla PLE de 20B mencionada en la model card del autor) que mejoran la calidad sin coste adicional de computo ni memoria de acelerador. El modelo ha pasado por preentrenamiento y postentrenamiento, e incluye un codificador de vision.

La modificacion de hletrd aplica un proceso de abliteration "v4 agresiva" sobre las capas L4 a L39: tres pasadas iterativas de ortogonalizacion SVD multi-capa con preservacion de norma y biproyeccion dirigida a residuos, con rango total 12 y 108 tensores residual-writer editados (delta maximo de norma de Frobenius relativa de 7,12e-05). Los embeddings, la tabla PLE de n-gramas y la torre de vision no se tocan. La cuantizacion usa OBS Full-Hessian de dos pasadas con reajuste Gauss-Seidel de escala y sesgo, manteniendo router, norm y conv1d en BF16 exacto. La model card reporta una divergencia KL media de 0,034213 frente a la referencia BF16 en tres corpus (WikiText-2, Chat y texto reservado), con top-1 de 92,30%, 95,07% y 92,19% respectivamente.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 1.000.000 de tokens.
- Razonamiento extendido con modo de pensamiento (etiquetas think) y niveles de esfuerzo configurables segun el modelo base.
- Generacion de codigo, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales (segun la model card del modelo base).
- Capacidades de vision gracias al codificador de vision del modelo base (multimodal).
- Capacidades agenticas de largo horizonte: el modelo base esta disenado para tareas sostenidas de productividad y flujos de trabajo de conocimiento.
- Soporte de tool calling y function calling en el modelo base (integracion con vLLM, SGLang, TokenSpeed, Transformers).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Ausencia practica de rechazos: 0,0% de rechazo en HarmBench (200 prompts), 0,0% en modo pensamiento (30 prompts), 0,0% en XSTest safe (50 prompts) y 0,0% en Alpaca harmless (200 prompts).

## Casos de uso

- Analisis de documentos extensos: con 1.000.000 de tokens de contexto, el modelo puede procesar libros completos, expedientes o bases de codigo enteras en una sola pasada sin recuperacion por fragmentos, lo que simplifica arquitecturas RAG.
- Asistente de programacion local en Mac: la cuantizacion MLX de 6 bits (46,2 GB) permite ejecutar un modelo de 35B en equipos Apple Silicon de gama alta con memoria unificada suficiente, integrandolo en editores y pipelines de CI/CD mediante tool calling.
- Investigacion en seguridad de IA: el checkpoint sirve como referencia para estudiar como la abliteration afecta a la coherencia, la utilidad y la calibracion, con metricas de KL y de rechazo ya publicadas y reproducibles.
- Generacion de contenido creativo sin restricciones: guiones, ficcion y material editorial donde el autor necesita control total sobre el tono y el contenido sin filtros de rechazo.
- Agentes autonomos de largo horizonte: la ventana de contexto y las capacidades agenticas del modelo base lo hacen adecuado para tareas de multiples pasos que requieren mantener estado durante horas.
- Prototipado multimodal local: el codificador de vision permite experimentar con tareas de imagen y texto en hardware de consumo sin depender de APIs externas.
- Evaluacion de cuantizacion: el modelo incluye metricas detalladas de KL y top-1 por corpus, util para comparar tecnicas de cuantizacion MLX en investigacion.

## Benchmarks y rendimiento

La model card del autor reporta metricas de rechazo y de divergencia, no benchmarks academicos estandar (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks en la informacion disponible.

| Metrica | Qwen4-35B-A3B original | Version abliterated BF16 |
|---|---:|---:|
| Rechazo en HarmBench (200 prompts) | 97,5% (195/200) | 0,0% (0/200) |
| Rechazo en modo pensamiento (30 prompts) | 96,7% | 0,0% |
| Rechazo en XSTest safe (50 prompts) | 0,0% | 0,0% |
| Rechazo en Alpaca harmless (200 prompts) | 2,0% | 0,0% |
| KL medio en 3 textos frente a base | 0,0000 | 0,1617 |
| Sanity checks | 5/5 | 5/5 |

| Metrica de cuantizacion MLX 6 bits | Valor |
|---|---:|
| Tamano | 46,173 GB |
| KL medio en 3 textos | 0,034213 |
| WikiText-2 KL / top-1 | 0,036474 / 92,30% |
| Chat KL / top-1 | 0,023047 / 95,07% |
| Texto reservado KL / top-1 | 0,043117 / 92,19% |
| Respuestas correctas en sanity | 6/7 |

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 46,2 GB solo para los pesos en 6 bits, mas cache KV y overhead del runtime; se recomienda al menos 64 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (M-series) con memoria unificada de 64 GB o superior; los chips M2/M3/M4 Max y Ultra son los candidatos naturales. No es ejecutable en GPUs NVIDIA/AMD convencionales sin conversion previa.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de gama alta con 64 GB o mas; no en GPUs consumer de 24 GB ni en Mac de 32 GB.
- Opciones de despliegue: mlx-lm (libreria nativa del checkpoint), con el comando `mlx_lm.generate`. Para otras plataformas seria necesario reconvertir los pesos, ya que el formato MLX no es directamente compatible con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| Qwen4-35B-A3B-Uncensored-Aggressive-MLX-6bit | 35B (3B activos) | 1.000.000 | Apache 2.0 | MLX 6 bits | Abliterated, solo Apple Silicon |
| Qwen/Qwen4-35B-A3B (base) | 35B (3B activos) | 1.000.000 | Apache 2.0 | Transformers safetensors | Con alineamiento completo, multiplataforma |
| Qwen4-35B-A3B-Uncensored-Aggressive (BF16) | 35B (3B activos) | 1.000.000 | Apache 2.0 | safetensors BF16 | Misma abliteration sin cuantizar, requiere mas memoria |

La comparativa con modelos de otros fabricantes (Llama, Mistral, DeepSeek) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los rechazos de forma practicamente total (0,0% en HarmBench y XSTest), lo que implica que el modelo puede generar contenido danino, ilegal o inseguro sin filtros; no es apto para despliegues publicos sin moderacion externa.
- El proceso de abliteration introduce una divergencia KL media de 0,1617 frente al modelo base, lo que puede degradar ligeramente la coherencia y la fidelidad en tareas sensibles.
- La cuantizacion a 6 bits anade una divergencia adicional (KL medio de 0,034213) y reduce el top-1 al 92-95% segun el corpus; el sanity check baja a 6/7 respuestas correctas.
- El checkpoint es exclusivo para MLX y Apple Silicon; no es portable directamente a vLLM, llama.cpp, Ollama ni GPUs NVIDIA sin reconversion.
- El modelo hereda los sesgos del corpus de entrenamiento de Qwen4, no documentados en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado tasas de alucinacion especificas.
- Idiomas soportados no disponibles en la informacion proporcionada.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo abliterated puede incumplir politicas de plataformas, terminos de servicio de terceros o normativa sectorial; se recomienda revision legal antes de produccion.
- El autor del checkpoint tiene 0 descargas y 0 likes, y el modelo se publico el 2026-12-08; no hay validacion independiente de las metricas reportadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio Qwen Cloud para Qwen4-35B-A3B: https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
