# anan19990108/mayaku-n-det-320-htp

## Resumen

Mayaku Nano Detection 320 es un modelo de detección de objetos de tipo "nano", derivado del checkpoint `mayaku-n-det.pth` del zoo de modelos Mayaku de Datamarkin. Detecta 365 categorías del dataset Objects365 a partir de una entrada RGB de 320 × 320 píxeles. El autor del paquete es el usuario de Hugging Face `anan19990108`, que publica una exportación optimizada del modelo original orientada a despliegue en dispositivos edge con aceleración Qualcomm.

La relevancia de esta ficha reside en su empaquetado: no se distribuye solo un checkpoint de PyTorch, sino un conjunto de artefactos listos para producción en formatos ONNX FP32, TFLite FP16 e INT8 (W8A8) y un contexto QNN compilado para el HTP v73 del SoC Qualcomm QCS8550. Esto permite ejecutar detección de objetos con latencias de inferencia por debajo del milisegundo en hardware embebido, un régimen poco habitual en modelos de detección de esta categoría.

El modelo es de tamaño muy reducido (21,10 MB en FP32, 5,74 MB en INT8) y está pensado para tareas de detección en tiempo real en dispositivos con recursos limitados. La licencia es Apache-2.0, lo que facilita su uso comercial. No se dispone de información sobre arquitectura interna, número de parámetros ni datos de entrenamiento en la documentación proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de detección de objetos; familia Mayaku Nano) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 320 × 320 RGB) |
| Tipos de cuantización | FP32 (ONNX), FP16 (TFLite), INT8 W8A8 (TFLite), contexto QNN compilado |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX, TFLite, QNN context binary (`.bin`) |
| Entrada | imagen RGB 320 × 320 |
| Salida | cajas, puntuaciones y clases (365 categorías Objects365) |
| Tamaño del repositorio | 0,1 GB |
| Descargas | 140 |
| Pipeline | object-detection |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo en la documentación proporcionada. El modelo base es `anan19990108/mayaku-n-det-htp`, y el checkpoint original `mayaku-n-det.pth` proviene del zoo de modelos Datamarkin Mayaku (revisión `2026-11-03`). La exportación de 320 píxeles deriva de una build de 640 píxeles publicada por el mismo autor.

El paquete incluye artefactos compilados para el HTP (Hexagon Tensor Processor) v73 de Qualcomm, con QAIRT 2.47.0.260601 y TFLite C 2.11.1 con el delegado QNN. La variante "pool optimized" reduce la latencia p95 de Invoke de 0,907 a 0,868 ms (un 4,32 % menos) manteniendo salidas byte-idénticas al modelo de comparación en 128 imágenes de COCO val2017. No se documentan datos de entrenamiento, número de tokens ni procesos de RLHF/DPO, ya que no es un modelo de lenguaje.

## Capacidades

- Detección de objetos en 365 categorías del dataset Objects365.
- Entrada de imagen RGB de 320 × 320 píxeles.
- Salida de cajas delimitadoras, puntuaciones de confianza y etiquetas de clase.
- Preprocesamiento y NMS (Non-Maximum Suppression) ejecutados en el host, no en el modelo.
- Ejecución en CPU mediante ONNX Runtime (FP32).
- Ejecución en dispositivos Android y Linux aarch64 con aceleración HTP v73 (QCS8550).
- Inferencia de baja latencia: p50 de 0,890 ms y p95 de 0,932 ms en INT8 sobre HTP (Linux).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo "thinking", visión generativa, audio ni otras capacidades multimodales más allá de la detección de objetos.

## Casos de uso

- Detección de objetos en tiempo real en dispositivos edge con SoC Qualcomm QCS8550: el modelo INT8 con delegado QNN alcanza latencias de Invoke inferiores a 1 ms, lo que permite procesar vídeo a alta frecuencia de fotogramas sin sobrecargar la CPU.
- Visión artificial en robótica móvil y drones: la ventana de entrada de 320 × 320 y el tamaño de 5,74 MB permiten integrar el modelo en sistemas embebidos con memoria limitada, detectando las 365 categorías de Objects365 para navegación y evitación de obstáculos.
- Vigilancia y análisis de vídeo en cámaras IP: el modelo puede ejecutarse en el propio dispositivo (Linux aarch64 con HTP) y enviar solo las detecciones al servidor, reduciendo el ancho de banda y preservando la privacidad.
- Automatización industrial y control de calidad: detección de piezas, defectos o elementos en cadenas de producción mediante la variante ONNX FP32 en CPU o la variante TFLite en hardware embebido.
- Aplicaciones móviles Android de realidad aumentada o accesibilidad: el paquete incluye ejemplos Android con TFLite en coma flotante, lo que facilita prototipado rápido en teléfonos compatibles con el delegado QNN.
- Procesamiento por lotes en servidores sin GPU: la variante ONNX FP32 (21,10 MB) puede ejecutarse en ONNX Runtime CPU para tareas de etiquetado automático de imágenes o preprocesamiento de datasets.
- Sistemas de conteo y analítica de aforo: la detección de 365 categorías permite clasificar y contar objetos en escenas urbanas o interiores con un coste computacional mínimo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre un subconjunto de 100 imágenes de COCO val2017 (69 clases compartidas con Objects365), con 10 calentamientos:

