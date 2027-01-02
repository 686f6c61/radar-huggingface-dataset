# flintglass/PrismSklearn-9B

## Resumen

PrismSklearn-9B es un adaptador LoRA (PEFT) desarrollado por flintglass sobre el modelo base Qwen/Qwen3.5-9B, especializado en ingeniería de pipelines de scikit-learn 1.x. El problema que aborda es la generación de código de machine learning clásico que sea ejecutable y verificado: cada módulo candidato se comprueba sintácticamente mediante AST (importaciones reales de sklearn, sin llamadas de red o prohibidas) y se ejecuta en subprocesos aislados con scikit-learn 1.7.2 contra aserciones de ML visibles y ocultas (Pipeline/ColumnTransformer, estimadores personalizados, validación cruzada sin fuga de datos, calibración de probabilidades, clases desbalanceadas, ensembles, GLM regularizados, descomposición, clustering, detección de anomalías, selección de características, vectorización de texto e invariantes de clone()).

El adaptador se entrenó sobre el corpus sintético flintglass/PrismSklearn-Hard-Corpus, generado con profesores Apache-2.0 (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b) y verificado en vivo. Es relevante porque eleva el Pass@1 en tareas duras de sklearn del 11,00 % (modelo base idéntico) al 27,60 % (+16,60 puntos) manteniendo un tamaño efectivo de 9B parámetros densos, por debajo de modelos de 27B a 120B que obtienen resultados comparables o ligeramente superiores.

