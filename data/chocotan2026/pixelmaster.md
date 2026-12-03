# chocotan2026/pixelmaster

## Resumen

PixelMaster Studio — Runtime Models es un paquete de modelos en formato ONNX publicado por el usuario chocotan2026 para el proyecto PixelMaster Studio, una aplicación de retoque fotográfico de retratos. No se trata de un modelo de lenguaje, sino de una colección de 47 modelos ONNX (aproximadamente 1,03 GB en total) orientados a tareas de visión por computador: segmentación semántica de cuerpo y rostro, retoque de piel, arrugas, ojos, dientes, cabello, manos y ropa, además de detección facial, landmarks y estimación de pose.

El paquete combina 43 modelos entrenados por el propio autor (unos 991 MB) con 4 modelos preentrenados de terceros (unos 51 MB) que se distribuyen bajo sus licencias originales. La mayoría de los pesos propios se publican bajo GNU GPL-3.0-or-later, mientras que los modelos de terceros arrastran restricciones adicionales, incluida una licencia de investigación no comercial en el caso de InsightFace.

Su relevancia es práctica: ofrece un conjunto completo y autocontenido de modelos de retoque y parsing humano listos para ejecutarse con ONNX Runtime, lo que facilita el despliegue en aplicaciones de edición fotográfica sin depender de frameworks de aprendizaje profundo pesados. No se dispone de información sobre arquitectura detallada más allá de los backbones citados, ni de parámetros totales, contexto o idiomas, por lo que muchos campos de la ficha quedan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Colección de modelos ONNX; backbones ConvNeXt (parsing de cuerpo) y SegNeXt (parsing de rostro); modelos de retoque propios sin arquitectura detallada; terceros: SCRFD, 2d106det, YOLOv8-Pose, RawNIND UtNet2 |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelos de visión) |
| Tipos de cuantización | no disponible (se distribuyen pesos ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no aplica; tarea de visión) |
| Licencia | GPL-3.0-or-later para los modelos propios; terceros bajo sus licencias originales (MIT + InsightFace Non-Commercial Research License, AGPL-3.0, GPL-3.0) |
| Formato de pesos | ONNX (con archivos `.export.json` asociados en los modelos de retoque) |

## Arquitectura y entrenamiento

El paquete no es un único modelo, sino un conjunto de 47 archivos ONNX organizados por función. Los 41 modelos de retoque (`ml/exports/retouch/*.onnx`) cubren tareas específicas de retoque de retrato: piel, arrugas, ojos y dientes, cabello, manos y ropa. A ellos se suman dos modelos propios de parsing semántico: `body_parsing_convnext29.onnx` (114 MB, 29 clases de segmentación corporal, backbone ConvNeXt con licencia MIT) y `face_parsing_segnext22.onnx` (106 MB, 22 clases de segmentación facial, backbone SegNeXt con licencia Apache-2.0 y sujeción a los términos del dataset CelebAMask-HQ).

Los 4 modelos de terceros incluidos son: `scrfd_2.5g_bnkps.onnx` (3,2 MB, detección facial, de InsightFace/SCRFD), `landmark_2d106.onnx` (4,9 MB, 106 landmarks faciales, de InsightFace), `yolov8n_pose.onnx` (13 MB, estimación de pose humana, de Ultralytics YOLOv8-Pose) y `rawnind_bayer.onnx` (30 MB, denoising de RAW Bayer, de darktable-ai, RawNIND UtNet2). No se documentan datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF/DPO, ya que son modelos de visión y la model card no aporta esa información.

## Capacidades

- Retoque de retratos: 41 modelos especializados en piel, arrugas, ojos, dientes, cabello, manos y ropa.
- Segmentación semántica de cuerpo humano en 29 clases (`body_parsing_convnext29`).
- Segmentación semántica de rostro en 22 clases (`face_parsing_segnext22`).
- Detección facial mediante SCRFD.
- Detección de 106 landmarks faciales 2D.
- Estimación de pose humana con YOLOv8-Pose.
- Denoising de imágenes RAW Bayer con RawNIND UtNet2.
- Ejecución mediante ONNX Runtime, lo que permite despliegue multiplataforma.
- No se documentan capacidades de generación de texto, razonamiento, código, tool calling, agentes ni multilingüismo, al no ser un modelo de lenguaje.

## Casos de uso

