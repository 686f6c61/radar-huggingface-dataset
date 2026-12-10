# BUT-FIT/metakat-chapter-title-page-qwen

## Resumen

MetaKat Chapter Title Page Qwen es un modelo de visión-lenguaje especializado en la detección y extracción estructurada de aperturas de capítulos y secciones en páginas de libros digitalizados. Lo desarrolla BUT-FIT (Universidad Técnica de Brno) como un fine-tuning mediante LoRA del modelo base Qwen3.5-2B, distribuido originalmente por Unsloth. El modelo resuelve un problema muy concreto dentro de los pipelines de digitalización bibliotecaria: identificar automáticamente qué páginas contienen el inicio de un capítulo o sección y extraer sus metadatos (designación, número de parte y títulos con idioma) en formato JSON estructurado.

La entrada combina una imagen de página escalada a 24 px de altura de línea del cuerpo de texto junto con su texto OCR en formato ALTO, sin necesidad de system prompt. La salida es siempre un JSON con una lista de entradas o una lista vacía cuando la página no contiene ninguna apertura. Esta especialización lo hace útil para automatizar la catalogación y segmentación estructural de corpus bibliográficos a gran escala.

Con 2.274.069.824 parámetros totales y un tamaño de repositorio de 4,6 GB, se trata de un modelo compacto que puede desplegarse con vLLM y que hereda la arquitectura multimodal de la familia Qwen3.5. Su licencia Apache 2.0 facilita la integración en proyectos comerciales y académicos sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Qwen3.5-2B |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa max-model-len 8192) |
| Tipos de cuantizacion | no disponible (el repo contiene export merged en 16 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B, un transformer multimodal de la familia Qwen3.5 que procesa conjuntamente imagen y texto. Sobre esta base se aplicó un fine-tuning mediante LoRA, cuyos pesos se fusionaron posteriormente en un export standalone de 16 bits (checkpoint 225). El resultado es un modelo denso de aproximadamente 2.270 millones de parámetros, sin componentes de mezcla de expertos.

El entrenamiento se orienta a una tarea de extracción estructurada: dada una imagen de página (escalada a 24 px de altura de línea del texto principal) y su OCR en ALTO, el modelo debe emitir JSON con las aperturas de capítulo o sección detectadas. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá de la propia especialización de la tarea.

## Capacidades

- Detección de aperturas de capítulos y secciones en imágenes de páginas de libros digitalizados.
- Extracción de metadatos estructurados en JSON: `designation`, `partNumber` y `titleInfo[].{title, lang}`.
- Emisión de una lista vacía (`{"entries": []}`) cuando la página no contiene ninguna apertura.
- Procesamiento conjunto de imagen de página y texto OCR en formato ALTO.
- Funcionamiento sin system prompt: la tarea está codificada en el propio modelo.
- Salida estrictamente estructurada, adecuada para consumo programático.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible.

## Casos de uso

- Digitalización de fondos bibliográficos: el modelo se integra en el pipeline de escaneo para etiquetar automáticamente qué páginas contienen el inicio de un capítulo, permitiendo segmentar el libro en unidades estructurales sin intervención manual.
- Catalogación automática de metadatos: a partir de la salida JSON, un sistema posterior puede poblar registros bibliográficos con los títulos de capítulo y su idioma, reduciendo el trabajo de catalogación manual en bibliotecas digitales.
- Generación de índices y tablas de contenido: las aperturas detectadas permiten reconstruir la estructura de un libro y generar índices navegables para lectores o repositorios digitales.
- Control de calidad de OCR: al depender del texto ALTO y de la imagen, el modelo ayuda a verificar que la segmentación estructural coincide con el contenido real de la página, señalando discrepancias entre OCR y maquetación.
- Procesamiento por lotes de corpus históricos: al ser un modelo de 2B parámetros desplegable con vLLM, puede ejecutarse sobre miles de páginas en paralelo en infraestructura moderada, lo que lo hace viable para proyectos de digitalización masiva.
- Enriquecimiento de repositorios tipo IIIF: la salida estructurada puede mapearse a anotaciones o manifiestos que describan la estructura interna de cada documento digitalizado.
- Investigación en humanidades digitales: permite analizar patrones de estructura capitular en corpus amplios (por ejemplo, evolución de convenciones de titulación) de forma automatizada y reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: aproximadamente 4,5-5 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 6-8 GB con contexto moderado.
- VRAM estimada en cuantización de 8 bits: en torno a 2,5-3 GB de pesos.
- VRAM estimada en cuantización de 4 bits: en torno a 1,5-2 GB de pesos.
- GPU recomendadas: A100, H100 o L40S para despliegues de alto throughput; RTX 4090, RTX 3090 o RTX A6000 para servidores de inferencia de gama alta.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM en 16 bits (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 3070); en 4 bits cabría en GPUs de 4-6 GB.
- Opciones de despliegue: vLLM (el ejemplo oficial usa `vllm serve ... --max-model-len 8192`); al ser un modelo transformers con safetensors, también es desplegable con TGI u otros servidores compatibles.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MetaKat Chapter Title Page Qwen | 2,27B | no disponible | Extracción de aperturas de capítulo (imagen + OCR) | Apache 2.0 | Hugging Face |
| Qwen3.5-2B (base) | ~2B | no disponible | Visión-lenguaje general | no disponible | Hugging Face |
| Alternativas especializadas en análisis de documentos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (extracción de estructura capitular a partir de imagen y OCR) en la documentación proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: fuera de la tarea de detección de aperturas de capítulo su rendimiento no está documentado y probablemente sea limitado.
- Depende de la calidad del OCR en formato ALTO y del escalado correcto de la imagen (24 px de altura de línea); desviaciones en el preprocesado pueden degradar los resultados.
- Riesgo de alucinación en la salida JSON: aunque el formato es fijo, el modelo podría inventar títulos o números de parte en páginas ambiguas; conviene validar la salida en producción.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no declarados; el campo `lang` de la salida sugiere capacidad multilingüe, pero no se especifica su cobertura.
- Longitud de contexto: no documentada; el ejemplo de despliegue limita a 8192 tokens, lo que puede ser insuficiente para páginas con OCR muy extenso.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el modelo base Qwen3.5-2B debe verificarse por si impone condiciones adicionales.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni evidencia pública de robustez en producción.

## Enlaces

- Hugging Face: https://huggingface.co/BUT-FIT/metakat-chapter-title-page-qwen
- Modelo base (Unsloth): https://huggingface.co/unsloth/Qwen3.5-2B
- Modelo base original (Qwen): https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio de pesos base (commit): https://huggingface.co/unsloth/Qwen3.5-2B/tree/fffbc0d8711cf87df6d1f97938c5e50ef94aadc7
