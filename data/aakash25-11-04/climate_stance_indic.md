# Aakash25-11-04/Climate_Stance_Indic

## Resumen

Indic Climate Stance (Hindi / Bengali) es un sistema de clasificación de postura (stance detection) desarrollado por Aakash25-11-04 que determina si un comentario en hindi o bengali se posiciona a favor, en contra o de forma neutra respecto a la afirmación "Climate change and global warming is a serious concern". El modelo resuelve un problema concreto de análisis de discurso climático en lenguas indias, un ámbito donde no existían datos de entrenamiento oficiales y donde los sistemas multilingües genéricos rinden de forma deficiente ante texto romanizado y code-mixed.

La versión actual (v2) no es un único transformer, sino un ensemble de peso equitativo compuesto por 11 miembros: 8 transformers afinados (seis variantes de MuRIL y dos de XLM-R, en dos rondas de entrenamiento) y 3 modelos clásicos (TF-IDF con Complement Naive Bayes, TF-IDF con regresión logística y embeddings BGE-M3 con regresión logística). El repositorio incluye además un único modelo MuRIL en la raíz, pensado como alternativa rápida con menor coste computacional.

El conjunto de parámetros reportado en safetensors asciende a 237.558.531, correspondiente al transformer base MuRIL (BERT multilingüe adaptado a lenguas indias). El repositorio ocupa 9,9 GB debido a que contiene todos los pesos del ensemble. Es relevante ahora porque ofrece una evaluación rigurosa sobre un gold set escrito a mano de 306 comentarios y una suite de desafíos de 1.084 pruebas que mide robustez ante negación, sarcasmo, romanización, code-mixing y errores tipográficos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Ensemble: 8 transformers (MuRIL x6, XLM-R x2) + 3 modelos clásicos (TF-IDF + Complement NB, TF-IDF + LR, BGE-M3 + LR) |
| Parámetros totales | 237.558.531 (modelo base MuRIL en safetensors) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Hindi (hi), bengali (bn), inglés (en), incluyendo texto romanizado y code-mixed |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El sistema combina dos familias de enfoques. Por un lado, transformers encoder-only afinados para clasificación de secuencias: MuRIL, un BERT multilingüe preentrenado específicamente con corpus de lenguas indias, y XLM-R, el encoder multilingüe de referencia. Por otro, modelos clásicos sobre representaciones TF-IDF y sobre embeddings densos de BGE-M3. La predicción final se obtiene promediando con peso equitativo las probabilidades de los 11 miembros sobre las tres clases (Favour, Against, None). El transformer individual se usa con entrada de par (comentario + afirmación en inglés).

El entrenamiento parte de una carencia de datos: no existía un corpus de stance climático en hindi o bengali. El autor construyó el conjunto traduciendo con NLLB-200 datasets públicos en inglés (SemEval-2016 Task 6 con objetivo climático, GWSD y ClimateStance), filtrando las traducciones por similitud semántica con LaBSE (coseno >= 0,75), añadiendo titulares en bengalí de Dhoroni, copias romanizadas y code-mixed, y comentarios sintéticos por plantilla. La v2 incorpora 3.994 ejemplos de contraste dirigidos (negación citada, sarcasmo, preocupación implícita, objetivo distinto) filtrados para eliminar solapamiento con test y validación (Jaccard de 4-gramas de caracteres >= 0,45), alcanzando 23.272 filas de entrenamiento. La selección de modelo se hizo sobre un conjunto de validación manuscrito de 108 comentarios, nunca sobre el test.

## Capacidades

