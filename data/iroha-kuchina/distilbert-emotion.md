# iroha-kuchina/distilbert-emotion

## Resumen

DistilBERT Emotion es un modelo de clasificación de texto en inglés obtenido mediante fine-tuning de `distilbert-base-uncased` sobre el dataset `emotion`, que contiene seis clases de emoción (habitualmente sadness, joy, love, anger, fear y surprise). Lo publica el usuario iroha-kuchina en Hugging Face bajo licencia Apache 2.0, con un tamaño de repositorio de 0,3 GB y 66.958.086 parámetros reales según los pesos en safetensors.

El modelo resuelve una tarea acotada y bien delimitada: clasificar una frase corta en una de seis categorías emocionales. No es un modelo generativo ni conversacional, sino un encoder de la familia DistilBERT (destilación de BERT-base con la mitad de capas) adaptado como cabeza de clasificación. Su relevancia práctica reside en el coste de inferencia muy bajo y en la facilidad de despliegue con la librería transformers o con Text Embeddings Inference.

La información publicada es escasa: la model card solo documenta el proceso de fine-tuning, las métricas de validación y test, y un ejemplo de uso con `pipeline`. No se detallan hiperparámetros de entrenamiento, composición del dataset ni procedimiento de evaluación más allá de los tres valores reportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder DistilBERT (destilado de BERT-base, 6 capas) con cabeza de clasificación de 6 clases |
| Parametros totales | 66.958.086 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (límite estándar de DistilBERT; no confirmado explícitamente en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización posible vía herramientas externas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es DistilBERT, un transformer encoder de 6 capas obtenido por destilación de conocimiento de BERT-base (12 capas), lo que reduce el número de parámetros aproximadamente a la mitad manteniendo alrededor del 97 % del rendimiento del profesor en tareas de comprensión del lenguaje. Sobre esta base se ha añadido una cabeza de clasificación lineal con 6 salidas, una por clase emocional.

El entrenamiento consiste en un fine-tuning supervisado sobre el dataset `emotion`, un conjunto etiquetado de frases cortas en inglés con seis categorías. La model card no especifica el número de épocas, la tasa de aprendizaje, el tamaño de batch, la semilla ni si se aplicó algún tipo de aumento de datos. Tampoco documenta el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un clasificador. No se menciona ninguna innovación técnica adicional (atención lineal, decodificación especulativa, etc.); el modelo es una adaptación convencional de un encoder preentrenado.

## Capacidades

- Clasificación de texto en inglés en seis clases de emoción (sadness, joy, love, anger, fear, surprise, según la convención del dataset `emotion`).
- Salida de etiqueta y puntuación de confianza mediante `pipeline("text-classification")`.
- Procesamiento de frases cortas y textos de hasta 512 tokens.
- Inferencia rápida en CPU y GPU gracias al tamaño reducido del encoder.
- Compatible con Text Embeddings Inference y con endpoints de Hugging Face (`endpoints_compatible`).
- No soporta generación de texto, tool calling, agentes, visión, audio ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés; no se ha entrenado ni evaluado en otros idiomas.

## Casos de uso

- Moderación de comunidades y redes sociales: clasificar mensajes de usuarios en categorías emocionales para priorizar revisiones humanas o activar respuestas automáticas en función del tono detectado. El modelo es adecuado por su baja latencia y su ventana de 512 tokens, suficiente para comentarios y publicaciones cortas.
- Análisis de sentimiento fino en reseñas de producto: en lugar de una polaridad binaria, el modelo distingue entre alegría, enfado, tristeza, miedo, amor y sorpresa, lo que permite segmentar el feedback de clientes con mayor granularidad.
- Enrutamiento de tickets de soporte: clasificar el tono emocional de un correo o mensaje de chat para derivarlo a un agente especializado o a un flujo de escalado cuando se detecta enfado o frustración.
- Monitorización de salud mental en foros: detectar señales de tristeza o miedo en textos de apoyo entre pares para que moderadores o profesionales puedan intervenir, siempre con supervisión humana y salvaguardas éticas.
- Anotación asistida de datasets: preetiquetar grandes corpus de frases con categorías emocionales antes de una revisión manual, reduciendo el coste de anotación gracias al throughput alto del modelo en CPU.
- Análisis de opinión en encuestas abiertas: procesar respuestas de texto libre en inglés y agregar la distribución emocional por segmento de usuarios o por pregunta.
- Filtrado previo en pipelines de datos: descartar o etiquetar contenido con carga emocional negativa antes de alimentar modelos generativos o sistemas de recomendación.

## Benchmarks y rendimiento

| Conjunto | Accuracy | Weighted-F1 | Macro-F1 |
|---|---|---|---|
| Validación | 0,9410 | 0,9408 | 0,9135 |
| Test | 0,9285 | 0,9273 | 0,8765 |

No se han publicado resultados comparativos con otros modelos ni métricas adicionales (precisión, recall por clase, matriz de confusión) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP32 (66,9 M de parámetros ocupan aproximadamente 268 MB en FP32 y 134 MB en FP16); el repositorio completo pesa 0,3 GB.
- GPU recomendadas: cualquier GPU moderna es sobredimensionada; funciona bien en T4, L4, RTX 3060, RTX 4090 e incluso en CPU.
- Cabe en cualquier GPU de consumo e integrada; también en dispositivos de borde y en CPU sin GPU.
- Opciones de despliegue: `transformers` (pipeline), Text Embeddings Inference (TEI), endpoints de Hugging Face, ONNX Runtime y `optimum` para exportación. No se documenta soporte GGUF ni llama.cpp, aunque la conversión es posible con herramientas externas.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en CPU y muy alto en GPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| iroha-kuchina/distilbert-emotion | 66,9 M | 512 tokens | Clasificación de emociones (6 clases, inglés) | Apache 2.0 | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | 67 M | 512 tokens | Análisis de sentimiento binario (inglés) | Apache 2.0 | Hugging Face |
| bhadresh-savani/distilbert-base-uncased-emotion | 67 M | 512 tokens | Clasificación de emociones (6 clases, inglés) | Apache 2.0 | Hugging Face |
| j-hartmann/emotion-english-distilroberta-base | 82 M | 512 tokens | Clasificación de emociones (7 clases, inglés) | MIT | Hugging Face |

No se dispone de métricas comparativas publicadas en la información proporcionada para contrastar el rendimiento de este modelo frente a las alternativas. La comparación se limita a parámetros, contexto, tarea y licencia.

## Limitaciones y advertencias

- Solo admite inglés; su uso en otros idiomas producirá predicciones poco fiables.
- Entrenado sobre el dataset `emotion`, de dominio y composición limitados; puede generalizar mal a registros muy distintos (jerga técnica, sarcasmo, texto literario).
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas con alta confianza en textos ambiguos o con emociones mixtas.
- No se documentan sesgos demográficos, culturales ni de dominio; al ser un modelo de emociones, es probable que herede sesgos del corpus de anotación, pero no hay análisis publicado.
- La model card no detalla hiperparámetros, composición del dataset ni protocolo de evaluación, lo que dificulta la reproducibilidad.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- No debe usarse como único criterio en aplicaciones sensibles (salud mental, moderación) sin supervisión humana y validación adicional.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/iroha-kuchina/distilbert-emotion
- Dataset `emotion` referenciado en la model card: no se proporciona URL directa en la información disponible.
- Paper de DistilBERT (referencia de la arquitectura base): no incluido en la información proporcionada.
