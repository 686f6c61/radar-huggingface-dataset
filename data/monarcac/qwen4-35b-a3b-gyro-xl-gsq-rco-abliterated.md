# Monarcac/Qwen4-35B-A3B-Gyro-XL-GSQ-RCO-Abliterated

## Resumen

Qwen4-35B-A3B-Gyro-XL-GSQ-RCO-Abliterated es una compilación cuantizada y modificada del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario Monarcac en Hugging Face. Se trata de un modelo de arquitectura MoE (mixture of experts) con 35.037.607.040 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, empaquetado en formato GGUF y optimizado para su uso con el runtime Strata (versión 0.1.77 o superior). El modelo base es Qwen4-35B-A3B, desarrollado por el equipo Qwen de Alibaba.

La build incorpora una cuantización no uniforme denominada GSQ-RCO (Gumbel-Softmax Quantization con Riemannian Constrained Optimization) sobre el núcleo denso y una compresión TQP7 (Trellis Tensor-Packed Quantization v7) sobre los expertos enrutados del MoE. Además, el autor ha aplicado un proceso de "abliteración" ortogonal que elimina los comportamientos de rechazo del modelo base sin recurrir a fine-tuning supervisado, lo que da como resultado un modelo sin censura (uncensored) orientado a casos de uso agénticos de largo horizonte.

El modelo está pensado para razonamiento agéntico prolongado, ejecución de herramientas en múltiples rondas y contextos de hasta 1.048.576 tokens con estabilidad de prefijo KV, según declara el autor. Se distribuye bajo licencia Apache 2.0 y soporta inglés, español y chino. Su relevancia radica en la combinación de una ventana de contexto de 1M tokens con un perfil de hardware muy bajo (8 GB de VRAM más 32 GB de RAM del sistema), lo que permite desplegar un MoE de 35B en equipos de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención dispersa Qwen Sparse Attention, Hyper-Connections de 4 flujos y dinámica de estado Gated DeltaNet (SSM híbrido) |
| Parámetros totales | 35.037.607.040 |
| Parámetros activos | Aproximadamente 3.000 millones (10.240 expertos enrutados, 40 capas × 256 expertos) |
| Longitud de contexto | 1.048.576 tokens (1M); nativo Qwen4 con soporte de 256K, 512K y 1M en Strata KV |
| Tipos de cuantización | TQP7/TPQ7 (expertos MoE, 3.625–3.917 bpw), Q8_0 (32 tensores), Q6_K (108 tensores), Q5_K (111 tensores), IQ4_NL en down_proj de capas 10–29; backbone estructural en FP16/FP32 |
| Idiomas soportados | Inglés, español, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo principal Qwen4-35B-A3B-Uncensored-Gyro-XL-Clean.gguf, 19,34 GB / 18,01 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina atención transformer con atención dispersa (Qwen Sparse Attention con Lightning Indexers), Hyper-Connections de cuatro flujos y dinámica de estado Gated DeltaNet (parámetros ssm_alpha, ssm_beta, ssm_a, ssm_dt.bias y ssm_conv1d). El componente MoE consta de 40 capas con 256 expertos enrutados cada una, sumando 10.240 expertos, de los cuales se activa un subconjunto por token (aproximadamente 3B de parámetros activos).

La build de Monarcac aplica un pipeline de post-entrenamiento en seis etapas. La primera calibra matrices de Hessian con 61 secuencias de 512 tokens y una matriz ridge FP16 de 5,0 MiB. La segunda y cuarta resuelven la asignación no uniforme de bits mediante RCO y GSQ, alcanzando 6,5491 bpw sobre 251 matrices densas (objetivo 6,60 bpw). La tercera comprime los 10.240 expertos con rotación Sylvester-Walsh-Hadamard de signo explícito en bloques de 128, con un error máximo absoluto de 8,196e-8 en 8.900 expertos con down_proj compensado. La quinta etapa aplica un bloqueo de normas en FP32 (150 pasos sobre 81 tensores) y una curación de trayectoria Muon (150 pasos sobre 34 tensores del núcleo, con loss de 0,49914). La sexta etapa realiza la abliteración ortogonal con 52 proyectores distintos de cero (104 tensores, max_u_norm de 2,305) integrados en el tronco, eliminando comportamientos de rechazo sin deriva de fine-tuning supervisado. No se especifica en la información disponible el volumen de tokens de entrenamiento ni la composición del dataset del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Razonamiento profundo en modo Xhigh (modo de deducción profunda entrenado), con hasta 65.536 tokens de respuesta por turno.
- Ejecución de herramientas en múltiples rondas (multi-hundred-round tool execution) para flujos agénticos de largo horizonte.
- Soporte de tool calling y function calling, según los tags agentic y endpoints_compatible.
- Capacidades multilingües en inglés, español y chino.
- Comportamiento sin censura (abliterated/uncensored) que elimina los rechazos del modelo base.
- Estabilidad de prefijo KV en contextos de 1M tokens, según declara el autor.
- Capacidad de razonamiento agéntico de largo horizonte con planificación multi-paso.

