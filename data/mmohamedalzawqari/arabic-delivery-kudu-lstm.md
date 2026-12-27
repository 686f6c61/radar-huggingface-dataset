# MMohamedAlZawqari/arabic-delivery-kudu-lstm

## Resumen
Modelo de clasificación de sentimiento en árabe especializado en reseñas de servicios de entrega y pedidos de la cadena de comida rápida Kudu en Arabia Saudí. Lo desarrolla el usuario de Hugging Face MMohamedAlZawqari y se distribuye bajo el pipeline `text-classification` con la librería Keras. Su propósito es etiquetar reseñas de Google Maps en tres clases (negativa, neutra, positiva), con foco exclusivo en aspectos de reparto, atención al cliente, retrasos, pedidos incompletos y temperatura de la comida.

Técnicamente es una red recurrente muy ligera: embedding entrenable de 50 dimensiones sobre un vocabulario de 20.000 palabras árabes, una capa LSTM de 32 unidades, dropout de 0,2 y una capa densa de tres clases con softmax. Se entrenó con un límite de 30 tokens por secuencia, un tamaño de repositorio de aproximadamente 0,1 GB y un dataset derivado de `Musaed1/kudu-google-maps-reviews`. Su relevancia práctica radica en que ofrece un punto de partida reproducible y desplegable en CPU para el análisis de sentimiento árabe orientado a dominio (delivery en el Golfo), aunque con una precisión reportada modesta.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal recurrente (LSTM) sobre embeddings entrenables |
| Parametros totales | No disponible (vocabulario de 20.000 palabras, embedding de 50 dimensiones, LSTM de 32 unidades) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 30 tokens (`maxlen=30`) |
| Tipos de cuantizacion | No disponible (formato nativo Keras); no se publican variantes cuantizadas |
| Idiomas soportados | Arabe (`ar`) |
| Licencia | No disponible |
| Formato de pesos | `.keras` (modelo TensorFlow/Keras), `tokenizer.pkl`, `config.json` |

## Arquitectura y entrenamiento
La arquitectura consta de una capa `Input` que acepta secuencias de hasta 30 tokens, una capa `Embedding` entrenable de 50 dimensiones con `mask_zero=True` y un vocabulario de 20.000 palabras únicas, una capa `LSTM` de 32 unidades, un `Dropout` de 0,2 y una capa `Dense` final de tres neuronas con `softmax`. Las clases se indexan como `0` = negative, `1` = neutral y `2` = positive.

El pipeline de preprocesado documentado incluye limpieza de URLs, menciones y hashtags; eliminación de diacríticos, tashkil y tatweel; normalización de alif, ya y ta marbuta; compresión de repeticiones caracterizadas; y un filtro por palabras clave (reparto, repartidor, conductor, aplicación, retraso, pedido incompleto, comida fría, etc.) para restringir las reseñas al dominio de servicio a domicilio. Se aplicó balanceo de clases y una partición estratificada del 80 % para entrenamiento y validación y 20 % para test independiente. La mejor época fue la 1, con una precisión de test del 70,80 % y una pérdida de test de 0,6905. No se documentan datos sobre el número de tokens de entrenamiento, composición exacta del dataset ni técnicas de alineación tipo RLHF o DPO.

## Capacidades
- Clasificación de texto en árabe con salida de tres categorías (negativa, neutra, positiva) y probabilidades por clase.
- Análisis de sentimiento específico de dominio: reseñas sobre servicio a domicilio, repartidores, aplicación, retrasos y calidad del pedido.
- Manejo de texto árabe sin normalizar de entrada (la función de limpieza incluida normaliza alif, ya, ta marbuta, diacríticos y repeticiones).
- Soporte de procesado por lotes mediante `tokenizer.texts_to_sequences` y `pad_sequences`.
- No soporta tool calling, function calling, uso como agente, razonamiento multi-paso, visión, audio ni modos de "thinking".
- Capacidades multilingües limitadas al árabe; no se declara soporte de otros idiomas.

