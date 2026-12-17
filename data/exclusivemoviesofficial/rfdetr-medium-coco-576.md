# ExclusiveMoviesOfficial/rfdetr-medium-coco-576

## Resumen

`rfdetr-medium-coco-576` es una exportación a ONNX del modelo de detección de objetos RF-DETR Medium de Roboflow, entrenado sobre COCO. El repositorio pertenece al usuario ExclusiveMoviesOfficial y su propósito es ofrecer el checkpoint en formato ONNX (opset 17) listo para ejecutarse con onnxruntime, con una interfaz fija de entrada y salida. No se ha reentrenado ni modificado ningún peso: la conversión cambia únicamente el contenedor y la interfaz.

El modelo resuelve detección de objetos genérica en 91 categorías COCO (80 clases efectivas más clase de fondo en la salida de logits) con una entrada RGB de 576×576 píxeles y un batch fijo de 1. La relevancia de esta ficha es limitada: el repositorio es privado y **no contiene los pesos**. El autor indica que el push del ONNX fue rechazado por el Hub al alcanzar el límite de almacenamiento privado de la organización, y que los mismos bytes están publicados en el repositorio público `ExclusiveMoviesOfficial/rfdetr-medium-coco-576-onnx`.

El archivo ONNX pesa 120.764.985 bytes (unos 121 MB) y deriva del checkpoint PyTorch `rf-detr-medium.pth` distribuido por Roboflow (404.992.918 bytes). La licencia es Apache 2.0, heredada del proyecto upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (Real-Time Detection Transformer), exportado a grafo ONNX opset 17 |
| Parametros totales | no disponible (el checkpoint PyTorch ocupa 404.992.918 bytes; el ONNX 120.764.985 bytes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (el archivo publicado es float32) |
| Idiomas soportados | no disponible (modelo de visión; etiquetas COCO en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17), batch fijo 1 |
| Entrada | `input` float32 `[1, 3, 576, 576]`, RGB, mean (0.485, 0.456, 0.406), std (0.229, 0.224, 0.225) |
| Salidas | `dets` `[1, 300, 4]` (cx, cy, w, h normalizados); `labels` `[1, 300, 91]` (logits por clase y query) |
| SHA-256 del ONNX | `ae58e84bf79c69f1c41ce3db43e5a003984c226040454dad463c5c3262bcb8fd` |
| SHA-256 del checkpoint | `749ff6071828aaffac63e204c4f4135ed3d6cdae4d702e086c360edc3b5768c8` |
| MD5 del checkpoint | `7223f764a87b863f02eb8d52bf0ce2ee` |

## Arquitectura y entrenamiento

RF-DETR es un detector basado en transformer (DETR) diseñado para detección en tiempo real. La arquitectura emplea un backbone con atención y un decoder de queries que produce un conjunto fijo de 300 detecciones por imagen, cada una con una caja normalizada y 91 logits de clase. El proceso de decodificación descrito en la model card es: aplicar sigmoid a `labels`, seleccionar la mejor clase por query, aplicar umbral de confianza y escalar las cajas por el tamaño de la imagen.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset (más allá de COCO), ni si se usó RLHF/DPO o técnicas de destilación. El autor declara explícitamente que el archivo es una conversión y no un reentrenamiento: ningún tensor de peso fue modificado. La exportación se realizó con `rfdetr` 1.13.2 (torch 2.14.1+cpu, onnx 1.23.2, onnxruntime 1.23.2), con nombres de entrada y salida fijos y batch de 1.

## Capacidades

- Detección de objetos en 91 categorías COCO (80 clases de objeto más fondo en los logits).
- Salida de hasta 300 detecciones por imagen con cajas normalizadas (cx, cy, w, h) y logits por clase.
- Inferencia con onnxruntime sobre CPU o GPU, sin dependencia de PyTorch en tiempo de ejecución.
- Entrada de imagen de tamaño fijo 576×576 con normalización ImageNet estándar.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo de visión puro).
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Detección de objetos en pipelines de producción con onnxruntime: el grafo ONNX permite integrar el modelo en servicios C++, Python o C# sin cargar PyTorch, reduciendo el tamaño del runtime y la latencia de arranque.
- Procesamiento por lotes offline de imágenes: con batch fijo de 1, el modelo se ejecuta imagen a imagen; es adecuado para tareas de etiquetado masivo donde el throughput no es crítico.
- Sistemas de videovigilancia o análisis de vídeo: al ser un detector en tiempo real (RF-DETR), puede procesar fotogramas individuales a 576×576 para localizar personas, vehículos u objetos COCO.
- Automatización de inventario o conteo de objetos: la salida de 300 queries con logits permite filtrar por clase y umbral para contar instancias en escenas controladas.
- Prototipado de aplicaciones de visión en dispositivos con onnxruntime: el archivo de 121 MB cabe en memoria de GPU consumer y permite desplegar detección sin infraestructura de entrenamiento.
- Verificación de integridad de conversiones: el sidecar `.mrex.json` y los hashes permiten auditar que el ONNX reproduce el checkpoint original, útil en flujos de validación de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta una verificación de paridad contra el checkpoint en una imagen semilla: `detections_identical` 1.0 (9 de 9 en el frame de paridad), deriva en queries confiadas (score sigmoid > 0.3) de 3.576e-06 en cajas y 1.544e-03 en logits, frente a una tolerancia de 0.01. En el frame de referencia `000000000139.jpg` (sha256 `ffe0f0cec3b2e27aab1967229cdf0a0d7751dcdd5800322f0b8ac0dffb3b8a8d`) se obtienen 26 detecciones con confianza 0.25. No hay métricas COCO (mAP, AP50) publicadas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo ONNX ocupa unos 121 MB en float32, por lo que la huella de memoria es moderada y cabe en GPUs consumer.
- GPU recomendadas: no disponible; al ser un modelo de detección en tiempo real de tamaño medio, es apto para GPUs consumer como RTX 3060, RTX 4090 o superiores, así como para ejecución en CPU con onnxruntime.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM libres, aunque el dato exacto no está publicado.
- Opciones de despliegue: onnxruntime (CPU o GPU), integración en aplicaciones Python/C++/C#; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de visión).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rfdetr-medium-coco-576 (ONNX) | no disponible (121 MB ONNX) | no aplica | paridad con checkpoint; sin mAP publicado | Apache 2.0 | pesos en repo público separado |
| RF-DETR Medium (PyTorch, upstream) | no disponible (405 MB checkpoint) | no aplica | no disponible en la información | Apache 2.0 | Roboflow |
| RF-DETR Nano/Small/Large | no disponible | no aplica | no disponible | Apache 2.0 | Roboflow |
| RF-DETR Atto/Femto/Pico/XL/2XL | no disponible | no aplica | no disponible | Roboflow Platform Model License | Roboflow |

