# chocotan2026/pixelmaster

## Resumen

PixelMaster Studio — Runtime Models es un paquete de modelos en formato ONNX publicado por el usuario chocotan2026 para el proyecto PixelMaster Studio, una aplicación de retoque fotográfico de retratos. El repositorio no contiene un único modelo generativo, sino un inventario versionado de 46 archivos ONNX: 41 modelos propios de retoque (772 MB), un modelo de parsing corporal basado en DINOv2-B/DPT (368,7 MB en FP32), un modelo de parsing facial de 22 clases basado en SegNeXt (106 MB) y 4 modelos de terceros (51 MB) para detección facial, landmarks, pose humana y denoising de RAW Bayer.

El paquete resuelve el problema de ejecutar en local una cadena completa de visión por computador para retoque de retratos: detección de cara, landmarks, segmentación de piel, ojos, dientes, pelo, manos y ropa, más tareas independientes de retoque. Su relevancia radica en que se distribuye como runtime ONNX listo para producción en escritorio, sin dependencia de servicios en la nube, y con un desglose explícito de licencias por componente.

El tamaño total del repositorio es de 4,9 GB. No se dispone de información sobre arquitectura de los 41 modelos de retoque, número de parámetros, longitud de contexto (no aplica, es un modelo de visión) ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible para los 41 modelos de retoque. Parsing corporal: DINOv2-B/DPT. Parsing facial: SegNeXt. Terceros: SCRFD, 2d106det, YOLOv8-Pose, RawNIND UtNet2 |
| Parametros totales | No disponible de forma agregada. body_parsing_v5_base: 368.700.162 bytes en FP32. face_parsing_segnext22: 106 MB. 41 modelos de retoque: 772 MB en conjunto |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión image-to-image) |
| Tipos de cuantizacion | No disponible. El modelo principal de parsing corporal se distribuye en FP32; no se documentan variantes cuantizadas |
| Idiomas soportados | No disponible (modelo de visión, sin componente de lenguaje) |
| Licencia | GPL-3.0-or-later para los 41 modelos propios de retoque; body_parsing_v5_base: candidato de investigación con términos de dataset y teacher aplicables; face_parsing_segnext22: Apache-2.0 en backbone con términos de CelebAMask-HQ; terceros con licencias propias (MIT + InsightFace Non-Commercial Research License, AGPL-3.0, GPL-3.0) |
| Formato de pesos | ONNX (con archivos .export.json y .metadata.json asociados) |

## Arquitectura y entrenamiento

El repositorio agrupa varios modelos heterogéneos. Los 41 modelos propios de retoque (`ml/exports/retouch/*.onnx`) cubren tareas de retoque de retrato, piel, arrugas, ojos, dientes, pelo, manos y ropa, pero la model card no detalla su arquitectura interna ni el proceso de entrenamiento. El modelo `body_parsing_v5_base.onnx` emplea un backbone DINOv2-B con cabeza DPT para segmentación semántica de 29 clases más cuatro tareas independientes de retoque, con un ABI de letterbox calibrado. El modelo `face_parsing_segnext22.onnx` realiza parsing facial semántico de 22 clases sobre backbone SegNeXt.

Los 4 modelos de terceros son componentes auxiliares: SCRFD 2.5G para detección facial, 2d106det para 106 landmarks faciales 2D, YOLOv8-Pose para estimación de pose humana y RawNIND UtNet2 para denoising de RAW Bayer. No se documenta número de tokens de entrenamiento, composición de datasets (salvo CelebAMask-HQ, COCO 2017, RawNIND) ni uso de RLHF o DPO, que no aplican a este tipo de modelos. La model card advierte explícitamente que `body_parsing_v5_base` es un candidato de investigación con regresiones conocidas y sin aprobación para uso comercial o release.

## Capacidades

- Retoque de retratos por tareas específicas: piel, arrugas, ojos, dientes, pelo, manos y ropa (41 modelos ONNX).
- Parsing semántico corporal de 29 clases mediante DINOv2-B/DPT.
- Parsing facial semántico de 22 clases mediante SegNeXt.
- Detección facial con SCRFD 2.5G.
- Detección de 106 landmarks faciales 2D.
- Estimación de pose humana con YOLOv8-Pose.
- Denoising de imágenes RAW Bayer con RawNIND UtNet2.
- Ejecución local en runtime ONNX, sin servicio en la nube.
- No dispone de generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al ser un paquete de visión por computador.

