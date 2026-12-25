# JustANormalTinkerer/hayai-ocr-v2.8-hypernova

## Resumen

hayai-ocr-v2.8-hypernova es un modelo publicado en Hugging Face por el usuario JustANormalTinkerer, orientado por su nombre y su familia ("hayai-ocr") a tareas de reconocimiento óptico de caracteres (OCR). El modelo se distribuye en formato safetensors con código personalizado (`custom_code`), lo que implica que su arquitectura no corresponde a una clase estándar de Transformers y requiere cargar código del repositorio para poder instanciarlo.

El repositorio cuenta con 165.424.465 parámetros según los metadatos del Hub y un tamaño aproximado de 0,7 GB, lo que sitúa al modelo en la franja de los ~165 millones de parámetros, un tamaño manejable para inferencia en GPU de consumo. Fue creado y actualizado el 25 de diciembre de 2026, con 0 descargas y 1 like en el momento de la consulta, lo que indica que se trata de un lanzamiento muy reciente y con escasa validación comunitaria.

La relevancia de este modelo es limitada por la ausencia de documentación pública: no se dispone de model card con detalles de arquitectura, datos de entrenamiento, licencia ni idiomas, por lo que cualquier evaluación rigurosa exige inspeccionar directamente el código y los pesos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (requiere `custom_code`; no es una arquitectura estándar de Transformers) |
| Parametros totales | 165.424.465 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (con código personalizado en el repositorio) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo. Los metadatos del Hub indican únicamente el uso de safetensors, la etiqueta `hayai`, la etiqueta `custom_code` y la región `us`. La presencia de `custom_code` indica que el modelo define clases propias que deben ejecutarse con `trust_remote_code=True` o mediante carga manual del código del repositorio, y que no está soportado de forma nativa por las implementaciones estándar de Transformers.

Tampoco se dispone de datos sobre el corpus de entrenamiento, el número de tokens procesados, la composición del dataset, ni sobre si se aplicaron técnicas de ajuste como RLHF, DPO o supervisión instruccional. No hay información sobre innovaciones técnicas específicas (atención lineal, decodificación especulativa, arquitecturas híbridas, etc.). El nombre del modelo sugiere un enfoque a OCR, pero no se documenta el tipo de salida (texto plano, cajas delimitadoras, estructura de documento) ni el preprocesado de imagen esperado.

## Capacidades

- Reconocimiento óptico de caracteres (OCR): inferido únicamente del nombre del modelo; no hay documentación que confirme el alcance exacto.
- Generación de texto: no confirmada.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponible. Aunque el nombre apunta a OCR, no se confirma que el modelo acepte entrada de imagen.

## Casos de uso

Como no existe documentación funcional, los casos de uso siguientes son hipótesis condicionadas a que el modelo se comporte como un OCR conforme a su nombre; deben validarse inspeccionando el repositorio antes de cualquier despliegue.

