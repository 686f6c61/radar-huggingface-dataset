# jongrock17/DEBATE-kor-large

## Resumen

DEBATE-kor-large es un modelo de inferencia de lenguaje natural (NLI) binaria especializado en texto político en coreano. Lo desarrolla jongrock17, investigador del Departamento de Ciencia Política y Relaciones Internacionales de la Universidad de Corea, y se construye inicializando el checkpoint original Political DEBATE DeBERTa-large (de mlburnham) y ajustándolo después sobre el conjunto PolNLI-kor, una traducción y adaptación al coreano de PolNLI.

El modelo aborda la clasificación de pares premisa-hipótesis en dos clases: `entailment` (implicación) y `not_entailment` (no implicación), agrupando en esta última todos los casos de contradicción y neutralidad. Frente a la familia PolNLI-kor-RoBERTa, que parte de encoders KLUE-RoBERTa preentrenados en coreano, esta variante adapta directamente el checkpoint político original de DeBERTa, lo que permite comparar dos estrategias de adaptación transcultural sobre la misma tarea.

La relevancia del modelo es metodológica: sirve como pieza de investigación para medir la transferencia de un modelo político entrenado en inglés hacia el coreano y para analizar el rendimiento desagregado por tareas (extracción de eventos, discurso de odio, detección de postura y clasificación temática). Con 435 millones de parámetros y una ventana de evaluación de 256 tokens, es un encoder compacto orientado a clasificación, no a generación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder DeBERTa-v2 (DeBERTa-large) con cabeza de clasificación de secuencias |
| Parametros totales | 435.063.810 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 256 tokens en evaluación (longitud máxima usada); límite nativo de DeBERTa no especificado en la información disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; sin variantes GGUF/AWQ/GPTQ documentadas) |
| Idiomas soportados | coreano (ko) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura es un encoder DeBERTa-v2 de tamaño large con una cabeza de clasificación binaria sobre la representación del token especial. El punto de partida es `mlburnham/Political_DEBATE_DeBERTa_large_v1.1`, el checkpoint Political DEBATE original, entrenado para NLI sobre texto político en inglés. Sobre él se realiza un ajuste supervisado con el dataset `jongrock17/PolNLI-kor`, que contiene pares premisa-hipótesis en coreano derivados de cuatro tareas políticas: extracción de eventos, discurso de odio y toxicidad, detección de postura y clasificación temática.

La formulación es de clasificación binaria: la etiqueta 1 corresponde a `entailment` y la 0 a `not_entailment`, que fusiona contradicción y neutralidad. No se documentan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF o DPO, algo esperable en un encoder de clasificación. La innovación principal es la propia línea de adaptación: en lugar de partir de un encoder preentrenado en coreano, se transfiere directamente el modelo político en inglés, lo que permite aislar el efecto del ajuste supervisado frente al preentrenamiento lingüístico. La evaluación se realizó sobre el conjunto de test completo de PolNLI-kor con 15.366 pares y longitud máxima de 256 tokens.

## Capacidades

- Clasificación de inferencia de lenguaje natural binaria en coreano: determina si una hipótesis se deduce de una premisa.
- Análisis de texto político: extracción de eventos, discurso de odio y toxicidad, detección de postura y clasificación temática.
- Puntuación de confianza calibrada: el modelo publica Brier Score (0,1015) y ECE (0,0727), lo que permite usar las probabilidades de salida en análisis cuantitativos.
- Procesamiento de pares premisa-hipótesis con truncado a 256 tokens.
- Integración con la librería transformers mediante `AutoModelForSequenceClassification` y `AutoTokenizer`.
- Compatibilidad con text-embeddings-inference y endpoints compatibles, según las etiquetas del repositorio.
- No soporta generación de texto, tool calling, agentes, visión ni audio: es un encoder de clasificación.
- Capacidad multilingüe limitada al coreano; no se documenta rendimiento en otros idiomas.

## Casos de uso

- Medición de encuadres políticos: dado un par de frases (declaración de un político y afirmación de referencia), el modelo estima la probabilidad de implicación para construir indicadores cuantitativos de posición o encuadre en corpus parlamentarios coreanos.
- Detección de discurso de odio y toxicidad: con un F1 ponderado de 0,8867 en esta tarea, puede integrarse como clasificador de segunda etapa que valide si una hipótesis tóxica se deduce del texto original, reduciendo falsos positivos de clasificadores simples.
- Extracción de eventos políticos: con 0,8707 de F1 ponderado, permite verificar si una premisa (noticia o comunicado) implica una hipótesis estructurada del tipo "el gobierno presentó la ley al parlamento".
- Análisis de postura en debates: aunque es la tarea más difícil para el modelo (0,8477 de F1 ponderado), sirve para clasificar si un fragmento respalda o no una proposición política en estudios de opinión y cobertura mediática.
- Clasificación temática de documentos: su mejor resultado (0,8998 de F1 ponderado) lo hace adecuado para etiquetar automáticamente textos políticos por área temática mediante hipótesis plantilla.
- Investigación en adaptación transcultural: como componente de experimentos que comparan la transferencia de modelos políticos en inglés a otros idiomas frente a encoders preentrenados localmente.
- Filtrado y curación de datasets: usar la probabilidad de implicación para descartar pares inconsistentes en la construcción de corpus NLI políticos en coreano.

