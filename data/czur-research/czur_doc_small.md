# CZUR-Research/czur_doc_small

## Resumen

CzurDoc es una familia de modelos de vision para el preprocesado de documentos capturados con camara o escaner movil. El modelo aqui descrito, `czur_doc_small`, es la variante de inferencia "Small" publicada por CZUR-Research, el brazo de investigacion de CZUR. Resuelve el problema de la rectificacion geometrica (dewarping y cropping) y la mejora de apariencia de paginas fotografiadas en condiciones no controladas, como paso previo a sistemas OCR.

La arquitectura es una pipeline de dos etapas. La primera, DocPriorNet, es un backbone compartido que estima de forma conjunta el campo UV inverso, la iluminacion, las mascaras de dedos y una clasificacion de apariencia en siete clases a partir de una entrada de 512 x 512. La segunda, CMUNet, aplica procesamiento compartido con condicionamiento por modo y expertos dispersos a escala gruesa (mixture-of-experts) para generar la pagina restaurada segun el objetivo de renderizado solicitado.

El conjunto suma 53,64M de parametros (33,47M en DocPriorNet y 20,17M en CMUNet, sin contar un detector YOLO opcional de cuatro esquinas). El repositorio ocupa 0,3 GB, la licencia es Apache 2.0 y los pesos se distribuyen en safetensors. Es relevante porque ofrece un pipeline completo y auditable (exporta overlays de deteccion, rejillas UV proyectadas, mapas de iluminacion y mascaras) con soporte de CPU y CUDA, y porque el informe tecnico reporta mejoras medibles en el OCR de sistemas externos sobre Wild-OmniDocBench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: DocPriorNet (backbone multitarea) + CMUNet (U-Net con condicionamiento por modo y MoE disperso) |
| Parametros totales | 53,64M (33,47M DocPriorNet + 20,17M CMUNet, sin detector de recorte) |
| Parametros activos | no disponible (MoE a escala gruesa, sin detalle de activacion) |
| Longitud de contexto | no aplica (modelo image-to-image; entrada de 512 x 512 en DocPriorNet) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh, en (etiquetas de la model card; el modelo no procesa texto, opera sobre imagenes) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-to-image |
| Libreria | czur-doc |
| Tamano del repositorio | 0,3 GB |
| Hardware soportado | CPU y CUDA |
| Entrada | 512 x 512 (DocPriorNet); sin limite fijo de lado mayor, dependiente de memoria |

## Arquitectura y entrenamiento

CzurDoc se organiza en dos etapas encadenadas. DocPriorNet emplea un unico backbone compartido entre cuatro cabezas de tarea: prediccion del campo UV inverso, estimacion de iluminacion, segmentacion de dedos y clasificacion de apariencia en siete clases. El campo UV alinea RGB, iluminacion y mascaras antes de que CMUNet lleve a cabo la restauracion, y la rectificacion se realiza muestreando la imagen original (no la version recortada), lo que preserva pixeles validos fuera del recorte detectado. CMUNet combina un procesamiento compartido con condicionamiento por modo y expertos dispersos a escala gruesa para adaptar el renderizado a distintos objetivos (mejora general, documentos tipo certificado o recibo, eliminacion de fondo, restauracion de fotos o color original).

La model card no detalla el numero de tokens ni la composicion exacta del dataset de entrenamiento, ni si se emplearon tecnicas de RLHF o DPO (no aplicables en un modelo image-to-image). Si se indica que RealDAE no se uso para entrenar y que se emplea como conjunto de evaluacion no visto. Un detector YOLO de cuatro esquinas, opcional, precede a las dos etapas principales. El informe tecnico esta disponible en arXiv (2612.14922).

## Capacidades

- Rectificacion geometrica de documentos: dewarping y cropping mediante un campo UV aprendido que muestrea la imagen original.
- Estimacion de iluminacion y correccion de sombras no uniformes.
- Segmentacion de dedos con reparacion opcional de la zona ocupada por el dedo.
- Clasificacion de apariencia en siete clases y seleccion automatica del modo de renderizado.
- Mejora de apariencia condicionada por modo: mejora general, certificado/recibo, eliminacion de fondo, restauracion de fotos y color original.
- Exportacion de artefactos intermedios para inspeccion: overlays de deteccion, rejillas UV proyectadas, mapas de iluminacion, mascaras y vista previa HTML.
- Procesamiento por lotes de varios modos de renderizado sobre la misma entrada.
- No realiza OCR: es un preprocesador para sistemas OCR externos.
- No dispone de tool calling, agentes ni razonamiento multi-paso; no es un modelo de lenguaje.

## Casos de uso

