# Lucasgitguy-co/Ultimate-OCR-v3-MLX

## Resumen

Ultimate-OCR-v3-MLX es la conversión al formato MLX del modelo Ultimate-OCR-v3, un modelo de visión-lenguaje especializado en reconocimiento óptico de caracteres (OCR) desarrollado por el usuario Lucasgitguy-co. Se trata de un modelo de tipo image-text-to-text construido sobre la arquitectura Qwen3.5, con 852.985.920 parámetros totales, lo que lo sitúa en la gama de modelos compactos aptos para despliegue en hardware de consumo, en particular en equipos Apple Silicon gracias al backend MLX.

El modelo resuelve la tarea de extraer texto estructurado a partir de imágenes de documentos, formularios y escenas, devolviendo la salida en formato conversacional. Su relevancia radica en que ofrece una alternativa ligera y con licencia Apache 2.0 para pipelines de digitalización documental, con versiones paralelas en GGUF, OpenVINO y BF16, lo que facilita su integración en distintos entornos de inferencia.

Esta variante concreta es una cuantización del modelo base Ultimate-OCR-v3 en BF16, empaquetada en safetensors y pensada para ejecutarse con mlx-vlm. El repositorio ocupa 1,7 GB y fue publicado en diciembre de 2026. No se dispone de información pública sobre idiomas soportados ni sobre resultados de benchmarks en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text basada en Qwen3.5 |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX (cuantizacion para Apple Silicon); el modelo base esta en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo se basa en la familia Qwen3.5, una arquitectura transformer multimodal que combina un codificador visual con un decodificador de lenguaje para tareas de image-text-to-text. La variante MLX mantiene la estructura del modelo base Ultimate-OCR-v3 en BF16, pero adapta los pesos al formato y las operaciones de MLX para su ejecución eficiente en chips Apple Silicon (serie M). El modelo cuenta con 852.985.920 parámetros, lo que corresponde a una escala compacta dentro de los modelos multimodales.

En cuanto al entrenamiento, la model card únicamente referencia el dataset nielsr/funsd, un corpus de formularios escaneados con anotaciones de entidades, y remite a la model card principal para los detalles del método de entrenamiento y las puntuaciones. No se especifica el número de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal en la información disponible.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de documentos y formularios.
- Extracción de texto estructurado en formato conversacional (image-text-to-text).
- Procesamiento de documentos tipo formulario, coherente con el dataset FUNSD empleado como referencia.
- Ejecución nativa en Apple Silicon mediante MLX a través de mlx-vlm.
- Integración con la herramienta mirage_ocr.py del autor, que permite seleccionar backend (MLX), tarea (text) y modo sin mirage.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): visión para OCR; no se documentan otras.

## Casos de uso

- Digitalización de formularios administrativos: el modelo puede extraer campos y valores de formularios escaneados (como los del dataset FUNSD) y devolverlos en formato conversacional, lo que facilita su volcado a bases de datos o sistemas de gestión documental.
- Automatización de entrada de datos en back office: integrado en un pipeline con mlx-vlm sobre un Mac con Apple Silicon, permite procesar lotes de documentos sin depender de servicios en la nube, reduciendo costes y mejorando la privacidad.
- Procesamiento de facturas y albaranes: al devolver texto estructurado, el modelo se puede encadenar con parsers posteriores para extraer importes, fechas y proveedores en flujos de contabilidad.
- Extracción de texto en aplicaciones de escritorio para macOS: gracias al backend MLX y al bajo tamaño del repositorio (1,7 GB), puede embeberse en herramientas locales de digitalización sin requerir GPU dedicada.
- Preprocesado para sistemas RAG documentales: el OCR alimenta un pipeline de indexación de documentos escaneados antes de la generación de embeddings y la recuperación semántica.
- Prototipado e investigación en OCR: al ser un modelo compacto con licencia Apache 2.0 y versiones en GGUF, OpenVINO y MLX, resulta adecuado para experimentar con distintas plataformas de inferencia y comparar resultados.
- Verificación de calidad en digitalización masiva: el modelo puede usarse como segundo pasador sobre documentos ya procesados para detectar discrepancias en la extracción de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card principal de Ultimate-OCR-v3 para consultar las puntuaciones, pero no se incluyen cifras en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 852 millones de parámetros en MLX, el peso en memoria es de aproximadamente 1,7 GB en el formato publicado; la memoria unificada necesaria en Apple Silicon será del orden de 2 a 4 GB según la longitud de contexto y el tamaño de las imágenes.
- GPU recomendadas: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) por el backend MLX. Para las versiones GGUF u OpenVINO del modelo base, sería aplicable hardware x86 con GPU Intel o NVIDIA, aunque no se documenta en esta ficha.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada; también en GPUs de consumo si se usan las variantes GGUF u OpenVINO del modelo base.
- Opciones de despliegue: mlx-vlm (recomendado para esta variante), la herramienta mirage_ocr.py del autor, y para el modelo base las variantes GGUF (llama.cpp/Ollama) y OpenVINO.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| Ultimate-OCR-v3-MLX | 852.985.920 | no disponible | Apache 2.0 | MLX safetensors | Variante MLX para Apple Silicon |
| Ultimate-OCR-v3 (base) | 852.985.920 | no disponible | Apache 2.0 | BF16 safetensors | Modelo original del mismo autor |
| Ultimate-OCR-v3-GGUF | 852.985.920 | no disponible | Apache 2.0 | GGUF | Variante para llama.cpp/Ollama |
| Ultimate-OCR-v3-OpenVINO | 852.985.920 | no disponible | Apache 2.0 | OpenVINO | Variante para hardware Intel |

No se dispone de información sobre modelos de terceros comparables en la documentación proporcionada; la comparativa se limita a las variantes del mismo modelo publicadas por el autor.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre FUNSD, podría estar sesgado hacia el estilo de formularios de ese corpus.
- Riesgo de alucinación: no cuantificado; como modelo generativo, puede producir texto plausible pero incorrecto en imágenes de baja calidad o con tipografías poco comunes.
- Limitaciones de contexto o idioma: no se especifican la longitud de contexto ni los idiomas soportados, lo que impide garantizar su comportamiento en documentos en castellano u otros idiomas.
- Restricciones de licencia: licencia Apache 2.0, que permite uso comercial con atribución y sin garantías; conviene revisar las condiciones del modelo base y del dataset FUNSD si se redistribuye.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica ausencia de validación comunitaria; la variante MLX requiere hardware Apple Silicon y el ecosistema mlx-vlm, lo que limita su portabilidad.
- La model card remite a la model card principal para benchmarks y método de entrenamiento, por lo que la evaluación independiente queda pendiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v3-MLX
- Modelo base: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v3
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v3-GGUF
- Variante OpenVINO: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v3-OpenVINO
- Repositorio de código, scripts de entrenamiento y evaluación: https://github.com/Gitguy268/ultimate-ocr-v3
- Dataset de referencia: https://huggingface.co/datasets/nielsr/funsd
