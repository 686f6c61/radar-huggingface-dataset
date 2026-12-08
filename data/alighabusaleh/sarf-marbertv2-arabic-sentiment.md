# alighabusaleh/SARF-MARBERTv2-Arabic-Sentiment

## Resumen

SARF-MARBERTv2 es un clasificador de sentimiento en tres clases (negativo, neutro, positivo) especializado en árabe dialectal. Lo desarrolla el Text Technology Lab de la Universidad Goethe de Fráncfort (Ali Abusaleh, Bhuvanesh Verma y Alexander Mehler) y se apoya en el encoder MARBERTv2 de UBC-NLP, un modelo BERT preentrenado específicamente para árabe y sus variedades dialectales. El modelo resuelve un problema clásico del procesamiento del árabe: la enorme variabilidad morfológica y ortográfica entre dialectos, que degrada los clasificadores entrenados solo con árabe estándar moderno (MSA).

La innovación central es la fusión multivista: cada frase se procesa en tres representaciones morfológicas (forma superficial normalizada, raíz ligera y raíz consonántica) que pasan por el mismo encoder compartido y se combinan mediante atención cruzada de ocho cabezas. Sobre esa representación fusionada se aplican ramas CNN y LSTM antes de la capa de clasificación. El modelo tiene unos 167,5 millones de parámetros y una longitud máxima de secuencia de 128 tokens.

Es relevante porque corresponde exactamente al sistema presentado por TTLab a la tarea compartida AraSentEval 2026 (OSACT7, LREC 2026), donde obtuvo un macro-F1 de 0,9263 en el conjunto de test oficial y quedó segundo de 15 equipos. Los pesos publicados son idénticos bit a bit al checkpoint de entrenamiento original y reproducen las 312 predicciones del envío a la competición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT multivista (MARBERTv2 compartido) + atención cruzada + CNN y LSTM |
| Parametros totales | 167.511.011 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud máxima de secuencia en entrenamiento e inferencia) |
| Tipos de cuantizacion | no disponible (repo con safetensors y ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | Árabe: MSA, egipcio, saudí, jordano y marroquí (dariya) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de MARBERTv2 y lo aplica tres veces con pesos compartidos sobre tres vistas morfológicas de la misma frase. La vista superficial elimina URLs y dígitos, quita diacríticos y tatweel, colapsa caracteres repetidos y normaliza variantes de alef y hamza (أ إ آ → ا, ؤ → و, ئ → ي). La vista de raíz ligera usa el stemmer Snowball árabe de PyStemmer y la vista de raíz consonántica emplea `ArabicLightStemmer.get_root()` de Tashaphyne. Las tres secuencias de estados ocultos se fusionan con una atención cruzada compartida de ocho cabezas donde las consultas provienen de la vista superficial y las claves y valores de las vistas de stem y raíz; el resultado es la media de los tres tensores. Sobre la vista superficial se aplica una CNN con filtros de tamaño 3, 4 y 5 (200 filtros cada uno) y sobre la representación fusionada un LSTM unidireccional de 128 unidades con mean-pooling. Ambas ramas se concatenan (728 dimensiones), pasan por dropout de 0,3 y una capa lineal de tres clases.

El entrenamiento tuvo dos etapas con los mismos hiperparámetros (AdamW, weight decay 0,02, batch de 128, longitud máxima de 128, pérdida de entropía cruzada). La primera etapa hace 10 épocas sobre reseñas hoteleras en árabe de SemEval-2016 Task 5 ABSA con etiquetas a nivel de frase y deduplicadas, a una tasa de aprendizaje de 1,24e-4. La segunda etapa hace 10 épocas de adaptación dialectal a una tasa diez veces menor (1,24e-5) sobre el conjunto de entrenamiento de AraSentEval 2026, formado por 1.731 frases equilibradas entre dariya, saudí, jordano y MSA. No se documenta RLHF ni DPO; es un ajuste supervisado clásico.

## Capacidades

- Clasificación de sentimiento en tres clases (negativo, neutro, positivo) sobre texto árabe, incluyendo variedades dialectales.
- Manejo explícito de morfología árabe mediante triple vista (superficial, stem y raíz), lo que mejora la robustez ante variación ortográfica y dialectal.
- Normalización de texto ruidoso: URLs, dígitos, diacríticos, tatweel, caracteres repetidos y variantes de alef y hamza.
- Extracción de características: la etiqueta `feature-extraction` y el método `encode()` permiten obtener las seis matrices de entrada (input_ids y attention_mask para cada vista) y reutilizarlas en pipelines propios.
- Salida de probabilidades por clase mediante `predict(..., return_probs=True)`.
- Inferencia en navegador a través de la demo de Spaces del autor.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio: es un clasificador de secuencia, no un modelo generativo.
- Capacidad multilingüe limitada al árabe; no cubre otras lenguas.

## Casos de uso

- Análisis de opiniones en turismo y hostelería: el modelo se entrenó con reseñas de hoteles y está adaptado a dialectos magrebíes y del Golfo, por lo que puede puntuar automáticamente reseñas de plataformas como Booking o TripAdvisor en árabe dialectal y agregar la distribución de sentimiento por establecimiento.
- Monitorización de reputación en redes sociales: clasificar tuits y comentarios en egipcio, saudí, jordano o dariya para detectar crisis de marca; la normalización de texto ruidoso (URLs, repeticiones, variantes ortográficas) encaja con el lenguaje informal de redes.
- Enrutado de atención al cliente: usar la etiqueta de sentimiento como señal para derivar conversaciones negativas a agentes humanos y positivas a respuestas automáticas, con la ventaja de que el modelo procesa frases cortas (hasta 128 tokens) con baja latencia en CPU.
- Análisis de encuestas y formularios abiertos: clasificar respuestas de texto libre en árabe dialectal recogidas en estudios de mercado en países del norte de África y Oriente Próximo, donde el MSA no refleja el habla real de los encuestados.
- Filtrado de reseñas en aplicaciones de comercio electrónico: priorizar reseñas negativas para revisión manual y calcular puntuaciones medias de sentimiento por producto, aprovechando la salida de probabilidades para umbrales ajustables.
- Investigación en morfología árabe: servir como línea base reproducible para estudiar el impacto de la raíz y el stem en tareas de clasificación, ya que el código y los pesos están publicados y el autor confirma que reproducen exactamente el envío a la competición.
- Moderación de contenido y detección de toxicidad (con reentrenamiento): la arquitectura de clasificación de secuencias puede reutilizarse cambiando la cabeza de clasificación, aunque requeriría un conjunto de datos etiquetado propio.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Modelo | Dataset | Métrica | Valor |
|---|---|---|---|
| SARF-MARBERTv2 | AraSentEval 2026 (OSACT7), test oficial | Macro-F1 | 0,9263 |

El autor indica que el modelo quedó segundo de 15 equipos en la tarea compartida. No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros), ni comparativas numéricas con modelos alternativos en la misma tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en FP32 (167,5 M de parámetros) y alrededor de 0,35 GB en FP16; el repo ocupa 0,9 GB e incluye pesos en safetensors y ONNX.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; una RTX 4090, A100 o H100 funcionan sobradamente, pero el modelo es lo bastante pequeño para ejecutarse en CPU con latencia aceptable para frases cortas.
- Cabe en GPU de consumo: sí, en cualquier tarjeta moderna (GTX 1650, RTX 3060, RTX 4090) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requiere PyStemmer, tashaphyne y pyarabic), ONNX Runtime para el export incluido, y servido detrás de un wrapper propio; no se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles en la información proporcionada. La restricción práctica es que hay que rellenar siempre a 128 tokens (padding fijo), lo que fija el coste por muestra independientemente de la longitud real de la frase.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SARF-MARBERTv2 | 167,5 M | 128 tokens | Sentimiento 3 clases en árabe dialectal | CC-BY-4.0 | Hugging Face, ONNX, demo en Spaces |
| MARBERTv2 (base) | ~163 M | 512 tokens | Representaciones de texto árabe (fine-tuning) | no disponible en la información | Hugging Face (UBC-NLP) |
| MARBERT (v1) | ~163 M | 512 tokens | Representaciones de texto árabe (fine-tuning) | no disponible en la información | Hugging Face (UBC-NLP) |

