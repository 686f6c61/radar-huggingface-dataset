# jongrock17/DEBATE-kor-base

## Resumen

DEBATE-kor-base es un modelo encoder de tipo DeBERTa-v2 adaptado al coreano para inferencia de lenguaje natural (NLI) binaria sobre texto político. Lo desarrolla jongrock17, investigador vinculado al Departamento de Ciencia Política y Relaciones Internacionales de la Universidad de Corea, y parte del checkpoint original Political DEBATE DeBERTa-base v1.1 de mlburnham, entrenado en inglés sobre datos políticos estadounidenses. La adaptación se realizó mediante fine-tuning sobre PolNLI-kor, una traducción y adaptación al coreano del corpus PolNLI.

El modelo resuelve un problema concreto: determinar si una hipótesis se deriva lógicamente de una premisa en el dominio del discurso político coreano, formulándolo como clasificación binaria (entailment frente a not_entailment). Es relevante porque explora una estrategia de adaptación poco habitual: en lugar de partir de un encoder preentrenado en coreano (como KLUE-RoBERTa), trasplanta un modelo especializado en NLI político en inglés al coreano, lo que permite comparar ambas rutas de adaptación con evidencia empírica.

Con 184,4 millones de parámetros, arquitectura DeBERTa-v2 base y una longitud de secuencia de evaluación de 256 tokens, el modelo alcanza un weighted F1 de 0,9000 sobre el conjunto de test completo de PolNLI-kor (15.366 pares), quedando aproximadamente 1,1 puntos porcentuales por debajo de PolNLI-kor-RoBERTa-base (0,9109) pero por delante de las variantes large de ambas familias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v2 base (encoder transformer con atención disentangled) |
| Parametros totales | 184.423.682 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card; la evaluación usa max_length de 256 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors, compatible con cuantización estándar de transformers) |
| Idiomas soportados | coreano (ko) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tarea | Clasificación de texto (NLI binaria) |
| Etiquetas | 0 = not_entailment, 1 = entailment |
| Modelo base | mlburnham/Political_DEBATE_DeBERTa_base_v1.1 |
| Dataset de adaptación | jongrock17/PolNLI-kor |
| Tamaño del repositorio | 4,4 GB |
| Descargas | 8 |
| Librería | transformers |

## Arquitectura y entrenamiento

El modelo es un DeBERTa-v2 base con 184 millones de parámetros, inicializado desde el checkpoint Political DEBATE DeBERTa-base v1.1. DeBERTa-v2 introduce atención disentangled, que separa el contenido y la posición relativa en dos vectores distintos dentro del mecanismo de atención, y un decoder mejorado para la cabeza de clasificación. La cabeza de salida es una capa de clasificación de dos etiquetas sobre el token de pooling.

El entrenamiento consiste en un fine-tuning supervisado sobre PolNLI-kor, un corpus de NLI político en coreano derivado de PolNLI mediante traducción y adaptación. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de regularización específicas más allá de los hiperparámetros estándar de fine-tuning. No se menciona RLHF, DPO ni ningún otro ajuste por preferencias, lo cual es coherente con un modelo encoder de clasificación. La innovación metodológica destacable no está en la arquitectura sino en el pipeline de adaptación: trasplantar un modelo especializado en NLI político en inglés a otro idioma en lugar de partir de un encoder preentrenado nativamente en coreano, y comparar ambas rutas de forma controlada.

## Capacidades

- Inferencia de lenguaje natural binaria en coreano: dado un par premisa-hipótesis, predice entailment o not_entailment con una probabilidad asociada.
- Clasificación de texto político en cuatro subtareas evaluadas: extracción de eventos, discurso de odio y toxicidad, detección de postura y clasificación temática.
- Salida probabilística calibrada de forma moderada (Brier score de 0,0908 y ECE de 0,0857), apta para umbrales ajustables en análisis posteriores.
- Análisis de lenguaje político basado en entailment: permite medir relaciones lógicas entre afirmaciones y textos de referencia.
- Adaptación cross-lingual como objeto de estudio: sirve para investigar la transferencia de modelos políticos entre inglés y coreano.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento extendido; es un encoder de clasificación, no un modelo generativo.

