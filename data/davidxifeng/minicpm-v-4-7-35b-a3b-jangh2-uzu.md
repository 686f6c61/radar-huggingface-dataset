# davidxifeng/MiniCPM-V-4.7-35B-A3B-JANGH2-uzu

## Resumen

MiniCPM-V-4.7-35B-A3B-JANGH2-uzu es una conversión cuantizada del modelo multimodal MiniCPM-V-4.7 de OpenBMB, empaquetada por el usuario davidxifeng para el motor de inferencia Uzu/Mirai sobre Apple Silicon. El modelo original es un transformer multimodal de tipo mezcla de expertos (MoE) que procesa entradas de imagen y texto y genera texto; esta variante concreta aplica una cuantización mixta agresiva (Jangtq2 para los expertos MoE y cuantización afín de 8 bits de MLX para capas compartidas y embeddings) para reducir el paquete a unos 13 GB.

La relevancia de esta ficha reside en su enfoque de despliegue: implementa la torre de visión SigLIP íntegramente en shaders Metal, sin dependencias de Python ni PyTorch, y expone un servidor compatible con la API de OpenAI (`/v1/chat/completions`) con soporte de streaming SSE y parámetros de muestreo. Está pensada para ejecutar razonamiento multimodal en memoria unificada de equipos Apple con chip de la serie M.

Conviene señalar que el repositorio declara 5.160.312.048 parámetros en los safetensors reales, mientras que el nombre del modelo alude a una arquitectura "35B-A3B" (35.000 millones totales, 3.000 millones activos). Esta discrepancia entre la denominación y el recuento de pesos publicados debe tenerse en cuenta al planificar el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal MoE (mezcla de expertos) con torre de vision SigLIP; inferencia via motor Uzu/Mirai sobre Metal |
| Parametros totales | 5.160.312.048 segun safetensors publicados (la denominacion del modelo indica 35B totales) |
| Parametros activos | 3B segun la denominacion "A3B" (no verificado en los pesos publicados) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Jangtq2 (2/3 bits con codebooks para expertos MoE) + cuantizacion afin de 8 bits MLX para embeddings y capas compartidas |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (3 shards: model-00001-of-00003 a model-00003-of-00003) |

## Arquitectura y entrenamiento

El modelo base MiniCPM-V-4.7 es un transformer multimodal de OpenBMB que combina una torre de visión SigLIP con un decodificador de lenguaje de tipo MoE. La variante aquí descrita no reentrena el modelo: aplica una conversión de pesos orientada al motor Uzu/Mirai, que implementa la torre de visión completamente en shaders Metal con atención de ventana fusionada y aceleración MPS GEMM, y utiliza memoria unificada nativa para el prefill. El decodificador emplea embeddings posicionales mROPE 3D, adecuados para el procesamiento de imágenes con disposición de rodajas de alta definición (HD slice layout) descrita en `vision_config.json`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo original utilizó RLHF o DPO, ya que la model card del repositorio no lo detalla. La innovación técnica destacable de esta conversión es la cuantización mixta Jangtq2, que usa codebooks de 2 y 3 bits para los expertos MoE mientras mantiene 8 bits afines en las capas compartidas, logrando un paquete de aproximadamente 13 GB.

## Capacidades

- Generación de texto condicionada por imagen (image-text-to-text) y descripción de imágenes.
- Comprensión de imágenes con soporte de rutas locales (`file://`), URLs de imagen y data URLs en base64.
- Razonamiento multimodal multi-turno mediante la API de chat compatible con OpenAI.
- Streaming de respuestas mediante Server-Sent Events (SSE).
- Control de muestreo con parámetros `temperature`, `top_p`, `top_k`, `repetition_penalty` y `seed`.
- Procesamiento de imágenes en alta definición mediante el esquema de rodajas HD (HD slice layout) de la torre de visión.
- Inferencia nativa en Apple Silicon con memoria unificada, sin dependencias de Python ni PyTorch.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Descripción y etiquetado automático de imágenes en local: el modelo procesa imágenes vía `file://` o base64 y genera descripciones textuales, adecuado para catalogar bibliotecas de fotos en un Mac sin enviar datos a la nube.
- Asistente visual de escritorio con API compatible con OpenAI: al exponer `/v1/chat/completions`, se puede conectar cualquier cliente que hable el protocolo de OpenAI (por ejemplo, interfaces de chat o SDKs existentes) apuntando a `127.0.0.1:8001`.
- Análisis de capturas de pantalla y documentos escaneados: la torre de visión con rodajas HD permite procesar imágenes de alta resolución, útil para extraer información de documentos o interfaces.
- Prototipado de aplicaciones multimodales en Apple Silicon: el paquete de ~13 GB y la ausencia de dependencias Python facilitan el despliegue en portátiles y equipos de sobremesa con chip M.
- Automatización de flujos de trabajo con imágenes en pipelines locales: mediante peticiones HTTP al servidor local, se pueden integrar tareas de análisis visual en scripts y herramientas de automatización sin infraestructura GPU dedicada.
- Evaluación de cuantizaciones extremas: sirve como referencia para medir la calidad de la cuantización Jangtq2 de 2/3 bits frente al modelo base en tareas de comprensión de imágenes.
- Chat multimodal con streaming en aplicaciones propias: el soporte SSE permite construir interfaces con respuestas token a token para experiencias conversacionales con imágenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el paquete cuantizado ocupa aproximadamente 13 GB, por lo que se requiere al menos esa cantidad de memoria unificada disponible en el chip Apple.
- Plataforma: exclusivamente Apple Silicon con Metal; no está pensado para GPU NVIDIA ni para ejecución en CPU x86.
- GPU recomendadas: chips de la serie M de Apple con memoria unificada suficiente (se recomienda 16 GB o más para dejar margen al sistema y al contexto).
- Cabe en consumer GPU: sí, en equipos Apple con memoria unificada; no aplica a GPU de consumo NVIDIA por la dependencia de Metal.
- Opciones de despliegue: motor Uzu/Mirai (`mirai server --model ... --port 8001`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Plataforma | Notas |
|---|---|---|---|---|---|
| MiniCPM-V-4.7-35B-A3B-JANGH2-uzu | 5.160.312.048 (safetensors) / 35B-A3B (denominacion) | no disponible | apache-2.0 | Apple Silicon (Metal) | Cuantizacion Jangtq2 2/3 bits, paquete ~13 GB |
| openbmb/MiniCPM-V-4.7 | no disponible | no disponible | apache-2.0 | Multiples | Modelo base sin cuantizar |
| Otros modelos multimodales de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos |

## Limitaciones y advertencias

- La cuantización Jangtq2 de 2/3 bits en los expertos MoE puede degradar la calidad de las respuestas frente al modelo base; no se han publicado evaluaciones que cuantifiquen esta pérdida.
- Existe una discrepancia entre la denominación "35B-A3B" y los 5.160.312.048 parámetros declarados en los safetensors; conviene verificar la arquitectura real antes de dimensionar el despliegue.
- Dependencia exclusiva de Apple Silicon y del motor Uzu/Mirai: no es portable a otras plataformas de inferencia habituales.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- Sesgos conocidos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible; no se puede garantizar un rendimiento adecuado en castellano.
- La licencia apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base openbmb/MiniCPM-V-4.7.
- Repositorio con pocas descargas (111) y sin likes, lo que reduce la validación comunitaria de la conversión.
- No se documentan límites de longitud de contexto ni de número de imágenes por petición.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/davidxifeng/MiniCPM-V-4.7-35B-A3B-JANGH2-uzu
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7
- Motor de inferencia Uzu: https://github.com/openbmb/uzu