| Modelo | AP | AP50 | AP75 | Invoke p50 / p95 (ms) |
|---|---|---|---|---|
| Baseline en coma flotante | 0,3179 | 0,4392 | 0,3549 | 1,397 / 1,426 |
| INT8 completo | 0,3165 | 0,4299 | 0,3407 | 0,890 / 0,932 |

Resultados de la variante "pool optimized" INT8 sobre 128 imágenes reservadas de COCO val2017:

| Métrica | Valor |
|---|---|
| AP | 0,2859 |
| AP75 | 0,3169 |
| Latencia p95 Invoke (media) | 0,868 ms (frente a 0,907 ms del modelo de comparación) |
| Mejora de latencia | 4,32 % inferior |
| Consistencia de salidas | 128/128 salidas byte-idénticas al modelo de comparación |

Las mediciones de latencia corresponden a `Invoke` de TFLite sobre HTP v73 en Linux. No se han publicado resultados comparativos con otros modelos de detección en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el modelo está diseñado para CPU y aceleradores HTP. En FP32 ONNX ocupa 21,10 MB; en INT8 TFLite, 5,74 MB.
- GPU recomendadas: no se documentan; el modelo está optimizado para CPU (ONNX Runtime) y para el HTP v73 del Qualcomm QCS8550.
- ¿Cabe en GPU de consumo? Sí, por tamaño (menos de 25 MB), aunque no es el objetivo del paquete.
- Opciones de despliegue:
  - ONNX Runtime CPU (variante FP32).
  - TFLite con delegado QNN en Android y Linux aarch64 (variantes FP16 e INT8).
  - Contexto QNN precompilado para QCS8550 HTP v73 con QAIRT 2.47.
- Latencia y throughput estimados: Invoke p50 de 0,890 ms y p95 de 0,932 ms en INT8 sobre HTP v73 (Linux); 0,868 ms de p95 en la variante pool-optimized. El baseline en coma flotante ronda 1,4 ms.
- Dependencias del ejemplo: `ai-edge-litert`, `numpy`, `opencv-python-headless` para la variante pool-optimized; `requirements.txt` para el ejemplo ONNX.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo pertenece a la categoría de detectores "nano" para edge (entrada 320 × 320, menos de 25 MB en FP32, 365 clases), pero no se han publicado comparaciones con alternativas como YOLO-nano, NanoDet o MobileNet-SSD en la información disponible.

| Modelo | Parámetros | Contexto/entrada | AP | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mayaku Nano Detection 320 | no disponible | 320 × 320 RGB | 0,3179 (FP32) / 0,3165 (INT8) | Apache-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se dispone de información sobre sesgos del modelo; al entrenarse sobre Objects365, puede heredar los sesgos de composición y anotación de ese dataset.
- Riesgo de alucinación en el sentido de falsos positivos y detecciones espurias, habitual en detectores de objetos con umbrales de confianza bajos; se recomienda calibrar el umbral de NMS y de puntuación.
- La entrada está fijada a 320 × 320 píxeles; objetos pequeños o escenas de alta resolución pueden degradar la precisión.
- El modelo solo detecta las 365 categorías de Objects365; no cubre clases fuera de ese vocabulario.
- El preprocesamiento y el NMS se ejecutan en el host, por lo que el rendimiento extremo a extremo depende también de la CPU anfitriona.
- Las variantes INT8 y el contexto QNN están ligados a hardware específico (QCS8550, HTP v73, QAIRT 2.47.0.260601); no son portables a otros aceleradores sin recompilación.
- La variante "pool optimized" presenta un AP inferior (0,2859) al de la variante INT8 estándar (0,3165) en el subconjunto evaluado; conviene validar en el dominio de aplicación antes de adoptarla.
- La licencia Apache-2.0 permite uso comercial, pero el paquete incluye un archivo `THIRD_PARTY_LICENSES.txt` que debe revisarse por posibles dependencias con condiciones adicionales.
- El checkpoint original `mayaku-n-det.pth` no estaba disponible para descarga directa en el momento de la verificación según la model card; la procedencia se documenta mediante un manifiesto y checksum archivados.
- No se documentan idiomas ni capacidades de texto; no debe utilizarse como modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/mayaku-n-det-320-htp
- Modelo base (build de 640): https://huggingface.co/anan19990108/mayaku-n-det-htp
- Zoo de modelos Datamarkin Mayaku: https://github.com/emrahnazif/mayaku#models
- Resultados completos de evaluación: https://huggingface.co/anan19990108/mayaku-n-det-320-htp/blob/eafc862d4f45c9d9de9eb7a95747c3b163e0b260/evaluation/results.json
- README detallado con configuración: https://huggingface.co/anan19990108/mayaku-n-det-320-htp/blob/eafc862d4f45c9d9de9eb7a95747c3b163e0b260/README.md
- Ejemplo Linux INT8: https://huggingface.co/anan19990108/mayaku-n-det-320-htp/blob/main/examples/LINUX_INT8.md
- Ejemplo Android: https://huggingface.co/anan19990108/mayaku-n-det-320-htp/blob/main/examples/ANDROID.md
- Configuración de entrada/salida: https://huggingface.co/anan19990108/mayaku-n-det-320-htp/blob/main/config.json
- Licencia: https://huggingface.co/anan19990108/mayaku-n-det-320-htp/blob/main/LICENSE