## Benchmarks y rendimiento

Evaluación sobre el test completo de PolNLI-kor (15.366 pares):

| Metrica | Valor |
|---|---:|
| Accuracy | 0,8765 |
| Balanced accuracy | 0,8626 |
| Macro F1 | 0,8694 |
| Weighted F1 | 0,8750 |
| Weighted F1 IC 95% | [0,8697; 0,8803] |
| MCC | 0,7440 |
| AUROC | 0,9344 |
| AUPRC | 0,9264 |
| Brier Score (menor es mejor) | 0,1015 |
| ECE (menor es mejor) | 0,0727 |

Comparativa publicada por el autor:

| Modelo | Weighted F1 | IC 95% |
|---|---:|---:|
| PolNLI-kor-RoBERTa-base | 0,9109 | [0,9062; 0,9155] |
| DEBATE-kor-base | 0,9000 | [0,8954; 0,9047] |
| PolNLI-kor-RoBERTa-large | 0,8946 | [0,8897; 0,8996] |
| DEBATE-kor-large | 0,8750 | [0,8697; 0,8803] |

Rendimiento por tarea:

| Tarea | N | Weighted F1 | Macro F1 | MCC |
|---|---:|---:|---:|---:|
| Extracción de eventos | 2.864 | 0,8707 | 0,8704 | 0,7614 |
| Discurso de odio y toxicidad | 3.002 | 0,8867 | 0,8284 | 0,6729 |
| Detección de postura | 4.993 | 0,8477 | 0,8426 | 0,6855 |
| Clasificación temática | 4.507 | 0,8998 | 0,8971 | 0,7996 |

Comparación pareada con PolNLI-kor-RoBERTa-base (test de McNemar con corrección de continuidad, mismos 15.366 ejemplos): 1.276 casos en que RoBERTa-base acierta y DEBATE-kor-large falla, frente a 739 en el sentido inverso; χ² = 142,58, p = 7,27 × 10⁻³³.

## Requisitos de hardware

- VRAM estimada en fp32: aproximadamente 1,7 GB para los 435 millones de parámetros, más overhead de activaciones y tokenizador; en la práctica, entre 2 y 3 GB.
- VRAM estimada en fp16/bf16: alrededor de 0,9 GB de pesos, con un total práctico de 1,5 a 2 GB.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, así como en GPUs de datacenter (A100, H100) para despliegues de alto throughput.
- También es viable en CPU para lotes pequeños, dado el tamaño moderado del encoder.
- Opciones de despliegue: transformers con `AutoModelForSequenceClassification`, text-embeddings-inference (etiqueta del repositorio), endpoints compatibles y servidores de inferencia basados en ONNX o TorchScript previa conversión.
- No se documentan latencia ni throughput medidos en la información disponible.
- El repositorio ocupa 10,4 GB, lo que sugiere la presencia de checkpoints de entrenamiento además de los pesos finales; conviene descargar solo los safetensors necesarios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Weighted F1 (PolNLI-kor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DEBATE-kor-large | 435 M | 256 tokens en evaluación | 0,8750 | no disponible | Hugging Face |
| DEBATE-kor-base | no disponible | no disponible | 0,9000 | no disponible | Hugging Face |
| PolNLI-kor-RoBERTa-base | no disponible | no disponible | 0,9109 | no disponible | Hugging Face |
| PolNLI-kor-RoBERTa-large | no disponible | no disponible | 0,8946 | no disponible | Hugging Face |

Los tres modelos comparables pertenecen al mismo proyecto de adaptación al coreano y comparten tarea y dataset de evaluación. Llama la atención que las variantes base superen a las large en F1 agregado, lo que el autor atribuye a un rendimiento heterogéneo por tarea; DEBATE-kor-large solo destaca en clasificación temática.

## Limitaciones y advertencias

- Rendimiento agregado inferior a DEBATE-kor-base y a ambas variantes RoBERTa en el test de PolNLI-kor, con una diferencia pareada estadísticamente significativa frente a PolNLI-kor-RoBERTa-base.
- La formulación binaria fusiona contradicción y neutralidad en `not_entailment`, por lo que no distingue entre ambos casos.
- Entrenado y evaluado solo en coreano y en dominio político; el rendimiento puede degradarse en otros géneros, dominios o periodos temporales, como advierte el propio autor.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas con alta confianza en textos fuera de distribución; el ECE de 0,0727 indica una calibración razonable pero no perfecta.
- No se documentan sesgos específicos, aunque al operar sobre texto político y discurso de odio puede heredar sesgos presentes en el corpus de entrenamiento y en el checkpoint original en inglés.
- Licencia no disponible: debe verificarse antes de cualquier uso comercial, ya que la licencia del modelo base y la del ajuste pueden imponer restricciones.
- Ventana de 256 tokens: los documentos largos requieren segmentación previa.
- No es un modelo generativo ni soporta tool calling; no debe emplearse para tareas conversacionales.
- El tamaño del repositorio (10,4 GB) incluye artefactos de entrenamiento; conviene revisar qué ficheros se descargan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jongrock17/DEBATE-kor-large
- Dataset PolNLI-kor: https://huggingface.co/datasets/jongrock17/PolNLI-kor
- Modelo base Political DEBATE DeBERTa-large: https://huggingface.co/mlburnham/Political_DEBATE_DeBERTa_large_v1.1
