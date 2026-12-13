# Laskenta/emotionnet-b0

## Resumen

EmotionNet B0 es un modelo de clasificación de imágenes especializado en reconocimiento de expresiones faciales, desarrollado por Nnaemeka Kingsley Ugwumba bajo el identificador Laskenta. El modelo clasifica rostros en cinco categorías de expresión: felicidad, tristeza, enfado, sorpresa y neutral. Se construye sobre EfficientNet-B0 preentrenado en ImageNet, al que se añade una cabeza de clasificación con pooling global, dos capas de dropout y una capa densa intermedia, sumando un total de 4.378.792 parámetros.

El modelo resuelve la tarea de clasificación de expresiones faciales a partir de recortes de rostro de 224 x 224 píxeles en escala de grises replicada a tres canales. Se entrenó sobre una combinación depurada de FER-2013 y RAF-DB, limitada a cinco clases (se excluyeron miedo y asco), con un total de 42.836 imágenes únicas tras eliminar duplicados por MD5 y ficheros ilegibles. La relevancia actual radica en su licencia MIT, su reducido tamaño (0,1 GB de repositorio) y su velocidad de inferencia, que lo hacen desplegable en hardware modesto.

La arquitectura es una CNN EfficientNet-B0 con pesos de ImageNet, ajustada mediante dos fases de entrenamiento (cabeza con backbone congelado y ajuste fino completo) y técnicas de aumento como MixUp, CutMix, label smoothing y transformaciones geométricas y fotométricas. El modelo se distribuye en formato `.keras` para TensorFlow 2.20 / Keras 3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B0 (pesos ImageNet) + GAP, Dropout 0.3, Dense 256 swish, Dropout 0.3, Dense 5 softmax |
| Parametros totales | 4.378.792 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 224 x 224) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de vision, sin procesamiento de lenguaje) |
| Licencia | MIT (modelo y codigo); las imagenes de entrenamiento se rigen por las licencias de sus datasets |
| Formato de pesos | `.keras` (TensorFlow 2.20 / Keras 3) |

## Arquitectura y entrenamiento

El modelo parte de EfficientNet-B0 con pesos preentrenados en ImageNet y le añade una cabeza compuesta por pooling global promedio, dropout de 0,3, una capa densa de 256 unidades con activación swish, otro dropout de 0,3 y una capa densa final de 5 unidades con softmax. La entrada es una imagen de 224 x 224 en escala de grises replicada a tres canales, con valores float de 0 a 255 y sin normalización adicional. Las capas de aumento aleatorio forman parte del modelo guardado pero están inactivas en inferencia.

El entrenamiento se realizó en dos fases: primero, con el backbone congelado, se entrenó la cabeza durante 6 épocas con Adam a 1e-3; después se ajustó toda la red con las capas BatchNorm congeladas, usando AdamW con weight decay 1e-4, calentamiento de 2 épocas hasta 1e-4 y decaimiento coseno, hasta 50 épocas con parada temprana por precisión de validación (paciencia 15). La mejor época fue la 39. Se aplicó label smoothing de 0,1, MixUp (alpha 0,2) o CutMix (alpha 1,0) en la mitad de los lotes, y aumentos de volteo, rotación, zoom, traslación, contraste y brillo. El entrenamiento se ejecutó en Kaggle con dos GPU NVIDIA T4 y precisión mixta, con 124,6 minutos de ajuste fino.

Los datos provienen de FER-2013 y RAF-DB, restringidos a cinco clases. Se eliminaron duplicados exactos por MD5 (1.470 imágenes, 22 con etiquetas contradictorias) y 19 ficheros ilegibles, quedando 42.836 imágenes únicas. Cada clase se dividió en 4.000 imágenes de entrenamiento, 500 de validación y 500 de test; la clase sorpresa, la más pequeña, requirió unas 120 imágenes de entrenamiento repetidas. Todas las imágenes se convirtieron a escala de grises para evitar que el color (RAF-DB) frente a gris (FER-2013) actuara como atajo.

## Capacidades

- Clasificación de expresiones faciales en cinco clases: felicidad, tristeza, enfado, sorpresa y neutral.
- Detección y recorte automático del rostro más grande de una imagen mediante el paquete `emotionnet` (`EmotionNet.predict`).
- Entrada de imagen de 224 x 224 en escala de grises replicada a tres canales, con valores float de 0 a 255.
- Salida de probabilidades softmax en el orden fijo: felicidad, tristeza, enfado, sorpresa, neutral.
- Inferencia rápida: 2,10 ms por imagen con lote de 32 y 8,5 ms para una imagen individual en una T4.
- Test time augmentation con espejo disponible (mejora la precisión de 0,7824 a 0,7868).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; es un clasificador de visión puro.

## Casos de uso