## Casos de uso
- Monitorización de la reputación de una franquicia Kudu: el modelo clasifica automáticamente reseñas de Google Maps y permite agregar sentimiento por tienda, ciudad o periodo.
- Enrutado de incidencias en atención al cliente: las reseñas clasificadas como negativas se redirigen al equipo de operaciones de última milla para su revisión.
- Análisis de la experiencia del repartidor y del tiempo de entrega: al filtrar por palabras clave y evaluar el sentimiento, se identifican sucursales con problemas recurrentes de retraso.
- Control de calidad en franquicias multimarca de delivery: la tubería de limpieza árabe puede reutilizarse para datasets de otras cadenas con mínimos cambios.
- Priorización de quejas en cuadros de mando: la salida probabilística permite ordenar por severidad en función de la confianza del clasificador.
- Investigación académica sobre sentimiento árabe en el Golfo: sirve como línea base reproducible (código y dataset públicos) frente a la que comparar modelos más grandes.
- Prototipado en CPU sin GPU: el tamaño reducido permite ejecutar el modelo en entornos con recursos limitados, ideal para pruebas con el Space demo asociado.

## Benchmarks y rendimiento
| Metrica | Valor |
|---|---|
| Precision en test | 0,7080 |
| Perdida en test | 0,6905 |
| Mejor epoca | 1 |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, F1, matriz de confusión, comparativa con otros modelos) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: insignificante; el modelo ocupa en torno a 0,1 GB en disco y cabe en memoria RAM convencional.
- GPU recomendadas: ninguna en particular; funciona en CPU. No es necesario A100, H100 ni RTX 4090.
- Cabe en cualquier GPU de consumo (o incluso sin GPU) al ser una LSTM de 32 unidades con vocabulario de 20.000 palabras.
- Opciones de despliegue: TensorFlow/Keras en Python (cargando `text_classification_model.keras` y `tokenizer.pkl`), exportación a TensorFlow SavedModel, TensorFlow Lite o TensorFlow.js. También es viable servir el modelo mediante una función de inferencia expuesta a través de un Space de Hugging Face (existe una demo pública del autor).
- Latencia y throughput estimados: no disponibles en la documentación; por el tamaño, la inferencia individual debería ser del orden de milisegundos en CPU, pero no se aportan cifras oficiales.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MMohamedAlZawqari/arabic-delivery-kudu-lstm | No disponible (LSTM 32u, emb 50d) | 30 tokens | LSTM dominio-específico (delivery Kudu) | No disponible | Público en HF (72 descargas, 0 likes) |
| Modelos BERT multilingues (e.g. MARBERT / AraBERT) | ~110-170M | 128-512 tokens | Transformer preentrenado en arabe | Variable segun modelo | Publicos en HF |
| Clasificadores de sentimiento arabe en HF (p. ej. CAMeL-Lab/sentiment-camel-bert) | ~110-170M | 512 tokens | BERT arabe afinado | Variable segun modelo | Publicos en HF |

No se han facilitado datos comparativos específicos con otros modelos en la informacion disponible; la comparativa anterior es orientativa y no procede de la model card.

## Limitaciones y advertencias
- Precisión de test del 70,80 % y pérdida de 0,6905 con mejor época en la 1: el entrenamiento parece haber alcanzado el mínimo muy pronto, lo que sugiere capacidad escasa para representar el contexto.
- Ventana de contexto de solo 30 tokens: reseñas largas se truncan y pueden perder el matiz que determine el sentimiento.
- Entrenado sobre un único dominio (una franquicia de comida rápida en Arabia Saudí); su rendimiento fuera del ámbito de delivery o en otras marcas no está validado.
- Sesgo de dataset: la recolección desde Google Maps puede sobrerrepresentar opiniones extremas; el balanceo de clases aplicado atenúa el problema pero no lo elimina.
- Las predicciones son sensibles a la normalización del texto; el preprocesado debe reproducirse fielmente (misma función de limpieza, mismo vocabulario).
- La licencia no está declarada, por lo que no se garantiza el derecho de uso comercial. Debería contactarse con el autor antes de integrarlo en producción.
- Posible riesgo de alucinación de etiquetas en textos cortos, ambiguos o fuera de dominio, dado el reducido tamaño del modelo.
- No se publican métricas desagregadas por clase ni matriz de confusión; la bondad del modelo para detectar la clase neutra (habitualmente la más difícil) es desconocida.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/MMohamedAlZawqari/arabic-delivery-kudu-lstm
- Demo (Space): https://huggingface.co/spaces/MMohamedAlZawqari/arabic-delivery-kudu-demo
- Dataset fuente: https://huggingface.co/datasets/Musaed1/kudu-google-maps-reviews
- Perfil del autor: https://huggingface.co/MMohamedAlZawqari
