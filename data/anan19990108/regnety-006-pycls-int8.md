# anan19990108/regnety-006-pycls-int8

## Resumen

regnety-006-pycls-int8 es una versión cuantizada a 8 bits del modelo de clasificación de imágenes timm/regnety_006.pycls_in1k, publicado por el usuario anan19990108. El modelo original emplea la arquitectura RegNetY, una familia de redes neuronales convolucionales diseñada mediante búsqueda sistemática de configuraciones de diseño (design space exploration) y entrenada sobre ImageNet-1k. Esta variante INT8 mantiene la tarea original: clasificar un recorte RGB de 224x224 píxeles en una de las 1.000 clases de ImageNet.

La relevancia de esta ficha no reside en el modelo en sí, sino en el empaquetado para despliegue en hardware de borde. El autor distribuye tres artefactos cuantizados (ONNX, TFLite y un contexto QNN nativo para el acelerador HTP de Qualcomm) con el objetivo declarado de reducir la latencia de inferencia en el SoC QCS8550. Según la model card, se reportan reducciones de latencia p95 de entre el 20% y el 27% frente a una referencia reconstruida con la cuantización W8A8 por defecto de Qualcomm AI Hub.

Se trata de un modelo pequeño (RegNetY-006, del orden de 2-3 millones de parámetros en su versión original, aunque el dato exacto no se especifica en la información disponible), orientado a clasificación de imágenes de propósito general y con licencia MIT. No es un modelo de lenguaje ni soporta generación de texto, tool calling ni razonamiento multi-paso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RegNetY (red neuronal convolucional) |
| Parámetros totales | no disponible (modelo base RegNetY-006 de timm; cifra exacta no especificada) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 224x224) |
| Tipos de cuantización | INT8 (pesos y activaciones de 8 bits, W8A8) |
| Idiomas soportados | no disponible (no es un modelo lingüístico; las etiquetas de clase están en inglés) |
| Licencia | MIT |
| Formato de pesos | ONNX, TFLite, QNN context (context.bin para HTP) |

## Arquitectura y entrenamiento

El modelo base es RegNetY-006, una CNN de la familia RegNet propuesta por Facebook AI Research. RegNetY se caracteriza por parametrizar el diseño de la red mediante un conjunto reducido de variables (anchura, profundidad, grupos) y por incorporar capas de squeeze-and-excitation (el sufijo "Y" indica el uso de estas capas). El checkpoint original, timm/regnety_006.pycls_in1k, fue entrenado sobre ImageNet-1k con la receta de entrenamiento de la librería timm, que incluye aumentos de datos y optimización con SGD o similar (los detalles exactos de la receta no se recogen en la información disponible).

La variante INT8 aplica cuantización post-entrenamiento (PTQ) con calibración sobre un conjunto de 400 imágenes, según se menciona en la sección de latencia. El autor indica que los tres artefactos (ONNX, TFLite y QNN nativo) se ejecutaron de forma independiente en el acelerador HTP del QCS8550 y comparten el mismo preprocesamiento (recorte bilineal de 224 píxeles). El modelo incorpora la normalización internamente, de modo que la entrada son píxeles RGB en bruto: formato NCHW para ONNX y nativo, y NHWC con signo para TFLite. No se documenta el uso de RLHF, DPO ni técnicas de alineación, ya que no aplican a un clasificador de imágenes.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de recortes RGB de 224x224 píxeles.
- Salida de las cinco clases más probables con sus probabilidades cuantizadas, según los ejemplos de uso de la model card.
- Inferencia en CPU mediante ONNX Runtime y LiteRT (antes TensorFlow Lite).
- Inferencia acelerada en el HTP de Qualcomm (QCS8550) mediante el runtime QNN y el contexto nativo proporcionado.
- Normalización integrada en el grafo, lo que simplifica el preprocesamiento en producción.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No dispone de capacidades multilingües ni de modo de razonamiento (thinking mode).
- No soporta visión general más allá de la clasificación de imagen única (no hay detección, segmentación ni captioning).

## Casos de uso

