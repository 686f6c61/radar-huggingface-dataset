# chocotan2026/pixelmaster

## Resumen

PixelMaster Studio — Runtime Models (v0.2.0) es un paquete de modelos ONNX para retoque de retratos, publicado por el autor `chocotan2026` bajo el proyecto PixelMaster Studio. No es un modelo de lenguaje, sino una coleccion de modelos de vision por computador orientados a tareas de imagen-a-imagen: retoque facial, piel, arrugas, ojos, labios, cuello, menton, cabello, dientes, manos y ropa, todos empaquetados como ficheros ONNX con hashes SHA-256 fijados en los manifiestos del proyecto.

El paquete se distribuye como runtime canónico en inglés para la aplicacion PixelMaster Studio (repositorio en GitHub). Ademas de los pesos propios del autor, incluye modelos preentrenados de terceros en `models/pretrained/`: deteccion facial y landmarks de InsightFace, deteccion de persona y pose de D-FINE / RTMPose, inpainting y segmentacion de LaMa / SAM 2 / Depth Anything V2, y denoising Bayer RAW de RawNIND. El repositorio ocupa 5,4 GB.

Su relevancia actual radica en que proporciona un conjunto reproducible y verificable (hashes fijados) de pipelines de retoque y parsing humano listos para despliegue local en ONNX Runtime, sin dependencia de API externas. Todos los modelos de terceros mantienen sus licencias originales, mientras que los pesos propios se publican bajo GPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (conjunto de modelos ONNX: redes de retoque, parsing, landmarks, deteccion y segmentacion; arquitecturas concretas no especificadas en la model card) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelos de imagen, no de texto) |
| Tipos de cuantizacion | No disponible (pesos distribuidos en formato ONNX; precision no especificada) |
| Idiomas soportados | No disponible (modelos de imagen) |
| Licencia | GPL-3.0 para los pesos propios; los modelos de terceros en `models/pretrained/` mantienen sus licencias originales |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card describe un conjunto de modelos ONNX organizado en tres directorios. `models/retouch/` contiene modelos especializados de retoque para retrato, piel, arrugas, ojos, labios, cuello, menton, cabello, dientes, manos y ropa, junto con plantillas de alineacion (`.template.bin` / `.template.json`) e informes de exportacion. `models/custom/` agrupa parsing de retrato (`face_parser.onnx`, `body_parser.onnx`), landmarks faciales (`pm_landmark_142.onnx`, `pm_landmark_ext52.onnx`) y modelos de fluidez facial y modelado corporal. `models/pretrained/` integra modelos upstream de terceros: deteccion facial y landmarks de InsightFace, deteccion de persona/pose de D-FINE y RTMPose, inpainting/segmentacion de LaMa, SAM 2 y Depth Anything V2, y denoising de RAW Bayer de RawNIND.

No se publican detalles sobre datos de entrenamiento, numero de tokens o imagenes, composicion del dataset ni procesos de RLHF/DPO (no aplicables a un paquete de vision estrictamente hablando, pero tampoco se detalla ningún esquema de ajuste tipo SFT o fine-tuning). Los ficheros se distribuyen en ONNX y estan verificados mediante SHA-256 en `config/model-manifest.json`, `config/local-retouch.json` y `scripts/fetch-release-models.py`, lo que proporciona trazabilidad de integridad para despliegue.

## Capacidades

- Retoque de retrato por partes: piel, arrugas, ojos, labios, cuello, menton, cabello, dientes, manos y ropa.
- Parsing de retrato facial y corporal (`face_parser.onnx`, `body_parser.onnx`).
- Deteccion de landmarks faciales de dos configuraciones: 142 puntos y 52 puntos extendidos.
- Alineacion facial mediante plantillas binarias y JSON incluidas en el paquete.
- Modelos de fluidez facial y modelado corporal.
- Deteccion facial y de landmarks (via InsightFace) y deteccion de persona/pose (via D-FINE y RTMPose).
- Inpainting y segmentacion de imagen (via LaMa, SAM 2 y Depth Anything V2).
- Denoising de RAW Bayer (via RawNIND).
- Ejecucion local mediante ONNX Runtime sin dependencias de API externas.
- Verificacion de integridad mediante SHA-256 de todos los ficheros.
- No disponible: tool calling, generacion de texto, capacidades multilingues o modo thinking (no son modelos de lenguaje).

## Casos de uso