- Digitalizacion masiva de archivos: digitalizar fondos documentales fotografiados con camara, aplicando dewarping y cropping antes de pasar las imagenes por un motor OCR, con exportacion de mascaras para control de calidad.
- Escaneo movil en aplicaciones de captura: integrar el pipeline en una app que fotografia documentos con el movil y necesita rectificar la perspectiva y corregir la iluminacion en el dispositivo o en servidor con CPU.
- Preprocesado para pipelines OCR en produccion: usar CzurDoc como etapa previa a Tesseract, PaddleOCR u otros motores; el informe tecnico reporta mejoras en las puntuaciones globales de OCR sobre Wild-OmniDocBench con la mejora de apariencia desactivada.
- Tramitacion de recibos y certificados: emplear el modo `certificate` para renderizar documentos con requisitos de apariencia especificos antes de su archivo o verificacion.
- Eliminacion de fondo en digitalizacion de documentos sueltos: usar el modo `background` para aislar la pagina del fondo de la mesa o superficie de captura.
- Restauracion de fotografias incluidas en documentos: aplicar el modo `photo` a imagenes antiguas embebidas en expedientes antes de su conservacion digital.
- Reparacion de capturas con dedos: activar la reparacion de dedos en capturas donde el operario sujeta la pagina, generando una version limpia para lectura o retencion.

## Benchmarks y rendimiento

La model card no presenta una tabla numerica de benchmarks. Indica que, sobre Wild-OmniDocBench, el cropping y dewarping de CzurDoc mejoran las puntuaciones globales de los sistemas OCR evaluados bajo los protocolos reportados (OmniDocBench v1.6 y v1.5, con la mejora de apariencia desactivada), y remite al informe tecnico para las puntuaciones detalladas. Tambien incluye comparaciones cualitativas de apariencia sobre imagenes de test de RealDAE frente a DocProj, UDoc-GAN, GCDRNet y DocRes.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 53,64M de parametros el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer, pero el consumo real depende de la resolucion de imagen procesada.
- GPU recomendadas: cualquier GPU CUDA moderna; el modelo soporta CPU y CUDA. Para lotes grandes o imagenes de alta resolucion se recomienda una GPU con memoria suficiente para la imagen completa, ya que no hay limite fijo de lado mayor y la memoria disponible determina el tamano practico.
- GPU consumer: si, cabe en GPUs consumer de gama baja; la restriccion principal es la resolucion de la imagen, no el tamano del modelo.
- Opciones de despliegue: paquete de inferencia oficial `czur-doc` (instalable con pip desde el repositorio de GitHub), con CLI y exportacion opcional desde Python. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CzurDoc small | 53,64M (sin detector) | 512 x 512 en DocPriorNet | Rectificacion + mejora condicionada por modo | Apache 2.0 | Hugging Face, ModelScope, GitHub |
| DocProj | no disponible | no disponible | Rectificacion de documentos | no disponible | comparado en la model card |
| UDoc-GAN | no disponible | no disponible | Mejora de documentos | no disponible | comparado en la model card |
| GCDRNet | no disponible | no disponible | Mejora de documentos | no disponible | comparado en la model card |
| DocRes | no disponible | no disponible | Restauracion de documentos | no disponible | comparado en la model card |

Los modelos DocProj, UDoc-GAN, GCDRNet y DocRes aparecen como referencias cualitativas en la comparacion de apariencia sobre RealDAE, pero la informacion proporcionada no incluye sus especificaciones tecnicas ni sus resultados numericos.

## Limitaciones y advertencias

- No realiza OCR: es exclusivamente un preprocesador; la calidad del texto reconocido depende del motor OCR posterior.
- La model card no documenta sesgos conocidos del modelo; al operar sobre imagenes, los riesgos de sesgo se trasladan a la deteccion de dedos, la clasificacion de apariencia y la iluminacion en funcion de los datos de entrenamiento, no detallados.
- Riesgo de artefactos en la restauracion: la reparacion de dedos es opcional y puede introducir contenido sintetico; conviene inspeccionar las mascaras y rejillas UV exportadas.
- El detector de recorte YOLO es opcional y no esta incluido en el recuento de parametros; su ausencia o fallo afecta al pipeline completo.
- El modelo esta etiquetado para zh y en, aunque procesa imagenes; no se documenta el comportamiento con documentos en otras escrituras.
- No hay limite fijo de lado mayor: imagenes muy grandes pueden agotar la memoria disponible, por lo que el tamano practico depende del hardware.
- La licencia Apache 2.0 permite uso comercial, pero la model card remite a un archivo LICENSE en el repositorio que conviene revisar antes de produccion.
- La integracion con el software CZUR Image+ aparece como "Soon" en la model card; no esta disponible en el momento de la publicacion.
- El modelo tiene muy poca adopcion (14 descargas, 1 like) y fue creado en diciembre de 2026; la validacion en produccion por terceros es practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/CZUR-Research/czur_doc_small
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.14922
- GitHub: https://github.com/CZUR-Developer/czur_doc/
- ModelScope: https://modelscope.cn/models/CZUR/czur_doc_small
- Documentacion de arquitectura e inferencia: docs/INFERENCE.md (en el repositorio)
- Soporte en CZUR Image+: https://c.czur.com/m/a/3SaFJbLeWk (anunciado como proximo)
- README en chino simplificado: README_zh.md (en el repositorio)
