# leafiy/mia-sentiment-en-2b

## Resumen

mia-sentiment-en-2b es un modelo de clasificación de sentimiento en inglés desarrollado por el usuario leafiy, especializado en textos cortos. A partir de una pregunta de elección múltiple ("juzga la actitud general que expresa el autor"), el modelo devuelve en un único forward pass probabilidades calibradas para tres clases: negativo, neutral y positivo. Forma parte de la familia Mia, cuyo miembro original es el modelo chino mia-decider-2b, y se construye como un ajuste fino de este último sobre datos en inglés.

El modelo deriva de la cadena Qwen/Qwen3.5-2B-Base → Mapika/decider-2b v11 → mia-decider-2b, y cuenta con 1.882 millones de parámetros en formato bf16. La innovación principal no reside en una arquitectura nueva, sino en el enfoque de "modelo de decisión": las respuestas se leen directamente de los logits de las letras de opción en la posición de respuesta, lo que permite obtener distribuciones de probabilidad calibradas sin una cabeza de clasificación adicional.

Es relevante para desarrolladores que necesitan un clasificador de sentimiento ligero, rápido y con buena calibración, desplegable en una única GPU de consumo. El ajuste sobre 14.767 filas en inglés mejora la precisión de validación de 0,833 a 0,881 y reduce el error de calibración (ECE) de 0,068 a 0,028 respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3_5ForCausalLM), clasificación por logits de letra de opción |
| Parametros totales | 1.882 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluación con textos truncados a 1.000 caracteres) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, 3,8 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only basado en Qwen3.5-2B, ajustado sobre el modelo de decisión Mapika/decider-2b v11 y posteriormente sobre mia-decider-2b. La particularidad es que la clasificación se realiza formulando una pregunta de elección múltiple y leyendo los logits de las letras de opción en la posición de respuesta, lo que produce probabilidades calibradas directamente. El repositorio incluye `final/decider_config.json` con las temperaturas de calibración.

El entrenamiento consistió en una época sobre 14.767 filas en inglés más 2.606 filas de replay de datos generales de decisión de decider (15%). Se realizaron 101 pasos de optimizador de 32.768 tokens con learning rate 4e-6, warmup de 10 pasos, la mitad de las muestras con la pregunta al principio, `none_prob` a 0, bf16 y semilla 0; aproximadamente 8 minutos en una RTX 4090. Los datos provienen de fuentes reales y corpus públicos (DynaSent, TweetEval, Amazon Reviews 2023, GoEmotions, SST-5, entre otros), etiquetados por un LLM bajo criterios explícitos y filtrados por acuerdo con una segunda opinión o con la etiqueta original del corpus. La distribución final es 23% negativo, 49% neutral y 28% positivo.

## Capacidades

- Clasificación de sentimiento en tres clases (negativo, neutral, positivo) con probabilidades calibradas en un único forward pass.
- Manejo de sarcasmo: el elogio sarcástico se clasifica como negativo según los criterios del modelo.
- Distinción entre evaluación del autor y reporte factual: las declaraciones objetivas y las descripciones de eventos buenos o malos se clasifican como neutral.
- Procesamiento de textos cortos en inglés de dominios diversos: reseñas, tuits, documentos financieros, emociones y opiniones.
- Salida estructurada mediante el esquema de `decider.infer.Decider`, con acceso a `probabilities` por clase.
- Procesamiento por lotes con gestión de longitudes variables y caché de prefijo de las preguntas.
- No se documentan capacidades de generación de texto libre, tool calling, agentes, visión ni audio.

## Casos de uso

- Monitorización de opiniones en redes sociales: clasificar tuits y comentarios en tiempo real con un modelo de 2B que cabe en una GPU de consumo, aprovechando su entrenamiento específico en TweetEval y Tweet Sentiment Extraction.
- Análisis de reseñas de productos: procesar lotes de reseñas de Amazon o Yelp para extraer la distribución de sentimiento por producto, con precisión de 0,867 en Amazon Reviews 2023 según la evaluación publicada.
- Atención al cliente automatizada: enrutar tickets o mensajes según el sentimiento del usuario (negativo a cola prioritaria, positivo a satisfacción) usando las probabilidades calibradas para fijar umbrales de confianza.
- Análisis de sentimiento financiero: clasificar titulares y frases de informes con el modelo entrenado parcialmente en Financial PhraseBank, útil para señales de mercado a pequeña escala.
- Filtrado de contenido y moderación: detectar tono negativo o quejas en foros y comentarios para priorizar revisiones humanas, apoyándose en el bajo ECE (0,028) para umbrales fiables.
- Investigación en NLP: servir como baseline ligero y reproducible para experimentos de clasificación de sentimiento, con pesos abiertos, licencia Apache 2.0 y scripts de evaluación publicados.
- Procesamiento por lotes de documentos largos: truncar entradas a 1.000 caracteres (como en la evaluación) y clasificar grandes volúmenes con `schema.batch`, desactivando CUDA graphs para lotes de longitudes muy dispares.