- Clasificación de imágenes en dispositivos de borde con Qualcomm QCS8550: el contexto QNN nativo permite ejecutar la inferencia en el HTP con una latencia p95 de 2,28 ms (frente a 2,918 ms de la referencia), adecuado para aplicaciones embebidas con requisitos estrictos de tiempo real.
- Filtrado y etiquetado automático de imágenes en pipelines de datos: al ser un clasificador ImageNet ligero y cuantizado, puede preetiquetar grandes lotes de imágenes en CPU con ONNX Runtime antes de un procesamiento más costoso.
- Moderación de contenido preliminar en aplicaciones móviles: clasificación rápida de recortes de cámara para descartar o marcar categorías concretas antes de enviar la imagen a un servicio en la nube.
- Prototipado de visión en Linux aarch64: los ejemplos en Python 3.12 y el script run-native.sh permiten validar el flujo completo (decodificación JPEG, recorte, empaquetado, inferencia y Top-5) en el propio dispositivo de destino.
- Clasificación de imágenes en entornos con recursos limitados: el tamaño reducido del modelo y la cuantización INT8 permiten desplegarlo en dispositivos sin GPU dedicada, usando LiteRT en CPU.
- Benchmarking de cuantización: sirve como artefacto de referencia para comparar estrategias de cuantización W8A8 (Qualcomm AI Hub por defecto frente al empaquetado del autor) sobre el mismo checkpoint y conjunto de calibración.
- Integración en aplicaciones de accesibilidad o catalogación: etiquetado de fotos en bibliotecas locales o aplicaciones de gestión de imágenes sin conexión a internet.

## Benchmarks y rendimiento

La model card reporta precisión Top-1 y Top-5 sobre tres particiones de ImageNetV2, comparando FP32 con los tres artefactos INT8 (ONNX, TFLite y nativo, que obtienen resultados idénticos entre sí):

| Partición ImageNetV2 | Imágenes | FP32 Top-1 / Top-5 | INT8 Top-1 / Top-5 |
|---|---:|---|---|
| mf | 10.000 | 61,72% / 83,23% | 61,37% / 82,75% |
| disjoint | 3.902 | 69,53% / 90,93% | 68,96% / 90,47% |
| topimages-confirm | 3.869 | 79,43% / 95,27% | 79,35% / 95,12% |

La pérdida relativa de precisión se mantiene por debajo de 1 punto porcentual en todas las particiones. El autor advierte que el preprocesamiento difiere de los benchmarks del paper original, que se desconoce el solapamiento con el conjunto de preentrenamiento y que no se midió la validación completa de ImageNet-1k.

En cuanto a latencia, medida en QCS8550 HTP con Linux aarch64 y QAIRT 2.47.0.260601114230 (10 calentamientos y 500 imágenes por ejecución, mediana de cuatro valores p95):

| Runtime | Referencia p95 (ms) | Este modelo p95 (ms) | Reducción |
|---|---:|---:|---:|
| onnx | 1,435 | 1,046 | 27,1% |
| tflite | 1,208 | 0,962 | 20,4% |
| native | 2,918 | 2,280 | 21,9% |

La referencia se reconstruyó desde el mismo checkpoint con la cuantización W8A8 por defecto de Qualcomm AI Hub y un conjunto de calibración de 400 imágenes; no es un modelo publicado por Qualcomm. La comparación incluye el empaquetado en el tiempo medido en ambos casos.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; al ser un modelo de ~2-3 millones de parámetros cuantizado a INT8, el peso de los artefactos es de pocos megabytes (el repositorio completo ocupa 0,0 GB según Hugging Face, es decir, menos de 100 MB).
- GPU recomendadas: no se especifican; el modelo está orientado a CPU (ONNX Runtime, LiteRT) y al acelerador HTP de Qualcomm (QCS8550).
- Cabe en cualquier GPU de consumo e incluso en CPU y en SoC de borde; no requiere GPU dedicada.
- Opciones de despliegue: ONNX Runtime (CPU y QNN EP en Linux), LiteRT (CPU y delegado QNN en Linux), y runtime QNN nativo (qnn-net-run con libQnnHtp.so) en Linux aarch64.
- Latencia: p95 de 1,046 ms (ONNX), 0,962 ms (TFLite) y 2,280 ms (nativo) en QCS8550 HTP, incluyendo decodificación JPEG en memoria, recorte, empaquetado, inferencia y Top-5, excluyendo E/S de fichero, carga y creación de contexto.
- Throughput: no disponible de forma explícita, aunque las latencias sub-milisegundo en ONNX y TFLite en el HTP sugieren varios cientos de inferencias por segundo en ese hardware.
- Requisitos de software: Python 3.12 en host Linux; QAIRT 2.47.0.260601114230 para el contexto nativo; las librerías de runtime y DSP del objetivo se suministran por separado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| regnety-006-pycls-int8 (este) | no disponible (RegNetY-006) | Imagen 224x224 | 61,37% Top-1 en ImageNetV2 mf (INT8) | MIT | Hugging Face (ONNX, TFLite, QNN) |
| timm/regnety_006.pycls_in1k (base) | no disponible (RegNetY-006) | Imagen 224x224 | 61,72% Top-1 en ImageNetV2 mf (FP32) | MIT (según model card) | Hugging Face |
| Otras variantes RegNetY de timm (p. ej. regnety_016, regnety_032) | mayor número de parámetros | Imagen 224x224 | mayor precisión esperada, no disponible en la información | MIT/Apache según variante | Hugging Face (timm) |
| MobileNetV3 / EfficientNet-B0 cuantizados | del orden de 2-5 M | Imagen 224x224 | no disponible en la información | variable | Hugging Face, TensorFlow Hub |

