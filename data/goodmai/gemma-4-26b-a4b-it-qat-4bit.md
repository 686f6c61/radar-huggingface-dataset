# goodmai/gemma-4-26B-A4B-it-qat-4bit

## Resumen

`goodmai/gemma-4-26B-A4B-it-qat-4bit` es una conversión al formato MLX de un modelo Gemma 4 de arquitectura MoE (26B parámetros totales, 4B activos) en su variante instruct y cuantizada a 4 bits mediante QAT (quantization-aware training). El repositorio lo publica el usuario `goodmai` como redistribución del artefacto original `mlx-community/gemma-4-26B-A4B-it-qat-4bit`, y está pensado para ejecutarse en Apple Silicon mediante la librería `mlx-vlm` o a través de la aplicación Basalt del mismo autor.

El modelo es multimodal de tipo image-text-to-text: acepta imágenes y texto como entrada y genera texto. Por su tamaño efectivo de 4B parámetros activos, está diseñado para tener un coste de inferencia bajo pese a los 26B totales, lo que lo hace adecuado para ejecución local en equipos con memoria unificada de gama alta (Mac con chip de la serie M). El repositorio ocupa 15,6 GB en disco.

La relevancia de esta ficha radica en que documenta una redistribución comunitaria con licencia no especificada en el repositorio, por lo que conviene consultar la licencia del modelo Gemma original antes de cualquier uso comercial. Los datos disponibles son escasos: no hay benchmarks, ni ficha técnica detallada, ni información sobre el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) basada en transformer, según la nomenclatura A4B y la referencia a MoE en los resultados de búsqueda |
| Parametros totales | 26B (según el nombre del modelo; el recuento de parámetros de Hugging Face figura como no verificado) |
| Parametros activos | 4B (según la nomenclatura A4B) |
| Longitud de contexto | 256K (según los resultados de búsqueda sobre Gemma 4 26B-A4B) |
| Tipos de cuantizacion | 4 bits, QAT (quantization-aware training) |
| Idiomas soportados | Inglés (etiqueta `en` en el repositorio) |
| Licencia | No disponible en el repositorio; la model card indica que cada repositorio de modelo lleva su propia licencia de pesos |
| Formato de pesos | MLX (safetensors en formato MLX), librería `mlx` |

## Arquitectura y entrenamiento

