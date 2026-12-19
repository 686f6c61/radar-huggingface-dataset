# arianaz/parking-vehicle-orientation

## Resumen

`arianaz/parking-vehicle-orientation` es un modelo de detección de objetos basado en la familia YOLO26 de Ultralytics, especializado en determinar la orientación de vehículos en imágenes de vigilancia de aparcamientos. Concretamente, clasifica cada vehículo detectado como `front` (cabeza del vehículo hacia la cámara) o `rear` (parte trasera hacia la cámara), devolviendo el cuadro delimitador completo del vehículo junto con la etiqueta de clase. El modelo lo publica el usuario `arianaz` en Hugging Face y se distribuye en dos variantes: `yolo26n` (2,38 M de parámetros, 5,4 MB) y `yolo26s` (9,47 M de parámetros, 20,3 MB).

La relevancia de este modelo radica en su aplicación práctica en sistemas de gestión de aparcamientos y control de accesos, donde conocer la orientación de un vehículo permite inferir si está entrando o saliendo, validar lecturas de matrícula o detectar maniobras anómalas. Con mAP@50 de 0,958 y mAP@50-95 de 0,890 en la variante `yolo26n`, y un rendimiento de aproximadamente 140 FPS en una RTX 3090 a resolución 960×960, está diseñado para despliegue en tiempo real sobre hardware de gama media.

