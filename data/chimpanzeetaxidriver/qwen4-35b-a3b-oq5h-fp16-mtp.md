# chimpanzeetaxidriver/Qwen4-35B-A3B-oQ5h-fp16-mtp

## Resumen

Qwen4-35B-A3B-oQ5h-fp16-mtp es una cuantización mixta publicada por el usuario chimpanzeetaxidriver sobre un modelo base de la familia Qwen4, presumiblemente de Alibaba Qwen, con arquitectura MoE (mezcla de expertos) y capacidades multimodales. El checkpoint combina pesos en 5, 6 y 8 bits con secciones en FP16 y FP32, además de una tabla de embeddings N-gram de 20.480 millones de parámetros lógicos que domina el recuento total. El resultado es un artefacto de 42,7 GB (39,78 GiB) con 30.391 millones de parámetros lógicos y un promedio efectivo de 11,245 bits por peso para el conjunto del checkpoint.

La relevancia de esta ficha es doble: por un lado documenta una técnica de cuantización de precisión mixta orientada a Apple Silicon mediante MLX, y por otro ilustra un patrón de empaquetado poco habitual, en el que la mayor parte de los parámetros pertenece a una tabla N-gram cuantizada a 5 bits con grupo 32, mientras que el modelo de lenguaje real ocupa solo 8.605 millones de pesos lógicos. Incluye además una cabeza MTP (multi-token prediction) de 0,859 mil millones de parámetros y un módulo de visión de 0,447 mil millones.

El modelo base no se identifica con un repositorio oficial en la información disponible, y el autor no publica model card con detalles de entrenamiento, licencia o idiomas. No hay descargas ni valoraciones en el momento de redactar esta ficha, creada el 4 de diciembre de 2026 y actualizada minutos después. Todo lo que sigue se basa exclusivamente en los metadatos y la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag `qwen4_moe`), con módulo de visión y cabeza MTP; pesos en formato MLX |
| Parametros totales | 30.390.942.355 (30,391 mil millones lógicos) |
| Parametros activos | no disponible (el tag A3B sugiere ~3 mil millones activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precisión mixta: affine 5-bit grupo 64, 6-bit grupo 64, 8-bit grupo 128, 8-bit grupo 64, FP16, FP32, U32, N-gram affine 5-bit grupo 32 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería MLX) |
| Bits efectivos por peso | 11,245 (checkpoint completo); 22,083 excluyendo la tabla N-gram |
| Desglose de almacenamiento | LM: 8,605B (23,245 GiB); N-gram: 20,480B (14,305 GiB); visión: 0,447B (1,664 GiB); MTP: 0,859B (0,569 GiB) |
| Tamaño del repositorio | 42,7 GB (39,783 GiB) |

## Arquitectura y entrenamiento

La información disponible no describe el entrenamiento del modelo base: no hay número de tokens, composición del dataset ni detalles sobre RLHF, DPO u otras fases de alineamiento. Lo que sí documenta el autor es la estructura del checkpoint cuantizado. Se trata de un modelo MoE con un módulo de visión y una cabeza MTP, empaquetado con la librería MLX para ejecución en Apple Silicon. La cuantización se realizó con oQ (oMLX v0.8.5), una herramienta de precisión mixta que asigna distintos esquemas de cuantización según el tensor.

El reparto de bits es el elemento técnico más destacable. La tabla de embeddings N-gram concentra 20.480 millones de pesos lógicos (67,39 % del total) en affine 5-bit con grupo 32, ocupando 14,305 GiB. El modelo de lenguaje, con 8.605 millones de pesos lógicos, se almacena en una mezcla de 5, 6 y 8 bits más secciones en FP16, FP32 y U32; esta última cubre 5.276 millones de pesos lógicos en 19,656 GiB, lo que sugiere que una parte importante de los tensores se mantiene en enteros sin signo de 32 bits. La cabeza MTP y el módulo de visión se conservan en mayor precisión. El resultado es un checkpoint de 11,245 bits por peso de media, aunque la métrica de 22,083 bits por peso excluyendo la tabla N-gram refleja mejor el coste del LM y del resto de componentes.

## Capacidades