El repositorio ocupa 0,3 GB (solo pesos del adaptador LoRA), la licencia es Apache-2.0 y la fecha de publicación es el 2 de enero de 2027.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen/Qwen3.5-9B) con adaptador LoRA (PEFT) |
| Parámetros totales | 9B (modelo base); tamaño del adaptador no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (formato PEFT; cuantizaciones del base no especificadas) |
| Idiomas soportados | no disponibles (el corpus de entrenamiento es de código Python/sklearn en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA montado sobre Qwen/Qwen3.5-9B, un transformer denso de 9.000 millones de parámetros. El adaptador se entrenó sobre flintglass/PrismSklearn-Hard-Corpus, un corpus sintético de tareas de ingeniería de ML en scikit-learn 1.7.2 generado con profesores Apache-2.0 (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b). La selección de checkpoint se realizó estrictamente sobre el conjunto de validación (best_epoch=2).

La innovación técnica del entrenamiento reside en la verificación de ejecución: cada módulo candidato pasa una comprobación AST (importaciones reales de sklearn, cero llamadas de red o prohibidas) y se ejecuta en subprocesos aislados contra aserciones de ML visibles y ocultas adversariales. Las aserciones cubren Pipeline/ColumnTransformer, BaseEstimator/TransformerMixin personalizados, validación cruzada sin fuga de datos, calibración de probabilidades, problemas desbalanceados y multilabel, ensembles, GLM regularizados, descomposición, clustering y detección de anomalías, selección de características, vectorización de texto e invariantes de clone(). No se documentan detalles sobre número de tokens de entrenamiento, composición exacta del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de código Python de machine learning clásico con scikit-learn 1.x, verificado mediante ejecución real en subprocesos aislados.
- Construcción de pipelines complejos: Pipeline y ColumnTransformer con transformaciones heterogéneas.
- Implementación de estimadores y transformadores personalizados (BaseEstimator/TransformerMixin) que respetan los invariantes de clone().
- Validación cruzada sin fuga de datos (leakage-free CV) y diseño de esquemas de evaluación.
- Calibración de probabilidades, gestión de clases desbalanceadas y clasificación multilabel.
- Ensembles (bagging, boosting, stacking), GLM regularizados (Ridge, Lasso, ElasticNet, logistic regression), técnicas de descomposición, clustering, detección de anomalías y selección de características.
- Vectorización de texto para pipelines de NLP clásico con sklearn.
- Higiene de código: restricción a importaciones reales de sklearn y ausencia de llamadas de red o prohibidas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Generación de pipelines de preprocesado reproducible: el modelo produce código de Pipeline y ColumnTransformer con imputación, escalado y codificación categórica listo para ejecutar en producción, validado contra aserciones de comportamiento reales.
- Automatización de experimentos de modelado: construir scripts de validación cruzada sin fuga de datos, comparación de ensembles y selección de hiperparámetros sobre datasets tabulares.
- Estimadores personalizados en librerías internas: generar clases BaseEstimator/TransformerMixin que cumplen los invariantes de clone() de scikit-learn 1.7, reduciendo errores de integración con GridSearchCV.
- Sistemas con clases desbalanceadas y métricas calibradas: el adaptador está entrenado en tareas de calibración de probabilidades y multilabel, útil en detección de fraude o scoring crediticio donde la calibración importa.
- Detección de anomalías y clustering en pipelines de monitorización: generación de código para Isolation Forest, One-Class SVM, KMeans o DBSCAN con evaluación integrada.
- Selección y extracción de características: pipelines de feature selection (SelectKBest, RFE, métodos basados en modelos) para reducir dimensionalidad antes de modelos lineales regularizados.
- Vectorización y clasificación de texto clásica: TfidfVectorizer y CountVectorizer integrados en pipelines de clasificación de documentos sin dependencias de modelos de lenguaje grandes.
- Evaluación comparativa de sistemas de código generado: usado como baseline experto de dominios específicos en benchmarks de ingeniería de ML (Pass@1 visible y oculto).

## Benchmarks y rendimiento

Resultados publicados en la model card sobre `hard_test` (n=500, comparativa con el modelo base idéntico):

| Modelo | All-Sklearn Pass@1 | Higiene | Visible Pass | Hidden Pass | Tokens medios |
|---|---:|---:|---:|---:|---:|
| GPT-OSS-120B (`openai/gpt-oss-120b`) | 35,60 % | 96,0 % | 64,4 % | 35,6 % | 1144,9 |
| DeepSeek-V3.2 (`deepseek/deepseek-v3.2`) | 35,40 % | 99,0 % | 64,2 % | 35,4 % | 982,7 |
| Gemma-4-31B-IT (`google/gemma-4-31b-it`) | 35,00 % | 99,4 % | 64,0 % | 35,0 % | 945,8 |
| Qwen3.6-35B-A3B (`qwen/qwen3.6-35b-a3b`) | 31,20 % | 93,8 % | 58,2 % | 31,2 % | 1198,9 |
| **flintglass/PrismSklearn-9B (9B denso)** | **27,60 %** | 90,8 % | 62,8 % | 30,2 % | 874,9 |
| Qwen3.8-27B (`qwen/qwen3.8-27b`) | 24,40 % | 71,8 % | 46,6 % | 24,4 % | 1089,0 |
| Base idéntico (`Qwen/Qwen3.5-9B`) | 11,00 % | 66,4 % | 24,0 % | 11,4 % | 913,5 |

Mejora del adaptador frente a su base: +16,60 puntos en Pass@1 total, +38,8 puntos en aserciones visibles (de 24,0 % a 62,8 %), +18,8 puntos en ocultas (de 11,4 % a 30,2 %) y una reducción del 4,2 % en tokens medios generados (de 913,5 a 874,9). Selección de checkpoint estricta sobre validación (best_epoch=2). Los benchmarks corresponden a tareas sintéticas de ingeniería de ML autoevaluadas en scikit-learn; el autor recomienda interpretarlos junto con benchmarks externos.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base Qwen3.5-9B: aproximadamente 18-20 GB en fp16/bf16; alrededor de 6-8 GB en cuantización de 4 bits (estimación orientativa, no publicada en la ficha).
- GPU recomendadas: A100 40GB, H100 80GB, RTX 4090 24GB para fp16; GPUs consumer de 8-12 GB para cuantizaciones de 4-8 bits.
- Compatible con GPUs consumer (RTX 3090/4090, etc.) cargando el base cuantizado y el adaptador LoRA en PEFT.
- Opciones de despliegue: biblioteca PEFT sobre transformers; vLLM, llama.cpp/Ollama y TGI requerirían fusión previa del adaptador al base (no documentado en la ficha).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Pass@1 sklearn | Higiene | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| flintglass/PrismSklearn-9B | 9B denso | 27,60 % | 90,8 % | Apache-2.0 | Hugging Face (PEFT) |
| Qwen/Qwen3.5-9B (base sin adaptador) | 9B denso | 11,00 % | 66,4 % | no disponible en la ficha | Hugging Face |
| Qwen3.8-27B | 27B | 24,40 % | 71,8 % | no disponible en la ficha | no disponible |
| Qwen3.6-35B-A3B | 35B (A3B MoE) | 31,20 % | 93,8 % | no disponible en la ficha | no disponible |
| Gemma-4-31B-IT | 31B | 35,00 % | 99,4 % | no disponible en la ficha | no disponible |
| DeepSeek-V3.2 | no disponible | 35,40 % | 99,0 % | no disponible en la ficha | no disponible |

PrismSklearn-9B supera a Qwen3.8-27B (11,6 puntos más) y se queda 3,6 puntos por debajo de Qwen3.6-35B-A3B y unos 7-8 puntos por debajo de los modelos de 31B-120B, con un tamaño efectivo de 9B y una licencia Apache-2.0 explícita.

## Limitaciones y advertencias

- Sesgos: los benchmarks son sintéticos y autoevaluados en scikit-learn 1.7.2; pueden sobreestimar el rendimiento en tareas reales de ML engineering con datos ruidosos o requisitos ambiguos.
- Riesgo de alucinación: el adaptador está especializado en código ejecutable de sklearn; fuera de ese dominio (deep learning, otros frameworks, tareas de texto libre) su rendimiento no está caracterizado y puede degradarse respecto al base.
- Limitaciones de contexto e idioma: longitud de contexto e idiomas soportados no disponibles en la ficha; el corpus de entrenamiento es código Python con comentarios en inglés.
- Licencia: Apache-2.0 para el adaptador; debe verificarse la licencia del modelo base Qwen/Qwen3.5-9B antes de uso comercial, no confirmada en la ficha.
- Advertencia de producción: el adaptador se distribuye en formato PEFT LoRA (0,3 GB); el despliegue requiere cargar primero el base y fusionar o montar el adaptador. No se documentan cuantizaciones oficiales ni soporte de vLLM/Ollama/TGI de forma directa.
- Higiene de código (90,8 %) ligeramente por debajo de los mejores modelos, con riesgo residual de importaciones o patrones no deseados en generaciones fuera del conjunto de verificación.
- El modelo no tiene soporte documentado de tool calling, agentes, visión ni audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismSklearn-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismSklearn-Hard-Corpus
- Profesor Gemma-4-26B-A4B-IT: https://huggingface.co/google/gemma-4-26b-a4b-it
- Profesor GPT-OSS-120B: https://huggingface.co/openai/gpt-oss-120b
