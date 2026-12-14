# anan19990108/yolov8m-cls-int8

## Resumen

YOLOv8m-cls-int8 es un paquete de artefactos de inferencia cuantizados a INT8 del checkpoint oficial de clasificación YOLOv8m de Ultralytics. No es un modelo de lenguaje ni un detector de objetos: es un clasificador de imágenes que predice las 1.000 clases de ImageNet a partir de un recorte RGB de 224 × 224 píxeles. El autor, anan19990108, publica tres artefactos equivalentes: un modelo ONNX (16,56 MiB), un modelo TFLite (16,57 MiB) y un contexto compilado para el backend HTP de Qualcomm (16,56 MiB) destinado a SoCs Qualcomm en Linux AArch64.

El interés del paquete reside en su enfoque de despliegue en el borde: cuantización post-entrenamiento (PTQ) con calibración determinista, verificación de precisión frente a FP32 sobre subconjuntos disjuntos de ImageNetV2 y mediciones de latencia comparadas contra un flujo de trabajo de referencia de Qualcomm. La licencia AGPL-3.0, heredada de Ultralytics, condiciona su uso comercial.

El modelo es relevante para quienes necesitan clasificación de imágenes de baja latencia en hardware Qualcomm (móvil, IoT, edge) con una pérdida de precisión inferior a un punto porcentual respecto a FP32, y con artefactos listos para ONNX Runtime QNN EP, LiteRT/TFLite QNN delegate o QNN nativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8m de clasificación (CNN, backbone YOLOv8 con cabeza de clasificación) |
| Parametros totales | no disponible (el checkpoint YOLOv8m-cls de Ultralytics ronda los 16 M, pero el dato no se declara en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224 × 224 RGB) |
| Tipos de cuantizacion | INT8 (PTQ con calibración determinista); FP32 como referencia |
| Idiomas soportados | no aplica (clasificación de imágenes, etiquetas en inglés de ImageNet) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX, TFLite, contexto QNN compilado (context.bin) |

## Arquitectura y entrenamiento

El modelo subyacente es el checkpoint oficial `yolov8m-cls.pt` de Ultralytics (release v8.4.0), una red convolucional de la familia YOLOv8 configurada para clasificación de imágenes en lugar de detección. La entrada es un recorte RGB de 224 × 224 y la salida es una distribución de probabilidad sobre las 1.000 clases de ImageNet. El paquete no reentrena el modelo: parte del checkpoint original y aplica transformaciones de grafo y un flujo de cuantización PTQ con receta de calibración determinista, documentado en `examples/rebuild/README.md`.

La cuantización se validó comparando FP32 contra cada runtime INT8 (ONNX, TFLite y nativo) sobre tres distribuciones de ImageNetV2: MatchedFrequency (10.000 imágenes), Threshold0.7 (3.902 imágenes, subconjunto disjunto) y TopImages (3.869 imágenes, confirmación final disjunta). Los hashes del checkpoint están en `config.json`, y `evaluation/results.json` incluye auditorías de precisión y sumas de comprobación de los artefactos. La card advierte que se desconoce el solapamiento con el conjunto de entrenamiento y que estas mediciones no sustituyen al benchmark oficial de validación de ImageNet.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de recortes RGB de 224 × 224.
- Inferencia INT8 en tres runtimes: ONNX Runtime QNN EP, LiteRT/TFLite QNN delegate y QNN nativo (contexto compilado para HTP).
- Predicción completa de las 1.000 clases en todos los runtimes (no se recorta el espacio de etiquetas).
- Ejemplo en Python que imprime las cinco etiquetas con mayor puntuación y sus probabilidades.
- Utilidades para escribir entrada nativa (`rgb.raw`) y leer puntuaciones nativas (`scores_native.raw`).
- No soporta tool calling, agentes, razonamiento multi-paso, texto, audio ni visión general más allá de clasificación.
- No hay capacidades multilingües: las etiquetas son las clases estándar de ImageNet en inglés.

## Casos de uso

- Clasificación en el borde sobre SoCs Qualcomm: el contexto compilado para HTP (SoC ID 603, QAIRT 2.47.0) permite ejecutar la inferencia en el acelerador neural del dispositivo con latencias p95 de 1,1 a 2,6 ms por imagen, adecuado para aplicaciones móviles e IoT.
- Preprocesado en pipelines de visión: usar el clasificador para etiquetar recortes antes de un detector o de un sistema de búsqueda; la salida de 1.000 clases sirve como señal auxiliar de bajo coste.
- Moderación y filtrado de contenido visual: clasificación rápida de imágenes subidas por usuarios para descartar o marcar categorías concretas antes de un análisis más costoso.
- Automatización de etiquetado de datasets: el modelo INT8 puede preetiquetar grandes colecciones de imágenes en CPU o en acelerador, con una pérdida de precisión inferior al 1 % respecto a FP32.
- Despliegue en dispositivos sin GPU dedicada: las variantes ONNX y TFLite corren en CPU (el ejemplo de Python funciona en CPU) y permiten clasificación en entornos con recursos limitados.
- Verificación de pipelines de cuantización: el paquete incluye receta de reconstrucción, hashes y resultados de evaluación, por lo que sirve como referencia reproducible para validar flujos PTQ propios en hardware Qualcomm.
- Prototipado de aplicaciones de realidad aumentada o cámaras inteligentes: la latencia de milisegundos permite clasificar fotogramas en tiempo real en el dispositivo sin enviar datos a la nube.

## Benchmarks y rendimiento

