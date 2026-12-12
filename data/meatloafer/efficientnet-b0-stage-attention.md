# meatloafer/efficientnet-b0-stage-attention

## Resumen

EfficientNet-B0 Stage Attention es un conjunto de checkpoints y módulos de construcción de modelos publicados por el autor Michael Schroeder (usuario meatloafer) como material de referencia del artículo "Where Global Context and Weight Sharing Work in Compact Vision Backbones". No es un modelo de lenguaje, sino una familia de variantes estructurales sobre el backbone convolucional EfficientNet-B0 para clasificación de imágenes, evaluadas sobre el split completo de validación de ImageNet-1k (50.000 imágenes).

El trabajo explora dos modificaciones complementarias: por un lado, la inserción de adaptadores de self-attention con compuertas inicializadas a cero en tres escalas semánticas (P3, P4 y P5), preservando el tronco MBConv completo; por otro, el atado recurrente de pesos en el bloque Stage 6 mediante un ciclo alterno de dos plantillas ([B1, A, B, A]). Ambas intervenciones buscan mejorar la relación entre rendimiento y coste paramétrico en backbones de visión compactos.

La relevancia del modelo es fundamentalmente metodológica: cuantifica con controles bit a bit cuánto aporta la atención global en cada nivel de profundidad y cuánto se puede comprimir un backbone mediante weight sharing sin colapsar la precisión. El modelo se distribuye en formato Keras/TensorFlow (.h5) con licencia Apache 2.0 y un tamaño de repositorio de 0,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B0 (MBConv) con adaptadores Pre-LN de self-attention y compuertas cero en P3/P4/P5; variante con weight sharing alterno en Stage 6 |
| Parametros totales | 6,27 M (Sparse Stage Attention standalone/matched); 5,33 M (Plain-B0 control); 4,75 M (Stage-6 alternating sharing); 3,86 M (Stages 4-6 single-template) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224x224 píxeles) |
| Tipos de cuantizacion | no disponible en esta ficha; el artículo complementario arXiv:2611.23445 estudia cuantización sub-4-bit y recuperación con precisión mixta |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | Keras HDF5 (.weights.h5), con manifiestos SHA-256 de verificación |

## Arquitectura y entrenamiento

La arquitectura parte del tronco MBConv completo de EfficientNet-B0 y añade tres adaptadores de self-attention residual Pre-LN con compuertas inicializadas a cero: en P3 (28x28, 40 canales) usa MHSA con ventanas no solapadas de 7x7; en P4 (14x14, 112 canales) y P5 (7x7, 320 canales) usa MHSA global. La actividad aprendida de las compuertas crece de forma monótona con la profundidad semántica (27,2% en P3, 45,4% en P4 y 66,3% en P5, medido como RMS relativo de actualización sobre entrada). La segunda modificación ata los bloques invertidos repetidos de Stage 6 a un ciclo alterno de dos plantillas [B1, A, B, A], donde el bloque 4 reutiliza los pesos convolucionales y SE del bloque 2 pero conserva estadísticas BatchNorm específicas de cada paso, lo que añade solo 1.536 parámetros (<0,03% del modelo).

El entrenamiento se realizó bajo un protocolo controlado de 88 épocas con ReLU6 y SGD, consumiendo lotes de imágenes sin estado idénticos bit a bit desde el mismo backbone inicial, lo que permite aislar el efecto estructural de cada intervención. La variante de weight sharing se evalúa mediante una continuación de una sola época (5.004 pasos). No se detalla en la información disponible la composición exacta del dataset de entrenamiento más allá de ImageNet-1k, ni si hubo fases de ajuste adicionales.

## Capacidades

- Clasificación de imágenes a 224x224 sobre las 1.000 clases de ImageNet-1k.
- Extracción de características multiescala en tres niveles semánticos (P3, P4, P5) gracias a los adaptadores de atención.
- Atención global en las escalas profundas (P4 y P5) y atención ventaneada local en P3, lo que combina contexto local y global.
- Reducción del número de parámetros mediante weight sharing alterno en Stage 6 (-10,9%) o en Stages 4-6 (-27,6%).
- Compatibilidad con Keras/TensorFlow para construcción del modelo y carga de pesos.
- Verificación de integridad de pesos mediante manifiestos SHA-256.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un backbone de visión puro.

## Casos de uso

