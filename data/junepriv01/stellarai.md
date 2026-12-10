# junepriv01/stellarai

## Resumen

El repositorio `junepriv01/stellarai` no contiene un modelo de lenguaje generativo, sino un espejo de ficheros de modelos de visión por computador para uso personal, empleados por la aplicación Android StellarAI. El autor lo describe explícitamente como un mirror de uso personal y no como un lanzamiento público. Cada fichero está fijado por commit y hash SHA-256 dentro de la app (concretamente en `core/ml/MlModelStore.kt`), lo que indica un uso como almacén de artefactos para descarga desde la aplicación.

El contenido abarca tareas de calibración geométrica de cámara (GeoCalib), segmentación de imagen (MediaPipe Selfie Multiclass, MagicTouch, MobileSAM y el decodificador de máscaras de Segment Anything), reconocimiento facial (ArcFace con backbones MobileFaceNet y ResNet50 de InsightFace) y restauración de imagen (GFPGAN, NAFNet, Real-ESRGAN). El tamaño total del repositorio es de 0,7 GB y los formatos de pesos son ONNX, TFLite y binarios propietarios de la app.

La relevancia de este repositorio es limitada para la comunidad: no hay pipeline declarado, no hay model card técnica con parámetros, contexto o benchmarks, y las licencias son heterogéneas y en varios casos restrictivas (uso exclusivamente no comercial). Se trata, por tanto, de un artefacto de despliegue más que de un modelo publicable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto heterogéneo de redes de visión: GeoCalib (calibración de cámara), MobileSAM/SAM (segmentación), ArcFace MobileFaceNet y ResNet50 (reconocimiento facial), GFPGAN/NAFNet/Real-ESRGAN (restauración), MediaPipe Selfie Multiclass y MagicTouch (segmentación) |
| Parametros totales | no disponible (no se declaran recuentos por fichero) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | fp16 en los ficheros `*_fp16.onnx`; float32 en los TFLite de MediaPipe; sin cuantización declarada en los ONNX de ArcFace y MobileSAM |
| Idiomas soportados | no disponible (modelos de visión, sin procesamiento de lenguaje) |
| Licencia | Mixta: Apache-2.0 para los ficheros marcados como tal; CC-BY-4.0 en pesos de GeoCalib; uso exclusivamente no comercial en `w600k_mbf.onnx` y `w600k_r50.onnx`; `LICENSE.txt` (Apache-2.0) aplica solo a los ficheros marcados Apache-2.0 |
| Formato de pesos | ONNX, TFLite y binarios propietarios (`mhr_lod3_core.bin`, `mhr_lod3_corr.bin`) |

## Arquitectura y entrenamiento

El repositorio agrupa artefactos de terceros, no un modelo entrenado por el autor. GeoCalib es una red de calibración de cámara presentada en ECCV 2024 por Veicht, Sarlin, Lindenberger y Pollefeys (ETH Zurich), convertida a ONNX con bases NMF fijas y precisión fp16 mediante `build_geocalib_onnx.py`. Los modelos de segmentación provienen de Google MediaPipe (Selfie Multiclass 256x256 y MagicTouch, en float32 v1 sin modificar) y de MobileSAM (encoder de imagen y decodificador de máscaras multi, exportados a ONNX por Acly/MobileSAM en el commit `0d3b4033`).

Los modelos de reconocimiento facial son ArcFace de InsightFace entrenados sobre WebFace600K, con backbones MobileFaceNet (`w600k_mbf.onnx`, del paquete `buffalo_sc.zip`) y ResNet50 (`w600k_r50.onnx`, del paquete `buffalo_l.zip`), ambos de la release v0.7 y sin modificar. Los modelos de restauración (GFPGAN, NAFNet SIDD y GoPro, Real-ESRGAN x4plus) están convertidos a fp16 y sus fuentes y advertencias de licencia se documentan en `tools/ml/README.md` de la app. No se aportan datos sobre número de tokens, composición de datasets ni procesos de RLHF/DPO, al no tratarse de modelos de lenguaje.

## Capacidades

