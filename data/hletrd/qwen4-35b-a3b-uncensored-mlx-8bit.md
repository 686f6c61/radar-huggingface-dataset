# hletrd/Qwen4-35B-A3B-Uncensored-MLX-8bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario hletrd. El modelo base es un transformer MoE disperso de la familia Qwen4, disenado por el equipo Qwen para inferencia eficiente en contextos largos y aplicaciones agenticas de horizonte prolongado. Esta version concreta anade una "abliteracion" (v3) que elimina los mecanismos de rechazo del modelo original, orientada a usuarios que necesitan respuestas sin filtros de seguridad en entornos controlados.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: una arquitectura hibrida de atencion lineal y dispersa con ventana nativa de 1.000.000 de tokens, un proceso de cuantizacion de alta fidelidad (KL media de 0,027946 sobre tres corpus) y una modificacion de pesos que reduce la tasa de rechazo en HarmBench del 97,5% al 1,5%. El resultado es un checkpoint de 60,3 GB que cabe en equipos Apple Silicon con memoria unificada abundante y que se ejecuta con `mlx-lm` u `oMLX`.

El modelo tiene 55.518.000.128 parametros totales segun los safetensors, de los cuales solo una fraccion se activa por token al ser MoE (la nomenclatura A3B sugiere aproximadamente 3.000 millones de parametros activos). Incluye torre de vision (333 tensores) y una tabla de embeddings n-gram de 20B, lo que amplia sus capacidades mas alla del texto puro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (atencion lineal + atencion dispersa), con torre de vision y embeddings n-gram |
| Parametros totales | 55.518.000.128 (55,5B) |
| Parametros activos | aproximadamente 3B (segun nomenclatura A3B; no confirmado en la informacion) |
| Longitud de contexto | 1.000.000 tokens (ventana nativa del modelo base Qwen4) |
| Tipos de cuantizacion | 8 bits affine MLX (gs=64), con router/norm/conv1d en BF16 exacto |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), mas `model-mtp.safetensors` opcional para decodificacion especulativa |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida que combina atencion lineal con atencion dispersa, lo que reduce drasticamente la huella de cache KV y acelera la inferencia en secuencias largas, permitiendo una ventana nativa de 1.000.000 de tokens. Incorpora ademas embeddings n-gram (una tabla PLE de 20B parametros) que mejoran la calidad del modelo sin coste adicional de computo ni memoria de acelerador. La variante incluye una torre de vision con 333 tensores, por lo que el modelo base es multimodal.

Esta publicacion concreta aplica dos transformaciones sobre el modelo base. Primero, una abliteracion v3 mediante ortogonalizacion SVD multi-capa con preservacion de norma y biproyeccion iterativa de dos pasadas sobre las capas 10 a 39 (90 tensores editados, delta maximo de norma de Frobenius relativa de 5,65e-05); las capas 0-9, los embeddings, la tabla PLE y la torre de vision quedan intactos. Segundo, una cuantizacion MLX de 8 bits con OBS Full-Hessian de dos pasadas y refit Gauss-Seidel de escala y sesgo, manteniendo router, normas y conv1d en BF16 exacto. El checkpoint incluye un drafter MTP de 912,9 MB (76 tensores `mtp.*`) para decodificacion especulativa en oMLX.

## Capacidades

- Generacion de texto conversacional y de formato largo con contexto de hasta 1.000.000 de tokens.
- Razonamiento multi-paso y modo "thinking" (el modelo base lo soporta; la abliteracion elimina los rechazos tambien en ese modo, con 0,0% de rechazo medido).
- Capacidades de vision gracias a la torre de vision intacta (333 tensores sin modificar).
- Procesamiento de codigo y matematicas (capacidades heredadas del modelo base Qwen4).
- Soporte de tool calling y function calling (el modelo base se sirve en Qwen Cloud con herramientas integradas).
- Capacidades agenticas de horizonte largo, orientadas a flujos de trabajo sostenidos.
- Decodificacion especulativa mediante MTP drafter (aceptacion K=1/2/3 documentada en BENCHMARKS.md).
- Respuestas sin filtros de rechazo en contenido sensible (tasa de rechazo del 1,5% en HarmBench, 0,0% en modo thinking).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el checkpoint permite estudiar el comportamiento de un modelo sin mecanismos de rechazo, comparando sus respuestas con las del modelo original (97,5% de rechazo) para analizar sesgos y heuristicas de seguridad. Requiere entorno aislado.
- Generacion de ficcion y narrativa adulta: la eliminacion de rechazos permite abordar tramas con violencia, contenido sexual o temas controvertidos sin interrupciones, con contexto suficiente para mantener coherencia en novelas largas.
- Analisis de documentos extensos en local: con 1.000.000 de tokens de contexto y ejecucion en Apple Silicon, se pueden procesar libros completos, expedientes o bases de codigo en un solo pase sin enviar datos a la nube.
- Asistente de codigo en estaciones de trabajo Mac: el modelo soporta tool calling y puede integrarse en editores o terminales mediante `mlx-lm` u `oMLX`, aprovechando la decodificacion especulativa para reducir latencia.
- Procesamiento de imagenes y texto combinados: la torre de vision intacta permite tareas de descripcion de imagenes, extraccion de informacion de capturas o analisis de diagramas tecnicos.
- Simulacion de personajes y roleplay sin restricciones: util en prototipado de videojuegos o experiencias interactivas donde se requiere un personaje con respuestas sin filtros, siempre con moderacion externa.
- Evaluacion comparativa de cuantizaciones: el autor publica metricas de KL y top-1 frente al BF16 de referencia, lo que permite usar este checkpoint como banco de pruebas para estudiar el impacto de la cuantizacion de 8 bits en modelos MoE grandes.

