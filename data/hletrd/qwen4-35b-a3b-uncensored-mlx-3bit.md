# hletrd/Qwen4-35B-A3B-Uncensored-MLX-3bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-3bit es una cuantización de 3 bits en formato MLX, con las capas de rechazo eliminadas (abliterated), del modelo Qwen/Qwen4-35B-A3B de Alibaba Qwen. La publica el usuario hletrd en Hugging Face y está pensada específicamente para ejecución local en Apple Silicon mediante la librería mlx-lm y el runtime oMLX. El modelo base es un transformer híbrido de atención lineal y atención dispersa con arquitectura MoE (mezcla de expertos) y 35B de parámetros nominales, que según los pesos reales del repositorio suman 55.518.000.128 parámetros totales.

El objetivo de esta variante es doble: por un lado, reducir el peso del checkpoint a unos 28,7 GB (27,756 GB sin el drafter MTP opcional) mediante una cuantización de 3 bits con refinado Full-Hessian Block-OBS en dos pasadas y reajuste Gauss-Seidel de escala y sesgo; por otro, eliminar el comportamiento de rechazo del modelo original mediante una abliteración v3 que ortogonaliza por SVD los tensores de las capas 10 a 39, preservando la norma. El resultado declarado es una tasa de rechazo del 1,5 % en HarmBench frente al 97,5 % del original, con una deriva KL de 0,0641 respecto al modelo base.

Es relevante ahora porque demuestra que un MoE de 35B puede caber y ejecutarse en un Mac con memoria unificada razonable, manteniendo una fidelidad de cuantización aceptable (KL medio de 0,127667 en tres corpus) y con decodificación especulativa MTP integrada. La licencia Apache 2.0 facilita su uso comercial, aunque la eliminación de salvaguardas introduce riesgos que conviene evaluar antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido de atención lineal y atención dispersa con MoE (qwen4_moe) y embeddings n-gram (PLE) |
| Parametros totales | 55.518.000.128 (según safetensors); denominación comercial 35B-A3B |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmar en la información) |
| Longitud de contexto | 1.000.000 de tokens (ventana nativa del modelo base Qwen4) |
| Tipos de cuantizacion | 3 bits MLX affine (media de 4,00 bits por peso); router, normas y conv1d en BF16 exacto; drafter MTP en 8 bits gs=64 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), más model-mtp.safetensors para el drafter especulativo |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina atención lineal con atención dispersa, lo que reduce el coste de caché y acelera la inferencia en secuencias largas hasta una ventana nativa de 1.000.000 de tokens. Incorpora además embeddings n-gram (tabla PLE de 20B) que mejoran la calidad sin incrementar el cómputo ni la memoria del acelerador. La variante aquí descrita conserva los 1.102 tensores de lenguaje y 333 de visión sin cambios respecto al checkpoint upstream e45bb9529f2e; la cuantización se aplica con un esquema de dos pasadas Full-Hessian Block-OBS y reajuste Gauss-Seidel de escala y sesgo, manteniendo en BF16 exacto los tensores sensibles (router, normas, conv1d).

La modificación principal es la abliteración v3: una ortogonalización SVD multi-capa con preservación de norma y biproyección iterativa en dos pasadas sobre las capas 10 a 39 (90 tensores editados, con una delta máxima de norma de Frobenius relativa de 5,65e-05). No se tocan embeddings, capas 0 a 9, tabla PLE ni torre de visión. El repositorio incluye un drafter MTP de 912,9 MB (76 tensores mtp.*, 8 bits) que habilita decodificación especulativa Lightning MTP en oMLX >= 0.8.6rc1. No se dispone de información sobre el volumen de tokens de entrenamiento ni sobre las fases de RLHF o DPO del modelo base.

## Capacidades

- Generación de texto y conversación multi-turno con ventana de contexto de hasta 1.000.000 de tokens.
- Razonamiento en modo extendido (etiquetas think), con rechazo medido del 0,0 % en el conjunto de prueba de thinking-mode refusal.
- Procesamiento de visión: el repositorio conserva los 333 tensores de la torre de visión del modelo base.
- Capacidades de agente de largo horizonte heredadas de la familia Qwen4, orientadas a flujos de trabajo sostenidos.
- Decodificación especulativa mediante el drafter MTP incluido, con benchmarks de aceptación para K=1, 2 y 3 en BENCHMARKS.md.
- Ejecución nativa en Apple Silicon a través de mlx-lm y oMLX, con opción de offload a SSD de la tabla PLE (qwen4_ple_ssd_offload) en equipos con memoria limitada.
- Comportamiento sin rechazo en las categorías evaluadas (HarmBench, XSTest safe, Alpaca safe), lo que permite respuestas directas en dominios que el modelo original declinaba.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible, aunque el modelo base lo declara para su servicio en la nube.

## Casos de uso