## Benchmarks y rendimiento

Conjunto de validación (1.206 filas), comparando con mia-decider-2b:

| Metrica | mia-decider-2b | mia-sentiment-en-2b |
|---|---|---|
| Exactitud | 0,833 | 0,881 |
| Macro-F1 | 0,837 | 0,882 |
| Exactitud, corpus públicos (937 filas) | 0,807 | 0,866 |
| Exactitud, documentos reales (269 filas) | 0,914 | 0,937 |
| Precisión negativo | 0,975 | 0,915 |
| Recuerdo neutral | 0,951 | 0,867 |
| Recuerdo positivo | 0,807 | 0,898 |
| Error de calibración (ECE) | 0,068 | 0,028 |

Etiquetas originales de los conjuntos de test públicos:

| Test set | Filas | Exactitud mia-decider-2b | Exactitud mia-sentiment-en-2b | Macro-F1 mia-decider-2b | Macro-F1 mia-sentiment-en-2b |
|---|---|---|---|---|---|
| Amazon Reviews 2023 | 1.000 | 0,705 | 0,867 | 0,820 | 0,900 |
| DynaSent | 1.000 | 0,630 | 0,736 | 0,627 | 0,736 |
| Financial PhraseBank | 251 | 0,558 | 0,570 | 0,321 | 0,331 |
| SemEval-2018 Task 1 | 906 | 0,692 | 0,689 | 0,687 | 0,653 |
| SST-5 | 1.000 | 0,711 | 0,807 | 0,663 | 0,699 |
| Tweet Sentiment Extraction | 1.000 | 0,691 | 0,692 | 0,695 | 0,694 |
| TweetEval | 1.000 | 0,727 | 0,712 | 0,702 | 0,696 |
| Yelp | no disponible en la información | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bf16 ocupan 3,8 GB; con caché de prefijo y activaciones, se estima un consumo de 6-10 GB según el tamaño de lote y la longitud de entrada (estimación, no dato publicado).
- GPU recomendadas: RTX 4090 (el entrenamiento se completó en una en 8 minutos), A100 o H100 para lotes grandes.
- Cabe en GPUs de consumo: sí, en tarjetas con al menos 8-12 GB de VRAM (RTX 3080/4080/4090, entre otras).
- Advertencia de memoria: con lotes de longitudes muy dispares, las CUDA graphs (una por combinación de tamaño de lote y bucket de longitud) pueden llenar incluso una tarjeta de 48 GB; se recomienda desactivarlas con `SchemaEngine(d.eng, use_graphs=False, chat=d.chat)`.
- Opciones de despliegue: la librería `decider-ai>=1.4` con `torch` y `transformers>=5` (con soporte `qwen3_5`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mia-sentiment-en-2b | 1.882 M | no disponible | Clasificación por logits de opción, 3 clases | Apache 2.0 | Hugging Face |
| mia-decider-2b | no disponible | no disponible | Modelo de decisión en chino, base del anterior | no disponible | Hugging Face |
| Mapika/decider-2b | no disponible | no disponible | Modelo de decisión general (v11) | no disponible | Hugging Face |

No se dispone de datos de benchmarks de modelos alternativos comparables en la información proporcionada para establecer una comparación cuantitativa adicional.

## Limitaciones y advertencias

- Solo soporta inglés; no se ha entrenado ni evaluado en otros idiomas.
- La evaluación trunca los textos a 1.000 caracteres; entradas más largas pueden perder información relevante y requerir el mismo truncado.
- El modelo clasifica sentimiento según criterios subjetivos definidos por el autor (por ejemplo, el sarcasmo cuenta como negativo); puede no coincidir con las convenciones de otros conjuntos de datos.
- El rendimiento es desigual entre dominios: en Financial PhraseBank la exactitud es de 0,570 y el Macro-F1 de 0,331, muy por debajo de otros conjuntos.
- La precisión de la clase negativa baja de 0,975 a 0,915 y el recuerdo neutral de 0,951 a 0,867 respecto al modelo base, lo que indica un posible sesgo hacia la clase positiva (recuerdo positivo 0,898).
- Riesgo de alucinación inherente a los modelos de lenguaje, aunque limitado por la tarea de clasificación restringida a tres opciones.
- Los datos de documentos reales no se distribuyen, lo que limita la reproducibilidad completa del entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las licencias de los modelos base de la cadena (Qwen3.5-2B-Base, Mapika/decider-2b) antes de un despliegue en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/leafiy/mia-sentiment-en-2b
- Repositorio GitHub (configuraciones y evaluación): https://github.com/leafiy/mia-sentiment-en-2b
- Serie Mia en chino: https://github.com/leafiy/mia
- Modelo base Mapika/decider-2b: https://huggingface.co/Mapika/decider-2b
- Modelo predecesor mia-decider-2b: https://huggingface.co/leafiy/mia-decider-2b