- Análisis de interacción en aplicaciones de videollamada: el modelo puede clasificar la expresión facial de los participantes en tiempo real (8,5 ms por imagen en T4) para métricas agregadas de engagement, sin almacenar identidades.
- Investigación en psicología experimental: permite etiquetar automáticamente recortes de rostro de participantes en estudios con estímulos controlados, aprovechando su entrenamiento sobre FER-2013 y RAF-DB y su licencia MIT para reproducibilidad.
- Moderación de contenido en plataformas de imágenes: puede filtrar o etiquetar imágenes con expresiones de enfado o sorpresa como señal auxiliar en pipelines de revisión, combinado con otros clasificadores.
- Evaluación de experiencia de usuario en pruebas de usabilidad: clasifica expresiones de usuarios durante sesiones grabadas para generar informes cuantitativos de reacción emocional aparente.
- Herramientas educativas y de accesibilidad: puede alimentar sistemas que adaptan contenido o ritmo según la expresión facial detectada, siempre como señal complementaria y no como decisión automatizada sobre personas.
- Prototipado rápido en investigación de visión por computador: su tamaño reducido (4,4 M de parámetros, 0,1 GB) y formato `.keras` permiten integrarlo en notebooks y entornos con GPU consumer para experimentos de aumento de datos o comparación de arquitecturas.
- Análisis de audiencia en medios: clasificación por lotes de fotogramas de vídeo para estimar la distribución de expresiones en un público, con las cautelas demográficas indicadas en las limitaciones.

## Benchmarks y rendimiento

Evaluación sobre conjunto de test balanceado de 2.500 imágenes:

| Clase | Precision | Recall | F1 | ROC AUC |
|---|---|---|---|---|
| happiness | 0,882 | 0,868 | 0,875 | 0,981 |
| sadness | 0,706 | 0,726 | 0,716 | 0,924 |
| anger | 0,811 | 0,736 | 0,772 | 0,933 |
| surprise | 0,894 | 0,862 | 0,878 | 0,978 |
| neutral | 0,665 | 0,742 | 0,701 | 0,923 |
| **Macro** | **0,792** | **0,787** | **0,788** | **0,948** |

Precisión global: 0,7868 con test time augmentation con espejo (0,7824 sin ella). Por fuente: FER-2013 0,757; RAF-DB 0,846. Velocidad en una T4: 2,10 ms por imagen con lote de 32, 8,5 ms para una imagen individual. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo tiene 4,4 M de parámetros y entrada de 224 x 224, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: NVIDIA T4 (medida por el autor), RTX 3060, RTX 4060, RTX 4090; también funciona en CPU para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM; incluso en CPU es viable para uso no interactivo.
- Opciones de despliegue: TensorFlow Serving, Keras 3 con `keras.models.load_model`, el paquete `emotionnet` del autor, o exportación a TensorFlow Lite / ONNX (no documentada en la información disponible).
- Latencia y throughput: 2,10 ms por imagen con lote de 32 y 8,5 ms para una imagen individual en una T4; el entrenamiento completo de ajuste fino tomó 124,6 minutos en dos T4.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia cualitativa, el modelo se sitúa en la categoría de clasificadores ligeros de expresiones faciales basados en EfficientNet-B0 con entrenamiento sobre FER-2013 y RAF-DB, pero no se han publicado comparaciones directas con alternativas en la documentación disponible.

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| EmotionNet B0 | 4,4 M | imagen 224 x 224 | MIT | Hugging Face, Keras |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo cinco clases: no reconoce miedo ni asco; los rostros con esas expresiones se asignarán a una de las cinco clases disponibles.
- Entrenado con imágenes posadas y de web (FER-2013 son caras de 48 x 48 píxeles, muchas posadas); la precisión en expresiones espontáneas, vistas laterales, mala iluminación, mascarillas u oclusiones será menor.
- Tristeza y neutral son las clases más débiles (F1 en torno a 0,70) y se confunden frecuentemente entre sí.
- La expresión facial no equivale a emoción: el modelo etiqueta expresiones visibles, no lo que la persona siente.
- Balance demográfico desconocido: los conjuntos de entrenamiento no fueron auditados por edad, género o tono de piel, por lo que el rendimiento puede diferir entre grupos.
- Uso prohibido por el autor para decisiones sobre personas (contratación, policía, crédito, educación, salud) o para vigilancia.
- Licencia MIT para modelo y código, pero las imágenes de entrenamiento se rigen por las licencias de FER-2013 y RAF-DB, lo que puede afectar a la redistribución de datos derivados.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí de falsos positivos en la clasificación cuando la imagen no contiene un rostro claro o está fuera de distribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Laskenta/emotionnet-b0
- Repositorio de código, scripts de entrenamiento y notebook: https://github.com/KingsleyTechie/emotionnet
- Cita del autor (BibTeX): Ugwumba, Nnaemeka Kingsley. "EmotionNet: Facial Emotion Recognition with an Improved EfficientNet-B0", 2026.
