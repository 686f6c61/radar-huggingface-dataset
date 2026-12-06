# dappuy/firevision-mobilenetv2

## Resumen

FireVision es un clasificador de imágenes basado en MobileNetV2, desarrollado por el usuario dappuy en el marco del Proyecto Final II de la Cyber Academy, división de IA, del CPS Laboratory. El modelo resuelve una tarea de clasificación en cuatro clases relacionadas con incendios forestales: Fire (fuego), No Fire (sin fuego), Smoke (humo) y SmokeFire (humo y fuego simultáneos). Se entrenó mediante transfer learning sobre MobileNetV2 con TensorFlow 2.21.0 y se distribuye en formato nativo de Keras.

El modelo acepta imágenes RGB de 224x224 píxeles con valores de píxel en el rango 0-255, ya que la normalización está integrada en el propio grafo del modelo, y devuelve una distribución softmax sobre las cuatro clases. El conjunto de datos de origen es el Forest Fire Image Classification Dataset publicado por obulisainaren en Kaggle, con un particionado por grupos de fotografías fuente para evitar fugas de datos entre entrenamiento y validación.

Su relevancia es limitada pero concreta: se trata de un artefacto pequeño y ligero pensado para experimentación y como componente de demostración en sistemas de monitorización visual de incendios, no como un sistema de alerta temprana en producción. El repositorio no contiene pesos en formato estándar de Hugging Face (safetensors o GGUF), sino un fichero `model.keras`, y no se declara licencia ni idiomas soportados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MobileNetV2 (red neuronal convolucional, transfer learning) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224x224x3) |
| Tipos de cuantización | no disponible (pesos en formato Keras, sin variantes publicadas) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes) |
| Licencia | no disponible |
| Formato de pesos | `model.keras` (Keras nativo, TensorFlow 2.21.0) |

## Arquitectura y entrenamiento

El modelo es una MobileNetV2 preentrenada sobre la que se aplicó transfer learning para una cabeza de clasificación de cuatro clases. MobileNetV2 es una CNN con bloques residuales invertidos y convoluciones separables en profundidad, diseñada para inferencia eficiente en dispositivos con recursos limitados. La entrada es una imagen RGB de 224x224 con píxeles en 0-255, y la normalización necesaria se aplica dentro del propio modelo, de modo que el usuario no tiene que preprocesar los valores de píxel.

El entrenamiento se realizó con TensorFlow 2.21.0 sobre el Forest Fire Image Classification Dataset de Kaggle (obulisainaren). Parte de las imágenes del dataset ya venían aumentadas por el autor original, por lo que el particionado se hizo por grupos de fotografías fuente para evitar que imágenes derivadas de la misma foto original cayeran a la vez en entrenamiento y test, lo que habría inflado artificialmente las métricas. No se documentan en la model card el número de épocas, el tamaño del conjunto de entrenamiento, la estrategia de congelación de capas ni si hubo ajuste fino completo de la red base.

## Capacidades

- Clasificación de imágenes en cuatro clases: Fire, No Fire, Smoke y SmokeFire.
- Entrada de imagen RGB de 224x224 píxeles con normalización interna (rango 0-255).
- Salida de probabilidades softmax con orden de clases definido en `class_names.json`.
- Detección visual de presencia de llama y de humo, incluyendo el caso combinado de ambos.
- Carga directa mediante `keras.models.load_model` con `compile=False`.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de modo de razonamiento (thinking), visión multimodal conversacional, audio ni generación de texto.
- No se documentan capacidades multilingües ni procesamiento de lenguaje natural.

## Casos de uso