## Casos de uso

- Verificación de afirmaciones políticas en coreano: dado un fragmento de un programa electoral o una declaración pública como premisa y una afirmación concreta como hipótesis, el modelo estima la probabilidad de que la afirmación se derive del texto, útil en pipelines de fact-checking asistido.
- Medición de coherencia programática: comparar las propuestas de un partido con sus votaciones o comunicados mediante pares de entailment para cuantificar la consistencia entre discurso y acción.
- Clasificación temática de corpus legislativos: usar la cabeza de clasificación sobre pares construidos para etiquetar iniciativas legislativas por área temática, con un weighted F1 de 0,8802 en la subtarea de topic classification.
- Detección de discurso de odio y toxicidad en debates parlamentarios: la subtarea correspondiente obtiene un weighted F1 de 0,9173, el mejor resultado por tarea, lo que lo hace adecuado para filtrar o priorizar contenido en moderación de foros políticos.
- Análisis de postura en cobertura mediática: con un weighted F1 de 0,9012 en stance detection, permite clasificar si un artículo o editorial respalda o rechaza una propuesta política concreta.
- Extracción de eventos políticos: con weighted F1 de 0,9116, puede emplearse para identificar relaciones de implicación entre descripciones de eventos (por ejemplo, una cumbre bilateral y una reunión entre líderes) en flujos de noticias.
- Investigación académica en adaptación cross-lingual: como baseline reproducible para estudiar si conviene partir de encoders nativos o de modelos especializados en otro idioma al trasladar tareas de NLP político a nuevos idiomas.

## Benchmarks y rendimiento

Evaluación sobre el conjunto de test completo de PolNLI-kor (15.366 pares premisa-hipótesis):

| Metrica | Valor |
|---|---:|
| Accuracy | 0,9009 |
| Balanced accuracy | 0,8903 |
| Macro F1 | 0,8958 |
| Weighted F1 | 0,9000 |
| Weighted F1 IC 95% | [0,8954, 0,9047] |
| MCC | 0,7946 |
| AUROC | 0,9620 |
| AUPRC | 0,9523 |
| Brier score (menor es mejor) | 0,0908 |
| ECE (menor es mejor) | 0,0857 |

Rendimiento por tarea:

| Tarea | N | Weighted F1 | Macro F1 | MCC |
|---|---:|---:|---:|---:|
| Extracción de eventos | 2.864 | 0,9116 | 0,9111 | 0,8315 |
| Discurso de odio y toxicidad | 3.002 | 0,9173 | 0,8786 | 0,7596 |
| Detección de postura | 4.993 | 0,9012 | 0,8979 | 0,7962 |
| Clasificación temática | 4.507 | 0,8802 | 0,8770 | 0,7596 |

Comparación con modelos alternativos sobre el mismo test:

| Modelo | Weighted F1 | IC 95% |
|---|---:|---|
| PolNLI-kor-RoBERTa-base | 0,9109 | [0,9062, 0,9155] |
| DEBATE-kor-base | 0,9000 | [0,8954, 0,9047] |
| PolNLI-kor-RoBERTa-large | 0,8946 | [0,8897, 0,8996] |
| DEBATE-kor-large | 0,8750 | [0,8697, 0,8803] |