## Casos de uso

- Agentes autónomos de largo horizonte: el modelo puede mantener conversaciones y ejecutar herramientas durante cientos de rondas gracias a su ventana de 1M tokens y a la estabilidad de prefijo KV declarada, lo que lo hace adecuado para tareas de automatización que requieren memoria de trabajo extensa.
- Asistencia en investigación documental: con 1M tokens de contexto, puede procesar corpus completos de documentación, artículos o bases de código en una sola pasada, manteniendo coherencia entre secciones.
- Generación y revisión de código en pipelines: su soporte de tool calling y su naturaleza agéntica permiten integrarlo en flujos de CI/CD para revisión automática, generación de parches y ejecución de pruebas iterativas.
- Atención al cliente automatizada: la ventana de contexto larga permite gestionar historiales de conversación extensos y bases de conocimiento completas sin truncamiento, con respuestas en inglés, español o chino.
- Análisis de repositorios de código completos: la combinación de contexto de 1M tokens y capacidades de razonamiento permite auditar proyectos enteros, detectar patrones y proponer refactorizaciones.
- Despliegue en hardware de consumo: al caber en 8 GB de VRAM más 32 GB de RAM del sistema (30–36 tok/s) o en estaciones de 24 GB (70–75+ tok/s), permite prototipado y uso local de un MoE de 35B sin infraestructura de datacenter.
- Investigación en alineación y seguridad: al ser una build abliterated, sirve para estudiar comportamientos sin rechazo y comparar con el modelo base en experimentos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 8 GB de VRAM más 32 GB de RAM del sistema en el perfil mínimo declarado; el archivo GGUF principal ocupa 18,01 GiB.
- GPU recomendadas: el autor cita GPUs de 8 GB (30–36 tok/s de decodificación) y estaciones de trabajo de 24 GB (70–75+ tok/s). No se especifican modelos concretos de GPU.
- Cabe en GPU de consumo: sí, según el autor, en GPUs de 8 GB con 32 GB de RAM del sistema.
- Opciones de despliegue: runtime Strata versión 0.1.77 o superior con CUDA 12–13, usando el bundle pack-gyro-xl-clean/ y la tabla de enrutamiento expert-profile-40x256.bin. El llama.cpp estándar no decodifica de forma nativa los blobs TQP7 (tipo 149) sin la capa de runtime de Strata.
- Latencia y throughput: 30–36 tok/s de decodificación en GPUs de 8 GB y 70–75+ tok/s en estaciones de 24 GB, según declara el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Gyro-XL-GSQ-RCO-Abliterated | 35B totales, ~3B activos | 1M | Apache 2.0 | GGUF (TQP7) | Build abliterated, requiere runtime Strata |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~3B activos | 256K–1M según variante | Apache 2.0 | safetensors | Modelo original sin cuantización no uniforme ni abliteración |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- El modelo ha sido sometido a abliteración, lo que elimina los mecanismos de rechazo; esto puede producir contenido inapropiado, ofensivo o inseguro y está etiquetado como not-for-all-audiences.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de fidelidad factual para esta build.
- La cuantización no uniforme y la compresión TQP7 introducen pérdida de precisión respecto al modelo base; el autor reporta errores controlados, pero no se ofrecen métricas de calidad downstream.
- Requiere el runtime Strata (versión 0.1.77 o superior) con CUDA 12–13; no es compatible de forma nativa con llama.cpp estándar, lo que limita la portabilidad.
- Los idiomas soportados se limitan a inglés, español y chino; no se garantiza un rendimiento adecuado en otras lenguas.
- La licencia Apache 2.0 permite uso comercial, pero el carácter uncensored y la etiqueta not-for-all-audiences trasladan al desplegador la responsabilidad sobre el contenido generado.
- No se dispone de información sobre sesgos específicos, datos de entrenamiento ni evaluaciones de seguridad de esta build.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria de su comportamiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Monarcac/Qwen4-35B-A3B-Gyro-XL-GSQ-RCO-Abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
