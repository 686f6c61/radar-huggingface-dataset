# LABR-PEFT-Sent-Benchmark/CAMeLBERT_dora_1000-shot_seed_789

## Resumen

CAMeLBERT_dora_1000-shot_seed_789 es un adaptador PEFT (LoRA con variante DoRA) entrenado sobre el modelo base CAMeL-Lab/bert-base-arabic-camelbert-mix. Lo publica el espacio de Hugging Face LABR-PEFT-Sent-Benchmark, que por su nombre sugiere un benchmark de clasificación de sentimiento en árabe con fine-tuning eficiente de parámetros en régimen de pocos ejemplos (1000-shot). El adaptador se distribuye como pesos safetensors compatibles con la librería PEFT 0.22.0 y se aplica sobre el encoder BERT multilingüe específico para árabe de CAMeL Lab.

El modelo base camelbert-mix es un transformer encoder BERT-base (aproximadamente 110 millones de parámetros) preentrenado sobre una mezcla de datos árabes clásicos, dialectales y modernos. El adaptador DoRA modifica un subconjunto de pesos para la tarea concreta de sentimiento, manteniendo congelado el backbone y reduciendo drásticamente el coste de entrenamiento y almacenamiento.

La relevancia de esta ficha es acotada: se trata de un artefacto experimental de benchmark, no de un modelo listo para producción. La model card está prácticamente vacía (todos los campos aparecen como "[More Information Needed]"), no hay métricas publicadas, ni licencia declarada, ni idiomas especificados, y el repositorio tiene 0 descargas y 0 likes en el momento de la consulta. Se documenta aquí como referencia técnica para quien evalúe adaptadores PEFT sobre BERT árabe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-base) con adaptador DoRA (PEFT/LoRA) |
| Parametros totales | No disponible (el adaptador no declara su recuento; el base camelbert-mix es BERT-base, ~110 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el base camelbert-mix es BERT-base, 512 tokens tipicamente) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el base camelbert-mix esta orientado a arabe) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se construye sobre CAMeL-Lab/bert-base-arabic-camelbert-mix, un encoder BERT-base preentrenado con una mezcla de corpus árabes (clásico, dialectal y moderno). Sobre ese backbone se aplica un adaptador DoRA (Weight-Decomposed Low-Rank Adaptation), una variante de LoRA que descompone los pesos en magnitud y dirección para mejorar la estabilidad del ajuste fino con pocos parámetros entrenables. La librería declarada es PEFT 0.22.0 y el tag `lora` confirma la familia de adaptadores.

No hay información sobre el dataset de entrenamiento, el número de tokens, la composición de los datos, ni si hubo etapas de RLHF o DPO (no aplica en un encoder de clasificación). El nombre del repositorio (`1000-shot_seed_789`) sugiere un régimen de 1000 ejemplos por clase o por tarea y una semilla concreta (789), pero esto es una inferencia a partir del identificador y no un dato confirmado en la model card. No se declaran hiperparámetros, régimen de precisión ni infraestructura de cómputo.

## Capacidades

- Clasificación de texto (presumiblemente sentimiento en árabe, según el nombre del benchmark), no generación.
- Ajuste fino eficiente de parámetros mediante DoRA sobre un encoder BERT-base.
- Compatible con el ecosistema PEFT/Transformers para cargar el adaptador sobre el modelo base.
- No se declaran capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidades multilingües: no declaradas; el base está orientado al árabe.
- No hay demos, pipelines ni ejemplos de uso publicados.

## Casos de uso

- Clasificación de sentimiento en árabe: cargar el adaptador sobre camelbert-mix y usarlo para etiquetar reseñas o comentarios, aprovechando el ajuste con 1000 ejemplos por clase.
- Evaluación de adaptadores PEFT: servir como punto de comparación en experimentos de DoRA frente a LoRA estándar sobre el mismo backbone.
- Reproducción de benchmarks: útil para replicar el protocolo 1000-shot con la semilla 789 y contrastar resultados con otros seeds del mismo espacio LABR-PEFT-Sent-Benchmark.
- Moderación de contenido en árabe: adaptar el clasificador a etiquetas de toxicidad o spam, aunque requeriría reentrenamiento del adaptador.
- Análisis de opiniones en redes sociales árabes: pipeline de inferencia por lotes con Transformers sobre CPU o GPU pequeña, dado el tamaño del encoder.
- Investigación en eficiencia de parámetros: medir la degradación de rendimiento al reducir el número de parámetros entrenables en tareas de clasificación con pocos datos.
- Base para fine-tuning posterior: partir del adaptador y continuar el ajuste con un dataset propio en árabe, manteniendo el backbone congelado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un BERT-base en fp32 ocupa aproximadamente 440 MB de pesos; en fp16 unos 220 MB. El adaptador DoRA añade una fracción pequeña (típicamente <1 % del total de parámetros). Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamaño del backbone, cualquier GPU con al menos 2 GB de VRAM es suficiente (GTX 1650, RTX 3060, RTX 4090, A100, H100).
- Cabe en GPU consumer: sí, en todas las GPU modernas con 2 GB o más de VRAM.
- Opciones de despliegue: Transformers + PEFT (carga del adaptador), vLLM no aplica de forma nativa a un encoder de clasificación, llama.cpp/Ollama no soportan este formato de adaptador PEFT directamente.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CAMeLBERT_dora_1000-shot_seed_789 (este) | Adaptador sobre BERT-base (~110 M) | No disponible | Clasificación (presumiblemente sentimiento árabe) | No disponible | Hugging Face, 0 descargas |
| CAMeL-Lab/bert-base-arabic-camelbert-mix | ~110 M | 512 tokens (BERT-base) | Encoder base árabe | No disponible en esta ficha | Hugging Face, ampliamente usado |
| MARBERT (UBC-NLP) | ~110 M | 512 tokens | Encoder base árabe dialectal | No disponible en esta ficha | Hugging Face |
| AraBERT v2 (aubmindlab) | ~110 M | 512 tokens | Encoder base árabe | No disponible en esta ficha | Hugging Face |

La comparativa se limita a la familia de encoders BERT árabes; no hay datos de rendimiento del adaptador para contrastar métricas.

## Limitaciones y advertencias

- Model card prácticamente vacía: todos los campos de descripción, licencia, idiomas, datos y evaluación aparecen como "[More Information Needed]".
- Sin licencia declarada: no se puede asumir uso comercial permitido; hay que contactar con el autor o consultar la licencia del modelo base.
- Sin métricas publicadas: no hay evidencia de calidad del adaptador más allá del nombre del benchmark.
- Repositorio con 0 descargas y 0 likes: artefacto experimental, sin validación comunitaria.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas por sesgo del dataset de entrenamiento (no documentado).
- Sesgos conocidos: no documentados; el base camelbert-mix puede heredar sesgos de los corpus árabes usados en su preentrenamiento.
- Limitación de contexto: al ser un encoder BERT-base, el contexto efectivo es de 512 tokens como máximo (dato del backbone, no confirmado en esta ficha).
- El identificador sugiere una semilla y un régimen 1000-shot concretos; los resultados no son necesariamente representativos de otros seeds o tamaños de muestra.
- No apto para producción sin una evaluación previa sobre el dominio objetivo y sin aclarar la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/LABR-PEFT-Sent-Benchmark/CAMeLBERT_dora_1000-shot_seed_789
- Modelo base: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-mix
- Paper de referencia PEFT/LoRA citado en los tags: https://arxiv.org/abs/1910.09700
- Librería PEFT: https://github.com/huggingface/peft
- Organización CAMeL Lab: https://huggingface.co/CAMeL-Lab
