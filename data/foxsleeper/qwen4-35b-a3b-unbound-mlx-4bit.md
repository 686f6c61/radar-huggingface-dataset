# FoxSleeper/Qwen4-35B-A3B-Unbound-MLX-4bit

## Resumen

FoxSleeper/Qwen4-35B-A3B-Unbound-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo nokeepai/Qwen4-35B-A3B-Unbound, que a su vez es un finetune del modelo base Qwen/Qwen4-35B-A3B. Está pensada para ejecutarse en hardware Apple Silicon mediante la librería MLX y la herramienta mlx-vlm, lo que permite desplegar un modelo multimodal de tipo image-text-to-text en equipos Mac con memoria unificada.

El modelo emplea una arquitectura MoE (mixture of experts) con 35B parámetros totales y 3B parámetros activos por token, e incorpora además una tabla de embeddings n-grama PLE y un codificador de visión. La cuantización aplicada es MLX Affine RTN con 4 bits y group_size 64, manteniendo el router de los expertos en 8 bits y el codificador de visión en BF16, lo que resulta en un tamaño de pesos de 29,93 GiB (4,594 bits efectivos por peso).

Es relevante porque ofrece una vía práctica de ejecutar un modelo MoE multimodal de gran tamaño en hardware de consumo Apple, con licencia Apache-2.0. No obstante, se trata de un finetune "uncensored" sin capa de seguridad añadida, y el repositorio tiene cero descargas y cero likes en el momento de la ficha, lo que indica que es una conversión reciente y poco validada por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (qwen4_moe), MoE + tabla de embeddings n-grama PLE + codificador de visión |
| Parametros totales | 55.964.637.075 (según safetensors); descrito como 35B total / 3B activos |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX Affine RTN 4 bits, group_size 64; router de expertos en 8 bits (g64); embeddings PLE en 4 bits (g32); visión en BF16; 4,594 bpw efectivos |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (7 shards, 3.263 tensores), librería mlx |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) denominada qwen4_moe, con 35B parámetros totales y 3B activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamaño. Además del bloque MoE, incorpora una tabla de embeddings n-grama PLE (probablemente "predictive language embedding" o similar) y un codificador de visión que lo habilita como modelo image-text-to-text. La conversión preserva el codificador de visión en BF16 y aplica cuantización diferenciada: 8 bits para las puertas del router (mlp.gate y shared_expert_gate) y 4 bits con group_size 32 para los shards de embeddings PLE.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO en el modelo base Qwen4-35B-A3B ni en el finetune Unbound. Tampoco se especifican innovaciones de decodificación como decodificación especulativa; de hecho, la cabecera MTP (multi-token prediction) no está incluida en esta conversión. La conversión se realizó con mlx-vlm 0.8.4 y mlx 0.32.5 a partir de los pesos BF16 del modelo original.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, chino y otros idiomas (etiqueta multilingual).
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), gracias al codificador de visión incluido en BF16.
- Razonamiento y generación de código, heredados del modelo base Qwen4-35B-A3B (no verificado con benchmarks en esta ficha).
- Capacidad de ejecución local en Apple Silicon mediante MLX y mlx-vlm.
- Finetune "uncensored": el modelo no incorpora capa de seguridad, por lo que responde sin los filtros habituales del modelo base.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar diálogos multi-turno directamente en un equipo Apple Silicon con memoria unificada suficiente, sin depender de servicios en la nube, gracias a su formato MLX 4 bits de 29,93 GiB.
- Análisis de imágenes con descripción textual: al ser image-text-to-text, permite tareas como descripción de capturas, extracción de información de documentos escaneados o respuesta a preguntas sobre imágenes, usando el codificador de visión en BF16.
- Prototipado de aplicaciones multimodales en investigación: investigadores que necesiten un modelo MoE multimodal de gran tamaño para experimentar con prompts y flujos image-text sin infraestructura de GPU dedicada pueden ejecutarlo en un Mac de gama alta.
- Generación de contenido sin restricciones de filtrado: dado su carácter uncensored, se usa en entornos controlados de investigación sobre comportamiento de modelos sin capa de seguridad, siempre con las cautelas legales y éticas correspondientes.
- Desarrollo y prueba de pipelines con mlx-vlm: sirve como banco de pruebas para validar integraciones de la librería MLX en aplicaciones de visión-lenguaje antes de escalar a otros entornos.
- Experimentación con cuantización mixta: su configuración de precisión por capa (router en 8 bits, PLE en 4 bits g32, visión en BF16) lo convierte en un caso de estudio para evaluar el impacto de esquemas de cuantización diferenciada en calidad y velocidad.
- Traducción y asistencia multilingüe entre inglés y chino: el modelo declara soporte de ambos idiomas y multilingüe, lo que permite tareas de traducción y redacción bilingüe en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos ocupan 29,93 GiB, por lo que se necesita memoria unificada disponible de al menos ~32 GiB para cargar el modelo, más margen para el contexto y el codificador de visión.
- Hardware recomendado: equipos Apple Silicon con memoria unificada de 48 GB o superior (por ejemplo, Mac Studio o MacBook Pro con M3/M4 Max o Ultra) para operar con comodidad; 32 GB puede ser insuficiente en la práctica por el overhead de mlx-vlm.
- GPU NVIDIA: no aplicable directamente, ya que el formato es MLX y está pensado para Apple Silicon; para GPUs CUDA habría que recurrir a otras conversiones del modelo base.
- Cabe en GPU de consumo: no en el sentido tradicional (RTX 4090 con 24 GB no es suficiente para 29,93 GiB); sí en Apple Silicon de gama alta con memoria unificada.
- Opciones de despliegue: mlx-vlm (CLI y API Python) con `trust_remote_code=True`; requiere `tiktoken` y `xgrammar`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FoxSleeper/Qwen4-35B-A3B-Unbound-MLX-4bit | 55,96B (safetensors) / 35B nominales | 3B | no disponible | MLX safetensors 4 bits | Apache-2.0 | Hugging Face, 0 descargas |
| nokeepai/Qwen4-35B-A3B-Unbound | 35B | 3B | no disponible | BF16 | Apache-2.0 (según base) | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B | 3B | no disponible | BF16 | Apache-2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo linaje, ya que la información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos de otros desarrolladores. No se dispone de benchmarks que permitan comparar calidad entre estas variantes.

