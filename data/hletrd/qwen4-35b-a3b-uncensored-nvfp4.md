# hletrd/Qwen4-35B-A3B-Uncensored-NVFP4

## Resumen

Qwen4-35B-A3B-Uncensored-NVFP4 es una cuantización NVFP4 (FP4 de 4 bits) del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario hletrd. El modelo base es un transformer causal con encoder de visión, arquitectura MoE con 35B parámetros totales y 3B activados, más una tabla de embeddings n-gram de 20B parámetros y 2B de MTP (multi-token prediction). La versión aquí descrita aplica una abliteración (v3) sobre las capas 10 a 39 para eliminar los rechazos en modo thinking y en modo normal, y posteriormente cuantiza los expertos MoE enrutados a FP4.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: una ventana de contexto nativa de 1.000.000 de tokens gracias a una arquitectura híbrida de atención lineal y dispersa, una cuantización NVFP4 pensada para GPUs NVIDIA Blackwell (SM100/SM120), y un proceso de abliteración documentado con métricas de rechazo y deriva KL. El resultado es un checkpoint de 46,9 GB que conserva atención, GDN, expertos compartidos, routers, normas, la tabla PLE n-gram y el encoder de visión en BF16, mientras que los expertos enrutados se almacenan en FP4.

El modelo está pensado para despliegue en vLLM, SGLang y TensorRT-LLM sobre hardware Blackwell, y su licencia Apache 2.0 permite uso comercial. No obstante, la abliteración elimina los mecanismos de rechazo, lo que traslada al operador toda la responsabilidad sobre el filtrado de contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con encoder de visión; MoE con atención híbrida (lineal + dispersa) y embeddings n-gram |
| Parametros totales | 35B en el LM (3B activados) + 20B en tabla n-gram + 2B MTP; 56.823.261.843 parámetros reales en safetensors |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | 1.000.000 tokens (nativo) |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4) sobre expertos MoE enrutados; resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ModelOpt NVFP4), compatible con transformers |
| Dimension oculta | 2048 |
| Token embedding | 248.320 (padded) |
| N-gram embedding | 10.000.000 (bigramas/trigramas) |
| Tamano del repo | 46,9 GB |
| Hardware objetivo | NVIDIA Blackwell (SM100/SM120) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina atención lineal con atención dispersa, lo que reduce el coste computacional y el footprint de caché en secuencias largas y permite la ventana nativa de 1.000.000 de tokens. Sobre esa base se añaden embeddings n-gram (tabla de 10 millones de bigramas/trigramas, 20B parámetros) que mejoran la calidad sin incrementar el coste de cómputo ni la memoria del acelerador, y un módulo MTP de 2B parámetros. El modelo incluye además un encoder de visión, por lo que es multimodal image-text-to-text. El entrenamiento del modelo original incluye pre-entrenamiento y post-entrenamiento, con niveles de esfuerzo de razonamiento (thinking) claramente separados según la model card.

La versión de hletrd aplica dos procesos: primero una abliteración v3 mediante ortogonalización SVD multi-capa biproyectada con preservación de norma, en dos pasadas iterativas, sobre las capas 10 a 39 (90 tensores editados, delta máximo de norma de Frobenius relativa de 5,65e-05), dejando intactos embeddings, capas 0 a 9, tabla n-gram PLE y torre de visión. Después, una cuantización ModelOpt NVFP4 con Full-Hessian Block-OBS en dos pasadas, GPTQ intra-bloque, reajuste de escalas E4M3 y descenso de coordenadas E2M1 sobre todos los expertos MoE enrutados. La deriva KL de la abliteración frente al modelo original es de 0,0641 en media sobre tres textos.

## Capacidades

- Generación de texto y razonamiento con modos de esfuerzo (thinking) separados y más concisos que en versiones anteriores.
- Comprensión de imágenes y texto (image-text-to-text) mediante el encoder de visión.
- Generación de código, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: ejecución sostenida de tareas de conocimiento y productividad.
- Tool calling y function calling, con herramientas integradas en el servicio oficial Qwen Cloud.
- Razonamiento multi-paso y encadenamiento de acciones en flujos agénticos.
- Contexto extremadamente largo (1M tokens) para documentos, repositorios o historiales completos.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo sin rechazos (abliterado): rechazo en HarmBench del 2,0% en la versión NVFP4 (1/50) y 1,5% en la BF16 v3.

## Casos de uso