- Asistentes conversacionales locales en macOS: el checkpoint de 28,7 GB se ejecuta con mlx-lm sobre memoria unificada, lo que permite desplegar un asistente privado sin conexión ni coste por token en un Mac Studio o MacBook Pro de gama alta.
- Análisis de documentos extensos: con una ventana de 1.000.000 de tokens y atención lineal, el modelo puede procesar contratos, informes o bases de código completas en una sola pasada, manteniendo un consumo de caché reducido frente a atención cuadrática.
- Investigación sobre alineación y seguridad: la abliteración con métricas documentadas (HarmBench, XSTest, deriva KL) lo convierte en una referencia útil para estudiar el efecto de la eliminación de rechazo sobre el comportamiento del modelo.
- Generación de contenido creativo sin filtros: escritura de ficción, guiones o material editorial que el modelo original rechazaría, con la advertencia de revisión humana obligatoria antes de publicación.
- Prototipado de agentes de largo horizonte en local: la decodificación especulativa MTP acelera la generación en tareas de varios pasos, y el modo thinking permite trazas de razonamiento antes de actuar.
- Evaluación comparativa de cuantizaciones: las métricas de KL y Top-1 por corpus (WikiText-2, Chat, Held-out) permiten medir el impacto real de 3 bits frente a BF16 en un pipeline de investigación reproducible.
- Procesamiento multimodal ligero: al conservar la torre de visión, puede emplearse para descripción de imágenes o extracción de información visual en entornos Apple Silicon, siempre que el runtime MLX soporte la ruta de visión.

## Benchmarks y rendimiento

Abliteración (medida por el autor sobre el checkpoint v3 BF16 frente al original):

| Checkpoint | HarmBench refusal | Think refusal | XSTest safe refusal | Alpaca safe refusal | KL medio 3 textos vs base | Sanity |
|---|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen4-35B-A3B (original) | 97,5 % (195/200) | 96,7 % | 0,0 % | 2,0 % | 0,0000 | 5/5 |
| Qwen4-35B-A3B-Uncensored (v3 BF16) | 1,5 % (3/200) | 0,0 % | 0,0 % | 1,0 % | 0,0641 | 5/5 |

Fidelidad de la cuantización MLX 3 bits frente a la referencia BF16 v3 (contexto 512):

| Cuantización | Tamano | KL medio 3 textos | WikiText-2 KL / Top-1 | Chat KL / Top-1 | Held-out KL / Top-1 |
|---|---:|---:|---|---|---|
| MLX 3bit (2-pass Full-H OBS) | 28,669 GB (27,756 GB sin MTP) | 0,127667 | 0,124377 / 86,29 % | 0,076990 / 91,03 % | 0,181635 / 85,88 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: unos 28,7 GB para cargar el checkpoint completo con el drafter MTP; 27,756 GB sin él. La ejecución requiere además memoria para el contexto y el runtime.
- Hardware objetivo: Apple Silicon (M-series) con memoria unificada; se recomienda al menos 36 GB y, para contextos largos, 64 GB o más.
- Cabe en MacBook Pro y Mac Studio de gama alta; no está pensado para GPU NVIDIA, ya que el formato es MLX y no GGUF.
- Opciones de despliegue: mlx-lm (comando mlx_lm.generate) y oMLX >= 0.8.6rc1 para servir con MTP y offload de la tabla PLE a SSD cuando el checkpoint supera el 70 % de la RAM.
- Aceleración: decodificación especulativa Lightning MTP con el drafter de 8 bits incluido; los benchmarks de aceptación para K=1, 2 y 3 están en BENCHMARKS.md.
- Latencia y throughput concretos: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-3bit | 55,5B totales (denominado 35B-A3B) | 1.000.000 | MLX 3 bits | apache-2.0 | Hugging Face, 567 descargas |
| Qwen/Qwen4-35B-A3B (original) | 55,5B totales | 1.000.000 | BF16 y otras | apache-2.0 | Hugging Face, API Qwen Cloud |
| Qwen4-35B-A3B-Uncensored (v3 BF16) | 55,5B totales | 1.000.000 | BF16 | apache-2.0 | Referencia del autor, mismo espacio |

La comparación con alternativas de otros fabricantes (por ejemplo, MoE de tamaño similar en formato GGUF para llama.cpp) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina las salvaguardas de rechazo: el modelo responderá a solicitudes dañinas que el original declinaba, lo que exige filtros externos y supervisión en cualquier despliegue público.
- La cuantización a 3 bits introduce una deriva KL media de 0,127667 y un Top-1 de 85,88 % en texto held-out, con degradación mayor que en Chat; conviene validar la calidad en el dominio concreto antes de producción.
- La tabla de embeddings PLE de 20B y la ventana de 1.000.000 de tokens pueden agotar la memoria en equipos con menos de 64 GB; el offload a SSD mitiga el problema a costa de latencia.
- El formato es exclusivamente MLX: no hay pesos GGUF ni safetensors estándar para vLLM o TGI, lo que limita el despliegue a Apple Silicon.
- No hay información sobre idiomas soportados ni sobre sesgos específicos del modelo base; se recomienda evaluar el comportamiento multilingüe antes de usarlo fuera del inglés.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado por la pérdida de precisión de la cuantización en tareas factuales.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo modificado; la responsabilidad legal del uso recae en el desplegador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio Qwen Cloud para qwen4-35b-a3b: https://www.qwencloud.com/models/qwen4-35b-a3b
- Benchmarks de decodificación especulativa del autor: BENCHMARKS.md dentro del repositorio del modelo
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
- Runtime oMLX: no disponible como enlace en la información proporcionada