Precisión Top-1 / Top-5 sobre recortes RGB idénticos (medido el 2026-12-10):

| Evaluación | Imágenes | FP32 | ONNX | TFLite | Nativo |
|---|---:|---:|---:|---:|---:|
| ImageNetV2 MatchedFrequency | 10000 | 65,05 % / 85,68 % | 64,62 % / 84,85 % | 64,80 % / 84,87 % | 64,62 % / 84,85 % |
| ImageNetV2 Threshold0.7 (subconjunto disjunto) | 3902 | 73,65 % / 92,62 % | 73,35 % / 91,82 % | 73,53 % / 91,98 % | 73,35 % / 91,82 % |
| ImageNetV2 TopImages (confirmación final disjunta) | 3869 | 82,32 % / 97,05 % | 82,27 % / 96,77 % | 82,32 % / 96,77 % | 82,27 % / 96,77 % |

Latencia Linux (JPEG a top-5, p95, mismas condiciones de placa, entrada 224 × 224 y afinidad de CPU; orden ABBABAAB, diez calentamientos y 500 imágenes por ejecución; mediana de cuatro mediciones p95):

| Runtime | p95 | Referencia p95 | Reducción |
|---|---:|---:|---:|
| ONNX QNN EP | 1,305 ms | 1,468 ms | 11,10 % |
| TFLite QNN delegate | 1,117 ms | 1,174 ms | 4,78 % |
| QNN nativo | 2,612 ms | 2,972 ms | 12,14 % |

La referencia es el mismo checkpoint cuantizado con el flujo PTQ por defecto de Qualcomm (train400), reconstruido para la comparación; no es un modelo descargado de Qualcomm. El tiempo incluye decodificación JPEG en memoria, redimensionado/recorte, empaquetado, inferencia en HTP y ranking; excluye lecturas de fichero e inicialización. La aritmética neuronal corre en HTP y el preprocesado JPEG y el ranking en el host. No se midieron consumo, temperatura ni memoria.

## Requisitos de hardware

- VRAM: no aplica; el modelo es de 16,56 MiB por artefacto y está pensado para inferencia en CPU o en el acelerador HTP de Qualcomm, no en GPU.
- GPU recomendadas: no se documentan; el paquete no está orientado a GPU.
- Consumer GPU: no aplica; no se proporcionan artefactos CUDA ni TensorRT.
- CPU: el ejemplo de Python con ONNX y TFLite corre en CPU (Python 3.12).
- Acelerador Qualcomm: contexto nativo probado en QTI Linux AArch64, Qualcomm SoC ID 603, QAIRT 2.47.0.
- Despliegue: ONNX Runtime con QNN EP, LiteRT/TFLite con QNN delegate y QNN nativo; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este modelo).
- Latencia: p95 de 1,117 a 2,612 ms por imagen según runtime en el hardware Qualcomm indicado; throughput no declarado.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv8m-cls-int8 (este) | no disponible | 224 × 224 RGB | Top-1 64,62–82,32 % según distribución ImageNetV2 | AGPL-3.0 | ONNX, TFLite, QNN |
| YOLOv8m-cls (Ultralytics, FP32) | no disponible | 224 × 224 RGB | Referencia FP32 de la propia card | AGPL-3.0 | PyTorch (.pt) |
| Checkpoint PTQ por defecto de Qualcomm (train400) | no disponible | 224 × 224 RGB | Referencia de latencia de la card | no disponible | no disponible |

No se dispone de datos de benchmarks de otros clasificadores comparables en la información proporcionada, por lo que la comparación se limita al checkpoint FP32 de origen y a la referencia de cuantización de Qualcomm.

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso comercial en servicios en red exige cumplir las obligaciones de la AGPL; Ultralytics ofrece licencias comerciales alternativas.
- Solo clasificación de imágenes: no detecta objetos, no segmenta, no procesa texto ni audio.
- Entrada fija de 224 × 224 RGB; el rendimiento fuera de esa distribución (resoluciones, dominios distintos de ImageNet) no está evaluado.
- La card advierte que se desconoce el solapamiento entre los subconjuntos de evaluación y el conjunto de entrenamiento, y que las mediciones no sustituyen al benchmark oficial de validación de ImageNet.
- Los benchmarks se realizaron sobre ImageNetV2 y subconjuntos disjuntos, no sobre el conjunto de validación estándar.
- Riesgo de sesgo heredado del checkpoint de Ultralytics y de las clases de ImageNet; no se documentan análisis de sesgo.
- La latencia se midió en un hardware Qualcomm concreto (SoC ID 603, QAIRT 2.47.0); no es extrapolable a otras plataformas.
- No se midieron consumo energético, temperatura ni uso de memoria.
- El contexto nativo solo es válido para la plataforma y versión de QAIRT indicadas.
- El paquete tiene 29 descargas y 0 likes; no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/yolov8m-cls-int8
- ONNX: https://huggingface.co/anan19990108/yolov8m-cls-int8/resolve/main/onnx/model.onnx?download=true
- TFLite: https://huggingface.co/anan19990108/yolov8m-cls-int8/resolve/main/tflite/model.tflite?download=true
- Contexto QNN: https://huggingface.co/anan19990108/yolov8m-cls-int8/resolve/main/qnn/linux-aarch64-htp/context.bin?download=true
- Checkpoint oficial de origen: https://github.com/ultralytics/assets/releases/download/v8.4.0/yolov8m-cls.pt
- Licencia Ultralytics: https://www.ultralytics.com/license
