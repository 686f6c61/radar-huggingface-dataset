# Aishaaaaaahdiei3u/thawq-gru-attention

## Resumen

Thawq GRU-Attention es un modelo de clasificación binaria de sentimiento para reseñas en árabe, desarrollado por el usuario Aishaaaaaahdiei3u. Se trata de una red recurrente GRU con mecanismo de atención aprendido, entrenada desde cero (sin modelo base) con Keras y JAX sobre un conjunto de reseñas de reparto procedentes del corpus Talabat (Dheya Mustafa, 2025). El modelo clasifica cada texto como positivo o negativo y alcanza un 90,75 % de accuracy y un Macro F1 de 0,9046 sobre 4.931 reseñas de test.

Con apenas 262.435 parámetros y una ventana fija de 32 tokens, es un modelo muy ligero pensado para inferencia local o en entornos con recursos limitados. Su relevancia radica en que sirve como referencia reproducible y didáctica para clasificación de texto árabe, con artefactos exportados en ONNX y un cuaderno de Colab, y como línea base frente a enfoques clásicos como TF-IDF + LinearSVC (90,85 % de accuracy en el mismo split).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU + atención escalar aprendida con softmax pooling |
| Parametros totales | 262.435 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32 tokens (truncado fijo) |
| Tipos de cuantizacion | No disponible (exportación ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | Árabe (ar) |
| Licencia | Apache 2.0 (pesos y código; el dataset tiene licencia independiente CC BY 4.0) |
| Formato de pesos | Keras y ONNX (`model.onnx`), con `tokenizer.json` |

## Arquitectura y entrenamiento

La arquitectura es una red recurrente GRU con 32 unidades que procesa secuencias de hasta 32 tokens. La entrada pasa por una capa de embedding de 8.000 × 32, seguida de la GRU, un mecanismo de atención escalar aprendido con softmax pooling sobre los estados recurrentes, dropout de 0,2 y una capa final softmax para clasificación binaria.

El entrenamiento se realizó desde pesos aleatorios con Keras y JAX en local, sin modelo base preentrenado. Los datos provienen del corpus Talabat (Dheya Mustafa, 2025, CC BY 4.0) en su versión Thawq: 17.752 ejemplos de entrenamiento, 1.973 de validación y 4.931 de test. Se eliminaron diacríticos, se normalizaron las letras y se comprobaron duplicados. El vocabulario se construyó solo con el conjunto de entrenamiento y la selección de pesos se hizo por mínima pérdida de validación en un máximo de cuatro épocas. No se usaron técnicas de reemplazo de sinónimos (RES) ni frases sintéticas adicionales.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) en reseñas árabes.
- Representación de secuencias cortas mediante GRU con atención, que pondera los estados recurrentes más relevantes.
- Manejo de texto normalizado: elimina diacríticos y unifica variantes de letras (أ، إ، آ، ى، ة).
- Inferencia ligera en local mediante ONNX Runtime o Keras.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No dispone de capacidades multilingües: solo árabe.
- No tiene modo de pensamiento ni capacidades de visión o audio.

## Casos de uso

- Análisis de sentimiento en reseñas de reparto: el modelo clasifica comentarios de clientes sobre servicios de entrega en árabe, aprovechando su entrenamiento específico sobre el corpus Talabat.
- Monitorización de opiniones en tiempo real: al ser un modelo de 262.435 parámetros y exportable a ONNX, puede desplegarse en servidores modestos o en el borde para procesar flujos de reseñas con baja latencia.
- Línea base en experimentos de NLP árabe: sirve como referencia reproducible frente a enfoques clásicos como TF-IDF + LinearSVC o modelos transformer más grandes.
- Filtrado de comentarios negativos para atención al cliente: permite priorizar reseñas con sentimiento negativo en bandejas de soporte.
- Docencia y experimentación: el cuaderno de Colab y el código de entrenamiento facilitan reproducir el pipeline completo (limpieza, tokenización, entrenamiento y evaluación).
- Evaluación de robustez ante negación y errores ortográficos: el espacio de demo incluye un laboratorio para comparar cómo cambia la predicción al insertar "مش" (negación) o alterar la ortografía.

## Benchmarks y rendimiento

| Metodo | Accuracy | Macro F1 |
|---|---:|---:|
| GRU-ATTENTION (Keras) | 90,75 % | 0,9046 |
| TF-IDF + LinearSVC | 90,85 % | 0,9059 |
| GRU-ATTENTION (PyTorch, semilla 31) | 88,68 % | 0,8826 |

Matriz de confusión del modelo Keras (filas = verdad, negativo y luego positivo): `[[1808, 241], [215, 2667]]`.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB; el modelo tiene 262.435 parámetros y el archivo ONNX ocupa una fracción muy pequeña del repositorio (tamaño del repo: 0,0 GB).
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (incluso integradas) es suficiente.
- Cabe en cualquier GPU consumer y en CPU de gama baja.
- Opciones de despliegue: ONNX Runtime (ejemplo oficial en la model card), Keras/TensorFlow, y exportación a otros runtimes compatibles con ONNX.
- Latencia y throughput: no disponibles en la información proporcionada, aunque por el tamaño del modelo se espera latencia de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thawq GRU-Attention | 262.435 | 32 tokens | 90,75 % | Apache 2.0 | Hugging Face (ONNX + Keras) |
| TF-IDF + LinearSVC | No disponible | No aplica | 90,85 % | No disponible | Implementación propia |
| GRU-Attention (PyTorch, semilla 31) | No disponible | 32 tokens | 88,68 % | No disponible | Código de experimento |

No se dispone de comparación con modelos transformer árabes (como AraBERT) en la información proporcionada.

## Limitaciones y advertencias

- El modelo no reconoce la neutralidad: fuerza toda entrada a positivo o negativo.
- Trunca el texto a los primeros 32 tokens, por lo que pierde información en reseñas largas.
- Falló en casos de negación como "الخدمة مش ممتازة" (la servicio no es excelente), clasificándolo como positivo.
- No hay evidencia de generalización a dialectos como el yemení; el entrenamiento se centra en reseñas de reparto.
- El sentimiento evaluado puede estar sesgado hacia el dominio de servicio de reparto.
- No debe usarse de forma aislada para tomar decisiones sobre personas.
- La licencia Apache 2.0 cubre pesos y código, pero el dataset de entrenamiento tiene licencia independiente (CC BY 4.0).
- Riesgo de alucinación no aplica directamente (no genera texto), pero sí de clasificaciones erróneas en contextos ambiguos o con negación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aishaaaaaahdiei3u/thawq-gru-attention
- Demo (Space): https://huggingface.co/spaces/Aishaaaaaahdiei3u/thawq-gru-attention-demo
- Laboratorio de robustez: https://huggingface.co/spaces/Aishaaaaaahdiei3u/thawq-lab
- Dataset: https://huggingface.co/datasets/Aishaaaaaahdiei3u/thawq-reviews
- Cuaderno de Colab: https://colab.research.google.com/#fileId=https://huggingface.co/Aishaaaaaahdiei3u/thawq-gru-attention/blob/main/notebook.ipynb
- Fuente de datos (Talabat, Dheya Mustafa, 2025): https://doi.org/10.17632/gpg5s6g8s7.2
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