Comparación pareada con PolNLI-kor-RoBERTa-base mediante test de McNemar con corrección de continuidad sobre los mismos 15.366 ejemplos: 982 casos en los que RoBERTa-base acierta y DEBATE-kor-base falla, frente a 819 en el sentido inverso; χ² = 14,57, p = 1,35 × 10⁻⁴. La diferencia es estadísticamente significativa, aunque su magnitud absoluta es de aproximadamente 1,1 puntos porcentuales de weighted F1.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,75 GB solo para pesos (184 millones de parámetros × 4 bytes), más activaciones y overhead del runtime; en la práctica, menos de 2 GB para lotes pequeños.
- VRAM estimada en fp16: aproximadamente 0,37 GB para pesos, con un consumo total por debajo de 1,5 GB incluyendo activaciones.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para volúmenes moderados de inferencia.
- GPU recomendadas para alto throughput: A100, H100 o L4 para servir lotes grandes; para desarrollo y evaluación, cualquier GPU con 4 GB o más es suficiente.
- Opciones de despliegue: transformers con AutoModelForSequenceClassification, Text Embeddings Inference (el repositorio está etiquetado como compatible con endpoints), y exportación a ONNX para optimización. No se proporcionan datos de latencia ni throughput en la model card.
- El tamaño del repositorio (4,4 GB) es desproporcionado respecto a los pesos del modelo, probablemente por artefactos de entrenamiento (checkpoints intermedios, logs de tensorboard); conviene descargar solo los ficheros safetensors necesarios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Weighted F1 (PolNLI-kor) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| DEBATE-kor-base | 184 M | no disponible (eval. a 256) | 0,9000 | no disponible | Hugging Face (jongrock17) |
| PolNLI-kor-RoBERTa-base | no disponible en la informacion | no disponible | 0,9109 | no disponible | Hugging Face (familia PolNLI-kor) |
| PolNLI-kor-RoBERTa-large | no disponible en la informacion | no disponible | 0,8946 | no disponible | Hugging Face (familia PolNLI-kor) |
| DEBATE-kor-large | no disponible en la informacion | no disponible | 0,8750 | no disponible | Hugging Face (jongrock17) |

La comparación relevante es entre las dos estrategias de adaptación: partir de un encoder preentrenado en coreano (RoBERTa-base, mejor resultado global) frente a partir de un modelo especializado en NLI político en inglés (DEBATE-kor-base, competitivo y con mejor rendimiento que las variantes large de ambas familias). No se dispone de datos de parámetros ni licencia de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: al derivar de un modelo entrenado sobre discurso político estadounidense y adaptarse mediante traducción, pueden persistir sesgos culturales y políticos del dominio original que no se trasladan de forma neutra al contexto coreano.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el modelo puede producir falsos positivos de entailment cuando la hipótesis es plausible pero no está respaldada por la premisa; el MCC de 0,7946 indica un margen de error considerable en la clasificación binaria.
- Calibración moderada: un ECE de 0,0857 implica que las probabilidades no deben usarse directamente como confianza sin recalibración en aplicaciones críticas.
- Dominio restringido: el modelo está entrenado para NLI sobre texto político coreano; su rendimiento en otros géneros, dominios o periodos temporales no está validado y la propia model card recomienda validarlo antes de aplicarlo.
- Idioma: solo coreano; no soporta otros idiomas ni code-switching.
- Longitud de secuencia: la evaluación usa 256 tokens; secuencias más largas requieren truncamiento y pueden degradar el rendimiento.
- Licencia no disponible: la ausencia de licencia explícita impide confirmar si el uso comercial está permitido; debe consultarse con el autor antes de cualquier despliegue en producción.
- Madurez: con 8 descargas y sin likes, es un modelo de investigación reciente (creado en septiembre de 2026) sin validación externa ni comunidad establecida.
- Clasificación temática: es la subtarea con peor rendimiento (weighted F1 de 0,8802), por lo que conviene ser conservador al usarlo para etiquetado temático fino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jongrock17/DEBATE-kor-base
- Dataset PolNLI-kor: https://huggingface.co/datasets/jongrock17/PolNLI-kor
- Modelo base Political DEBATE DeBERTa-base v1.1: https://huggingface.co/mlburnham/Political_DEBATE_DeBERTa_base_v1.1