- Clasificación de imágenes en dispositivos con recursos limitados: los checkpoints de 4,75 M y 3,86 M parámetros permiten desplegar un clasificador de 1.000 clases en hardware embebido, a costa de una pérdida de precisión conocida y cuantificada (70,92% y 66,10% Top-1 respectivamente).
- Investigación en arquitecturas híbridas CNN-Transformer: los módulos de construcción permiten reproducir los adaptadores de atención y comparar su efecto con controles bit a bit, útil para estudiar dónde aporta contexto global en backbones compactos.
- Destilación y compresión de modelos: la variante con weight sharing sirve como referencia de hasta dónde se puede comprimir un backbone antes de que la precisión colapse, informando decisiones de diseño en pipelines de compresión.
- Prototipado rápido en Keras: al estar en formato .h5 y con builders de referencia, se puede integrar en flujos de experimentación con TensorFlow sin conversiones adicionales.
- Evaluación de robustez y calibración: el conjunto de checkpoints con y sin atención permite analizar el efecto de la atención en la confianza y los errores del clasificador sobre ImageNet-1k.
- Base para tareas downstream de visión (detección, segmentación) que requieran un backbone ligero con características multiescala P3/P4/P5, aunque no se han publicado resultados en esas tareas.
- Estudio de cuantización: combinado con el repositorio complementario de precisión mixta sub-4-bit, sirve para analizar la degradación de CNNs de visión bajo cuantización agresiva.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de validación completo de ImageNet-1k (50.000 imágenes, 224x224):

| Checkpoint / variante | Parámetros | Top-1 (%) | Top-5 (%) |
|---|---:|---:|---:|
| Sparse Stage Attention P3/P4/P5, standalone e88 | 6,27 M | 74,020 | 91,696 |
| Sparse Stage Attention P3/P4/P5, matched e86 | 6,27 M | 73,878 | 91,616 |
| Plain EfficientNet-B0, control matched e87 | 5,33 M | 72,924 | 91,030 |
| Stage-6 alternating weight sharing [B1, A, B, A], 1 época | 4,75 M | 70,916 | 89,940 |
| Stages 4-6 single-template sharing [B1, A, A, A], 1 época | 3,86 M | 66,104 | 86,992 |

La ventaja de Sparse Stage Attention sobre el control Plain-B0 es de +0,954 puntos porcentuales en el par matched (73,878% frente a 72,924%). El weight sharing alterno recupera +10,82 puntos en una época de continuación respecto a la variante single-template (70,92% frente a 66,10%). Ninguno de los resultados está verificado de forma independiente según el model-index.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para los checkpoints de 6,27 M parámetros en FP32 a 224x224; el peso de los ficheros oscila entre 29,84 MB y 48,44 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; funciona en GTX 1650, RTX 3060, RTX 4090, A100 y H100 sin problema.
- Cabe en GPU de consumo y en CPU: es un modelo de visión compacto apto para inferencia en CPU y en dispositivos de borde.
- Opciones de despliegue: Keras/TensorFlow nativo (formato .h5); no se documentan exportaciones a ONNX, TensorRT ni TFLite en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| EfficientNet-B0 Stage Attention (este) | 6,27 M | 224x224 | 74,02% (declarado) | Apache 2.0 | Hugging Face (Keras .h5) |
| Plain EfficientNet-B0 (control del autor) | 5,33 M | 224x224 | 72,92% (declarado) | Apache 2.0 | Incluido en el repo |
| EfficientNet-B0 original (referencia pública) | ~5,3 M | 224x224 | no disponible en esta ficha | Apache 2.0 | Keras Applications / TF Hub |
| MobileNetV3-Small | no disponible en esta ficha | 224x224 | no disponible en esta ficha | Apache 2.0 | Keras Applications |

La comparación con el EfficientNet-B0 original y con MobileNetV3 no puede completarse con datos verificados en la información proporcionada; los resultados del autor no están verificados de forma independiente.

## Limitaciones y advertencias

- Modelo de visión puro: no procesa texto, no soporta tool calling ni agentes; no debe evaluarse como modelo de lenguaje.
- Resultados no verificados: el model-index marca los benchmarks como no verificados y proceden únicamente del autor.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin validación de la comunidad.
- El protocolo de entrenamiento es de 88 épocas con SGD/ReLU6, inferior en duración a los entrenamientos estándar de EfficientNet; las cifras no son directamente comparables con resultados de referencia de ImageNet entrenados a 350 épocas o más.
- La variante de weight sharing en Stages 4-6 pierde más de 6 puntos de Top-1 (66,10%), lo que la hace inadecuada para producción si la precisión es crítica.
- Riesgo de sesgo y alucinación: al ser un clasificador de imágenes, hereda los sesgos de ImageNet-1k en cuanto a representación de clases y contextos; no genera texto, por lo que el riesgo de alucinación textual no aplica.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene verificar los manifiestos SHA-256 antes de usar los pesos.
- No se documentan limitaciones de idioma porque el modelo no tiene componente lingüístico.
- El artículo asociado (arXiv:2611.23446) y el estudio complementario (arXiv:2611.23445) deben consultarse para entender el alcance exacto de las conclusiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/meatloafer/efficientnet-b0-stage-attention
- Artículo principal: https://arxiv.org/abs/2611.23446
- PDF del artículo principal: https://arxiv.org/pdf/2611.23446
- Artículo complementario sobre cuantización: https://arxiv.org/abs/2611.23445
- Repositorio complementario de precisión mixta sub-4-bit: https://huggingface.co/meatloafer/efficientnet-b0-sub4bit-mixed-precision
