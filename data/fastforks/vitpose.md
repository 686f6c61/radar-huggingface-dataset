# fastforks/vitpose

## Resumen

ViTPose es un modelo de estimación de pose humana 2D en imágenes, presentado por Xu et al. en 2022 y empaquetado en el repositorio `fastforks/vitpose` como una ficha de modelo sin pesos propios. La arquitectura sigue un esquema top-down: un detector de personas (por ejemplo, `fastforks.detection`) proporciona cajas delimitadoras, cada caja se recorta a 256 x 192 píxeles y un codificador ViT plano, junto con un decodificador ligero de deconvolución o bilineal, devuelve los 17 keypoints del esqueleto COCO con decodificación subpíxel DARK.

La familia incluye dos variantes: ViTPose, entrenada sobre COCO 2017, y ViTPose++, que entrena un único backbone sobre seis conjuntos de datos de pose con expertos MLP por conjunto. Los tamaños disponibles van desde `small` hasta `huge`, con pesos publicados por el equipo original en repositorios de `usyd-community` bajo licencia Apache-2.0. El repositorio `fastforks` actúa como capa de integración: descarga los pesos de los autores, verifica su SHA-256 y expone una API portable con backends `portable` y `kernels`.

La relevancia actual reside en su rendimiento y eficiencia: en pruebas sintéticas a 1080x1920, el backend `kernels` alcanza hasta 17,2x de aceleración frente a la implementación original en fp32 para la variante `small`, con un pico de memoria de 145 MiB. Esto lo hace viable para pipelines de visión en tiempo real sobre GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ViT plano (top-down) con decodificador de deconvolucion o bilineal |
| Parametros totales | no disponible (variantes small, base, large, huge; cifras por variante no publicadas) |
| Parametros activos | no aplica (no es MoE; ViTPose++ usa expertos MLP por dataset, no por token) |
| Longitud de contexto | no aplica (modelo de vision; entrada H x W >= 32, multiple de 32) |
| Tipos de cuantizacion | fp32 y fp16 documentados; otras no disponibles |
| Idiomas soportados | no aplica (vision; sin capacidades linguisticas) |
| Licencia | Apache-2.0 (pesos y codigo) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ViTPose emplea un codificador ViT estándar sin modificaciones estructurales sobre el que se añade un decodificador ligero que produce mapas de calor de keypoints. La variante ViTPose++ comparte un único backbone entrenado conjuntamente sobre seis conjuntos de datos de pose, con cabezas MLP específicas por conjunto que actúan como expertos. La entrada es una imagen RGB junto con una caja por persona; cada recorte se redimensiona a 256 x 192 y se procesa para devolver los 17 keypoints COCO con puntuaciones de confianza. La decodificación subpíxel DARK mejora la precisión de las coordenadas finales.

El entrenamiento utiliza COCO 2017 (anotaciones de instancias y keypoints) e ImageNet-1k para la inicialización del ViT mediante preentrenamiento MAE. No se documenta en la información disponible el número exacto de tokens de entrenamiento ni el uso de RLHF o DPO (no aplicables a esta tarea). La innovación destacable es la integración en `fastforks` con dos backends: `portable`, que mapea recortes a mapas de calor de forma genérica, y `kernels`, que aplica kernels optimizados y logra aceleraciones de hasta 17,2x frente a la implementación original en fp32.

## Capacidades

- Detección de pose humana 2D top-down con 17 keypoints COCO por persona.
- Salida de keypoints, puntuaciones de confianza, cajas y scores por persona.
- Procesamiento por lotes de múltiples personas en una misma imagen mediante cajas independientes.
- Entrada de cualquier resolución H x W >= 32, con padding a múltiplo de 32; probado hasta 3000x4000.
- Backend `portable` para portabilidad y backend `kernels` para máximo rendimiento.
- Compatibilidad con `torch.compile` y TensorRT (fp16) según la model card.
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües (es un modelo puramente visual).

## Casos de uso

- Análisis deportivo automatizado: el modelo recibe fotogramas de vídeo y cajas de jugadores para extraer esqueletos y calcular ángulos articulares; su latencia de 6-12 ms por frame en `kernels` permite procesamiento en tiempo real.
- Monitorización de ergonomía en puestos de trabajo: con una cámara fija y detección de personas previa, se estiman posturas para alertar de posiciones de riesgo, aprovechando el bajo consumo de memoria (145-274 MiB en variantes small y base).
- Animación y captura de movimiento: extracción de keypoints de actores para retargeting en motores 3D, usando la variante `plus-huge` cuando se requiere máxima precisión.
- Seguridad y análisis de multitudes: conteo y seguimiento de personas con pose estimada en imágenes de alta resolución (hasta 3000x4000 probado), útil para detectar caídas o aglomeraciones.
- Rehabilitación y fisioterapia: seguimiento de ejercicios comparando keypoints contra patrones de referencia, con la variante `plus-base` como equilibrio entre precisión y coste.
- Preprocesado para modelos de acción: generación de secuencias de esqueletos que alimentan clasificadores de acción o gestos en pipelines de vídeo.
- Investigación en visión por computador: reproducción de resultados ViTPose/ViTPose++ con pesos verificados por SHA-256 y backends comparables para experimentos de eficiencia.

