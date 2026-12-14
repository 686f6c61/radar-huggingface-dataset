# Juanpab07/xlm-roberta-16-ner-prostata-2026_JP07

## Resumen

El modelo `xlm-roberta-16-ner-prostata-2026_JP07` es un adaptador LoRA publicado por el usuario Juanpab07 sobre el checkpoint `FacebookAI/xlm-roberta-large-finetuned-conll02-spanish`. Se trata, por tanto, de un ajuste fino orientado a reconocimiento de entidades nombradas (NER) en el dominio de la próstata, según indica el nombre del repositorio. El modelo base es un XLM-RoBERTa large ya afinado para NER en castellano sobre el corpus CoNLL-2002.

El artefacto publicado no contiene pesos completos, sino un adaptador PEFT (LoRA) en formato safetensors que debe cargarse junto al modelo base. El repositorio tiene un tamaño de 0.0 GB, lo que es coherente con un adaptador de bajo rango y no con un modelo completo.

La relevancia de esta ficha es limitada: se trata de un experimento personal sin model card completada, sin licencia declarada y sin datos de evaluación independientes. Los resultados reportados por el autor (F1 de 0.9866 y accuracy de 0.9953 en el conjunto de evaluación) deben tomarse con cautela, ya que no se especifica el dataset de evaluación ni el esquema de etiquetas utilizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa large) con adaptador LoRA |
| Parametros totales | no disponible (el adaptador LoRA no declara rango ni numero de parametros entrenables) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (el modelo base XLM-RoBERTa large soporta 512 tokens, pero no se confirma en la model card) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; no se mencionan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (el modelo base esta orientado a castellano, pero la model card no lo declara) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base es XLM-RoBERTa large, un transformer encoder multilingue de tipo RoBERTa entrenado sobre datos multilingues, que en este caso ha sido previamente afinado para NER en castellano sobre CoNLL-2002. Sobre ese checkpoint se aplica un adaptador LoRA, lo que implica que solo se entrenan las matrices de bajo rango inyectadas en las capas del transformer, manteniendo congelados los pesos originales.

Según la model card, el entrenamiento se realizó con los siguientes hiperparámetros: learning rate de 0.0002, batch size de 16 (tanto en entrenamiento como en evaluación), semilla 42, optimizador AdamW con betas (0.9, 0.999) y epsilon 1e-08, scheduler lineal, 6 épocas y precisión mixta nativa (AMP). No se especifica el dataset de entrenamiento (aparece como "None dataset"), la composición de los datos, el esquema de etiquetas ni si hubo técnicas de regularización adicionales. Las versiones de framework declaradas son PEFT 0.22.0, Transformers 5.24.1, PyTorch 2.14.1+cu130, Datasets 5.0.1 y Tokenizers 0.23.3.

## Capacidades

- Reconocimiento de entidades nombradas (NER) en textos del dominio de la próstata, presumiblemente orientado a entidades biomédicas o clínicas.
- Clasificación token a token, propia de las tareas de sequence labeling.
- Herencia de las capacidades del modelo base XLM-RoBERTa large afinado para NER en castellano, aunque no se documentan explícitamente.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso.
- No se declaran capacidades multilingües específicas más allá de las del modelo base.
- No se declara modo de razonamiento (thinking mode), visión ni audio.

## Casos de uso

- Extracción de entidades clínicas en informes de próstata: el adaptador podría emplearse para identificar términos como localizaciones anatómicas, hallazgos patológicos o procedimientos en textos urológicos, siempre que el esquema de etiquetas coincida con el usado en el entrenamiento.
- Preprocesado de historiales clínicos: integración en pipelines de NLP médico para anonimizar o estructurar información de pacientes con patología prostática antes de su análisis posterior.
- Anotación asistida de corpus biomédicos: uso del modelo como preanotador en herramientas de etiquetado para acelerar el trabajo de anotadores humanos en dominios urológicos.
- Investigación académica en NER de dominio específico: punto de partida para experimentos de ajuste fino con LoRA en dominios clínicos restringidos.
- Filtrado y enriquecimiento de literatura científica: extracción de entidades de resúmenes o artículos sobre cáncer de próstata para construir bases de conocimiento.
- Prototipado rápido de sistemas de extracción de información: al ser un adaptador LoRA, permite cargar el modelo base y el adaptador con un coste de almacenamiento mínimo, lo que facilita experimentos en entornos con recursos limitados.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de evaluación (no se especifica el dataset ni el esquema de etiquetas):

| Metrica | Valor |
|---|---|
| Loss | 0.0285 |
| Precision | 0.9876 |
| Recall | 0.9856 |
| F1 | 0.9866 |
| Accuracy | 0.9953 |

Evolución durante el entrenamiento según la model card:

| Epoca | Step | Validation loss | Precision | Recall | F1 | Accuracy |
|---|---|---|---|---|---|---|
| 1.0 | 195 | 0.0289 | 0.9833 | 0.9912 | 0.9872 | 0.9955 |
| 2.0 | 390 | 0.0289 | 0.9858 | 0.9835 | 0.9847 | 0.9946 |
| 3.0 | 585 | 0.0285 | 0.9876 | 0.9856 | 0.9866 | 0.9953 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ni comparaciones con modelos similares.

## Requisitos de hardware

- El adaptador LoRA es de tamaño mínimo (repo de 0.0 GB); el coste real de inferencia lo determina el modelo base XLM-RoBERTa large.
- XLM-RoBERTa large tiene aproximadamente 560 millones de parámetros, por lo que en FP16 requiere del orden de 1.1 GB de VRAM solo para pesos, más memoria para activaciones y overhead.
- Cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4070, RTX 4090, así como en A100 y H100 sin problema.
- Despliegue posible con Transformers + PEFT, y con servidores de inferencia compatibles con PEFT como vLLM o TGI (sujeto a soporte del adaptador). No se documentan opciones GGUF ni llama.cpp.
- No se dispone de datos de latencia ni throughput medidos.

## Comparativa con modelos similares

No disponible. No se han encontrado en la información proporcionada modelos comparables de la misma categoría (NER clínico en castellano con adaptadores LoRA) con datos verificables.

## Limitaciones y advertencias

- Model card incompleta: no se especifica el dataset de entrenamiento, el esquema de etiquetas, el dominio exacto ni el conjunto de evaluación.
- Los resultados reportados (F1 0.9866) no son verificables de forma independiente y podrían reflejar sobreajuste al conjunto de evaluación o un esquema de etiquetas trivial.
- No se declara licencia, lo que impide determinar si el uso comercial está permitido.
- No se declaran sesgos conocidos, pero al derivar de un modelo base entrenado con datos multilingües y de un ajuste fino sobre un dataset no documentado, pueden existir sesgos de dominio y de idioma.
- Riesgo de alucinación en la extracción de entidades: al ser un modelo de clasificación token a token, puede etiquetar incorrectamente términos ambiguos o fuera de distribución.
- El adaptador está acoplado al checkpoint `FacebookAI/xlm-roberta-large-finetuned-conll02-spanish`; no es un modelo autónomo y requiere cargar el base.
- No se documentan limitaciones de contexto ni de idioma más allá de las del modelo base (512 tokens en XLM-RoBERTa).
- Para producción, se recomienda validar el modelo en un conjunto de datos propio del dominio prostático antes de confiar en las métricas declaradas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Juanpab07/xlm-roberta-16-ner-prostata-2026_JP07
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large-finetuned-conll02-spanish
