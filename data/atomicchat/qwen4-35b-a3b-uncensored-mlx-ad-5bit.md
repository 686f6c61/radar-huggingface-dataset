# AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-5bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-AD-5bit es una cuantización de 5 bits en formato MLX del modelo Qwen4-35B-A3B, publicada por AtomicChat. El modelo base lo desarrolla el equipo Qwen de Alibaba y emplea una arquitectura MoE (mixture of experts) con atención multimodal, ya que la pipeline declarada es image-text-to-text. Esta variante concreta aplica una edición de "abliteration" orientada a eliminar los rechazos del modelo original en inglés y ruso, manteniendo el resto de capacidades del modelo de referencia.

La relevancia de esta ficha radica en que se trata de una cuantización optimizada para Apple Silicon mediante el framework MLX, lo que permite ejecutar un modelo de gran tamaño en hardware de consumo de la gama Mac. El repo ocupa 40,1 GB y declara 55.964.637.075 parámetros totales en los safetensors, un dato que no coincide con la nomenclatura "35B-A3B" del nombre, probablemente porque el identificador refleja parámetros activos o una convención de marketing y no el total real.

La licencia es Apache 2.0, lo que facilita su uso comercial, aunque la edición uncensored introduce consideraciones éticas y de seguridad que conviene evaluar antes de desplegarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (qwen4_moe, image-text-to-text) |
| Parametros totales | 55.964.637.075 (según safetensors) |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5-bit affine en grupos de 64 (expertos enrutados y tablas n-gram), 8-bit en otros módulos de lenguaje, BF16 en el vision tower |
| Idiomas soportados | no disponible (la model card menciona edición de rechazos en EN/RU) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE), según el tag qwen4_moe, y admite entrada de imagen y texto (pipeline image-text-to-text), por lo que integra un vision tower además del stack de lenguaje. AtomicChat no documenta en esta ficha el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original; esa información correspondería a la model card de Qwen/Qwen4-35B-A3B.

La innovación técnica de esta variante es doble. Por un lado, la cuantización AD-5bit aplica pesos afines de 5 bits en grupos de 64 a los expertos enrutados y a las tablas n-gram, deja otros módulos elegibles en 8 bits y mantiene el vision tower en BF16, con validación de carga estricta, comprobación aritmética y una prueba de humo con imagen en color antes de publicar. Por otro, la edición uncensored aplica una modificación de escala 1.8 sobre las direcciones de rechazo en inglés y ruso, la misma que en la release GGUF del mismo autor. Frente al teacher BF16 sin cuantizar, la model card reporta un KLD medio de 0,05054 y un top-1 del 92,43% sobre 6.144 posiciones.

## Capacidades

- Generación de texto y conversación multi-turno.
- Comprensión de imágenes y respuesta en formato image-text-to-text.
- Razonamiento y matemáticas, heredados del modelo base Qwen4.
- Generación de código, presumiblemente con soporte de tool calling, aunque no se documenta explícitamente en esta ficha.
- Capacidades multilingües no detalladas; la edición de rechazos cubre inglés y ruso.
- Modo "uncensored": responde a peticiones que el modelo base rechazaría, tras la edición de abliteration.
- Ejecución nativa en Apple Silicon mediante MLX y mlx-vlm.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX y la cuantización de 5 bits permiten cargar un modelo de ~56B parámetros en equipos con memoria unificada amplia, sin GPU dedicada.
- Asistentes conversacionales privados: al ejecutarse en local, los datos no salen del dispositivo, lo que encaja en escenarios con requisitos de confidencialidad.
- Análisis de imágenes con descripción textual: la pipeline image-text-to-text permite construir herramientas de captioning, extracción de información de capturas o moderación visual asistida.
- Investigación sobre alineación y seguridad: la edición uncensored sirve para estudiar el comportamiento de modelos sin rechazos y comparar con el base.
- Prototipado rápido de agentes multimodales en entornos de desarrollo sobre macOS, usando mlx-vlm para generar respuestas a partir de prompts e imágenes.
- Evaluación de cuantizaciones: el KLD y el top-1 reportados permiten usar esta variante como referencia para medir el impacto de la cuantización 5-bit frente al teacher BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta métricas de fidelidad de la cuantización frente al teacher BF16:

| Metrica | Valor |
|---|---|
| KLD medio vs teacher BF16 | 0,05054 |
| Top-1 agreement | 92,43% |
| Posiciones evaluadas | 6.144 |

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo pesa 40,1 GB, por lo que se necesita al menos ~40 GB de memoria disponible para cargar los pesos, más overhead de contexto y activaciones.
- Hardware objetivo: Apple Silicon con memoria unificada de 48 GB o superior (M2/M3/M4 Max o Ultra). No es un formato para GPU NVIDIA.
- No cabe en GPUs de consumo tipo RTX 4090 (24 GB) en este formato; para esas GPUs habría que recurrir a la release GGUF del mismo autor con cuantizaciones más agresivas.
- Despliegue: MLX 0.32.5, transformers 5.17.0 y mlx-vlm (commit específico indicado en la model card). No aplica vLLM, TGI ni llama.cpp para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-5bit | 55.964.637.075 | no disponible | MLX safetensors 5-bit | apache-2.0 | Uncensored, orientado a Apple Silicon |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | safetensors BF16 | apache-2.0 | Modelo original con rechazos y alineación estándar |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | no disponible | no disponible | GGUF | apache-2.0 | Misma edición uncensored, para llama.cpp y GPUs |

## Limitaciones y advertencias

- La edición uncensored elimina rechazos de seguridad: puede generar contenido dañino, ilegal o sesgado sin filtros, lo que exige controles adicionales en producción.
- Riesgo de alucinación inherente al modelo base, no mitigado por la cuantización.
- La cuantización 5-bit introduce degradación medible (KLD 0,05054, top-1 92,43%); no es equivalente al teacher BF16 en tareas sensibles.
- Solo funciona en el ecosistema MLX (Apple Silicon); no es portable a CUDA sin reconvertir.
- Idiomas soportados no documentados; la edición de rechazos solo se validó en inglés y ruso.
- Longitud de contexto no disponible en esta ficha.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo uncensored puede acarrear responsabilidades legales según la jurisdicción y el caso de uso.
- Repo con 0 descargas y 0 likes en el momento de la consulta: poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-5bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release GGUF del mismo autor: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
