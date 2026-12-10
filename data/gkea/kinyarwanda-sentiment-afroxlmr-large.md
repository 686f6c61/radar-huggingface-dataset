# Gkea/kinyarwanda-sentiment-afroxlmr-large

## Resumen

El modelo `Gkea/kinyarwanda-sentiment-afroxlmr-large` es un clasificador de sentimiento en tres clases (positivo, neutro, negativo) especializado en tuits escritos en kinyarwanda. Se construye mediante fine-tuning del modelo multilingüe AfroXLMR-large, desarrollado por Davlan, sobre el subconjunto en kinyarwanda del corpus AfriSenti (Muhammad et al., 2023), un conjunto de referencia para análisis de sentimiento en lenguas africanas. Lo publica el usuario Gkea bajo licencia CC-BY-4.0.

El problema que resuelve es concreto: el análisis de sentimiento en kinyarwanda, una lengua bantú con recursos escasos y escasa representación en los pipelines de PLN comerciales. Al partir de AfroXLMR-large, el modelo hereda una representación multilingüe entrenada sobre decenas de lenguas africanas, lo que le permite adaptarse con relativamente pocos datos supervisados (en torno a 3.300 tuits de entrenamiento).

Es relevante ahora por su nicho: permite monitorización de opinión pública en redes sociales en kinyarwanda, un idioma con millones de hablantes y con presencia creciente en plataformas digitales, pero con pocos modelos públicos especializados. No obstante, sus cifras de rendimiento (macro-F1 de 0,697 en test) y su volumen de datos de entrenamiento limitan su uso a escenarios de baja exigencia o como línea base para experimentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa large, AfroXLMR-large) |
| Parametros totales | 559.893.507 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (arquitectura XLM-RoBERTa, típicamente 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | Kinyarwanda (rw) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer basado en XLM-RoBERTa large, concretamente en el checkpoint AfroXLMR-large de Davlan, que adapta XLM-RoBERTa a lenguas africanas mediante entrenamiento continuado. Sobre esa base se aplica una cabeza de clasificación de secuencia con tres etiquetas (positivo, neutro, negativo).

El fine-tuning se realizó con el subconjunto en kinyarwanda del dataset AfriSenti-twitter-sentiment, con un total aproximado de 3.300 tuits. Los hiperparámetros documentados son: learning rate de 1e-05, batch size de 16, 5 épocas con retención de la mejor época (época 3) y semilla 42. No se documenta el uso de RLHF, DPO ni técnicas de decodificación especulativa, algo esperable en un modelo de clasificación. Tampoco se detalla la composición exacta del split de entrenamiento ni si hubo aumento de datos o balanceo de clases.

## Capacidades

- Clasificación de sentimiento en tres clases (positivo, neutro, negativo) para texto en kinyarwanda.
- Procesamiento de texto corto tipo tuit, el dominio para el que fue entrenado.
- Herencia de representaciones multilingües de AfroXLMR-large, aunque el uso previsto es exclusivamente en kinyarwanda.
- No soporta tool calling ni function calling: es un modelo de clasificación, no generativo.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe limitada: el autor declara únicamente `rw` como idioma soportado.

## Casos de uso

- Monitorización de opinión pública en redes sociales: el modelo clasifica tuits en kinyarwanda para agregar tendencias de sentimiento sobre eventos, marcas o figuras públicas, aprovechando que fue entrenado específicamente sobre ese dominio.
- Línea base para investigación en PLN de bajos recursos: sirve como punto de partida reproducible (semilla 42, hiperparámetros documentados) para comparar futuras aproximaciones en análisis de sentimiento en kinyarwanda.
- Moderación de comunidades digitales: permite priorizar revisiones humanas filtrando mensajes con sentimiento negativo en foros y plataformas con audiencia ruandesa.
- Análisis de satisfacción de clientes: clasificación de comentarios y reseñas cortas en kinyarwanda recogidas por canales de atención al cliente, siempre con supervisión humana dado el F1 moderado.
- Estudio académico de dinámicas sociales: análisis de polaridad en corpus de tuits para trabajos de sociología o comunicación sobre opinión en Ruanda.
- Enriquecimiento de datasets: etiquetado automático preliminar de grandes volúmenes de texto en kinyarwanda para su posterior revisión y curación manual.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 (test) | 0,697 |
| Accuracy (test) | 0,693 |
| F1 clase positiva | 0,740 |
| F1 clase neutra | 0,653 |
| F1 clase negativa | 0,697 |
| Tamano del conjunto de test | 1.026 tuits |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 2,2 GB para los pesos (559,9 M de parámetros); en fp16, aproximadamente 1,1 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una NVIDIA T4, RTX 3060 o superior es suficiente.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, entre otras.
- Opciones de despliegue: Hugging Face Transformers (pipeline de text-classification), Text Embeddings Inference (TEI) para servir clasificadores, o exportación a ONNX. No hay pesos GGUF publicados, por lo que llama.cpp y Ollama no están disponibles de forma nativa.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gkea/kinyarwanda-sentiment-afroxlmr-large | 559,9 M | no disponible | Macro-F1 0,697 (test propio) | CC-BY-4.0 | Hugging Face |
| Davlan/afro-xlmr-large (base) | ~560 M | no disponible | no aplica (modelo base, sin cabeza de clasificación) | no disponible en esta ficha | Hugging Face |
| XLM-RoBERTa large | ~560 M | 512 tokens | no evaluado en kinyarwanda en esta ficha | MIT | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Entrenado con solo unos 3.300 tuits: el volumen de datos es reducido y limita la generalización.
- La clase neutra es la más débil (F1 0,653); los anuncios, la ironía y los chistes se clasifican mal con frecuencia, según el propio autor.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de etiquetado erróneo en textos ambiguos o fuera de dominio.
- Dominio restringido a tuits: el rendimiento en textos formales, literarios o de otra longitud no está validado.
- Solo soporta kinyarwanda; no debe usarse con otras lenguas aunque herede representaciones multilingües.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero conviene revisar los términos del dataset AfriSenti y del modelo base AfroXLMR-large para producción.
- Con 7 descargas y 0 likes, el modelo tiene muy poca validación comunitaria; se recomienda evaluarlo en el dominio objetivo antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gkea/kinyarwanda-sentiment-afroxlmr-large
- Modelo base AfroXLMR-large: https://huggingface.co/Davlan/afro-xlmr-large
- Dataset AfriSenti-twitter-sentiment: https://huggingface.co/datasets/shmuhammad/AfriSenti-twitter-sentiment
- Referencia AfriSenti (Muhammad et al., 2023): no disponible enlace directo en la información proporcionada