No se dispone de datos comparativos de rendimiento (mAP) ni de parámetros para establecer una comparativa cuantitativa con alternativas como YOLO u otros detectores DETR.

## Limitaciones y advertencias

- El repositorio es privado y no contiene los pesos: el push del ONNX fue rechazado por el Hub por límite de almacenamiento privado. Los bytes están en `ExclusiveMoviesOfficial/rfdetr-medium-coco-576-onnx`.
- El modelo tiene batch fijo de 1 y entrada fija de 576×576; no admite otras resoluciones ni lotes sin reexportar.
- No se ha medido la calidad de detección en imágenes propias del usuario; la verificación solo cubre paridad numérica con el checkpoint y un frame de referencia.
- Riesgo de alucinación en detecciones: como todo detector, puede producir falsos positivos en escenas fuera de la distribución de COCO; el umbral de confianza debe calibrarse.
- Sesgos heredados del dataset COCO: cobertura limitada a 80 clases de objeto, sesgo hacia escenas y objetos comunes en COCO, posible peor rendimiento en dominios no representados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las variantes Atto, Femto, Pico, XL y 2XL de RF-DETR usan la Roboflow Platform Model License, no aplicable a este archivo.
- No hay NOTICE file en el repositorio upstream, por lo que no hay obligaciones adicionales de atribución más allá de la licencia Apache 2.0.
- El modelo no procesa texto ni idiomas; las etiquetas de clase están en inglés.

## Enlaces

- Hugging Face (repositorio privado, sin pesos): https://huggingface.co/ExclusiveMoviesOfficial/rfdetr-medium-coco-576
- Hugging Face (repositorio público con los pesos): https://huggingface.co/ExclusiveMoviesOfficial/rfdetr-medium-coco-576-onnx
- Checkpoint upstream: https://repo.roboflow.com/rfdetr/medium_coco/checkpoint_best_regular.pth
- Repositorio RF-DETR: https://github.com/roboflow/rf-detr
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia RF-DETR: https://github.com/roboflow/rf-detr/blob/develop/LICENSE