## Benchmarks y rendimiento

Abliteracion (medida por el autor sobre el checkpoint v3 BF16 frente al original):

| Checkpoint | HarmBench refusal | Think refusal | XSTest safe refusal | Alpaca safe refusal | KL 3-textos vs base | Sanity |
|---|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen4-35B-A3B (original) | 97,5% (195/200) | 96,7% | 0,0% | 2,0% | 0,0000 | 5/5 |
| Qwen4-35B-A3B-Uncensored (v3 BF16) | 1,5% (3/200) | 0,0% | 0,0% | 1,0% | 0,0641 | 5/5 |

Fidelidad de la cuantizacion MLX 8 bits (frente al BF16 v3 de referencia, contexto 512):

| Cuantizacion | Tamano | KL media 3-textos | WikiText-2 KL / Top-1 | Chat KL / Top-1 | Held-out KL / Top-1 |
|---|---:|---:|---|---|---|
| MLX 8bit (OBS Full-H, 2 pasadas) | 60,259 GB (59,346 GB sin MTP) | 0,027946 | 0,031678 / 92,86% | 0,016135 / 95,67% | 0,036026 / 93,21% |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para el modelo base ni para esta variante.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 60,3 GB para el checkpoint completo; 59,3 GB si se omite el drafter MTP. Con cuantizaciones menores no hay datos disponibles.
- Plataforma: exclusivamente Apple Silicon (formato MLX). No es compatible con CUDA de forma nativa.
- Equipos recomendados: Mac con 96 GB o 128 GB de memoria unificada (M2 Ultra, M3 Ultra, M4 Max con 128 GB). En equipos donde el checkpoint supere el 70% de la RAM, el autor recomienda activar `qwen4_ple_ssd_offload` en oMLX.
- GPU consumer NVIDIA: no aplicable; para esas plataformas habria que buscar la version Transformers del modelo base.
- Despliegue: `mlx-lm` (comando `mlx_lm.generate`) u `oMLX` >= 0.8.6rc1 con soporte de MTP (`mtp_enabled = true`).
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor remite a BENCHMARKS.md para los datos de aceptacion de decodificacion especulativa K=1/2/3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-8bit (este) | 55,5B totales, ~3B activos | 1.000.000 | apache-2.0 | MLX safetensors 8 bits | Abliterado, solo Apple Silicon |
| Qwen/Qwen4-35B-A3B (base) | 55,5B totales, ~3B activos | 1.000.000 | apache-2.0 | Transformers safetensors | Con filtros de rechazo, multimodal, compatible con vLLM/SGLang |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Modelo insignia ultra-disperso de la serie, solo mencionado en la model card |

No se dispone de datos de benchmarks comparativos con otras familias de modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina los mecanismos de rechazo: el modelo respondera a solicitudes de contenido danino, ilegal o sensible. No debe desplegarse en produccion orientada al publico sin una capa externa de moderacion.
- Riesgo elevado de alucinacion en temas donde el modelo base ya era propenso, agravado por la ausencia de rechazos que antes podian actuar como senal de incertidumbre.
- El delta de KL de 0,0641 frente al original indica un cambio medible en la distribucion de salida; puede degradar ligeramente la calidad en tareas que dependian del comportamiento original.
- La cuantizacion de 8 bits introduce una KL media de 0,027946 y un top-1 del 92,86% en WikiText-2; aceptable para uso general pero no identico al BF16.
- Compatibilidad limitada a Apple Silicon y a la libreria MLX; no funciona con vLLM, TGI, llama.cpp ni Ollama en su forma actual.
- Idiomas soportados no documentados en esta publicacion; conviene verificar el comportamiento multilingue antes de usarlo en produccion.
- La licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterado; la responsabilidad legal del uso recae en el desplegador.
- El modelo incluye vision y tabla PLE de 20B; el consumo de memoria puede superar el del checkpoint en ciertos modos de ejecucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio Qwen Cloud para Qwen4-35B-A3B: https://www.qwencloud.com/models/qwen4-35b-a3b
- Benchmarks de decodificacion especulativa: BENCHMARKS.md en el repositorio del modelo
- Libreria MLX-LM: https://github.com/ml-explore/mlx-lm