- Calibración geométrica de cámara: estimación de parámetros intrínsecos y distorsión a partir de imágenes (GeoCalib).
- Segmentación semántica de personas en 256x256 con múltiples clases (MediaPipe Selfie Multiclass).
- Segmentación interactiva guiada por toques del usuario (MediaPipe MagicTouch).
- Segmentación de propósito general con encoder de imagen y decodificador de máscaras (MobileSAM + SAM mask decoder).
- Reconocimiento y verificación facial mediante embeddings ArcFace, con dos backbones de distinto coste computacional.
- Restauración y mejora de imagen: superresolución x4 (Real-ESRGAN), eliminación de ruido (NAFNet SIDD/GoPro) y restauración facial (GFPGAN).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Calibración de cámara en apps móviles: GeoCalib permite estimar intrínsecos y distorsión a partir de una sola imagen, útil para pipelines de fotografía computacional que necesitan rectificar antes de procesar.
- Recorte automático de fondos en retratos: el modelo Selfie Multiclass de MediaPipe segmenta personas y clases asociadas a 256x256, adecuado para filtros en tiempo real en Android.
- Edición interactiva por toques: MagicTouch permite al usuario indicar una región y obtener una máscara, integrándose en flujos de recorte manual asistido.
- Segmentación genérica en dispositivo: MobileSAM con encoder ONNX y decodificador de máscaras posibilita segmentar objetos arbitrarios sin depender de la nube, a coste reducido frente a SAM completo.
- Verificación de identidad en el dispositivo: los embeddings ArcFace de MobileFaceNet (ligero) o ResNet50 (mayor precisión) permiten comparar rostros localmente, con la advertencia de que la licencia es solo para investigación no comercial.
- Restauración de fotos antiguas o de baja calidad: la combinación de Real-ESRGAN x4plus, NAFNet y GFPGAN cubre superresolución, denoising y restauración facial en un mismo pipeline.
- Preprocesado en apps de realidad aumentada: la calibración y la segmentación alimentan efectos que requieren conocer la geometría de la escena y separar primer plano del fondo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de precisión, latencia ni throughput para ninguno de los ficheros.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; el repositorio completo ocupa 0,7 GB, por lo que los ficheros individuales son manejables en dispositivos móviles y GPUs de gama baja.
- Los TFLite de MediaPipe (float32) y los ONNX fp16 están pensados para ejecución en Android con aceleración NNAPI/GPU delegate.
- GPU recomendadas: no se especifican; por el tamaño de los artefactos, caben en GPUs consumer (RTX 3060 en adelante) e incluso en hardware móvil.
- Opciones de despliegue: ONNX Runtime (para los `.onnx`), TensorFlow Lite / MediaPipe (para los `.tflite`) y el runtime propio de la app para los `.bin`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stellarai (este repo) | Colección de modelos de visión | no disponible | no aplica | Mixta, con componentes no comerciales | Hugging Face, 11 descargas |
| MobileSAM (original) | Segmentación | ~10 M (encoder TinyViT) | no aplica | Apache-2.0 | GitHub ChaoningZhang/MobileSAM |
| InsightFace buffalo_l | Reconocimiento facial | ~65 M (ResNet50) | no aplica | No comercial | GitHub deepinsight/insightface |
| MediaPipe Selfie Multiclass | Segmentación de personas | no disponible | no aplica | Apache-2.0 | Google MediaPipe |

La comparativa se limita a los modelos de origen, ya que el repositorio es un espejo de estos sin modificaciones sustanciales salvo la conversión de formato.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta instrucciones en lenguaje natural.
- Licencias heterogéneas: `w600k_mbf.onnx` y `w600k_r50.onnx` son de uso exclusivamente no comercial e investigación; no deben usarse, redistribuirse ni integrarse en productos comerciales o públicos.
- Los pesos de GeoCalib están bajo CC-BY-4.0 y requieren atribución a los autores (ETH Zurich, ECCV 2024).
- Los términos de los datos de entrenamiento (por ejemplo SA-1B para SAM/MobileSAM) no fueron verificados por el autor; el propio autor indica "personal use only".
- GFPGAN se entrenó con datos FFHQ, con posibles restricciones no comerciales no detalladas en la model card.
- El repositorio no declara pipeline, idiomas ni licencia global; `LICENSE.txt` (Apache-2.0) solo cubre los ficheros marcados explícitamente.
- Sin benchmarks ni métricas de calidad publicadas: no es posible evaluar el rendimiento real frente a los originales.
- El número de descargas (11) y la ausencia de likes sugieren un uso muy restringido y sin validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/junepriv01/stellarai
- GeoCalib (paper ECCV 2024): https://github.com/cvg/GeoCalib
- MediaPipe Selfie Multiclass: https://storage.googleapis.com/mediapipe-models/image_segmenter/selfie_multiclass_256x256/float32/1/
- MediaPipe MagicTouch: https://storage.googleapis.com/mediapipe-models/interactive_segmenter/magic_touch/float32/1/
- MobileSAM: https://github.com/ChaoningZhang/MobileSAM
- Exportación ONNX de MobileSAM: https://github.com/Acly/MobileSAM (commit `0d3b4033`)
- InsightFace (ArcFace, buffalo_sc y buffalo_l): https://github.com/deepinsight/insightface (release v0.7)
- Segment Anything (SA-1B): https://github.com/facebookresearch/segment-anything
- GFPGAN: https://github.com/TencentARC/GFPGAN
- NAFNet: https://github.com/megvii-research/NAFNet
- Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
