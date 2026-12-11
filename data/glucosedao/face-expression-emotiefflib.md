# GlucoseDao/face-expression-emotiefflib

## Resumen

`GlucoseDao/face-expression-emotiefflib` es un empaquetado en formato ONNX del modelo `enet_b0_8_va_mtl` de la librería EmotiEffLib, desarrollado originalmente por Andrey Savchenko y colaboradores en el laboratorio SB AI Lab. El modelo realiza clasificación de expresiones faciales a partir de una única imagen, devolviendo la probabilidad de ocho expresiones (anger, contempt, disgust, fear, happiness, neutral, sadness y surprise) junto con dos valores continuos de afecto: valencia (agrado, de -1 a 1) y arousal (activación, de -1 a 1). GlucoseDAO no ha modificado los pesos internos: solo ha añadido la normalización de entrada y un softmax a la salida para que una aplicación pueda alimentar píxeles en bruto y leer probabilidades directamente.

El interés de esta publicación reside en su empaquetado ligero y listo para producción móvil: un único archivo ONNX de 16 MB, sin dependencias de frameworks de deep learning pesados, pensado para el cargador AnyModel de la aplicación GlucoWatch. Frente a alternativas más voluminosas, el autor reporta que esta variante de 16 MB supera en precisión a las variantes de 8 MB y 30 MB que también evaluó sobre FER2013.

La relevancia actual es doble: por un lado, ofrece un punto de partida práctico para integrar análisis de expresión facial en aplicaciones móviles con licencia Apache-2.0; por otro, la model card es inusualmente honesta sobre las limitaciones (el modelo lee expresión, no emoción sentida) y sobre el conflicto de licencias entre los pesos (Apache-2.0) y los datos de entrenamiento (AffectNet, solo para investigación).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN EfficientNet-B0 (variante `enet_b0_8_va_mtl` de EmotiEffLib) con cabecera multitarea (8 expresiones + valencia + arousal) |
| Parametros totales | no disponible (el archivo ONNX pesa 16 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen fija 224x224) |
| Tipos de cuantizacion | no disponible (se distribuye un único ONNX de 16 MB en precisión original) |
| Idiomas soportados | no aplica (modelo de imagen, sin componente textual) |
| Licencia | Apache-2.0 (pesos); datos de entrenamiento AffectNet con términos de solo investigación |
| Formato de pesos | ONNX (`face_expression.onnx`) |

## Arquitectura y entrenamiento

El modelo subyacente es `enet_b0_8_va_mtl` de EmotiEffLib, una red EfficientNet-B0 adaptada a una tarea multitarea: una cabeza clasifica ocho expresiones faciales y otra regresiona dos valores continuos de valencia y arousal. La entrada es un tensor float32 de forma `[N, 3, 224, 224]` en RGB con valores normalizados entre 0 y 1. El empaquetado de GlucoseDAO añade la normalización de píxeles en la entrada y una capa softmax en la salida de las ocho expresiones, de modo que las probabilidades suman 1 y la aplicación no necesita postprocesar.

El entrenamiento original se realizó sobre AffectNet, un dataset de imágenes faciales anotadas con expresiones y valores de valencia/arousal. No se dispone de información sobre el número exacto de tokens o imágenes de entrenamiento, la composición detallada del dataset ni si hubo etapas de ajuste fino adicionales más allá de lo publicado por los autores originales. GlucoseDAO declara explícitamente que no ha modificado nada del interior del modelo y que la licencia Apache-2.0 es la de los autores.

## Capacidades

- Clasificación de ocho expresiones faciales: anger, contempt, disgust, fear, happiness, neutral, sadness y surprise.
- Regresión de valencia (agrado, rango -1 a 1) y arousal (activación, rango -1 a 1) en paralelo a la clasificación.
- Procesamiento de una o varias imágenes por lote (dimensión `N` en la entrada).
- Inferencia ligera mediante ONNX Runtime, sin necesidad de GPU ni de frameworks de deep learning completos.
- Integración con el cargador AnyModel de la aplicación GlucoWatch mediante el archivo `anymodel.json`.
- Verificación de integridad mediante el par de referencia `reference.png` / `reference.json`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente visual).

## Casos de uso

- Análisis de expresión en aplicaciones móviles de bienestar: integrado vía ONNX Runtime en Android o iOS, el modelo de 16 MB permite clasificar la expresión de una selfie en el dispositivo sin enviar la imagen a un servidor, lo que reduce latencia y preserva la privacidad.
- Investigación en interacción persona-ordenador: permite etiquetar corpus de imágenes faciales con expresiones y valores de valencia/arousal para estudios de usabilidad o análisis de respuestas emocionales en entornos controlados.
- Filtros y efectos en tiempo real: la salida de ocho clases y dos valores continuos permite modular efectos visuales (por ejemplo, intensidad de un filtro según el arousal detectado) en aplicaciones de cámara.
- Docencia y divulgación en visión por computador: el par `reference.png` / `reference.json` y las puntuaciones sobre FER2013 permiten reproducir y verificar el pipeline completo en un cuaderno, lo que lo convierte en un ejemplo didáctico de clasificación de imágenes con ONNX.
- Prototipado rápido de pipelines de afecto: la salida de valencia y arousal, aunque no validada por GlucoseDAO, permite experimentar con representaciones continuas del afecto en proyectos de investigación exploratoria.
- Evaluación comparativa de modelos de expresión facial: al estar empaquetado en ONNX y con métricas publicadas sobre FER2013, sirve como línea base reproducible para comparar variantes de tamaño (8 MB, 16 MB, 30 MB) o arquitecturas alternativas.
- Automatización de etiquetado en datasets propios: para conjuntos de imágenes faciales ya recortadas al rostro, el modelo puede preanotar expresiones y reducir el trabajo manual antes de una revisión humana.