## Limitaciones y advertencias

- Modelo uncensored: el finetune Unbound elimina la capa de seguridad del modelo base y no se ha vuelto a añadir; puede generar contenido dañino, ilegal o inapropiado sin filtros.
- Riesgo de alucinación: no hay benchmarks publicados que permitan evaluar la fiabilidad factual de esta conversión cuantizada.
- La cuantización a 4 bits puede degradar la calidad respecto al modelo BF16 original, especialmente en tareas de razonamiento complejo; no se documenta una evaluación de la pérdida de calidad.
- Requiere `trust_remote_code=True` por incluir código Python personalizado de tokenizer y chat rendering (tokenization_qwen4.py, processing_qwen4.py, encoding_qwen4.py), lo que implica ejecutar código del repositorio.
- La cabecera MTP no está incluida, por lo que no se dispone de decodificación multi-token prediction en esta conversión.
- Compatibilidad limitada a MLX/Apple Silicon; no es directamente utilizable en GPUs NVIDIA ni en entornos CUDA estándar.
- Repositorio con 0 descargas y 0 likes: conversión reciente y sin validación comunitaria; conviene verificar la integridad de los pesos antes de usarla en producción.
- Licencia Apache-2.0 permite uso comercial, pero el carácter uncensored traslada al usuario la responsabilidad legal y ética del contenido generado.
- Idiomas declarados en, zh y multilingual; no se garantiza un rendimiento uniforme en otros idiomas, incluido el castellano.
- No se dispone de información sobre longitud de contexto, sesgos conocidos ni parámetros de muestreo recomendados en esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FoxSleeper/Qwen4-35B-A3B-Unbound-MLX-4bit
- Modelo base BF16: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo upstream original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Librería mlx-vlm: no disponible en la información proporcionada
- Paper, blog o demo: no disponible en la información proporcionada