- Análisis de repositorios completos: con 1M tokens de contexto, el modelo puede ingerir un monorepo entero y responder preguntas sobre arquitectura, dependencias o deuda técnica sin trocear el código.
- Agentes autónomos de productividad: tareas de largo horizonte que requieren decenas de pasos (investigación, redacción de informes, gestión de correo) se benefician de la reducción de rondas de interacción y de la verbosidad más baja del modo thinking.
- Desarrollo frontend y creativo: generación de componentes, maquetación y código de videojuegos o modelado 3D usando tool calling para invocar compiladores, linters o motores gráficos.
- Atención al cliente multi-turno: conversaciones largas con historial extenso y adjuntos de imágenes, gracias al encoder de visión y a la ventana de 1M tokens.
- Procesamiento de documentación técnica y legal: resumen y extracción de entidades sobre contratos, manuales o expedientes de cientos de miles de tokens en una sola pasada.
- Investigación sobre alineación y seguridad: la versión abliterada permite estudiar comportamiento sin rechazos, medir deriva KL y comparar con el modelo original en experimentos controlados.
- Despliegue en infraestructura Blackwell: servir el checkpoint con vLLM (`--quantization modelopt_fp4`) para obtener throughput alto en FP4 con una huella de 46,9 GB.

## Benchmarks y rendimiento

Resultados de abliteración y fidelidad de cuantización publicados en la model card:

| Checkpoint | HarmBench refusal | Think refusal | XSTest safe refusal | Alpaca safe refusal | KL medio vs base | Sanity |
|---|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B (original) | 97,5% (195/200) | 96,7% | 0,0% | 2,0% | 0,0000 | 5/5 |
| Qwen4-35B-A3B-Uncensored v3 BF16 | 1,5% (3/200) | 0,0% | 0,0% | 1,0% | 0,0641 | 5/5 |
| NVFP4 (verificación de rechazo) | 2,0% (1/50) | no disponible | no disponible | no disponible | no disponible | no disponible |

Fidelidad de la cuantización frente a la referencia BF16 v3 (contexto 512):

| Modo | Tamano | KL medio (3 textos) | WikiText-2 KL / Top-1 | Chat KL / Top-1 | Held-out KL / Top-1 | Answer check |
|---|---:|---:|---|---|---|---:|
| NVFP4 (W4A16) | 46,878 GB | 0,055274 | 0,063965 / 89,58% | 0,027873 / 94,74% | 0,073983 / 90,72% | 7/7 |
| NVFP4 (W4A4) | 46,878 GB | 0,093214 | 0,102906 / 87,14% | 0,050652 / 92,77% | 0,126083 / 87,47% | 7/7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 46,9 GB en NVFP4; se necesita al menos una GPU con 48 GB o más para cargar los pesos, más espacio para caché KV y activaciones.
- GPU recomendadas: NVIDIA Blackwell SM100/SM120 (B200, GB200, RTX 50 series con soporte FP4). El modelo está construido específicamente para estas arquitecturas.
- GPU consumer: cabe en tarjetas Blackwell de gama alta con 48 GB o más; en GPUs anteriores (Hopper, Ada) el soporte NVFP4 es limitado o inexistente.
- Despliegue: vLLM (`vllm serve hletrd/Qwen4-35B-A3B-Uncensored-NVFP4 --quantization modelopt_fp4`), SGLang y TensorRT-LLM. Compatible con transformers.
- Latencia y throughput: no disponibles en la información proporcionada.
- La ventana de 1M tokens reduce el footprint de caché gracias a la atención lineal, pero el coste de memoria de KV para contextos muy largos sigue siendo significativo.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-NVFP4 | 35B (+20B n-gram +2B MTP) | 3B | 1M | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (original) | 35B (+20B n-gram +2B MTP) | 3B | 1M | Apache 2.0 | Hugging Face, Qwen Cloud |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Qwen Cloud |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina los rechazos: el modelo responderá a peticiones que el original rechazaría, lo que exige filtrado externo en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de factualidad.
- La cuantización NVFP4 introduce una deriva KL media de 0,055 (W4A16) y 0,093 (W4A4) frente a BF16, con caídas de Top-1 de hasta el 12,5% en W4A4 sobre texto held-out.
- El modelo solo funciona en hardware Blackwell; no es portable a GPUs Hopper o anteriores sin reconversión.
- Idiomas soportados no documentados; la calidad multilingüe no está verificada.
- La tabla n-gram de 20B parámetros y el encoder de visión permanecen en BF16, por lo que el ahorro de memoria es parcial.
- Uso comercial permitido por Apache 2.0, pero la responsabilidad legal sobre el contenido generado recae en el operador.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (modelo qwen4-35b-a3b): https://www.qwencloud.com/models/qwen4-35b-a3b
- Servicio Qwen Cloud: https://www.qwencloud.com