La comparación numérica de rendimiento con alternativas no está disponible en la información proporcionada. Como referencia cualitativa, SARF-MARBERTv2 añade sobre MARBERTv2 la fusión morfológica multivista y la cabeza CNN/LSTM, pero reduce la longitud de contexto efectiva a 128 tokens y requiere código personalizado.

## Limitaciones y advertencias

- Dominio restringido: el ajuste se hizo sobre reseñas de hoteles y el conjunto de AraSentEval 2026; el rendimiento en otros dominios (noticias, textos legales, conversación técnica) no está validado.
- Cobertura dialectal limitada a egipcio, saudí, jordano, dariya marroquí y MSA; otros dialectos (iraquí, levantino del norte, yemení) no se mencionan.
- Contexto máximo de 128 tokens: frases o documentos más largos se truncan, lo que puede perder información en reseñas extensas.
- Requisito estricto de padding a 128 tokens: si se tokeniza con padding dinámico, las predicciones divergen de los resultados publicados; es un caveat importante para producción.
- Dependencia de código personalizado (`trust_remote_code=True`) y de tres paquetes externos (PyStemmer, tashaphyne, pyarabic), lo que añade superficie de mantenimiento y riesgo de seguridad al cargar código remoto.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificaciones erróneas en frases ambiguas, sarcásticas o con sentimiento mixto; la clase neutra puede absorber casos límite.
- Sesgos potenciales derivados del corpus de entrenamiento (reseñas hoteleras y un conjunto de competición de 1.731 frases), con posible desequilibrio por región o género textual.
- Licencia CC-BY-4.0: permite uso comercial con atribución; hay que citar a los autores y conservar el aviso de licencia.
- El resultado de 0,9263 está declarado por el autor y marcado como no verificado en el model-index; conviene reproducirlo antes de tomar decisiones de producción.
- Solo árabe: no admite texto en otros idiomas ni transliteración latina (arabizi) de forma fiable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alighabusaleh/SARF-MARBERTv2-Arabic-Sentiment
- Modelo base MARBERTv2: https://huggingface.co/UBC-NLP/MARBERTv2
- Paper (ACL Anthology): https://aclanthology.org/2026.osact-1.35/
- Código: https://github.com/aliabusaleh/ArabicSentimentAnalysis_AraSentEval_2026
- Demo en Spaces: https://huggingface.co/spaces/alighabusaleh/dialectal-arabic-demos
- Dataset de entrenamiento (SemEval-2016 ABSA árabe): https://huggingface.co/datasets/srinivasbilla/semeval-2016-absa-reviews-arabic