- Clasificación de postura en tres clases (Favour, Against, None) respecto a una afirmación climática fija.
- Procesamiento de texto en escritura nativa (devanagari, bengalí), romanizado y code-mixed hindi-inglés y bengalí-inglés.
- Robustez medida ante negación, sarcasmo, conspiración, texto implícito, errores tipográficos, emojis y alargamientos.
- Clasificación por lotes mediante script de línea de comandos (`scripts/predict.py`).
- Salida de probabilidades por clase, lo que permite umbrales ajustables.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Análisis de discurso climático en redes sociales: procesar secciones de comentarios en hindi y bengali para cuantificar la proporción de posturas a favor y en contra, aprovechando la robustez ante romanización y code-mixing que domina en plataformas como X o YouTube.
- Investigación académica sobre percepción climática en India: el modelo permite etiquetar corpus de encuestas abiertas y comentarios públicos con una métrica de acuerdo entre anotadores documentada (macro F1 de 0,881 sobre gold set).
- Monitorización de campañas de desinformación climática: la clase Against con alta exhaustividad (recall 0,962) sirve para priorizar comentarios que niegan el cambio climático, aunque requiere revisión humana por el riesgo de falsos positivos.
- Estudios comparativos entre lenguas: al reportar métricas separadas por idioma (macro F1 de 0,894 en hindi y 0,867 en bengalí), permite analizar diferencias de discurso entre comunidades lingüísticas.
- Filtrado previo en pipelines de anotación: usar el modelo como preetiquetador para reducir el volumen de texto que revisan anotadores humanos, con el transformer único MuRIL como opción rápida en CPU.
- Análisis de encuestas con preguntas abiertas: clasificar respuestas de formularios en hindi o bengali sobre preocupación climática, siempre que el texto se ajuste al dominio de comentarios sociales.
- Evaluación de robustez de sistemas NLP: la suite de desafíos de 1.084 pruebas y el desglose por categoría sirven como referencia para comparar clasificadores multilingües en condiciones adversas.

## Benchmarks y rendimiento

Evaluación sobre gold set manuscrito de 306 comentarios (14 categorías), solo test:

| Métrica | v1 (4 modelos) | v2 (11 modelos) |
|---|---|---|
| Macro F1 | 0,766 | 0,881 |
| Accuracy | 0,771 | 0,882 |
| Macro F1 (hi / bn) | 0,800 / 0,732 | 0,894 / 0,867 |
| Favour P / R / F1 | 0,840 / 0,573 / 0,681 | 0,957 / 0,809 / 0,877 |
| Against P / R / F1 | 0,797 / 0,904 / 0,847 | 0,885 / 0,962 / 0,922 |
| None P / R / F1 | 0,699 / 0,859 / 0,771 | 0,810 / 0,880 / 0,844 |
| Tasa de fallo en suite de desafíos (1.084 pruebas) | 0,209 | 0,171 |

La mejora de v2 sobre v1 en macro F1 del gold set es de +0,115, con intervalo de confianza del 95 % por bootstrap pareado de [+0,069, +0,161]. Sobre 95 comentarios reales de otros autores (no usados en entrenamiento ni selección), la macro F1 pasó de 0,789 a 0,840. El transformer MuRIL único alcanza una macro F1 de 0,804 en validación.

Tasa de fallo por categoría en la suite de desafíos (menor es mejor):