El modelo se entrenó con un conjunto de datos privado de 140 imágenes de vigilancia de un único aparcamiento (898 cajas anotadas) y se publica bajo licencia AGPL-3.0, lo que impone obligaciones de copyleft en caso de uso comercial o distribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (Ultralytics), detector de objetos de una etapa |
| Parametros totales | 2,38 M (`yolo26n`) / 9,47 M (`yolo26s`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | No disponible (se distribuye en FP32/AMP; exportación ONNX incluida para `yolo26n`) |
| Idiomas soportados | `zh`, `en` (etiquetas de documentación; las clases son `front` y `rear`) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`) y ONNX (`best.onnx`, solo `yolo26n`, entrada 960×960) |
| Tarea | Detección de objetos (2 clases: `0 = front`, `1 = rear`) |
| Resolución de entrada recomendada | 960×960 |
| Cómputo (GFLOPs) | `yolo26n`: 5,3 (@640) / 12,3 (@960); `yolo26s`: 20,8 (@640) / 47,4 (@960) |
| Framework | Ultralytics 8.4.161 |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26 de Ultralytics, un detector de objetos de una etapa basado en redes convolucionales con extracción de características multi-escala. A diferencia de versiones anteriores de YOLO, YOLO26 utiliza una función de pérdida `l1_loss` en lugar de DFL (Distribution Focal Loss). Se ofrecen dos variantes de escala: `yolo26n` (nano) y `yolo26s` (small), ambas inicializadas desde los pesos preentrenados `yolo26n.pt` y `yolo26s.pt` respectivamente.

El entrenamiento se realizó sobre un conjunto de datos privado de 140 imágenes de vigilancia de aparcamientos a 1920×1080, con 898 cajas anotadas (558 `front` y 340 `rear`). La partición fue temporal: 112 imágenes para entrenamiento (722 cajas) y 28 para validación (176 cajas), evitando fugas entre fotogramas adyacentes. Ambos modelos se entrenaron durante 100 épocas con batch 16, paciencia 30, optimizador automático, tasa de aprendizaje inicial 0,01, `close_mosaic=10`, semilla 0 y precisión AMP sobre una NVIDIA RTX 3090. El mejor checkpoint de `yolo26n` se guardó en la época 85 y el de `yolo26s` en la época 82, según el criterio de fitness de Ultralytics (mAP50-95).

## Capacidades

- Detección de vehículos en imágenes de vigilancia con cuadro delimitador completo y clasificación de orientación (`front` / `rear`).
- Inferencia en tiempo real: aproximadamente 7 ms por imagen en RTX 3090 a 960×960 (2,5 ms preprocesado, 3,5 ms inferencia, 1,0 ms postprocesado), lo que equivale a unos 140 FPS.
- Exportación a ONNX para despliegue con `onnxruntime` u otros runtimes (disponible para la variante `yolo26n`, entrada 960×960).
- Compatibilidad con el ecosistema Ultralytics: carga mediante `YOLO(...)`, predicción por línea de comandos (`yolo predict`) y acceso programático a cajas, clases y confianzas.
- No dispone de capacidades de generación de texto, razonamiento, tool calling, agentes ni procesamiento de lenguaje natural; es exclusivamente un modelo de visión por computador.
- No soporta visión multimodal ni audio; su única modalidad de entrada es imagen RGB.

## Casos de uso

- Control de accesos en aparcamientos: el modelo determina si un vehículo muestra la parte delantera o trasera en el plano de la cámara, lo que permite inferir la dirección de circulación (entrada o salida) y activar barreras o registrar eventos en un sistema de gestión.
- Validación de lecturas de matrícula: al conocer la orientación del vehículo, un pipeline OCR puede seleccionar el recorte correcto (parachoques delantero o trasero) y mejorar la tasa de acierto en la lectura de placas.
- Detección de maniobras anómalas: en combinación con seguimiento multi-objeto, la secuencia de orientaciones permite identificar vehículos que circulan en sentido contrario o realizan maniobras no permitidas dentro del aparcamiento.
- Auditoría de ocupación y flujos: el modelo permite contar vehículos por orientación en cada zona del aparcamiento, generando estadísticas de flujo de entrada y salida por franjas horarias.
- Integración en sistemas de videovigilancia existentes: al ser un modelo Ultralytics exportable a ONNX, puede desplegarse sobre cámaras IP con procesamiento en el borde (edge) o en servidores con GPU de gama media, sin requerir infraestructura de alto coste.
- Análisis forense de grabaciones: procesamiento por lotes de vídeos archivados para reconstruir la orientación de vehículos en incidentes (por ejemplo, colisiones o robos) y facilitar la revisión posterior.
- Prototipado de sistemas de aparcamiento inteligente: la variante `yolo26n` (5,4 MB, 140 FPS) permite iterar rápidamente en entornos de desarrollo con una única GPU consumer antes de escalar a la variante `yolo26s` si se requiere mayor precisión.

## Benchmarks y rendimiento

| Modelo | Parámetros | Tamaño pesos | Mejor época | Precision | Recall | mAP@50 | mAP@50-95 | mAP@50 / mAP@50-95 (época 100) |
|---|---|---|---|---|---|---|---|---|
| `yolo26n` | 2,38 M | 5,4 MB (ONNX 9,6 MB) | 85 | 0,938 | 0,937 | 0,958 | 0,890 | 0,937 / 0,868 |
| `yolo26s` | 9,47 M | 20,3 MB | 82 | 0,915 | 0,896 | 0,957 | 0,895 | 0,946 / 0,875 |

Métricas por clase de `yolo26n` (revalidación con los pesos subidos, RTX 3090, `imgsz=960`, Ultralytics 8.4.161):

| Clase | Instancias | Precision | Recall | mAP@50 | mAP@50-95 |
|---|---|---|---|---|---|
| all | 176 | 0,938 | 0,937 | 0,959 | 0,890 |
| front | 120 | 0,962 | 0,933 | 0,976 | 0,917 |
| rear | 56 | 0,913 | 0,940 | 0,941 | 0,863 |

Velocidad de inferencia de `yolo26n` en RTX 3090 a `imgsz=960`: 2,5 ms de preprocesado, 3,5 ms de inferencia y 1,0 ms de postprocesado, aproximadamente 7 ms por imagen (unos 140 FPS). La velocidad de `yolo26s` no se midió por separado. No se han publicado resultados de benchmarks frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la documentación; por el tamaño de los pesos (5,4 MB y 20,3 MB) y la resolución de entrada 960×960, el consumo es reducido y cabe holgadamente en GPUs consumer.
- GPU recomendadas: el autor reporta entrenamiento y validación en NVIDIA RTX 3090; por el tamaño del modelo es razonable esperar buen rendimiento en RTX 3060, RTX 4070, RTX 4090, A100 o H100, aunque no se han publicado mediciones en esas tarjetas.
- Cabe en GPU consumer: sí, ambas variantes. La variante `yolo26n` es especialmente adecuada para GPUs de gama media y para despliegue en el borde.
- Opciones de despliegue: Ultralytics (carga directa de `best.pt`), `onnxruntime` u otros runtimes ONNX (para `yolo26n/best.onnx`), y por línea de comandos con `yolo predict`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de visión de este tipo.
- Latencia y throughput: aproximadamente 7 ms por imagen y unos 140 FPS en RTX 3090 a 960×960 para `yolo26n`. Para `yolo26s` no se ha medido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `arianaz/parking-vehicle-orientation` (`yolo26n`) | 2,38 M | Imagen 960×960 | mAP@50 0,958; mAP@50-95 0,890 | AGPL-3.0 | Hugging Face (repo público) |
| `arianaz/parking-vehicle-orientation` (`yolo26s`) | 9,47 M | Imagen 960×960 | mAP@50 0,957; mAP@50-95 0,895 | AGPL-3.0 | Hugging Face (repo público) |
| YOLOv8n / YOLOv8s (Ultralytics) | ~3,2 M / ~11,2 M | Imagen configurable | No comparable directamente (clases COCO, no específicas de orientación) | AGPL-3.0 | Ultralytics / Hugging Face |
| YOLO11n / YOLO11s (Ultralytics) | ~2,6 M / ~9,4 M | Imagen configurable | No comparable directamente (clases COCO) | AGPL-3.0 | Ultralytics / Hugging Face |

La comparación con modelos genéricos de detección (YOLOv8, YOLO11) no es directa porque estos están entrenados sobre COCO y no incluyen la clase de orientación de vehículo; requerirían un ajuste fino adicional sobre un dataset similar para igualar la tarea. No se dispone de otros modelos públicos específicos de orientación de vehículos en aparcamientos en la información proporcionada.

## Limitaciones y advertencias

- Escenario único: los datos provienen de un solo aparcamiento y no se ha validado la generalización a otras ubicaciones, ángulos de cámara o condiciones de iluminación.
- Conjunto de datos pequeño: solo 140 imágenes, lo que provoca fluctuaciones en las métricas de validación; se recomienda recopilar datos del escenario objetivo antes de desplegar en producción.
- Comparación entre variantes: las métricas de `yolo26n` y `yolo26s` provienen de dos entrenamientos independientes sobre el mismo conjunto de validación, sin múltiples semillas ni validación cruzada; las diferencias de décimas de punto no deben sobreinterpretarse.
- Definición de orientación: `front` y `rear` describen la parte visible del vehículo en la imagen, no la dirección de movimiento; la interpretación de entrada o salida depende del contexto de la cámara.
- Resolución: reducir la entrada a 640×640 provoca una caída notable de precisión, ya que los vehículos lejanos ocupan pocos píxeles en imágenes de 1920×1080.
- Licencia AGPL-3.0: impone obligaciones de copyleft; el uso comercial o la distribución de software derivado requiere liberar el código fuente bajo la misma licencia, lo que puede ser restrictivo para productos propietarios.
- Riesgo de alucinación: como todo detector, puede producir falsos positivos en objetos con apariencia similar a vehículos o en condiciones de oclusión; no se han publicado tasas de error específicas.
- Sesgos: al entrenarse sobre un único aparcamiento, el modelo puede estar sesgado hacia tipos de vehículo, colores, disposición de plazas y condiciones de iluminación presentes en ese escenario.
- No se incluyen imágenes reales, vídeos ni anotaciones en el repositorio por motivos de privacidad; solo se publican métricas agregadas y matrices de confusión.

## Enlaces

- Hugging Face: https://huggingface.co/arianaz/parking-vehicle-orientation
- Documentación de Ultralytics YOLO: https://docs.ultralytics.com/
- Repositorio de Ultralytics: https://github.com/ultralytics/ultralytics
- Licencia AGPL-3.0: https://www.gnu.org/licenses/agpl-3.0.html