## Benchmarks y rendimiento

Rendimiento en pose sintética a 1080x1920 (tiempos en ms, memoria en MiB):

| Modelo | Original fp32 | Original | Portable | Kernels | Aceleración vs original | Pico memoria (portable) |
|---|---|---|---|---|---|---|
| vitpose-base | 139 | 105 | 17,8 | 12,0 | 8,8x | 299 / 322 |
| vitpose-base-simple | 145 | 109 | 18,1 | 12,1 | 9,0x | 312 / 342 |
| vitpose-plus-base | 162 | 113 | 17,9 | 11,9 | 9,5x | 299 / 322 |
| vitpose-plus-huge | 610 | 242 | 102 | 62,5 | 3,9x | 1382 / 1424 |
| vitpose-plus-large | 331 | 165 | 53,7 | 33,2 | 5,0x | 1014 / 1062 |
| vitpose-plus-small | 120 | 104 | 7,83 | 6,05 | 17,2x | 164 / 196 |

No se han publicado resultados de benchmarks de precisión (AP en COCO, MPJPE, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 145-364 MiB en `kernels` para variantes small y base; 706-1406 MiB para large y huge; hasta 5,5 GiB en fp16 a 3000x4000 con `plus-huge`.
- GPU recomendadas: cualquier GPU CUDA con al menos 2 GB; RTX 5060 Ti 16 GB es la referencia de las pruebas. A100 y H100 sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, desde GTX 1650 o superior para variantes small/base; RTX 3060 12 GB o superior para huge a resoluciones altas.
- Opciones de despliegue: backend `portable` (PyTorch), backend `kernels`, `torch.compile`, TensorRT fp16 y exportación ONNX.
- Latencia: 6,05 ms (plus-small) a 62,5 ms (plus-huge) por frame a 1080x1920 con `kernels`; primera llamada entre 0,34 y 0,50 s; carga entre 0,71 y 2,69 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ViTPose (fastforks) | small a huge (cifras no publicadas) | H x W >= 32, probado 3000x4000 | 6-62 ms por frame en kernels | Apache-2.0 | Hugging Face (pesos en usyd-community) |
| MMPose (RTMPose, etc.) | no disponible | no disponible | no disponible | Apache-2.0 | OpenMMLab |
| MediaPipe Pose | no disponible | imagen fija | no disponible | Apache-2.0 | Google |
| YOLOv8-pose | no disponible | 640x640 | no disponible | AGPL-3.0 | Ultralytics |

No se dispone de datos comparativos de precisión en la información proporcionada; la comparación se limita a licencia y disponibilidad.

## Limitaciones y advertencias

- Es un modelo top-down: requiere un detector de personas previo; errores en las cajas degradan la estimación de keypoints.
- Solo detecta las 17 articulaciones del esqueleto COCO; no cubre keypoints faciales detallados ni manos.
- Riesgo de fallo en oclusiones severas, poses extremas o personas muy pequeñas en la imagen.
- No es un modelo generativo: no produce texto ni razonamiento; no aplica el riesgo de alucinación lingüística.
- La licencia Apache-2.0 permite uso comercial, pero la model card advierte que el paquete original es de uso de investigación y recomienda revisar las cadenas de licencia antes de otros usos.
- El repositorio `fastforks/vitpose` no aloja pesos; la disponibilidad depende de los repositorios de `usyd-community` y de la verificación SHA-256.
- Sin datos publicados de sesgos demográficos ni de robustez en dominios distintos a COCO.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/vitpose
- Repositorio de código: https://github.com/kleinicke/fastforks
- Kernels: https://huggingface.co/fastforks/kernels
- Pesos ViTPose base: https://huggingface.co/usyd-community/vitpose-base
- Pesos ViTPose base simple: https://huggingface.co/usyd-community/vitpose-base-simple
- Pesos ViTPose++ base: https://huggingface.co/usyd-community/vitpose-plus-base
- Pesos ViTPose++ small: https://huggingface.co/usyd-community/vitpose-plus-small
- Pesos ViTPose++ large: https://huggingface.co/usyd-community/vitpose-plus-large
- Pesos ViTPose++ huge: https://huggingface.co/usyd-community/vitpose-plus-huge
- Código original de referencia: https://github.com/huggingface/transformers (v4.57.1)