## Casos de uso

- Aplicación de escritorio de retoque fotográfico: PixelMaster Studio integra los 41 modelos ONNX de retoque para procesar retratos localmente, aplicando mejoras de piel, ojos, dientes y pelo sin enviar imágenes a servidores externos.
- Pipeline de segmentación corporal para edición selectiva: `body_parsing_v5_base.onnx` permite separar 29 clases semánticas (piel, ropa, pelo, etc.) y aplicar retoques distintos por región, útil en herramientas de edición por capas.
- Maquillaje virtual y análisis facial: `face_parsing_segnext22.onnx` segmenta 22 clases faciales (labios, ojos, cejas, piel) para superponer maquillaje o efectos de forma precisa.
- Detección y alineación facial previa al retoque: SCRFD y 2d106det se usan como etapas de preprocesado para localizar la cara y sus landmarks antes de aplicar los modelos de retoque.
- Estimación de pose para encuadre y recorte automático: YOLOv8-Pose detecta puntos clave del cuerpo para reencuadrar retratos o aplicar correcciones de postura.
- Revelado de RAW con denoising previo: RawNIND UtNet2 reduce ruido en imágenes Bayer RAW antes de la etapa de retoque, mejorando la calidad de entrada en flujos de fotografía profesional.
- Procesado por lotes en servidor local: al ser ONNX, los modelos pueden ejecutarse con ONNX Runtime en CPU o GPU para procesar lotes de retratos en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada. Los 41 modelos de retoque suman 772 MB en disco; `body_parsing_v5_base` ocupa 368,7 MB en FP32 y `face_parsing_segnext22` 106 MB. Los 4 modelos de terceros suman 51 MB. La VRAM real depende de qué subconjunto se cargue simultáneamente y del tamaño de entrada.
- GPU recomendadas: no disponible en la model card. Al ser ONNX, es compatible con GPU NVIDIA vía ONNX Runtime con CUDA y con CPU.
- Cabe en GPU de consumo: sí, previsiblemente en GPUs de consumo actuales, dado que el modelo más grande pesa 368,7 MB en FP32; no se especifica el modelo mínimo.
- Opciones de despliegue: ONNX Runtime (CPU y GPU); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de visión ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La model card no incluye comparativas con otros paquetes de retoque o parsing facial, y no se dispone de datos de rendimiento para establecer una comparación rigurosa.

## Limitaciones y advertencias

- `body_parsing_v5_base.onnx` se declara candidato de investigación con regresiones conocidas y sin aprobación para uso comercial o release; los términos del dataset y del teacher aplican.
- `face_parsing_segnext22.onnx` usa backbone SegNeXt (Apache-2.0) pero los términos del dataset CelebAMask-HQ aplican al modelo entrenado.
- Los modelos de terceros tienen licencias restrictivas: SCRFD y 2d106det usan InsightFace Non-Commercial Research License en sus pesos preentrenados (no aptos para uso comercial); YOLOv8-Pose está bajo AGPL-3.0 o licencia enterprise de Ultralytics; RawNIND UtNet2 está bajo GPL-3.0.
- La licencia GPL-3.0-or-later de los 41 modelos propios de retoque implica obligaciones de copyleft si se distribuye el software que los integra.
- No se documentan sesgos conocidos, tasas de alucinación (no aplica a modelos de visión) ni limitaciones de idioma.
- No se especifican requisitos de hardware, latencia ni rendimiento medido, lo que dificulta planificar despliegues en producción.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, lo que indica un proyecto reciente y sin validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/chocotan2026/pixelmaster
- Repositorio del proyecto: https://github.com/chocotan/pixelmaster
- Contrato y restricciones de body_parsing_v5_base: models/custom/body_parsing_v5_base.md (referenciado en la model card)
- SegNeXt: https://github.com/Visual-Attention-Network/SegNeXt
- InsightFace (SCRFD y 2d106det): https://github.com/deepinsight/insightface/tree/master/detection/scrfd y https://github.com/deepinsight/insightface/tree/master/alignment/coordinate_reg
- Ultralytics YOLOv8-Pose: https://github.com/ultralytics/ultralytics
- darktable-ai (RawNIND UtNet2): https://github.com/darktable-org/darktable-ai/tree/master/models/rawdenoise-nind