- Retoque de retrato en aplicaciones de fotografia: el pipeline usa los modelos de `models/retouch/` para aplicar mejoras localizadas en piel, ojos, dientes o cabello, guiadas por los landmarks de `pm_landmark_142.onnx`, sin salir del entorno local.
- Herramienta de edicion fotografica de escritorio: los modelos ONNX se integran en PixelMaster Studio mediante el manifiesto `config/model-manifest.json`, que garantiza la integridad de cada peso con SHA-256 antes de ejecutar el pipeline.
- Segmentacion de personas y poses en produccion: D-FINE y RTMPose permiten extraer keypoints y mascaras para aplicaciones de fitness, moda virtual o analisis de movimiento.
- Eliminacion de objetos y reconstruccion de fondo: LaMa y SAM 2 cubren tareas de inpainting y segmentacion de mascaras; Depth Anything V2 aporta estimacion de profundidad para efectos de desenfoque o composicion.
- Limpieza de fotografias RAW: RawNIND aplica denoising Bayer sobre capturas RAW, incorporandose a un flujo de revelado previo al retoque facial.
- Automatizacion de alineacion y normalizacion facial: las plantillas `.template.bin` y `.template.json` junto con los landmarks permiten normalizar encuadres antes de cualquier paso de retoque, facilitando lotes de imagenes consistentes.
- Evaluacion comparativa de modelos de vision: el paquete reune en un mismo repositorio modelos de varios proveedores (InsightFace, D-FINE, RTMPose, LaMa, SAM 2, Depth Anything V2, RawNIND) bajo verificación SHA-256, útil como banco de pruebas reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el paquete ocupa 5,4 GB en disco e incluye múltiples modelos, pero no se especifica memoria por modelo ni precisión de pesos.
- GPU recomendadas: no disponible en la model card; al tratarse de ONNX, es comercializable con CUDA, DirectML, CoreML o CPU mediante los execution providers de ONNX Runtime, aunque el autor no detalla configuraciones de referencia.
- Encaje en GPU de consumo: no disponible (no hay datos de VRAM por modelo; algunos modelos individuales de retoque o landmarks podrían encajar en GPU de consumo, pero no está confirmado en la información proporcionada).
- Opciones de despliegue: ONNX Runtime (ejecución local integrada en PixelMaster Studio), con descarga de los ficheros mediante `hf download chocotan2026/pixelmaster --local-dir .`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Propósito |
|---|---|---|---|---|---|
| PixelMaster Studio (v0.2.0) | No disponible | No aplica | GPL-3.0 (pesos propios) + licencias upstream | ONNX | Retoque de retratos, parsing humano, segmentación e inpainting |
| PixelMaster Studio (modelos upstream individuales: InsightFace, D-FINE, RTMPose, LaMa, SAM 2, Depth Anything V2, RawNIND) | No disponible en la model card | No aplica | Licencias originales de cada upstream | ONNX | Detección facial/pose, inpainting, segmentación, profundidad, denoising RAW |

No dispone de información suficiente en la model card para hacer una comparativa cuantitativa con alternativas independientes; la tabla recoge los modelos presentes como componentes del propio paquete y las alternativas equivalentes citadas por el autor (los upstream individuales). No disponible: datos de parámetros, contexto y benchmarks de los modelos comparados.

## Limitaciones y advertencias

- No hay información sobre sesgos del modelo ni sobre degradaciones conocidas; los modelos de retoque pueden amplificar cánones estéticos o sesgos presentes en sus datos de entrenamiento, aunque el autor no lo documenta.
- Riesgo de alucinación: no aplica en el sentido de modelos generativos de texto, pero los modelos de inpainting y segmentación (LaMa, SAM 2) pueden generar contenido plausible no fiel al original en zonas enmascaradas.
- No se especifican idiomas (no aplica) ni límites de contexto.
- Licencia GPL-3.0 para los pesos propios: impone obligaciones copyleft en caso de redistribución o servicios de red que modifiquen el código. Los modelos de terceros en `models/pretrained/` mantienen sus licencias originales, que deben respetarse antes de su uso comercial; no se detalla cuál es cada una.
- El paquete se distribuye como runtime de la aplicación PixelMaster Studio; no se documenta su uso fuera de ese contexto, ni compatibilidad con otros motores distintos de ONNX Runtime.
- No hay datos públicos de precisión, rendimiento ni benchmarks; antes de producción conviene validar cada modelo individualmente sobre el caso de uso.
- La licencia GPL-3.0 y la presencia de modelos de terceros pueden complicar el cumplimiento en productos propietarios; se recomienda revisión legal.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/chocotan2026/pixelmaster
- Repositorio PixelMaster Studio en GitHub: https://github.com/chocotan/pixelmaster
- Paper o blog del modelo: no disponible
- Demo o documentación adicional: no disponible
