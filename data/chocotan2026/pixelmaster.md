# chocotan2026/pixelmaster

## Resumen

PixelMaster Studio — Runtime Models es un paquete de modelos ONNX publicado por el usuario chocotan2026 para el proyecto PixelMaster Studio (aplicación de retoque fotográfico y edición de imagen). No se trata de un único modelo con pesos propios, sino de una colección de 130 archivos ONNX verificados por SHA-256 que cubren segmentación semántica de personas y escenas, parsing facial y corporal, detección de landmarks faciales de 194 puntos, retoque local de retrato (piel, arrugas, ojos, labios, dientes, cabello, manos, cuerpo), reconstrucción estructural, emparejamiento de color y reducción de ruido RAW.

El repositorio mezcla pesos entrenados por el propio proyecto (`models/custom/` y `models/retouch/`) con modelos preentrenados de terceros integrados (`models/pretrained/`: InsightFace SCRFD, D-FINE, RTMPose, LaMa, SAM 2, Depth Anything V2 y RawNIND). El tamaño del repositorio es de 6,5 GB y la licencia declarada es GPL-3.0, aunque los modelos de terceros conservan sus licencias originales.

Es relevante porque ofrece un pipeline completo de visión por computador empaquetado como runtime offline en ONNX, con verificación de integridad criptográfica de cada archivo, lo que lo hace apropiado para despliegues de escritorio o locales sin dependencia de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Varias: redes neuronales convolucionales y transformers de visión, empaquetadas en formato ONNX (por componente; no se especifica arquitectura individual) |
| Parametros totales | No disponible (no se desglosa por archivo; el paquete ocupa 6,5 GB en disco) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (modelos de visión por computador, no de lenguaje) |
| Tipos de cuantizacion | No disponible (los archivos publicados están en ONNX; no se detallan variantes cuantizadas) |
| Idiomas soportados | No disponibles (modelos de imagen; no hay procesamiento de lenguaje) |
| Licencia | GPL-3.0 (los modelos de terceros en `models/pretrained/` mantienen sus licencias originales) |
| Formato de pesos | ONNX, con plantillas binarias y JSON (`*.template.bin`, `*.template.json`) y manifiesto `config/model-manifest.json` |

## Arquitectura y entrenamiento

La colección se organiza en tres directorios con funciones diferenciadas. `models/retouch/` contiene modelos ONNX de retoque de retrato offline: piel, imperfecciones, arrugas, ojos, labios, cuello, papada, dientes, cabello, manos, pies, cuerpo y dos etapas de eliminación de arrugas en la ropa, además de plantillas de alineación e informes de exportación. `models/custom/` agrupa análisis de personas y escenas (`face_parser.onnx`, `body_parser.onnx`, `matting_refine.onnx`, `person_role.onnx`, `scene_pet_seg.onnx`), landmarks faciales de 194 puntos en dos módulos (`pm_landmark_142.onnx` y `pm_landmark_ext52.onnx`), emparejamiento de color offline (`ai_color_match.onnx`) y modelos de modelado facial y corporal.

Por último, `models/pretrained/` integra modelos preentrenados de terceros: detección de caras con InsightFace SCRFD, detección de personas y pose con D-FINE y RTMPose, inpainting estructural y segmentación con LaMa, SAM 2 y Depth Anything V2, y denoising RAW con RawNIND en variantes Bayer y Greycard X-Trans Fast/Best. No se detallan en la información disponible los volúmenes de datos de entrenamiento, la composición de los datasets ni si se emplearon técnicas de ajuste como RLHF o DPO, algo esperable en modelos de visión y no documentado aquí. Tampoco se documentan innovaciones técnicas concretas más allá del empaquetado ONNX y la verificación SHA-256 de los 130 archivos frente a `config/model-manifest.json`, `config/local-retouch.json` y `scripts/fetch-release-models.py`.

## Capacidades

- Retoque de retrato offline: corrección de piel, imperfecciones, arrugas, ojos, labios, cuello, papada, dientes, cabello, manos, pies, cuerpo y eliminación de arrugas en ropa en dos etapas.
- Parsing facial y corporal: segmentación semántica de regiones de la cara y del cuerpo mediante `face_parser.onnx` y `body_parser.onnx`.
- Landmarks faciales de 194 puntos divididos en dos módulos (`pm_landmark_142.onnx` y `pm_landmark_ext52.onnx`), con plantillas de alineación para las fases de retoque.
- Segmentación de escena y mascotas (`scene_pet_seg.onnx`) y detección de rol de persona (`person_role.onnx`).
- Refinado de matting (`matting_refine.onnx`) para recortes y separación de sujeto.
- Emparejamiento de color mediante IA (`ai_color_match.onnx`), con funcionamiento offline.
- Detección facial con InsightFace SCRFD y detección de persona y pose con D-FINE y RTMPose.
- Inpainting estructural y segmentación con LaMa, SAM 2 y Depth Anything V2.
- Reducción de ruido RAW con RawNIND en variantes Bayer y Greycard X-Trans, en modos Fast y Best.
- Ejecución en formato ONNX, apta para runtimes locales sin dependencia de la nube.
- No se documentan capacidades de generación de texto, agentes, tool calling ni multilingüismo, al no ser modelos de lenguaje.

## Casos de uso