## Benchmarks y rendimiento

Evaluación realizada por GlucoseDAO sobre el conjunto de test de FER2013 (7.178 imágenes; el modelo no entrenó con FER2013). FER2013 no incluye la clase "contempt", por lo que se comparan las siete expresiones restantes.

| Metrica | Este modelo | Baseline (clase mayoritaria "happy") |
|---|---|---|
| Accuracy | 57,6 % [56,4; 58,7] | 24,7 % |
| Balanced accuracy | 56,9 % [55,3; 58,5] | 14,3 % |

Precisión por expresión: happiness 85 %, disgust 72 %, angry 55 %, surprise 55 %, neutral 53 %, sadness 47 %, fear 33 %. La matriz de confusión completa está en `fer2013_confusion.csv`. Las variantes de 8 MB y 30 MB evaluadas por el mismo autor obtuvieron 55,0 % y 54,6 % de accuracy respectivamente, por lo que se conservó la de 16 MB.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo de clasificación de imágenes.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32; el archivo ONNX ocupa 16 MB y la entrada es una imagen de 224x224, por lo que la huella es mínima.
- GPU recomendadas: no requiere GPU; funciona en CPU. En caso de usar GPU, cualquier tarjeta con soporte CUDA es suficiente (GTX 1050, RTX 3050, RTX 4090, A100, H100).
- Cabe en cualquier GPU de consumo e incluso en dispositivos móviles (el empaquetado está pensado para la app GlucoWatch).
- Opciones de despliegue: ONNX Runtime (CPU o GPU), ONNX Runtime Mobile, integración directa en aplicaciones Android/iOS mediante el cargador AnyModel de GlucoWatch.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al tratarse de EfficientNet-B0 con entrada 224x224, se espera latencia de milisegundos en CPU moderna, pero no se ha publicado una medición concreta.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `GlucoseDao/face-expression-emotiefflib` (este) | 16 MB ONNX | Imagen 224x224 | 57,6 % accuracy en FER2013 | Apache-2.0 (pesos); AffectNet solo investigación | Hugging Face |
| EmotiEffLib `enet_b0_8_va_mtl` original | EfficientNet-B0 | Imagen 224x224 | Mismo modelo base, sin métricas FER2013 publicadas en esta ficha | Apache-2.0 | GitHub sb-ai-lab/EmotiEffLib |
| Variante EmotiEffLib 8 MB | EfficientNet más pequeño | Imagen 224x224 | 55,0 % accuracy en FER2013 (según GlucoseDAO) | Apache-2.0 | No publicada como repo independiente en la información disponible |
| Variante EmotiEffLib 30 MB | EfficientNet más grande | Imagen 224x224 | 54,6 % accuracy en FER2013 (según GlucoseDAO) | Apache-2.0 | No publicada como repo independiente en la información disponible |

No se dispone de datos comparativos con otros modelos de expresión facial (por ejemplo, FER, DeepFace o variantes de EfficientNet entrenadas en FER2013) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos de dominio: el modelo se entrenó con AffectNet y se evaluó con FER2013, cuyas caras son pequeñas, en escala de grises y de baja resolución; no se ha medido su rendimiento en selfies de cámara móvil porque no existe un conjunto etiquetado abierto de selfies.
- Confusión entre expresiones: la precisión en "fear" es solo del 33 %, y en "sadness" del 47 %, lo que indica confusión sistemática con clases cercanas; no es fiable para detección fina de miedo o tristeza.
- Valencia y arousal no verificados: GlucoseDAO no pudo validar estas dos salidas porque FER2013 no contiene etiquetas de valencia/arousal; deben tratarse como no calibradas.
- Riesgo de interpretación errónea: el modelo lee la expresión facial, no la emoción sentida; una sonrisa no implica felicidad. La model card lo declara explícitamente como no apto para medir estado de ánimo ni salud mental.
- Conflicto de licencias: los pesos son Apache-2.0, pero los datos de entrenamiento (AffectNet) tienen términos de solo investigación; para uso comercial es necesario revisar los términos de AffectNet de forma independiente.
- Requiere recorte previo del rostro: el modelo no incluye detector facial; si la imagen no está centrada en una cara que ocupe la mayor parte del encuadre, la salida no es fiable.
- Sin soporte de texto ni multilingüe: no aplica a tareas de lenguaje, tool calling ni agentes.
- Sin datos de latencia ni throughput publicados: no se puede garantizar un SLA de rendimiento sin medición propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GlucoseDao/face-expression-emotiefflib
- Repositorio original de EmotiEffLib: https://github.com/sb-ai-lab/EmotiEffLib
- Commit de referencia de EmotiEffLib: 8de2d590c5d6
- Repositorio de GlucoseDAO (privado por ahora): GlucoseDAO/glucosuite-ml
- Dataset AffectNet (términos de uso): no disponible en la información proporcionada
- Dataset FER2013 (evaluación): no disponible en la información proporcionada