- Digitalización de documentos escaneados: el modelo podría extraer texto de facturas, albaranes o formularios en un pipeline por lotes; su tamaño de ~165 M de parámetros permitiría procesar páginas en GPU de consumo, pero solo si se confirma la interfaz de entrada (imagen o pixel values).
- Extracción de texto en aplicaciones móviles o de escritorio: con 0,7 GB de pesos en safetensors, el modelo es candidato a ejecutarse en local si se convierte a GGUF u ONNX, algo que hoy no está publicado y habría que generar.
- Automatización de archivo y búsqueda: indexar documentos históricos escaneados y alimentar un motor de búsqueda textual, siempre que el modelo produzca texto con calidad suficiente y se valide en los idiomas objetivo.
- Preprocesado en pipelines de RAG sobre documentación en papel: usar el OCR como primer eslabón para convertir PDFs escaneados en texto antes de trocearlo e indexarlo en un almacén vectorial.
- Verificación de formularios y campos estructurados: si el modelo devuelve texto por regiones, podría emplearse para comprobar coincidencias entre campos declarados y su representación impresa; requiere confirmar si produce bounding boxes.
- Servicio interno de OCR detrás de una API: desplegado con un servidor propio (FastAPI o similar) dado que no hay soporte conocido en vLLM, TGI ni Ollama; el coste por página sería bajo por el tamaño reducido del modelo.
- Evaluación comparativa como caso de estudio: al ser un modelo con código personalizado y sin model card, sirve como ejemplo de revisión de seguridad y reproducibilidad antes de adoptar modelos publicados por autores individuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 165.424.465 parámetros, los pesos en fp32 ocupan aproximadamente 0,66 GB; en fp16/bf16, unos 0,33 GB. A ello hay que sumar el coste de activaciones y búferes de imagen, no cuantificable sin conocer la arquitectura.
- GPU recomendadas: no disponibles. Por tamaño, el modelo cabría en GPUs de consumo como RTX 3060 (12 GB), RTX 4070, RTX 4080 o RTX 4090, y en GPUs de datacenter como A100 o H100, pero no existe confirmación de compatibilidad.
- Cabe en GPU de consumo: previsiblemente sí, en cualquier GPU con 4 GB o más de VRAM, siempre que se resuelva la carga con `trust_remote_code=True`.
- Opciones de despliegue: no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI. Al usar `custom_code`, el despliegue probablemente requiera un script propio con PyTorch y el código del repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que no es posible una comparativa cuantitativa. A título orientativo de categoría (OCR de tamaño pequeño-medio), se listan alternativas conocidas del ecosistema, sin afirmar superioridad de ninguna:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento comparado |
|---|---|---|---|---|---|
| hayai-ocr-v2.8-hypernova | 165.424.465 | No disponible | No disponible | Hugging Face (0 descargas) | No disponible |
| Tesseract OCR | No aplica (motor clásico) | No aplica | Apache 2.0 | Ampliamente disponible | No disponible en esta ficha |
| TrOCR (Microsoft) | ~334 M (base) / ~558 M (large) | No disponible | MIT | Hugging Face | No disponible en esta ficha |
| PaddleOCR (modelos de reconocimiento) | Decenas de millones | No disponible | Apache 2.0 | PaddlePaddle / Hugging Face | No disponible en esta ficha |

La comparación de rendimiento no puede realizarse porque hayai-ocr-v2.8-hypernova carece de benchmarks publicados.

## Limitaciones y advertencias

- Ausencia total de model card: no hay información sobre arquitectura, entrenamiento, idiomas, licencia ni uso previsto.
- Licencia no disponible: no puede asumirse uso comercial; sin licencia explícita, los derechos de uso son inciertos y el riesgo legal en producción es alto.
- Código personalizado: la carga requiere `trust_remote_code=True`, lo que implica ejecutar código arbitrario del repositorio; debe auditarse antes de usarlo en cualquier entorno.
- Riesgo de alucinación en OCR: en modelos de reconocimiento de texto, los fallos se manifiestan como caracteres inventados o campos omitidos; sin evaluación publicada no puede medirse la tasa de error.
- Sesgos conocidos: no disponibles; no hay información sobre sesgos por idioma, tipografía o calidad de imagen.
- Limitaciones de contexto o idioma: no disponibles; no se declaran idiomas soportados ni resolución máxima de imagen.
- Madurez del proyecto: 0 descargas y 1 like en el Hub, publicación y actualización el mismo día; no hay evidencia de mantenimiento ni de validación por terceros.
- Sin formatos alternativos: no se ofrecen versiones GGUF, ONNX ni cuantizadas, lo que dificulta el despliegue en entornos sin PyTorch o con requisitos de memoria estrictos.
- Uso en producción: desaconsejado sin una evaluación propia previa con un conjunto de validación representativo del dominio objetivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JustANormalTinkerer/hayai-ocr-v2.8-hypernova
- No se han encontrado otros enlaces (papers, blogs, repositorios de código o demos) en la información disponible.
