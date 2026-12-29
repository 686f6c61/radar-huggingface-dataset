# Lucasgitguy-co/hsemotion-onnx

## Resumen

HSEmotion ONNX es un repositorio de réplica que distribuye en formato ONNX dos modelos de reconocimiento de expresiones faciales desarrollados originalmente por Andrey Savchenko en el proyecto `av-savchenko/face-emotion-recognition`. El autor de este repositorio (Lucasgitguy-co) no ha entrenado los modelos: los ha copiado sin cambios desde el commit `8de2d59` del repositorio fuente y los ha renombrado como `hsemotion_b2_7.onnx` (7 clases, entrada 260×260) y `hsemotion_b0_8.onnx` (8 clases, entrada 224×224).

El modelo resuelve la tarea de clasificación de expresiones faciales en imágenes: recibe un recorte de rostro en RGB con normalización ImageNet y devuelve un logit por clase emocional (Angry, Disgust, Fear, Happy, Neutral, Sad, Surprise y, en la variante de 8 clases, Contempt). Es relevante para desarrolladores que necesitan inferencia ligera en CPU mediante `onnxruntime` sin dependencias de frameworks de deep learning pesados, y para pipelines de análisis de afecto que ya usen UniFace para detección y alineamiento facial.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0.0 GB reportado, por lo que su adopción es aún inexistente. Los idiomas soportados no están disponibles (la tarea es visual, no textual).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional tipo EfficientNet (según la nomenclatura `enet_b0` / `enet_b2` del repositorio fuente); no se detalla en la model card |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible; se distribuyen pesos ONNX en precisión original (float32 según el ejemplo de uso) |
| Idiomas soportados | no disponible (tarea de clasificación de imágenes) |
| Licencia | Apache-2.0 (repo fuente); los modelos se entrenaron con AffectNet, que tiene sus propios términos |
| Formato de pesos | ONNX (`hsemotion_b2_7.onnx`, `hsemotion_b0_8.onnx`) |

Datos adicionales por fichero:

| Fichero | Nombre original | Clases | Entrada | SHA-256 |
|---|---|---|---|---|
| `hsemotion_b2_7.onnx` | `enet_b2_7.onnx` | 7 | 260×260 | `7863032d8c0c0bc259aa0dd7b8ebf6b607af454e7a0ea82be2b37767914ecd0f` |
| `hsemotion_b0_8.onnx` | `enet_b0_8_best_vgaf.onnx` | 8 | 224×224 | `fa07e841fd06c7a67ee651ea4e6e4a3a2bb5695f47b37a7da50492526f59c898` |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura; únicamente indica que los ficheros provienen de los modelos `enet_b2_7.onnx` y `enet_b0_8_best_vgaf.onnx` del repositorio `av-savchenko/face-emotion-recognition` (carpeta `models/affectnet_emotions/onnx`, commit `8de2d59`). La nomenclatura `enet_b0` y `enet_b2` corresponde a variantes EfficientNet-B0 y EfficientNet-B2, aunque este dato no se explicita en la información proporcionada. El pipeline declarado es `image-classification` y la librería `onnx`.

El entrenamiento se realizó sobre el dataset AffectNet, según se menciona en la sección de licencia de la model card. No se proporcionan datos sobre número de tokens (no aplica), composición del dataset, uso de RLHF/DPO ni innovaciones técnicas como decodificación especulativa o atención lineal. El autor del repositorio declara explícitamente que no ha entrenado los modelos y que los copia sin cambios.

## Capacidades

- Clasificación de expresiones faciales en imágenes: 7 clases (Angry, Disgust, Fear, Happy, Neutral, Sad, Surprise) en `hsemotion_b2_7.onnx` y 8 clases (con Contempt tras Angry) en `hsemotion_b0_8.onnx`.
- Entrada: recorte de rostro en RGB con normalización ImageNet (media `[0.485, 0.456, 0.406]`, desviación `[0.229, 0.224, 0.225]`), en layout NCHW.
- Salida: un logit por clase; la clase predicha es el `argmax`.
- Inferencia mediante `onnxruntime` en Python (ejemplo en la model card con OpenCV para lectura y redimensionado).
- Integración con UniFace mediante el pull request `yakhyo/uniface#205`, que aporta detección y alineamiento facial previos.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente ni multilingües: es un clasificador de visión.
- No se documentan capacidades especiales como modo thinking, visión adicional, audio ni decodificación especulativa.

## Casos de uso

