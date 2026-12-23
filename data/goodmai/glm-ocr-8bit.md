# goodmai/GLM-OCR-8bit

## Resumen

GLM-OCR-8bit es una conversión a formato MLX cuantizada a 8 bits del modelo zai-org/GLM-OCR, un modelo de visión-lenguaje especializado en reconocimiento óptico de caracteres (OCR) y extracción de texto desde imágenes. La conversión ha sido realizada por el usuario goodmai utilizando mlx-vlm 0.3.11, y está orientada a su ejecución en Apple Silicon mediante el stack MLX y la herramienta Basalt del mismo autor.

El modelo resuelve el problema de extraer texto estructurado y descripciones a partir de imágenes en ocho idiomas (chino, inglés, francés, español, ruso, alemán, japonés y coreano), con un pipeline image-to-text. Su relevancia radica en que permite ejecutar OCR basado en modelos de lenguaje de forma local en hardware Apple Silicon, sin depender de Python en el caso de Basalt, y con un formato cuantizado de 8 bits que reduce el espacio de almacenamiento (el repositorio ocupa 1,6 GB).

La información pública disponible sobre esta ficha concreta es escasa: se trata de un artefacto derivado, no del modelo original, por lo que muchos detalles técnicos (arquitectura exacta, número de parámetros, datos de entrenamiento) deben consultarse en la model card del modelo original zai-org/GLM-OCR.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base GLM-OCR; conversión MLX) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8 bits (MLX) |
| Idiomas soportados | zh, en, fr, es, ru, de, ja, ko |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura del modelo original en la información proporcionada. Se sabe que el modelo base es zai-org/GLM-OCR, un modelo de visión-lenguaje con pipeline image-to-text, y que esta versión ha sido convertida a MLX mediante mlx-vlm 0.3.11 y cuantizada a 8 bits.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas de esta conversión más allá de la cuantización a 8 bits para Apple Silicon.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) multilingüe en ocho idiomas: chino, inglés, francés, español, ruso, alemán, japonés y coreano.
- Generación de descripciones de imágenes (image-to-text) mediante prompt de texto.
- Extracción de texto estructurado a partir de imágenes, orientada a documentos.
- Ejecución local en Apple Silicon mediante MLX y mlx-vlm.
- Integración con Basalt como servidor local compatible con APIs OpenAI (`/v1/*`), Anthropic (`/v1/messages`) y MCP (`basalt serve --mcp`).
- No se documenta soporte explícito de tool calling, agentes o modo de razonamiento en la información disponible.

## Casos de uso

- Digitalización de documentos en macOS: el modelo puede procesar imágenes de documentos escaneados o fotografías y extraer el texto en cualquiera de los ocho idiomas soportados, ejecutándose localmente en Apple Silicon sin enviar datos a la nube.
- Extracción de texto de capturas y facturas: integrado en un flujo de trabajo con Basalt como servidor local compatible con la API de OpenAI, permite que aplicaciones existentes envíen imágenes y reciban el texto extraído sin cambiar el código cliente.
- Procesamiento de documentos multilingües: adecuado para entornos con mezcla de idiomas (por ejemplo, documentación técnica en inglés y chino, o facturas en español y francés) gracias a su cobertura de ocho idiomas.
- Automatización de archivo documental en equipos Mac: mediante `basalt serve --model goodmai/GLM-OCR-8bit --rest` se puede exponer el modelo como servicio local para pipelines de indexación de documentos.
- Prototipado de aplicaciones de OCR sin Python: la variante Basalt permite lanzar el modelo desde una app macOS nativa en Swift 6.4 sobre Apple Silicon, útil para desarrolladores que quieran integrar OCR en aplicaciones de escritorio.
- Evaluación de modelos OCR en local: investigadores que necesiten comparar calidad de extracción de texto entre idiomas pueden ejecutar el modelo con `python -m mlx_vlm.generate` pasando la imagen y un prompt de descripción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 1,6 GB, lo que da una cota superior del espacio en disco necesario para los pesos cuantizados a 8 bits; no se dispone de una estimación verificada de VRAM ni de memoria unificada.
- Orientado a Apple Silicon (macOS 27+, Swift 6.4 en el caso de Basalt); no se documentan requisitos para GPU NVIDIA.
- Despliegue mediante mlx-vlm (`python -m mlx_vlm.generate`) o mediante Basalt (`basalt serve`), que expone APIs locales compatibles con OpenAI, Anthropic y MCP.
- No se dispone de datos de latencia ni throughput en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni comparativas con otros modelos OCR, por lo que no es posible establecer una comparación rigurosa con alternativas.

## Limitaciones y advertencias

- Se trata de una conversión de terceros (goodmai) del modelo original zai-org/GLM-OCR; la fidelidad respecto al modelo base no está verificada en la información disponible.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser un modelo de extracción de texto, el riesgo principal es la transcripción errónea de caracteres, pero no hay datos cuantitativos.
- La licencia MIT del repositorio aplica a esta conversión; el modelo original puede tener condiciones distintas que conviene revisar antes de uso comercial.
- La cuantización a 8 bits puede degradar la precisión del OCR respecto al modelo original en precisión completa; no se han publicado evaluaciones comparativas.
- El alcance está limitado a tareas image-to-text/OCR; no se documentan capacidades de razonamiento general, código o tool calling.
- La ejecución está orientada a Apple Silicon con MLX; no se documenta soporte para CUDA ni para otros backends en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/GLM-OCR-8bit
- Modelo original: https://huggingface.co/zai-org/GLM-OCR
- Conversión MLX de referencia: https://huggingface.co/mlx-community/GLM-OCR-8bit
- Basalt (GitHub, v0.23.0): https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Basalt (GitHub, v0.11.0): https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Basalt (sitio web): https://bas-alt.vercel.app
- Basalt Agent Index: https://bas-alt.vercel.app/llms.txt
- Basalt ModelScope: https://www.modelscope.ai/models/goodmai/Basalt
- Lanzador Basalt: https://goodmai-run-with-basalt.static.hf.space/