- Generación de texto y razonamiento: el componente de lenguaje de 8.605 millones de pesos lógicos es el encargado de la decodificación autoregresiva.
- Procesamiento de imágenes: el módulo de visión de 0,447 mil millones de parámetros indica capacidades multimodales de entrada visual, aunque no se detalla el tipo de tareas.
- Decodificación multi-token: la cabeza MTP de 0,859 mil millones de parámetros permite predecir varios tokens por paso, lo que en la práctica se traduce en aceleración de la inferencia.
- Capacidad MoE: el tag `qwen4_moe` confirma una arquitectura de mezcla de expertos con enrutamiento disperso.
- Uso de embeddings N-gram: la tabla de 20.480 millones de parámetros sugiere un mecanismo de recuperación o memoria léxica, no confirmado en la documentación.
- Tool calling, agentes, modo thinking y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y la cuantización mixta permiten ejecutar un modelo de 30,4 mil millones de parámetros lógicos en equipos con memoria unificada de gama alta, algo inviable con el checkpoint en FP16.
- Investigación sobre cuantización de precisión mixta: el desglose por tensor y bits efectivos sirve como referencia para estudiar el impacto de distintas asignaciones de bits en modelos MoE con tablas N-gram grandes.
- Evaluación de decodificación especulativa con MTP: la cabeza MTP incluida permite medir la ganancia de throughput de la predicción multi-token frente a la decodificación clásica.
- Prototipado multimodal: el módulo de visión posibilita experimentos de descripción de imágenes o respuesta a preguntas visuales en local, siempre que el modelo base las soporte.
- Pruebas de pipelines MLX: útil para validar flujos de carga, tokenización y generación con la librería MLX antes de desplegar variantes más grandes.
- Benchmarking de cuantización: comparar la calidad de este checkpoint frente al modelo base en FP16 o BF16 permite cuantificar la degradación introducida por la mezcla de 5, 6 y 8 bits.
- Docencia y experimentación: el tamaño manejable en memoria unificada lo hace apto para entornos académicos con hardware de Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: al menos 43 GB para cargar el checkpoint completo en memoria, según el tamaño del repositorio (42,7 GB).
- Hardware objetivo: Apple Silicon con memoria unificada de 48 GB o superior (M2 Ultra, M3 Max de 48 GB, M4 Max de 64 GB o superiores). El formato MLX no está pensado para GPUs NVIDIA.
- GPU NVIDIA: no aplicable directamente; requeriría conversión del checkpoint a otro formato, no documentada.
- Despliegue: librería MLX y herramienta oQ/oMLX. No hay indicios de soporte para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponible.
- Almacenamiento: 42,7 GB en disco para el repositorio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ5h-fp16-mtp | 30,391B lógicos (8,605B en LM) | no disponible | no disponible | safetensors MLX | 0 descargas |
| Modelo base Qwen4-35B-A3B (presunto) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa rigurosa con modelos alternativos. El checkpoint es una variante cuantizada de un modelo base cuya identidad exacta no se documenta en la información proporcionada.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar el uso comercial del checkpoint ni del modelo base; conviene verificar la licencia del modelo original antes de cualquier despliegue en producción.
- Modelo base no identificado: la model card no enlaza al repositorio original de Qwen4-35B-A3B, lo que dificulta validar la procedencia de los pesos y la versión concreta.
- Sin datos de evaluación: no hay benchmarks que permitan estimar la degradación de calidad introducida por la cuantización mixta.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay información sobre mitigaciones aplicadas en el modelo base.
- Idiomas y sesgos: no disponible; no se documenta la composición lingüística del entrenamiento ni los sesgos conocidos.
- Contexto: se desconoce la longitud máxima de contexto soportada.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la ficha, lo que reduce la validación comunitaria del artefacto.
- Compatibilidad limitada: el formato MLX restringe el despliegue a hardware Apple; no se documenta conversión a GGUF u otros formatos.
- Los 20.480 millones de parámetros de la tabla N-gram inflan el recuento total; a efectos prácticos, el modelo de lenguaje tiene 8.605 millones de pesos lógicos, dato relevante para dimensionar el hardware.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/chimpanzeetaxidriver/Qwen4-35B-A3B-oQ5h-fp16-mtp
- Herramienta oQ / oMLX: https://github.com/jundot/omlx
- Modelo base Qwen4-35B-A3B: no disponible en la información proporcionada
- Paper, blog o demo oficial: no disponible en la información proporcionada
