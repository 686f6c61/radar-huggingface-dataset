# moonbox-dev/Ministral-3-3B-Instruct-2512-MLX

## Resumen

Ministral-3-3B-Instruct-2512-MLX es una redistribución comunitaria (Moonbox) del modelo Ministral 3 3B Instruct 2512 de Mistral AI, convertido a cuantización MLX para ejecutarse en Apple Silicon. No es una publicación oficial de Mistral AI: se trata de builds completos de mlx-vlm que incluyen pesos, `config.json`, tokenizador, plantilla de chat y configuración de procesador listos para cargar en Macs con chip Apple.

El modelo base es un modelo de 3B parámetros con capacidades de visión (pipeline `image-text-to-text`), ajustado para instrucciones y con soporte de entrada de imagen y texto. Su relevancia práctica radica en que permite ejecutar localmente un modelo multimodal en hardware de consumo Apple, con cuantizaciones de 8 y 6 bits cuantificadas y verificadas frente al bf16 original con métricas de divergencia (KL, acuerdo top-1 y perplejidad).

La ficha se centra en los datos verificables de la model card y del repositorio; los detalles de arquitectura interna, datos de entrenamiento y benchmarks del modelo base no están documentados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + imagen); detalles internos no disponibles |
| Parametros totales | 3B (según nombre del modelo); desglose no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits y 6 bits (MLX) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, sharded en 2 archivos) |

Tamaños de los builds:

| Precision | Tamano total de pesos | KL vs bf16 | Acuerdo top-1 | Perplejidad |
|---|---|---|---|---|
| 8 bits | 3,03 GB + 1,45 GB (4,48 GB) | 0,0010 nats (p95 0,0024) | 97,4 % | 18,05 vs 18,03 |
| 6 bits | 2,52 GB + 1,11 GB (3,63 GB) | 0,0049 nats (p95 0,014) | 95,2 % | 18,14 vs 18,03 |

## Arquitectura y entrenamiento

El modelo base es Ministral 3 3B Instruct 2512 de Mistral AI, un modelo de 3B parámetros con capacidades de visión (entrada `image-text-to-text`) y ajuste para instrucciones. La información disponible no detalla la arquitectura interna (tipo de atención, configuración de capas, mecanismos de visión), el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

La contribución específica de esta ficha es la conversión a MLX realizada por Moonbox mediante mlx-vlm, con cuantizaciones de 8 y 6 bits y métricas de fidelidad frente al bf16 original: divergencia KL, acuerdo top-1 y perplejidad. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) en la información proporcionada.

## Capacidades

- Generación de texto a partir de instrucciones (modelo Instruct).
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`), con configuración de procesador incluida.
- Ejecución local en Apple Silicon mediante MLX y mlx-vlm.
- Plantilla de chat y tokenizador de Mistral incluidos en cada build.
- Soporte de tool calling / function calling: no disponible en la información.
- Razonamiento multi-paso y agentes: no disponible en la información.
- Capacidades multilingües: no disponible en la información.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: cargar el build de 8 o 6 bits con mlx-vlm para ejecutar el modelo sin conexión y sin GPU dedicada, aprovechando la memoria unificada del chip.
- Descripción y análisis de imágenes en local: usar el pipeline `image-text-to-text` para generar descripciones, responder preguntas sobre imágenes o extraer información de capturas y documentos escaneados.
- Prototipado de asistentes multimodales: integrar el modelo en una aplicación de escritorio para Mac que reciba texto e imagen y devuelva respuestas en lenguaje natural.
- Evaluación de cuantizaciones: comparar los builds de 8 y 6 bits frente al bf16 usando las métricas publicadas (KL, acuerdo top-1, perplejidad) para decidir el equilibrio entre tamaño y fidelidad.
- Procesamiento por lotes de imágenes en local: clasificar o resumir conjuntos de imágenes en un flujo de trabajo de escritorio sin enviar datos a servicios externos.
- Base para ajuste o experimentación: partir de los pesos MLX cuantizados para pruebas de prompting, plantillas de chat o evaluación de calidad en tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las únicas métricas publicadas son de fidelidad de la cuantización frente al bf16 original:

| Metrica | 8 bits | 6 bits |
|---|---|---|
| KL (nats) | 0,0010 (p95 0,0024) | 0,0049 (p95 0,014) |
| Acuerdo top-1 | 97,4 % | 95,2 % |
| Perplejidad | 18,05 | 18,14 |
| Perplejidad bf16 de referencia | 18,03 | 18,03 |

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 4,5 GB para el build de 8 bits y 3,6 GB para el de 6 bits, solo en pesos; hay que añadir el overhead de mlx-vlm, el procesador de imagen y la caché KV.
- Hardware objetivo: Apple Silicon (Macs con chip M). No está pensado para GPU NVIDIA ni CUDA.
- GPU recomendadas: no aplica; el despliegue es en Apple Silicon con memoria unificada. No se especifican modelos de chip concretos en la información.
- Cabe en hardware de consumo: sí, en Macs Apple Silicon con suficiente memoria unificada (los builds de 6 y 8 bits ocupan menos de 5 GB en pesos).
- Opciones de despliegue: mlx-vlm (librería indicada en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| Ministral-3-3B-Instruct-2512-MLX (esta ficha) | 3B | No disponible | Si | Apache 2.0 | MLX safetensors (8/6 bits) |
| mistralai/Ministral-3-3B-Instruct-2512 (bf16) | 3B | No disponible | Si | Apache 2.0 | safetensors bf16 |
| Otras alternativas de 3B multimodales | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base oficial, del que esta ficha es una conversión cuantizada a MLX; no se dispone de datos de rendimiento ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- No es una publicación oficial de Mistral AI; es una conversión comunitaria de Moonbox, con 0 descargas y 0 likes en el momento de la consulta.
- Las cuantizaciones introducen divergencia frente al bf16: el build de 6 bits pierde aproximadamente un 4,8 % de acuerdo top-1 y eleva la perplejidad de 18,03 a 18,14.
- Solo funciona en Apple Silicon con MLX y mlx-vlm; no es portable a CUDA ni a otros runtimes sin reconversión.
- No se documentan sesgos conocidos, riesgo de alucinación, límites de contexto ni idiomas soportados.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de Mistral AI.
- El repositorio ocupa 11,3 GB en total al incluir varios builds; hay que descargar solo la carpeta de la precisión deseada.
- No hay benchmarks de tareas publicados, por lo que no se puede evaluar su calidad en razonamiento, código o matemáticas a partir de esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/moonbox-dev/Ministral-3-3B-Instruct-2512-MLX
- Modelo base (bf16): https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Modelo base (referencia): https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Paper referenciado en tags (arxiv:2601.08584): https://arxiv.org/abs/2601.08584