- Análisis de afecto en investigación: el modelo permite etiquetar recortes de rostro en datasets propios con 7 u 8 categorías usando `onnxruntime` en CPU, sin necesidad de instalar PyTorch. Es adecuado porque el formato ONNX reduce la dependencia de frameworks y facilita la reproducibilidad.
- Pipelines de vídeo con detección facial previa: combinado con UniFace (detección, alineamiento y recorte), se puede aplicar frame a frame para obtener series temporales de expresión facial en grabaciones. La entrada de 224×224 o 260×260 mantiene el coste por frame bajo.
- Sistemas de interacción persona-máquina en tiempo real: en aplicaciones de escritorio o web que capturan webcam, el clasificador puede ejecutarse en CPU con `onnxruntime` y alimentar respuestas de la interfaz (por ejemplo, ajustar contenido según la expresión detectada). Es adecuado por su tamaño reducido y su formato portable.
- Moderación y análisis de contenido audiovisual: para marcar fotogramas con expresiones compatibles con contenido violento o angustioso, el modelo sirve como filtro previo de bajo coste antes de revisión humana. La variante de 8 clases añade la categoría Contempt, útil en análisis de interacciones.
- Control de calidad de datasets de imagen: al aplicar el clasificador a grandes lotes de recortes faciales, se pueden detectar etiquetas inconsistentes o rostros mal recortados antes de entrenar otros modelos. La salida de logits permite umbralizar la confianza.
- Evaluación comparativa de modelos de expresión facial: dado que la model card reporta precisión sobre FER2013 `PrivateTest` con etiquetas FER+, el modelo puede usarse como referencia base en experimentos que comparen arquitecturas o preprocesados de alineamiento.
- Análisis de experiencia de usuario en estudios con participantes: en sesiones grabadas, el clasificador permite cuantificar la distribución de expresiones por segmento temporal tras el alineamiento facial, siempre con las advertencias de fiabilidad indicadas.

## Benchmarks y rendimiento

Datos reportados en la model card sobre FER2013 `PrivateTest` con etiquetas mayoritarias de FER+ y rostros alineados con UniFace. La model card advierte que las imágenes de FER2013 son de 48×48 en escala de grises, por lo que las puntuaciones en fotos normales serán distintas.

| Modelo | Precision 7 clases (3.338 rostros) | Recall medio 7 clases | Precision 8 clases (3.364 rostros) |
|---|---|---|---|
| `hsemotion_b2_7` | 62.6% | 66.6% | no disponible |
| `hsemotion_b0_8` | 59.5% | 64.0% | 57.4% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; no aplican a un clasificador de visión.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Al tratarse de modelos EfficientNet-B0 y B2 en ONNX, el espacio de pesos es reducido, pero no se proporcionan cifras concretas de memoria.
- GPU recomendadas: no disponible; la model card demuestra el uso en CPU con `onnxruntime`.
- Cabe en GPU consumer: no se indica explícitamente, pero el ejemplo de inferencia con `onnxruntime` y una única imagen de 260×260 sugiere que puede ejecutarse en CPU y, por extensión, en cualquier GPU consumer compatible con ONNX Runtime.
- Opciones de despliegue: ONNX Runtime en Python (ejemplo incluido); el repositorio fuente y el pull request de UniFace son las rutas de integración documentadas. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se proporcionan en la información disponible datos de modelos comparables (por ejemplo, otras variantes de HSEmotion o clasificadores de expresión facial de la misma categoría) con parámetros, contexto, rendimiento, licencia y disponibilidad que permitan una comparativa rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hsemotion_b2_7` | no disponible | no aplica | 62.6% precisión 7 clases en FER2013 PrivateTest | Apache-2.0 (repo fuente); AffectNet con términos propios | ONNX en este repositorio |
| `hsemotion_b0_8` | no disponible | no aplica | 59.5% precisión 7 clases; 57.4% en 8 clases | Apache-2.0 (repo fuente); AffectNet con términos propios | ONNX en este repositorio |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los modelos predicen cómo parece una expresión, no lo que siente la persona, y según la propia model card «a menudo se equivocan».
- Las métricas reportadas (62.6% y 59.5% de precisión en 7 clases) son moderadas y se obtuvieron sobre FER2013 `PrivateTest` con rostros de 48×48 en escala de grises; el rendimiento en fotos reales de mayor resolución será distinto y no está cuantificado.
- Sesgos conocidos: no se documentan en la model card; el entrenamiento sobre AffectNet puede introducir sesgos demográficos y culturales no analizados en la información disponible.
- Limitaciones de contexto o idioma: no aplican por ser un modelo de visión; no se especifican limitaciones de resolución más allá de las entradas fijas de 224×224 y 260×260.
- Restricciones de licencia: el repositorio fuente es Apache-2.0, pero su README nombra solo el código al describir la licencia. Los modelos se entrenaron con AffectNet, que tiene sus propios términos; deben revisarse antes de un uso comercial.
- Este repositorio es una réplica sin cambios de modelos ajenos; el autor no ha entrenado ni validado los pesos más allá de copiarlos y renombrarlos.
- El repositorio tiene 0 descargas y 0 likes y un tamaño reportado de 0.0 GB, lo que puede indicar que los ficheros no están disponibles o que el repositorio está vacío en el momento de la consulta; conviene verificar la integridad con los SHA-256 indicados.
- Para producción, es necesario un paso previo de detección y alineamiento facial (por ejemplo, UniFace) y una umbralización de confianza sobre los logits; no se documentan calibraciones de probabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Lucasgitguy-co/hsemotion-onnx
- Repositorio fuente: https://github.com/av-savchenko/face-emotion-recognition
- Commit de origen: https://github.com/av-savchenko/face-emotion-recognition/tree/8de2d590c5d6174cd6c381848db64da54daff46f/models/affectnet_emotions/onnx
- Pull request de UniFace: https://github.com/yakhyo/uniface/pull/205
- Proyecto UniFace: https://github.com/yakhyo/uniface
- FER+: https://github.com/microsoft/FERPlus