- Aplicaciones de retoque fotográfico profesional: el paquete integra detección facial, landmarks y modelos de retoque de piel y ojos, permitiendo construir un flujo completo de embellecimiento de retratos dentro de una app de escritorio o web.
- Edición automática de retratos en estudios fotográficos: la segmentación de cuerpo (29 clases) y rostro (22 clases) permite aplicar ajustes localizados por región (piel, cabello, ropa) de forma selectiva.
- Herramientas de maquillaje virtual o prueba de productos: los modelos de parsing facial y de retoque de ojos, dientes y piel sirven para previsualizar cambios estéticos sobre la imagen del usuario.
- Procesado de fotografía RAW: el modelo RawNIND permite reducir ruido en imágenes Bayer antes del revelado, integrándose en pipelines de edición fotográfica.
- Análisis de pose para aplicaciones de fitness o moda: YOLOv8-Pose aporta la estimación de puntos clave del cuerpo para medir posturas o encajar prendas virtuales.
- Automatización de flujos de postproducción por lotes: al ser modelos ONNX ligeros (la mayoría entre 3 y 114 MB), pueden ejecutarse en CPU o GPU en pipelines de procesamiento masivo de imágenes sin necesidad de un stack de deep learning completo.
- Integración en aplicaciones móviles o de borde: el formato ONNX y el tamaño reducido de varios modelos permiten despliegues en dispositivos con recursos limitados mediante ONNX Runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el paquete completo ocupa unos 1,03 GB en disco, y los modelos individuales van de 3,2 MB a 114 MB, por lo que la huella en memoria es moderada.
- GPU recomendadas: no disponible; al ser modelos ONNX pequeños, caben previsiblemente en GPUs de consumo, aunque no se documentan requisitos concretos.
- ¿Cabe en consumer GPU? No se especifica, pero por el tamaño de los modelos individuales es plausible; no confirmado por el autor.
- Opciones de despliegue: ONNX Runtime (formato nativo de los pesos). No se documentan otras opciones como vLLM, llama.cpp o TGI, que no aplican a modelos de visión.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|
| PixelMaster Studio — Runtime Models | Paquete de 47 modelos ONNX de retoque y parsing | ~1,03 GB total | GPL-3.0-or-later (propios); terceros con licencias originales | Hugging Face |
| InsightFace (SCRFD + 2d106det) | Detección y landmarks faciales | Incluido como subconjunto (3,2 MB + 4,9 MB) | MIT (código) + Non-Commercial Research License (pesos) | Repositorio upstream |
| Ultralytics YOLOv8-Pose | Estimación de pose | Incluido como subconjunto (13 MB) | AGPL-3.0 o licencia enterprise | Repositorio upstream |
| darktable-ai RawNIND | Denoising RAW | Incluido como subconjunto (30 MB) | GPL-3.0 | Repositorio upstream |

No se dispone de datos de rendimiento comparativo entre estos modelos y alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia GPL-3.0-or-later en los modelos propios: implica obligaciones de copyleft para obras derivadas distribuidas; conviene revisar su compatibilidad con el uso comercial previsto.
- Modelos de terceros con licencias restrictivas: los pesos de InsightFace (SCRFD y 2d106det) están bajo una licencia de investigación no comercial, lo que limita su uso en productos comerciales; YOLOv8-Pose está bajo AGPL-3.0 o licencia enterprise de Ultralytics.
- El modelo de parsing facial está sujeto a los términos del dataset CelebAMask-HQ, que pueden imponer condiciones adicionales.
- No se documentan sesgos conocidos, pero los modelos de visión entrenados en datasets de rostros pueden presentar sesgos demográficos (edad, etnia, género) no evaluados en la model card.
- No se aportan datos sobre robustez ante imágenes de baja calidad, iluminación adversa u oclusiones.
- No hay información sobre el rendimiento real ni métricas de calidad de los modelos de retoque.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, por lo que no hay validación comunitaria documentada.
- No se especifican requisitos de hardware ni latencias, lo que dificulta planificar despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/chocotan2026/pixelmaster
- Repositorio del proyecto PixelMaster Studio: https://github.com/chocotan/pixelmaster
- ConvNeXt: https://github.com/facebookresearch/ConvNeXt
- SegNeXt: https://github.com/Visual-Attention-Network/SegNeXt
- InsightFace (SCRFD): https://github.com/deepinsight/insightface/tree/master/detection/scrfd
- InsightFace (2d106det): https://github.com/deepinsight/insightface/tree/master/alignment/coordinate_reg
- Ultralytics YOLOv8: https://github.com/ultralytics/ultralytics
- darktable-ai (RawNIND): https://github.com/darktable-org/darktable-ai/tree/master/models/rawdenoise-nind
