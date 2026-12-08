# BUT-FIT/metakat-article-title-page-qwen

## Resumen

MetaKat Article Title Page Qwen es un modelo vision-lenguaje de 2.274 millones de parámetros (2,27 B) desarrollado por BUT-FIT, un grupo de investigación vinculado a la Brno University of Technology. Se trata de un ajuste fino mediante LoRA del modelo base Qwen3.5-2B, distribuido por Unsloth, orientado a una tarea muy concreta: extraer metadatos estructurados de las páginas iniciales de artículos y reseñas en publicaciones periódicas digitalizadas. El modelo recibe como entrada una imagen de página junto con su texto OCR y devuelve un JSON estructurado con títulos, autores, resúmenes, declaraciones de financiación, licencias y copyright.

La relevancia de este modelo reside en su especialización vertical: no es un asistente generalista, sino un extractor de metadatos para proyectos de digitalización de prensa y revistas científicas, donde la combinación de imagen y OCR aporta robustez frente a errores de reconocimiento óptico. Al estar construido sobre una arquitectura transformer multimodal de 2,27 B de parámetros, puede desplegarse en hardware modesto y servirse con vLLM con una longitud máxima de contexto configurada en 8.192 tokens.

El repositorio contiene el export fusionado en 16 bits del checkpoint 600 del ajuste fino, publicado bajo licencia Apache 2.0. El modelo no cuenta con descargas ni interacciones en el momento de redactar esta ficha, lo que indica que se trata de una publicación reciente y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.5-2B |
| Parametros totales | 2.274.069.824 (2,27 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (configurado en el ejemplo de servicio con vLLM con `--max-model-len 8192`) |
| Tipos de cuantizacion | No disponible (el repo contiene pesos en 16 bits; no se documentan otras cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 4,6 GB |
| Libreria | transformers |
| Pipeline | image-text-to-text |
| Modelo base | unsloth/Qwen3.5-2B |
| Metodo de ajuste | LoRA fusionado en export de 16 bits (checkpoint 600) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura multimodal de Qwen3.5-2B, un transformer que procesa conjuntamente imagen y texto (pipeline image-text-to-text). Sobre esa base se aplicó un ajuste fino mediante LoRA, cuyos pesos se fusionaron posteriormente en el export de 16 bits publicado. El checkpoint utilizado es el 600 del entrenamiento, según indica la model card.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. La tarea de entrenamiento es la extracción de metadatos de páginas iniciales de artículos y reseñas en publicaciones periódicas digitalizadas: la entrada combina una imagen de página con su texto OCR y la salida es un JSON estructurado. El benchmark de referencia utilizó una imagen de página y su texto OCR por petición, sin system prompt, con un umbral de página inicial de 0,5 y hasta 2.048 tokens de salida.

## Capacidades

- Extracción de metadatos estructurados en JSON a partir de imágenes de páginas de publicaciones periódicas y su texto OCR.
- Identificación de títulos y autores de artículos.
- Identificación de obras reseñadas y de sus reseñadores.
- Extracción de resúmenes (abstracts).
- Detección de declaraciones de financiación.
- Detección de declaraciones de licencia.
- Detección de declaraciones de copyright.
- Procesamiento conjunto de imagen y texto (visión + OCR) para mejorar la robustez frente a errores de reconocimiento óptico.
- Clasificación implícita de página inicial mediante umbral (0,5 en el benchmark descrito).
- Generación de salida estructurada limitada a 2.048 tokens en la configuración de referencia.
- No se documentan capacidades de tool calling, agentes, modo thinking ni soporte multilingüe explícito.

## Casos de uso

- Digitalización de prensa histórica: el modelo procesa imágenes de primeras páginas de artículos junto con el OCR para generar metadatos JSON que alimentan catálogos y repositorios digitales, reduciendo la catalogación manual.
- Indexación de revistas científicas digitalizadas: extracción automática de títulos, autores y resúmenes para construir índices de búsqueda y bases de datos bibliográficas.
- Gestión de derechos y licencias: detección de declaraciones de copyright y licencia en las páginas iniciales, útil para pipelines de cumplimiento en repositorios institucionales.
- Extracción de financiación para informes: identificación de declaraciones de financiación en artículos, facilitando la elaboración de informes de agencias y proyectos.
- Enriquecimiento de metadatos en pipelines de preservación digital: integración del modelo en flujos que ya disponen de OCR y necesitan estructuración adicional de la información de cabecera.
- Análisis de reseñas en publicaciones periódicas: identificación de obras reseñadas y reseñadores para estudios bibliométricos o históricos de la crítica.
- Filtrado de páginas iniciales: uso del umbral de página inicial (0,5 en el benchmark) para descartar páginas que no contienen cabecera de artículo antes de pasarlas a etapas posteriores del pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: aproximadamente 4,6 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 8-10 GB de VRAM para contexto de 8.192 tokens.
- GPU recomendadas: A100, H100 o L40S para despliegues de producción con vLLM; también tarjetas consumer de gama alta.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3090, RTX 4090 y modelos con 12 GB o más de VRAM en 16 bits; con cuantización a 8 bits o 4 bits cabría en GPUs de 8 GB, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: vLLM es la opción documentada por el autor (`vllm serve BUT-FIT/metakat-article-title-page-qwen --max-model-len 8192`); al ser un modelo transformers con safetensors, también podría servirse con TGI u otras pilas compatibles, aunque no se documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BUT-FIT/metakat-article-title-page-qwen | 2,27 B | 8.192 tokens (config. vLLM) | Extraccion de metadatos de paginas de articulos | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-2B | 2,27 B (aprox.) | No disponible | Vision-lenguaje generalista | No disponible en la informacion | Hugging Face |
| unsloth/Qwen3.5-2B | 2,27 B (aprox.) | No disponible | Vision-lenguaje generalista (distribucion) | No disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este ajuste fino con alternativas especializadas en extracción de metadatos de documentos.

## Limitaciones y advertencias

- Modelo de nicho: entrenado específicamente para páginas iniciales de artículos y reseñas en publicaciones periódicas digitalizadas; su rendimiento fuera de ese dominio no está documentado.
- Dependencia del OCR: aunque combina imagen y texto, la calidad de la extracción puede verse afectada por OCR deficiente, especialmente en digitalizaciones antiguas.
- Riesgo de alucinación: como todo modelo generativo, puede producir campos JSON con contenido inventado o mal atribuido; se recomienda validación posterior en producción.
- Idiomas soportados no documentados: no se especifica qué lenguas cubre el ajuste fino, lo que limita su uso en colecciones multilingües sin evaluación previa.
- Contexto limitado a 8.192 tokens en la configuración de referencia; páginas con texto OCR muy extenso podrían truncarse.
- Salida limitada a 2.048 tokens en el benchmark de referencia; metadatos muy extensos podrían quedar incompletos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-2B puede tener condiciones adicionales que conviene revisar antes de desplegar en producción.
- Sin descargas ni validación comunitaria en el momento de la ficha: no hay evidencia externa de calidad más allá de la model card.
- No se documentan sesgos conocidos; al tratarse de un ajuste fino sobre un modelo generalista, podría heredar sesgos del base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BUT-FIT/metakat-article-title-page-qwen
- Modelo base (distribución Unsloth): https://huggingface.co/unsloth/Qwen3.5-2B/tree/fffbc0d8711cf87df6d1f97938c5e50ef94aadc7
- Modelo base original Qwen: https://huggingface.co/Qwen/Qwen3.5-2B