| Categoría | v2 | v1 |
|---|---|---|
| dir_negation | 0,53 | 0,31 |
| sarcasm | 0,50 | 0,40 |
| conspiracy | 0,37 | 0,33 |
| implicit | 0,30 | 0,57 |
| different_target | 0,27 | 0,32 |
| short | 0,22 | 0,28 |
| inv_elongation | 0,20 | 0,07 |
| inv_emoji_append | 0,17 | 0,03 |
| emoji | 0,15 | 0,27 |
| negation | 0,10 | 0,20 |
| romanized | 0,10 | 0,30 |
| codemixed | 0,08 | 0,20 |
| typos | 0,07 | 0,17 |
| neutral_topic | 0,03 | 0,13 |
| long / offtopic / inv_whitespace | 0,00 | 0,00 |

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El ensemble completo ocupa aproximadamente 7,7 GB en disco; el transformer único MuRIL es considerablemente más ligero.
- GPU recomendadas: no especificadas por el autor. Por el tamaño del ensemble y de los encoders BERT, una GPU con al menos 16 GB de VRAM es un punto de partida razonable para el ensemble completo; el transformer único puede ejecutarse en GPUs consumer de gama media.
- Cabe en GPU consumer: el transformer único MuRIL sí; el ensemble completo es lento en CPU según el propio autor.
- Opciones de despliegue: el código vive en el repositorio de GitHub y se instala con pip; se ofrece un script de predicción por lotes (`scripts/predict.py`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles. El autor advierte que el ensemble v2 es lento en CPU y recomienda el MuRIL único como opción rápida.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto | Rendimiento reportado | Licencia |
|---|---|---|---|---|---|
| Indic Climate Stance v2 | Ensemble stance detection | hi, bn, en | No disponible | Macro F1 0,881 (gold set propio) | MIT |
| Indic Climate Stance v1 | Ensemble stance detection | hi, bn, en | No disponible | Macro F1 0,766 (gold set propio) | MIT |
| MuRIL (base) | Encoder multilingüe | Lenguas indias + en | No disponible | Macro F1 0,804 en validación (afinado) | Apache 2.0 |
| XLM-R (base) | Encoder multilingüe | 100 idiomas | No disponible | No disponible en esta ficha | MIT |

No se dispone de comparativas con otros sistemas de stance detection en lenguas indias dentro de la información proporcionada; los benchmarks del autor son sobre su propio gold set y no son directamente comparables con resultados publicados de terceros.

## Limitaciones y advertencias

- El texto de entrenamiento es mayoritariamente traducción automática de tuits y noticias en inglés; el estilo difiere del de comentarios reales en hindi y bengali.
- El gold set, el conjunto de validación y los ejemplos dirigidos fueron escritos por el propio autor del proyecto; el estilo compartido puede inflar las puntuaciones.
- El gold set se usó para evaluación dos veces (v1 y v2), por lo que ya no es un test completamente virgen.
- v2 empeora respecto a v1 en las pruebas de negación con inversión de significado (0,53 frente a 0,31), sarcasmo (0,50 frente a 0,40), alargamiento (0,20 frente a 0,07) y emoji añadido (0,17 frente a 0,03), y en comentarios con objetivo distinto del gold set (accuracy de 0,69 a 0,56).
- El ensemble v2 ocupa unos 7,7 GB y es lento en CPU; el MuRIL único es la opción rápida.
- Puede reflejar encuadres políticos presentes en los datos fuente en inglés (debate climático de EE. UU. y Reino Unido).
- Uso previsto limitado a investigación y análisis educativo de discurso público; no debe usarse para moderación sobre individuos ni para inferir atributos personales.
- No cubre idiomas distintos de hindi, bengali e inglés (incluyendo mezclas).
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en casos de ironía, negación compleja y texto implícito, como refleja la suite de desafíos.
- Licencia MIT: permite uso comercial, pero el autor restringe explícitamente el uso previsto a investigación y análisis educativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aakash25-11-04/Climate_Stance_Indic
- Repositorio de código: https://github.com/Aakash25-11-04/Climate_Stance_Indic
- Datasheet del conjunto de datos: `docs/datasheet.md` dentro del repositorio de GitHub
- Etiqueta git de la versión anterior: `v1` en el repositorio de Hugging Face
- SemEval-2016 Task 6 (dataset fuente): https://alt.qcri.org/semeval2016/task6/
- GWSD (dataset fuente): no disponible
- ClimateStance (dataset fuente): no disponible
- Dhoroni (titulares en bengalí): no disponible
- NLLB-200 (modelo de traducción usado): https://huggingface.co/facebook/nllb-200-distilled-600M
- LaBSE (filtro de similitud): https://huggingface.co/sentence-transformers/LaBSE
- BGE-M3 (embeddings): https://huggingface.co/BAAI/bge-m3
- MuRIL: https://huggingface.co/google/muril-base-cased
- XLM-R: https://huggingface.co/FacebookAI/xlm-roberta-base
