# LABR-PEFT-Sent-Benchmark/CAMeLBERT_qdora_25-pct_seed_2024

## Resumen

CAMeLBERT_qdora_25-pct_seed_2024 es un adaptador PEFT (LoRA con inicialización QDoRA) publicado en Hugging Face por el usuario LABR-PEFT-Sent-Benchmark. El adaptador se aplica sobre el modelo base CAMeL-Lab/bert-base-arabic-camelbert-mix, un encoder BERT preentrenado en árabe por el CAMeL Lab de la Universidad de Nueva York en Abu Dabi. Por el nombre del repositorio y del autor, el adaptador parece orientado a tareas de análisis de sentimiento (Sent) en árabe, aunque la model card no lo confirma explícitamente.

El artefacto es un adaptador de bajo rango, no un modelo completo: el repositorio pesa 0.0 GB y contiene únicamente los pesos del adaptador en formato safetensors junto con la configuración PEFT. Para utilizarlo es necesario descargar por separado el modelo base CAMeL-BERT mix y cargar el adaptador mediante la librería peft. La nomenclatura "25-pct" sugiere que se entrenó con un 25 % de los datos disponibles, y "seed_2024" indica una semilla concreta de entrenamiento, lo que apunta a un experimento de ablation o de reproducibilidad más que a un modelo listo para producción.

La relevancia de esta ficha es limitada: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, sin model card cumplimentada, sin licencia declarada y sin resultados de evaluación publicados. Resulta útil como referencia para quienes replican experimentos de PEFT sobre modelos árabes, pero no como componente de un sistema en producción sin una validación adicional por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QDoRA) sobre BERT base (transformer encoder) |
| Parametros totales | No disponible (el adaptador es de bajo rango; el modelo base CAMeL-BERT mix tiene aproximadamente 110 M de parámetros, dato no confirmado en la información proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base BERT suele limitarse a 512 tokens, dato no confirmado en la información proporcionada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el modelo base está especializado en árabe) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se construye sobre CAMeL-Lab/bert-base-arabic-camelbert-mix, un encoder BERT entrenado específicamente para árabe por el CAMeL Lab. La técnica declarada en los tags es LoRA, y el nombre del repositorio indica QDoRA, una variante de DoRA (Weight-Decomposed Low-Rank Adaptation) con inicialización QLoRA, que descompone los pesos en magnitud y dirección y aplica la actualización de bajo rango sobre la componente direccional. El sufijo "25-pct" sugiere un entrenamiento sobre el 25 % del conjunto de datos, y "seed_2024" fija la semilla de inicialización y mezcla de datos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO (poco habitual en un encoder de clasificación), ni los hiperparámetros del adaptador (rango, alpha, dropout). La model card es una plantilla sin cumplimentar. La única referencia técnica es el paper de Lacoste et al. (2019) sobre el impacto ambiental, citado en la plantilla estándar de Hugging Face y no como contribución del autor.

## Capacidades

- Clasificación de texto: el adaptador se aplica sobre un encoder BERT, por lo que su uso esperado es la clasificación de secuencias (probablemente análisis de sentimiento en árabe, según el nombre del repositorio).
- Extracción de representaciones: al ser un encoder, puede emplearse para obtener embeddings contextuales de texto árabe.
- Ajuste fino adicional: al ser un adaptador PEFT, puede combinarse con otros adaptadores o seguir entrenándose con peft.
- Tool calling / function calling: no soportado; es un encoder de clasificación, no un modelo generativo.
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingües: no disponibles; el modelo base está especializado en árabe.
- Modo thinking, visión o audio: no soportado.
- Generación de texto libre: no soportado de forma nativa (BERT no es un modelo causal).

## Casos de uso