- Monitorización de cámaras de vigilancia forestal: el modelo puede procesarse sobre fotogramas capturados periódicamente por cámaras fijas en torres de observación para generar una señal de alerta cuando la clase Fire o SmokeFire supera un umbral de probabilidad, aprovechando su bajo coste computacional.
- Triaje previo en sistemas de alerta temprana: como primer filtro barato que descarta la mayoría de fotogramas sin fuego ni humo antes de enviar las imágenes candidatas a un revisor humano o a un modelo de mayor capacidad.
- Procesamiento a bordo en dispositivos de borde: al estar basado en MobileNetV2, es viable ejecutarlo en placas con acelerador neuronal o en Raspberry Pi con TensorFlow Lite, lo que permite desplegarlo en estaciones remotas con conectividad limitada.
- Etiquetado asistido de imágenes satelitales o aéreas: uso como preanotador en flujos de anotación de datasets de incendios, marcando candidatos que un anotador humano confirma o corrige.
- Análisis retrospectivo de archivos fotográficos: clasificación por lotes de imágenes históricas de una zona para estudiar la frecuencia de episodios de humo o fuego y construir series temporales.
- Demostración educativa y prototipado: por su tamaño reducido y su API sencilla en Keras, sirve como ejemplo reproducible de transfer learning aplicado a visión por computador en cursos y talleres.
- Integración en paneles de situación: alimentar un panel que muestre el estado estimado de varias cámaras (sin fuego, humo, fuego) con la confianza asociada, para apoyo a la decisión de operadores.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son los del conjunto de test deduplicado con n=800:

| Métrica | Valor |
|---|---|
| Accuracy | 0,7600 |
| Macro F1 | 0,7616 |

No se han publicado resultados de benchmarks en la información disponible para comparaciones con otros modelos (MMLU, HumanEval, GSM8K y similares no aplican a un clasificador de imágenes; no hay datos de precisión por clase, matriz de confusión ni comparación con otras CNN).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; por el tamaño típico de MobileNetV2 (del orden de 3,5 millones de parámetros en la red base), la huella es de decenas de megabytes en FP32 y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo, que funciona bien incluso en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en iGPU y en CPU.
- Opciones de despliegue: TensorFlow/Keras nativo (carga con `keras.models.load_model`), exportación a TensorFlow Lite o TensorFlow Serving; no se publican artefactos para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FireVision (dappuy) | MobileNetV2 + transfer learning | no disponible | imagen 224x224 | Accuracy 0,76; Macro F1 0,7616 (n=800) | no disponible | Hugging Face, formato Keras |
| MobileNetV2 (Google, base ImageNet) | CNN | ~3,5 M | imagen 224x224 | no aplica a esta tarea (1000 clases ImageNet) | Apache 2.0 (referencia habitual) | TensorFlow/Keras, TF Hub |
| EfficientNet-B0 (clasificación genérica) | CNN con escalado compuesto | ~5,3 M | imagen 224x224 | no aplica a esta tarea | Apache 2.0 (referencia habitual) | TensorFlow/Keras, TF Hub |
| Otros clasificadores de incendios en Hugging Face | variable | no disponible | imagen | no disponible | variable | Hugging Face |

La comparación directa con otros clasificadores específicos de incendios forestales no está disponible en la información proporcionada; los datos de MobileNetV2 y EfficientNet-B0 se incluyen solo como referencia de la familia de arquitecturas.

## Limitaciones y advertencias

- Entrenado sobre un único dataset público; el rendimiento puede degradarse con condiciones de iluminación, ángulos de cámara o tipos de vegetación distintos a los del conjunto de entrenamiento.
- Confusión documentada por el autor entre niebla y nubes con humo, lo que puede generar falsos positivos en la clase Smoke.
- Accuracy de 0,76 sobre test deduplicado: no es adecuado como sistema de alerta autónomo, sino como herramienta de apoyo a la monitorización.
- El autor indica explícitamente que es solo una ayuda de monitorización y no sustituye a los sistemas de alerta oficiales ni al personal autorizado.
- Licencia no declarada: no se puede asumir permiso para uso comercial sin contactar con el autor.
- No se documentan sesgos demográficos ni geográficos, pero la procedencia del dataset condiciona el dominio visual del modelo.
- Riesgo de alucinación en sentido estricto no aplica (no genera texto), pero sí de clasificaciones erróneas con alta confianza.
- Repositorio con 0 descargas y tamaño de 0,0 GB según la ficha de Hugging Face: conviene verificar la integridad de los ficheros antes de usarlo.
- El orden de las clases debe leerse de `class_names.json`; asumir un orden distinto produce etiquetas incorrectas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dappuy/firevision-mobilenetv2
- Dataset de origen (Kaggle, obulisainaren): no disponible como enlace verificado en la información proporcionada
- Paper de MobileNetV2 (Sandler et al., 2018): no disponible como enlace verificado en la información proporcionada
- Documentación de Keras para carga de modelos: no disponible como enlace verificado en la información proporcionada