La información disponible indica que se trata de un modelo Gemma 4 con arquitectura MoE: 26B parámetros totales y 4B activos, con una ventana de contexto de 256K según los resultados de búsqueda. La variante `it` corresponde al modelo ajustado para instrucciones, y el sufijo `qat-4bit` indica que la cuantización a 4 bits se realizó mediante quantization-aware training, lo que suele preservar mejor la calidad que una cuantización post-entrenamiento. La modalidad es image-text-to-text, por lo que incorpora un codificador de visión.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF o DPO, ni sobre innovaciones técnicas concretas más allá de lo indicado. Tampoco se detalla el mecanismo exacto de enrutamiento de expertos ni el número de expertos por capa. Todo ello debe considerarse "no disponible" en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés, en formato de chat con roles (conversational).
- Procesamiento de imágenes: entrada multimodal image-text-to-text, con generación de descripciones o respuestas basadas en la imagen.
- Razonamiento y respuesta a instrucciones, al ser una variante instruct.
- Capacidad de ejecución local en Apple Silicon mediante MLX y `mlx-vlm`.
- Integración con servidores compatibles con la API de OpenAI (`/v1/*`), la API de Anthropic (`/v1/messages`) y MCP a través de Basalt.
- Capacidades multilingües: no disponibles; el repositorio declara únicamente inglés.
- Soporte de tool calling o function calling: no disponible en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en macOS: el modelo puede ejecutarse con `basalt serve --model goodmai/gemma-4-26B-A4B-it-qat-4bit --rest` y exponer una API compatible con OpenAI, lo que permite integrarlo en aplicaciones de escritorio sin depender de la nube.
- Descripción y análisis de imágenes en local: gracias a su pipeline image-text-to-text, puede usarse para generar descripciones de capturas de pantalla, documentos escaneados o fotografías desde una Mac, manteniendo los datos en el dispositivo.
- Prototipado de agentes con MCP: Basalt ofrece soporte MCP (`basalt serve --mcp`), de modo que el modelo puede actuar como backend de un agente que invoca herramientas locales en un entorno de desarrollo.
- Evaluación de modelos MoE cuantizados en Apple Silicon: el formato MLX 4-bit QAT permite medir el equilibrio entre calidad y consumo de memoria en chips de la serie M, útil para investigadores que comparan estrategias de cuantización.
- Chat multimodal en aplicaciones internas: con una ventana de contexto de 256K (según los resultados de búsqueda), puede mantener conversaciones largas con múltiples imágenes adjuntas en un flujo de trabajo de soporte técnico.
- Integración en pipelines de visión por computador: mediante la API compatible con OpenAI que expone Basalt, se puede conectar a scripts de automatización que envían imágenes y reciben texto estructurado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 15,6 GB en disco; los pesos en MLX 4-bit requieren aproximadamente esa cantidad de memoria unificada para cargarse.
- Diseñado para Apple Silicon (etiqueta `apple-silicon`); se ejecuta en Macs con memoria unificada de al menos 16 GB, y se recomienda 24 GB o más para dejar margen al contexto y a la caché KV.
- No está pensado para GPU NVIDIA consumer ni de datacenter; el formato MLX es específico de Apple.
- Opciones de despliegue: `mlx-vlm` (Python) y Basalt v0.11.0 o superior (Swift 6.4, macOS 27+, sin Python), que expone endpoints REST compatibles con OpenAI y Anthropic y soporte MCP.
- Latencia y throughput estimados: no disponibles. Los resultados de búsqueda mencionan "fast inference" para la variante MoE 26B-A4B, pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| goodmai/gemma-4-26B-A4B-it-qat-4bit | 26B totales / 4B activos (MoE) | 256K (según búsqueda) | No disponible | Hugging Face, MLX |
| mlx-community/gemma-4-26B-A4B-it-qat-4bit | 26B totales / 4B activos (MoE) | 256K (según búsqueda) | No disponible | Hugging Face, MLX (upstream) |
| gemma4:26b-a4b (16-19 GB) | 26B totales / 4B activos (MoE) | 256K (según búsqueda) | No disponible | Resultados de búsqueda de descarga de Gemma 4 |
| gemma4:26b-a4b-it-qat (16 GB) | 26B totales / 4B activos (MoE) | 256K (según búsqueda) | No disponible | Resultados de búsqueda de descarga de Gemma 4 |

La comparativa se limita a variantes del mismo modelo Gemma 4 26B-A4B en distintos formatos y cuantizaciones; no se dispone de datos de rendimiento para contrastar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- La licencia no está especificada en el repositorio; la model card advierte de que cada repositorio de modelo lleva su propia licencia de pesos. Antes de un uso comercial debe verificarse la licencia del modelo Gemma 4 original.
- Es una redistribución comunitaria (autor `goodmai`) de un artefacto de `mlx-community`; no es una publicación oficial del desarrollador original del modelo.
- El recuento de parámetros de Hugging Face no está verificado, por lo que el tamaño real de los pesos debe comprobarse en disco.
- Solo se declara soporte de inglés; el rendimiento en castellano u otros idiomas no está documentado.
- No hay información sobre sesgos, tasas de alucinación ni evaluación de seguridad.
- El formato MLX limita el despliegue a Apple Silicon; no es portable a CUDA sin conversión previa.
- El contexto de 256K proviene de resultados de búsqueda sobre Gemma 4, no de la model card del repositorio; conviene verificarlo en la documentación oficial.
- No se documentan capacidades de tool calling ni de razonamiento extendido, por lo que no deben asumirse en producción.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/gemma-4-26B-A4B-it-qat-4bit
- Repositorio upstream: https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-4bit
- Basalt (GitHub, v0.11.0): https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Basalt (GitHub, v0.23.0): https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Basalt (web): https://bas-alt.vercel.app
- Basalt Agent Index (llms.txt): https://bas-alt.vercel.app/llms.txt
- Basalt en ModelScope: https://www.modelscope.ai/models/goodmai/Basalt
- Lanzador de un clic: https://goodmai-run-with-basalt.static.hf.space/
- Resultados de búsqueda sobre descarga de Gemma 4: http://go/v1/ATcWBVjiHYtiaysA8AHNSWenoY4V1GpmU87J5bndgfobt7tNzNWEyKnnGvclmvcUnX64eBvTpnvufUSr7ggOjaCZHvLuV4wQiCbJnRzbjSZVNw_AcNqt2fG5pt4YqZjmySvBzNfepMUxEN9E5kR-9iPhpY7rHTu-TNaaNUVQwVXHgA7rAHGN_IVDUzWobc0L