La comparación con alternativas de la misma categoría (clasificadores ligeros cuantizados para borde) no puede completarse con datos de precisión y latencia porque la información proporcionada no incluye resultados de esos modelos en el mismo hardware y conjunto de evaluación. La ventaja diferencial de este artefacto es la disponibilidad de un contexto QNN nativo probado en QCS8550 con métricas de latencia publicadas.

## Limitaciones y advertencias

- Solo clasifica en las 1.000 clases de ImageNet; no reconoce categorías fuera de ese vocabulario y no ofrece detección, segmentación ni descripción textual.
- Riesgo de sesgo heredado del conjunto ImageNet-1k, que presenta desequilibrios de representación por clase, geografía y contexto cultural.
- El propio autor advierte que se desconoce el solapamiento entre el conjunto de evaluación (ImageNetV2) y los datos de preentrenamiento, por lo que las cifras de precisión podrían estar infladas.
- No se midió la validación completa de ImageNet-1k; las cifras reportadas corresponden solo a tres particiones de ImageNetV2.
- El preprocesamiento de evaluación difiere del usado en el paper y en los benchmarks del publicador original, lo que dificulta la comparación directa con otras publicaciones.
- La comparación de latencia se hace contra una referencia reconstruida por el autor, no contra un modelo publicado por Qualcomm, y el autor reconoce que compara artefactos con distintos presupuestos de optimización, no algoritmos de cuantización aislados.
- El contexto QNN nativo está probado únicamente en QCS8550 con Linux aarch64 y QAIRT 2.47.0.260601114230; no hay garantía de compatibilidad con otros SoC, versiones de runtime o plataformas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente.
- El modelo está pensado para uso comercial bajo licencia MIT, pero las licencias de los ejemplos y etiquetas se detallan en THIRD_PARTY_LICENSES.txt y deben revisarse por separado.
- No dispone de documentación sobre calibración más allá de las 400 imágenes mencionadas, ni sobre el impacto de la cuantización en clases minoritarias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/regnety-006-pycls-int8
- Modelo base (timm): https://huggingface.co/timm/regnety_006.pycls_in1k
- Checkpoint original (safetensors): https://huggingface.co/timm/regnety_006.pycls_in1k/resolve/19da2f91f8b56021ec9ea4060fc99cd4317e753a/model.safetensors
- README del modelo base (commit fijado): https://huggingface.co/timm/regnety_006.pycls_in1k/blob/19da2f91f8b56021ec9ea4060fc99cd4317e753a/README.md
- Licencia MIT del modelo: https://huggingface.co/anan19990108/regnety-006-pycls-int8/blob/main/LICENSE
- Atribución: https://huggingface.co/anan19990108/regnety-006-pycls-int8/blob/main/NOTICE
- Licencias de ejemplos y etiquetas: https://huggingface.co/anan19990108/regnety-006-pycls-int8/blob/main/THIRD_PARTY_LICENSES.txt
- Sumas de verificación: https://huggingface.co/anan19990108/regnety-006-pycls-int8/blob/main/SHA256SUMS
- Contrato de tensores: https://huggingface.co/anan19990108/regnety-006-pycls-int8/blob/main/config.json
- Etiquetas: https://huggingface.co/anan19990108/regnety-006-pycls-int8/blob/main/assets/labels.json
- Detalles de evaluación: https://huggingface.co/anan19990108/regnety-006-pycls-int8/blob/main/evaluation/results.json