- Clasificación de sentimiento en árabe: cargar el modelo base CAMeL-BERT mix y aplicar el adaptador con peft para predecir polaridad en reseñas o tuits en árabe. Adecuado por la especialización del encoder base en árabe, aunque requiere validación previa dado que no hay métricas publicadas.
- Experimentos de reproducibilidad en PEFT: usar el adaptador como punto de partida para replicar el efecto de QDoRA con un 25 % de datos y semilla 2024, comparándolo con otras configuraciones del mismo benchmark.
- Investigación sobre eficiencia de adaptadores: analizar el impacto del submuestreo de datos (25 %) en la calidad final frente a adaptadores entrenados con el conjunto completo.
- Extracción de embeddings para búsqueda semántica en árabe: emplear el encoder con el adaptador como extractor de features para indexar documentos y consultas en un motor vectorial.
- Filtrado de contenido en pipelines de moderación: clasificar textos árabes por sentimiento o toxicidad (si el adaptador se entrenó para ello) como paso previo a una revisión humana.
- Baseline en benchmarks de PEFT multilingües: servir como referencia de bajo coste computacional en comparaciones con adaptadores entrenados sobre modelos multilingües como XLM-R o mBERT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para el modelo base BERT (~110 M de parámetros) más el adaptador; en fp16, alrededor de 250-300 MB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090); también funciona en CPU para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM; incluso en CPU con latencias aceptables para clasificación.
- Opciones de despliegue: transformers + peft (referencia), ONNX Runtime tras fusión del adaptador, TorchServe o FastAPI con el pipeline de clasificación. llama.cpp, vLLM y Ollama no son aplicables de forma nativa a un encoder BERT con adaptador PEFT.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y del tamaño de lote. Para BERT base en una RTX 4090 se esperan varios cientos de secuencias por segundo, pero no se ha medido para este adaptador concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CAMeLBERT_qdora_25-pct_seed_2024 | Adaptador sobre BERT base (~110 M) | No disponible | No disponible | Hugging Face, 0 descargas |
| CAMeL-Lab/bert-base-arabic-camelbert-mix (modelo base) | ~110 M (no confirmado) | No disponible | No disponible | Hugging Face, ampliamente utilizado |
| UBC-NLP/MARBERT | ~110 M | 512 tokens | MIT (habitual, no confirmado) | Hugging Face |
| FacebookAI/xlm-roberta-base | ~278 M | 512 tokens | MIT | Hugging Face |

La comparación directa con MARBERT o XLM-R es imperfecta: este repositorio es un adaptador, no un modelo completo, y no publica métricas. Frente a un fine-tuning completo de CAMeL-BERT, el adaptador ofrece un coste de almacenamiento mucho menor a cambio de una posible pérdida de rendimiento no cuantificada.

## Limitaciones y advertencias

- Model card sin cumplimentar: no hay información sobre datos de entrenamiento, hiperparámetros ni evaluación, lo que impide valorar su calidad.
- Sin licencia declarada: no se puede asumir uso comercial permitido; es necesario contactar con el autor antes de cualquier despliegue en producción.
- Cero descargas y cero likes: no hay evidencia de uso ni validación por parte de la comunidad.
- Entrenado presumiblemente con solo el 25 % de los datos: mayor riesgo de infraajuste y de sesgos derivados de la muestra reducida.
- Dependencia del modelo base: el adaptador solo funciona junto con CAMeL-Lab/bert-base-arabic-camelbert-mix; no es un modelo autónomo.
- Especialización en árabe: no apto para otros idiomas sin un modelo base distinto.
- Riesgo de alucinación no aplicable en sentido estricto (es un encoder de clasificación), pero sí de clasificaciones erróneas o poco calibradas.
- Sesgos potenciales heredados del corpus árabe de preentrenamiento del modelo base, no documentados.
- No apto para generación de texto, agentes ni tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/LABR-PEFT-Sent-Benchmark/CAMeLBERT_qdora_25-pct_seed_2024
- Modelo base: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-mix
- Paper de PEFT: https://arxiv.org/abs/1910.09700
- Librería PEFT: https://github.com/huggingface/peft
- CAMeL Lab: https://camel.abudhabi.nyu.edu/
