# alpha-studio/alphamocap-models

## Resumen

`alpha-studio/alphamocap-models` no es un modelo de lenguaje, sino un paquete de modelos ONNX que constituye el motor de captura de movimiento de AlphaMocap: una aplicacion que convierte el video de una persona en movimiento corporal. El paquete lo publica alpha-studio, pero los modelos no son suyos: son piezas de terceros (OpenMMLab, NVIDIA, Meta, Google) exportadas o modificadas para ejecutarse con ONNX Runtime sobre GPU NVIDIA sin depender de PyTorch.

El repositorio agrupa detectores de personas (YOLOX-X, RTMO), estimadores de pose 2D y 3D (GEM-X, SAM 3D Body con su decodificador de manos), un estimador facial basado en MediaPipe Face Landmarker, un extractor de caracteristicas DINOv2 ViT-S/14 para distinguir personas y ficheros binarios con estadisticas del decodificador, esqueleto y modelo de esqueleto en reposo. El tamano total del repositorio es de 13,3 GB.

Es relevante porque documenta un caso practico de empaquetado de un pipeline de vision por computador completo en formato ONNX para despliegue en produccion, con licencias heterogeneas por componente (Apache-2.0, NVIDIA Open Model License y SAM License). No es un modelo de proposito general: segun la propia model card, los ficheros no sirven para nada fuera del solver de AlphaMocap sin su codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paquete de multiples modelos: CNN (YOLOX-X), transformers de vision (GEM-X, SAM 3D Body, DINOv2 ViT-S/14, RTMO), redes faciales MediaPipe |
| Parametros totales | No disponible (paquete de varios modelos; tamano del repo 13,3 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (modelos de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible (los ficheros se distribuyen en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Multiples licencias por fichero: Apache-2.0, NVIDIA Open Model License, SAM License; licencia del paquete: alphamocap-model-pack |
| Formato de pesos | ONNX (`.onnx` con ficheros `.data` externos) y binarios propios (`.bin`) |

## Arquitectura y entrenamiento

El paquete combina varias etapas de un pipeline de mocap. La deteccion de personas corre a cargo de YOLOX-X (OpenMMLab, MMPose RTMPose SDK), con una variante `yolox_raw.onnx` recortada antes de la supresion de no maximos para captura en vivo. La estimacion de pose 2D usa GEM-X de NVIDIA, un modelo de 77 keypoints cuyos pesos se han reempaquetado en un unico fichero, junto con `gem.onnx`, el regresor de movimiento de GEM-X con su cabeza de contacto restaurada. La reconstruccion 3D corre por SAM 3D Body de Meta, exportado completo con su token de pose, 70 keypoints (3D y 2D) y el modelo corporal MHR integrado, mas `sam3d_hand.onnx` para el decodificador de manos. El rostro se resuelve con MediaPipe Face Landmarker de Google (detector, landmarks, blendshapes ARKit de 52 pesos y malla facial canonica), convertido desde TFLite. Para distinguir personas dentro de un grupo se usan caracteristicas de DINOv2 ViT-S/14 sobre el recorte de cada persona y RTMO de OpenMMLab entrenado solo con COCO (17 keypoints COCO y caja por persona). `videomocap.bin` contiene estadisticas del decodificador, esqueleto y modelo de esqueleto en reposo, derivados de GEM-X y NVIDIA SOMA.

No se documentan en la informacion disponible los datos de entrenamiento, el numero de tokens o imagenes, ni si hubo ajuste fino, RLHF o DPO. Las innovaciones tecnicas destacables son de empaquetado e integracion: exportacion a ONNX sin PyTorch, recorte del detector antes de NMS para captura en vivo, restauracion de la cabeza de contacto de GEM-X, conversion de MediaPipe desde TFLite y consolidacion de pesos en ficheros `.data` externos. Existe un `manifest.json` con tamano y SHA-256 de cada fichero.

## Capacidades

- Deteccion de personas en imagen y video (YOLOX-X, con variante sin NMS para captura en vivo).
- Estimacion de pose 2D con 77 keypoints (GEM-X) y pose 3D con 70 keypoints 3D y 2D (SAM 3D Body), incluyendo el modelo corporal MHR.
- Decodificacion de manos a partir del recorte de la mano (SAM 3D Body hand decoder).
- Deteccion facial, landmarks faciales, 52 pesos de expresion ARKit y malla facial canonica (MediaPipe Face Landmarker).
- Estimacion de pose multi-persona en una sola pasada con 17 keypoints COCO y caja por persona (RTMO).
- Extraccion de caracteristicas de imagen sobre el recorte de una persona para distinguir individuos de un grupo (DINOv2 ViT-S/14).
- Regresion de movimiento corporal y datos de esqueleto en reposo a partir de las estadisticas del decodificador.
- Ejecucion con ONNX Runtime sobre GPU NVIDIA, sin dependencia de PyTorch.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, capacidades de agente ni soporte multilingue: no es un modelo de lenguaje.

## Casos de uso

- Captura de movimiento para animacion 3D en Blender: el pipeline completo (deteccion, pose 2D, pose 3D, manos y rostro) alimenta el solver de AlphaMocap para generar movimiento corporal y expresiones a partir de un video de una persona.
- Captura en vivo con baja latencia: `yolox_raw.onnx` elimina la supresion de no maximos del detector para reducir la latencia en escenarios de captura en tiempo real.
- Reconstruccion 3D de cuerpo y manos: `sam3d.onnx` y `sam3d_hand.onnx` producen 70 keypoints 3D y 2D y el modelo corporal MHR, utiles para animacion de personajes o analisis biomecanico.
- Animacion facial y avatares: los blendshapes ARKit de 52 pesos y la malla facial de MediaPipe permiten transferir expresiones faciales a avatares o personajes digitales.
- Seguimiento multi-persona en escenas grupales: RTMO estima el esqueleto de todas las personas en una pasada y DINOv2 ViT-S/14 ayuda a mantener la identidad de cada individuo entre fotogramas.
- Integracion en pipelines de produccion sin PyTorch: al estar en ONNX, los modelos se pueden servir con ONNX Runtime en infraestructura GPU NVIDIA con un runtime ligero y sin el stack de PyTorch.
- Analisis de video deportivo o ergonomico: la combinacion de pose 3D, manos y contacto (cabeza de contacto de GEM-X) permite medir posturas y contactos corporales en video.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU NVIDIA obligatoria: la model card indica que los ficheros ONNX se ejecutan con ONNX Runtime sobre GPU NVIDIA.
- VRAM estimada: no disponible. El repositorio ocupa 13,3 GB, pero no se documenta el consumo de memoria en inferencia ni por componente.
- GPU recomendadas: no disponible. No se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ONNX Runtime sobre GPU NVIDIA; el paquete esta pensado para el solver de AlphaMocap y, segun la model card, no es util sin su codigo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. El repositorio es un paquete de modelos de terceros empaquetados para una aplicacion concreta (AlphaMocap), no un modelo individual comparable con alternativas de la misma categoria; la informacion proporcionada no incluye modelos comparables ni metricas para establecer una comparativa.

## Limitaciones y advertencias

- No es un modelo de proposito general: segun la model card, los ficheros no sirven para nada fuera del solver de AlphaMocap sin su codigo.
- Los modelos no son de alpha-studio: son trabajo de terceros (OpenMMLab, NVIDIA, Meta, Google) exportado o modificado, y cada fichero tiene su propia licencia que debe leerse en `LICENSES/` antes de usarlo por separado.
- Restricciones de licencia: `sam3d` y `sam3d_hand` estan bajo SAM License, que entre otras cosas prohibe el uso con fines militares y somete su uso a controles comerciales; `vitpose` y `gem` estan bajo NVIDIA Open Model License; el resto, Apache-2.0 (con anotaciones COCO bajo CC BY 4.0).
- La licencia del paquete es `alphamocap-model-pack`, distinta de las licencias de los componentes; su texto esta en `LICENSES/NOTICE.txt`.
- alpha-studio no esta afiliada ni respaldada por NVIDIA, Meta, Google ni OpenMMLab.
- No se documentan sesgos conocidos, riesgo de alucinacion, limitaciones de contexto ni de idioma porque no es un modelo de lenguaje.
- No se documentan requisitos de VRAM, latencia ni throughput, lo que dificulta planificar el despliegue en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado y actualizado en 2026, por lo que no hay evidencia publica de uso o validacion por la comunidad.
- La ejecucion depende de GPU NVIDIA y de ONNX Runtime; no se documentan alternativas en CPU u otras aceleradoras.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alpha-studio/alphamocap-models
- Licencias del paquete: https://huggingface.co/alpha-studio/alphamocap-models/blob/main/LICENSES/NOTICE.txt
- NVIDIA GEM-X: https://huggingface.co/nvidia/GEM-X
- Meta SAM 3D Body: https://github.com/facebookresearch/sam-3d-body
- Google MediaPipe Face Landmarker: https://ai.google.dev/edge/mediapipe/solutions/vision/face_landmarker
- Meta DINOv2: https://github.com/facebookresearch/dinov2
- OpenMMLab RTMO: https://github.com/open-mmlab/mmpose/tree/main/projects/rtmo