- Retoque fotográfico profesional por lotes en estación de trabajo: aplicar los modelos de `models/retouch/` sobre retratos en bruto manteniendo ejecución offline, con la ventaja de que las plantillas de alineación (`*.template.bin` / `*.template.json`) permiten fijar coordenadas faciales consistentes entre imágenes.
- Pipeline de selección y recorte automático de retrato: combinar SCRFD para detección facial, `face_parser.onnx` para segmentar regiones y `matting_refine.onnx` para refinar el canal alfa, lo que resulta adecuado por la integración de todos los componentes en un mismo runtime ONNX.
- Reducción de ruido en RAW de cámaras Bayer y X-Trans: emplear RawNIND en modo Fast para previsualizaciones rápidas y en modo Best para exportación final, dado que el repositorio ofrece ambas variantes documentadas.
- Retoque de ropa y cuerpo antes de impresión: usar los modelos de eliminación de arrugas en dos etapas y los de cuerpo, con landmarks de 194 puntos que permiten ajustar la deformación a la anatomía detectada.
- Edición de mascotas o sujetos no humanos en escenas: `scene_pet_seg.onnx` y `person_role.onnx` cubren la segmentación de escena y la identificación de roles, útil en aplicaciones de fotografía de mascotas o de consumo.
- Emparejamiento de color entre tomas o entre cámara y referencia: `ai_color_match.onnx` funciona offline, lo que permite aplicar un estilo de color coherente a un lote sin enviar imágenes a servidores externos.
- Reconstrucción de fondos tras eliminar objetos: LaMa y SAM 2 en `models/pretrained/` cubren inpainting y segmentación estructural, con Depth Anything V2 aportando estimación de profundidad para composiciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas cuantitativas (PSNR, SSIM, mIoU, FID u otras) ni comparativas con modelos de referencia.

## Requisitos de hardware

- VRAM estimada: no disponible. El paquete completo ocupa 6,5 GB en disco y contiene 130 archivos; la VRAM necesaria depende del componente concreto que se ejecute.
- GPU recomendadas: no disponibles. Al estar en ONNX, es ejecutable en cualquier runtime compatible (CPU, CUDA, DirectML, TensorRT) según la disponibilidad del proveedor de ejecución elegido.
- Ejecución en GPU de consumo: no disponible. No se documenta un mínimo de VRAM ni un modelo de GPU de referencia.
- Opciones de despliegue: ejecución con ONNX Runtime y sus proveedores de ejecución (CPU, CUDA, ROCm, DirectML, TensorRT). No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que no son modelos de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|
| chocotan2026/pixelmaster | Paquete ONNX de retoque y análisis de imagen | GPL-3.0 (terceros con sus licencias) | Hugging Face + repo GitHub del proyecto | 130 archivos verificados por SHA-256, 6,5 GB |
| Modelos individuales de terceros incluidos (InsightFace SCRFD, D-FINE, RTMPose, LaMa, SAM 2, Depth Anything V2, RawNIND) | Componentes sueltos | Licencias originales de cada proyecto | Publicados por sus autores | Usables por separado; el paquete los agrupa en un runtime ONNX |
| Alternativas de retoque de retrato basadas en píxeles (p. ej. pipelines GAN/difusión) | Modelos individuales | Variables según autor | Hugging Face y otros | No disponible una comparación cuantitativa desde la información proporcionada |

No se dispone de datos de rendimiento para establecer comparativas numéricas con modelos alternativos.

## Limitaciones y advertencias

- Licencia GPL-3.0 para los pesos propios: implica obligaciones de copyleft en la distribución de derivados que los incluyan, lo que debe evaluarse antes de usarlos en productos propietarios.
- Los modelos de terceros en `models/pretrained/` mantienen sus licencias originales (InsightFace, D-FINE, RTMPose, LaMa, SAM 2, Depth Anything V2, RawNIND); la model card no detalla cuál es cada una, por lo que hay que verificarlas en los repositorios upstream.
- Tamaño de repositorio de 6,5 GB: poco práctico para entornos con almacenamiento o ancho de banda limitados y sobredimensionado si solo se necesita uno o dos componentes.
- No se documentan sesgos conocidos, tasas de alucinación, ni métricas de calidad de retoque; en modelos de visión el riesgo se centra en artefactos y detalles faciales falsos, sin datos publicados al respecto.
- No hay documentación de idiomas, pero el procesamiento es visual, por lo que la limitación no aplica a texto; sí hay que validar el comportamiento con diferente tonalidad de piel, iluminación y tipos de cámara, algo no documentado.
- La verificación SHA-256 se realiza contra los manifiestos del propio repositorio; requiere ejecutar `python3 scripts/fetch-release-models.py --dry-run` para confirmar la integridad tras la descarga.
- El repositorio se presenta como runtime de una aplicación concreta (PixelMaster Studio en GitHub y pixmaster.art); su uso fuera de ese proyecto exige revisar el pipeline de entrada/salida esperado y los formatos de plantillas.
- No se documentan requisitos de hardware ni latencias; en producción conviene medir el componente concreto con el proveedor de ejecución de ONNX Runtime que se vaya a emplear.

## Enlaces

- Hugging Face: https://huggingface.co/chocotan2026/pixelmaster
- Repositorio GitHub del proyecto: https://github.com/chocotan/pixelmaster
- Sitio del proyecto: https://pixmaster.art/
- Llamada de descarga citada en la model card: `hf download chocotan2026/pixelmaster --local-dir .`
- Verificación de archivos citada en la model card: `python3 scripts/fetch-release-models.py --dry-run`
