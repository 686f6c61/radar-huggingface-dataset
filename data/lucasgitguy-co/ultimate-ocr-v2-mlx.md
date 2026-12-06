# Lucasgitguy-co/Ultimate-OCR-v2-MLX

## Resumen

Ultimate-OCR-v2-MLX es la conversión al formato MLX del modelo Ultimate-OCR-v2, un modelo de visión-lenguaje especializado en reconocimiento óptico de caracteres (OCR) y extracción de texto e información estructurada a partir de imágenes de documentos. Lo desarrolla el usuario independiente Lucasgitguy-co y se distribuye con licencia Apache 2.0. El modelo base pertenece a la familia Qwen3.5 (tag `qwen3_5`), de la que hereda la arquitectura, y esta variante concreta está pensada para ejecutarse en hardware Apple Silicon mediante la librería MLX y la herramienta mlx-vlm.

El modelo resuelve el problema de convertir imágenes de documentos en texto y estructuras utilizables (pares clave-valor, tablas, formularios), una tarea habitual en digitalización de archivos, automatización de procesos y pipelines de datos. Con aproximadamente 853 millones de parámetros, se sitúa en el rango de modelos ligeros que pueden ejecutarse en equipos de consumo, lo que lo hace interesante para despliegues locales y flujos de OCR sin dependencia de servicios en la nube.

Esta ficha se basa en la información pública disponible en Hugging Face y en la model card del autor. Dado que el modelo tiene cero descargas y cero likes en el momento de la consulta, la información sobre benchmarks, idiomas y detalles de entrenamiento es muy limitada y se indica explícitamente cuando un dato no está disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5, `qwen3_5`), image-text-to-text |
| Parámetros totales | 852.985.920 (~853 M) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el repo MLX contiene safetensors; el autor referencia una variante GGUF separada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX |

## Arquitectura y entrenamiento

El modelo se etiqueta con `qwen3_5`, lo que indica que parte de la arquitectura de la familia Qwen3.5, un transformer multimodal de tipo image-text-to-text. El pipeline declarado es `image-text-to-text`, coherente con una tarea de OCR que combina un codificador visual con un decodificador de lenguaje. No se dispone de información pública sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

El único dataset declarado en la model card es `nielsr/funsd`, un corpus de formularios escaneados con anotaciones de entidades (texto y pares clave-valor), lo que sugiere un enfoque en extracción de información estructurada de documentos, no solo en transcripción de texto plano. El modelo base es Ultimate-OCR-v2, y esta variante MLX es una conversión cuantizada (`base_model_relation: quantized`) orientada a inferencia en Apple Silicon. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de documentos.
- Extracción de información estructurada, incluyendo pares clave-valor, a partir de formularios y documentos escaneados (el dataset de referencia es FUNSD).
- Conversión de imágenes a texto en formato conversacional (pipeline image-text-to-text).
- Ejecución local en hardware Apple Silicon mediante MLX y mlx-vlm.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Modo thinking, visión adicional o audio: no disponible.

## Casos de uso

- Digitalización de formularios administrativos: el modelo puede extraer pares clave-valor de documentos escaneados, aprovechando su entrenamiento sobre FUNSD, para alimentar sistemas de gestión documental.
- Automatización de entrada de datos en back office: procesar facturas, albaranes o solicitudes en papel y convertirlas en texto estructurado, reduciendo la introducción manual.
- Procesamiento local en Mac: al estar en formato MLX, permite ejecutar OCR en un Mac con Apple Silicon sin enviar documentos sensibles a servicios externos, útil por motivos de privacidad y cumplimiento.
- Preprocesado en pipelines de datos: extraer texto de imágenes de documentos antes de indexarlas en un motor de búsqueda o en un sistema RAG.
- Digitalización de archivos históricos o escaneos de baja calidad: un modelo ligero de ~853 M permite procesar lotes de imágenes en hardware modesto.
- Prototipado rápido de aplicaciones de OCR: la disponibilidad de variantes MLX y GGUF facilita integrar el modelo en demos y herramientas de escritorio con `mirage_ocr.py`, el script de referencia del autor.
- Verificación y corrección de extracciones: al ser un modelo generativo, puede reformatear o normalizar el texto extraído en la misma pasada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: con ~853 M de parámetros, los pesos en precisión completa rondan 1,7 GB (tamaño del repo); en cuantizaciones de 8 o 4 bits el uso de memoria se reduce aproximadamente a la mitad o a un cuarto, respectivamente. No se especifican cuantizaciones concretas en el repo MLX.
- GPU recomendadas: el formato MLX está pensado para Apple Silicon (series M1, M2, M3, M4); en GPUs NVIDIA o AMD habría que usar la variante GGUF o el modelo original.
- ¿Cabe en GPU de consumo? Sí, por tamaño; en el ecosistema Apple cabe en equipos con 8 GB o más de memoria unificada, aunque no se dispone de cifras oficiales de consumo.
- Opciones de despliegue: MLX con mlx-vlm, el script `mirage_ocr.py` del autor, y la variante GGUF para llama.cpp u otros runners compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ultimate-OCR-v2-MLX | ~853 M | no disponible | Apache 2.0 | Hugging Face (MLX) |
| Ultimate-OCR-v2 (original) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Ultimate-OCR-v2-GGUF | no disponible | no disponible | Apache 2.0 | Hugging Face (GGUF) |
| Alternativas de OCR ligeras (p. ej. Donut, TrOCR) | no disponible en esta ficha | no disponible | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- Modelo con cero descargas y cero likes: no hay evidencia pública de uso ni validación por parte de la comunidad.
- No se documentan benchmarks ni evaluaciones independientes, por lo que su calidad real en OCR es desconocida.
- No se declaran los idiomas soportados; no se puede asumir buen rendimiento en castellano sin verificación.
- Riesgo de alucinación inherente a los modelos generativos: puede inventar texto o campos que no aparecen en la imagen, especialmente en documentos de baja calidad.
- El dataset de referencia (FUNSD) es de formularios en inglés, lo que puede sesgar el modelo hacia ese tipo de documento y ese idioma.
- La variante MLX está atada al ecosistema Apple; para otros entornos hay que usar la versión GGUF o el modelo original.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene verificar la procedencia de los datos de entrenamiento del modelo base antes de un despliegue en producción.
- No se especifican límites de contexto, por lo que no se puede garantizar el procesamiento de documentos de gran tamaño en una sola pasada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v2-MLX
- Modelo base: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v2
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v2-GGUF
- Repositorio de código, scripts de entrenamiento y evaluación: https://github.com/Gitguy268/ultimate-ocr-v2
- Dataset de referencia: https://huggingface.co/datasets/nielsr/funsd
