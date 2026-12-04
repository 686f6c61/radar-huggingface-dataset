# Chao-Yun/ArbDR

## Resumen

ArbDR (Cascaded Robust Rectification for Arbitrary Document Images) es un modelo de vision por computador especializado en la rectificacion y enderezado (dewarping) de imagenes de documentos capturadas en condiciones arbitrarias: fotografias con perspectiva, curvatura de pagina, iluminacion irregular o deformaciones no rigidas. Lo desarrolla Chao-Yun y se publica como articulo en IEEE Transactions on Multimedia (2026), con identificador arXiv 2511.23150. No es un modelo de lenguaje, sino una red neuronal convolucional de vision que predice un campo de flujo de deformacion para recuperar la geometria plana del documento.

El modelo resuelve un problema clasico en pipelines de digitalizacion OCR: cuando un documento se fotografia con un movil o camara, la pagina aparece curvada o en perspectiva y los motores OCR pierden precision. ArbDR aborda esto con una arquitectura en cascada de tres etapas (L-Net, C-Net y F-Net) que localiza el documento, aplica un desenderezado grueso y refina iterativamente el resultado. El checkpoint completo tiene 24,0 millones de parametros, un tamano muy contenido que permite ejecucion en CPU, como demuestra la demo publica del autor.

La relevancia actual del modelo esta en su ligereza y su empaquetado para produccion: se distribuyen pesos PyTorch y exportaciones ONNX de cada etapa, lo que facilita su integracion en pipelines de ingesta documental sin depender de GPUs. La licencia Apache-2.0 permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional en cascada de tres etapas (L-Net de localizacion, C-Net de desenderezado grueso, F-Net de refinamiento iterativo) |
| Parametros totales | 24,0 M (checkpoint completo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de 712x488 px) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos FP32 en PyTorch y ONNX) |
| Idiomas soportados | no disponible (independiente del idioma del documento) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (.pkl), ONNX (FP32) |

## Arquitectura y entrenamiento

ArbDR es una arquitectura en cascada compuesta por tres subredes convolucionales. La primera, L-Net (Localization Network), recibe la imagen del documento a resolucion 712x488 y predice una rejilla de flujo de 2x45x31 que representa la deformacion global. La segunda, C-Net (Coarse Unwarping Network), aplica una correccion gruesa sobre la salida de la primera etapa. La tercera, F-Net (Iterative Refinement Network), refina iterativamente el campo de flujo para reducir el error residual de enderezado. Cada etapa se exporta de forma independiente a ONNX con la misma firma de entrada y salida (`[1,3,712,488] -> [1,2,45,31]`), lo que permite encadenarlas en inferencia.

El modelo se entrena especificamente para la tarea de document dewarping y su evaluacion se realiza con metricas de OCR aguas abajo, como ACER (Average Character Error Rate) y AED (Average Edit Distance), apoyandose en un modelo RAFT de estimacion de flujo optico (incluido en el repositorio como `optical_flow_estimation_raft_2023aug.onnx`) para alinear la evaluacion. La informacion disponible no detalla el volumen de tokens ni la composicion exacta del dataset de entrenamiento, ni si se emplearon tecnicas de ajuste fino con preferencias humanas (no aplicables a esta tarea). La innovacion principal es el diseno en cascada con refinamiento iterativo, que permite obtener correcciones precisas con un presupuesto de parametros muy bajo.

## Capacidades

- Rectificacion y enderezado de imagenes de documentos con deformaciones arbitrarias (curvatura de pagina, perspectiva, pliegues).
- Prediccion de campos de flujo de deformacion densos a partir de una unica imagen RGB.
- Localizacion del area del documento dentro de la imagen de entrada.
- Refinamiento iterativo del resultado mediante una tercera etapa dedicada.
- Exportacion a ONNX de cada etapa para despliegue en CPU o aceleradores sin dependencia de PyTorch.
- Integracion como preprocesado en pipelines de OCR (mejora de ACER/AED aguas abajo).
- Ejecucion en CPU con latencia apta para servicios en linea (segun la demo publica del autor).

## Casos de uso

- Digitalizacion masiva de documentos: en un pipeline de escaneo con movil, ArbDR se aplica como paso previo al OCR para corregir la curvatura de paginas fotografiadas y reducir la tasa de error de caracteres.
- Aplicaciones moviles de escaneo: el modelo, con 24 M de parametros y exportacion ONNX, cabe en el dispositivo y permite enderezar documentos en tiempo real sin enviar imagenes a la nube.
- Procesamiento de facturas y formularios: la rectificacion previa mejora la deteccion de campos y la extraccion estructurada en documentos capturados con camara en entornos no controlados.
- Archivo y preservation digital: correccion de libros y manuscritos escaneados con curvatura de encuadernacion antes de su almacenamiento a largo plazo.
- Preprocesado en servicios OCR en la nube: ArbDR puede desplegarse como microservicio ONNX delante de motores OCR comerciales para estandarizar la geometria de entrada.
- Investigacion en vision documental: como baseline reproducible (pesos publicos y codigo en GitHub) para comparar metodos de dewarping con metricas ACER/AED.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la evaluacion con metricas ACER y AED y el uso de RAFT para alineacion, pero no incluye cifras numericas de rendimiento ni comparativas cuantitativas con otros metodos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 24 M de parametros y pesos FP32, el checkpoint completo ocupa aproximadamente 92 MB, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo esta disenado para funcionar incluso en CPU (la demo publica del autor se ejecuta en CPU).
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (recomendado, dado el empaquetado ONNX por etapas), PyTorch nativo con el checkpoint `.pkl`, y frameworks que consuman ONNX (OpenVINO, TensorRT, etc.).
- Latencia y throughput estimados: no disponible; la model card no proporciona cifras.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos de document dewarping (como DocTr, UVDoc o DocUNet) que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Modelo de vision especializado: no genera texto ni mantiene conversaciones; no debe usarse fuera de tareas de rectificacion documental.
- Riesgo de artefactos en documentos con deformaciones extremas o fuera de la distribucion de entrenamiento; la calidad del enderezado condiciona la precision del OCR posterior.
- Entrada de resolucion fija (712x488 px); documentos de relacion de aspecto muy distinta pueden requerir redimensionado y perder detalle.
- No se detalla la composicion del dataset de entrenamiento, por lo que no se pueden evaluar sesgos de dominio (idiomas, tipos de documento, condiciones de captura).
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- Para produccion, conviene validar el modelo con un conjunto propio de imagenes y medir el impacto real en el OCR aguas abajo, dado que no hay benchmarks publicados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chao-Yun/ArbDR
- Demo online (CPU): https://huggingface.co/spaces/Chao-Yun/ArbDR
- Demo directa: https://chao-yun-arbdr.hf.space/
- Codigo en GitHub: https://github.com/chaoyunwang/ArbDR
- Paper en arXiv: https://arxiv.org/abs/2511.23150
- DOI IEEE TMM: 10.1109/TMM.2026.3689432
