# FinText/Synthetic_BERT_Sentiment

## Resumen

FinText/Synthetic_BERT_Sentiment (denominado BERTsyn-Sentiment en su model card) es un clasificador BERT para análisis de sentimiento a nivel de frase en texto financiero. Lo desarrolla el equipo FinText y se inicializa a partir de google-bert/bert-base-uncased, sobre el que se aplica un ajuste fino supervisado.

El modelo resuelve el problema de la escasez de etiquetas en el dominio financiero: en lugar de entrenar con anotaciones humanas costosas, se apoya en supervisión sintética generada mediante el marco generate-tag-consensus descrito en el artículo *When Labels Are Scarce: Synthetic Supervision for Financial Text Analysis* (Rahimikia, Zhang y Poon, 2026). El conjunto de ajuste fino es una muestra equilibrada de 1.500 frases financieras sintéticas etiquetadas por consenso, con 500 ejemplos en cada una de las tres clases: Negative, Neutral y Positive.

Es relevante porque demuestra una vía práctica para construir clasificadores de dominio específico con muy pocos datos etiquetados reales, manteniendo la arquitectura estándar de BERT (encoder transformer, 110 millones de parámetros, contexto de 512 tokens) y una licencia permisiva Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base, google-bert/bert-base-uncased) |
| Parametros totales | 110 millones (BERT base; dato derivado del modelo base, no explicito en la model card) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (heredada de BERT base; no explicitada en la model card) |
| Tipos de cuantizacion | No disponible (pesos en punto flotante estándar; admite cuantización posterior con herramientas como ONNX, bitsandbytes o similar, no documentada por el autor) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de transformers (safetensors/PyTorch); tamano del repo 1,3 GB |

## Arquitectura y entrenamiento

El modelo es un BERT base de 12 capas y 110 millones de parámetros, inicializado desde google-bert/bert-base-uncased y ajustado para clasificación de secuencias en tres clases (Negative, Neutral, Positive), mapeadas como LABEL_0, LABEL_1 y LABEL_2 respectivamente. La entrada es una frase financiera en inglés y la salida es una etiqueta de sentimiento con su puntuación de confianza.

El ajuste fino se realizó sobre una muestra equilibrada de 1.500 frases sintéticas etiquetadas por consenso (500 por clase). La supervisión se construye con el marco generate-tag-consensus del artículo citado: se generan frases sintéticas en el dominio financiero, se etiquetan mediante múltiples anotadores o modelos y se retienen las etiquetas con consenso. La model card no detalla hiperparámetros de entrenamiento (tasa de aprendizaje, épocas, tamaño de lote, función de pérdida) ni la composición exacta del generador de datos sintéticos, por lo que esos datos se consideran no disponibles.

## Capacidades

- Clasificación de sentimiento a nivel de frase en texto financiero en inglés, con tres clases: Negative, Neutral y Positive.
- Inferencia directa mediante la pipeline text-classification de transformers.
- Compatible con text-embeddings-inference y endpoints compatibles, según las etiquetas del repositorio.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un clasificador discriminativo, no un modelo generativo.
- No dispone de modo thinking, visión, audio ni capacidades multimodales.
- Capacidad multilingüe limitada al inglés, al estar basado en bert-base-uncased.

## Casos de uso

- Análisis de sentimiento de titulares y noticias financieras: el modelo clasifica frases individuales en Negative, Neutral o Positive, lo que permite construir series temporales de sentimiento por empresa o sector a partir de feeds de noticias.
- Procesamiento de informes de resultados y comunicados: se pueden extraer frases relevantes de earnings calls o notas de prensa y clasificarlas para medir el tono de la dirección en cada trimestre.
- Señales de trading cuantitativo: integrado en un pipeline que puntúa titulares en tiempo real, el clasificador puede alimentar estrategias de sentimiento de mercado junto a datos de precios.
- Monitorización de riesgo reputacional: clasificación automática de menciones en medios y redes sobre una compañía para detectar cambios de tono negativos antes de que escalen.
- Filtrado y enriquecimiento de datasets financieros: etiquetado masivo de grandes corpus de texto financiero para tareas posteriores de búsqueda, agregación o entrenamiento de modelos mayores.
- Investigación académica en NLP financiero: como línea base reproducible para comparar métodos de supervisión sintética frente a etiquetado humano en tareas de sentimiento.
- Análisis de opiniones de analistas y reseñas de productos financieros: clasificación de comentarios cortos en inglés para agregar opiniones por entidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en precisión completa (FP32) para un BERT base de 110 millones de parámetros, y menos de 0,5 GB en FP16 o int8.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; funcionan A100, H100, RTX 4090, RTX 3090, T4 y GPUs consumer de gama media como RTX 3060.
- Cabe holgadamente en GPU consumer y también puede ejecutarse en CPU para cargas por lotes moderadas.
- Opciones de despliegue: transformers (pipeline), text-embeddings-inference (según las etiquetas del repo), exportación a ONNX o TorchScript para optimización, y servidores de inferencia compatibles con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al tratarse de un BERT base, el throughput esperado es alto en GPU, pero no hay cifras publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FinText/Synthetic_BERT_Sentiment | 110 M (BERT base) | 512 tokens | Sentimiento financiero (3 clases) | Apache 2.0 | Hugging Face |
| FinBERT (ProsusAI/finbert) | 110 M (BERT base) | 512 tokens | Sentimiento financiero (3 clases) | Apache 2.0 | Hugging Face |
| google-bert/bert-base-uncased | 110 M | 512 tokens | Clasificación general (base) | Apache 2.0 | Hugging Face |
| No disponible | - | - | - | - | - |

La comparativa con FinBERT es la más directa por tamaño, arquitectura y tarea, pero no se dispone de resultados de benchmarks del modelo evaluado que permitan comparar rendimiento numérico.

## Limitaciones y advertencias

- El ajuste fino se realizó con solo 1.500 frases sintéticas, lo que limita la cobertura de vocabulario y estilos financieros reales y puede reducir la generalización frente a datos de producción.
- Las etiquetas provienen de supervisión sintética por consenso, no de anotación humana directa, por lo que pueden heredar sesgos del generador y de los anotadores utilizados.
- Riesgo de alucinación no aplica en sentido generativo (es un clasificador), pero sí existe riesgo de clasificaciones erróneas o sobreconfiadas en frases ambiguas o fuera de dominio.
- El modelo solo procesa inglés y frases de hasta 512 tokens; textos más largos deben dividirse en fragmentos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base google-bert/bert-base-uncased impone sus propios términos que conviene revisar.
- No hay benchmarks publicados ni métricas de evaluación en la model card, por lo que el rendimiento real en producción no está verificado.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y ausencia de validación comunitaria.
- No se documentan hiperparámetros de entrenamiento ni el proceso exacto de construcción de los datos sintéticos, lo que dificulta la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/FinText/Synthetic_BERT_Sentiment
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Artículo citado: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7825304
- Perfil del autor en Hugging Face: https://huggingface.co/FinText
