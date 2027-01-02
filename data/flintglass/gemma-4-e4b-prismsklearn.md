# flintglass/Gemma-4-E4B-PrismSklearn

## Resumen

Gemma-4-E4B-PrismSklearn es un adaptador LoRA (PEFT) desarrollado por flintglass, construido sobre el modelo base google/gemma-4-e4b-it. Es un especialista en ingenieria de pipelines de machine learning con scikit-learn 1.x en entornos de produccion: genera codigo Python que importa y utiliza scikit-learn de forma real, sin llamadas de red ni dependencias prohibidas, y cuyo resultado se verifica mediante ejecucion en subprocesos aislados con scikit-learn 1.7.2.

El adaptador se entrena exclusivamente sobre el corpus sintetico flintglass/PrismSklearn-Hard-Corpus, generado con profesores Apache-2.0 (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b) y verificado en vivo con aserciones ML visibles y ocultas. El modelo base es un Gemma-4 con 4.500 millones de parametros efectivos, del que el adaptador hereda el contexto y las capacidades generales.

Su relevancia radica en que mejora de forma medible al modelo base en tareas de ingenieria ML: el Pass@1 en el conjunto hard_test (n=500) pasa del 10,80 % al 22,80 % (+12,00 puntos), con reduccion del 24,6 % en tokens generados. Es el primer adaptador de la serie Wave 68 de flintglass orientado especificamente a scikit-learn y publicado bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Google Gemma-4 (modelo base google/gemma-4-e4b-it) |
| Parametros totales | 4,5 B efectivos (modelo base); tamano del adaptador: repositorio de 0,3 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye como adaptador safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado con la libreria PEFT sobre google/gemma-4-e4b-it, un transformer de 4,5 B de parametros efectivos de la familia Gemma-4. No se modifican los pesos del modelo base: el adaptador se superpone en las capas del transformer y se carga junto con el base.

El entrenamiento se realizo unicamente sobre el corpus sintetico flintglass/PrismSklearn-Hard-Corpus, generado con profesores Apache-2.0 (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b) y verificado en tiempo real con scikit-learn 1.7.2 frente a suites de pruebas ML visibles y ocultas. Cada modulo candidato pasa por una comprobacion AST (importaciones reales de sklearn, cero llamadas de red o prohibidas) y por ejecucion en subprocesos aislados que validan Pipeline y ColumnTransformer, estimadores personalizados BaseEstimator y TransformerMixin, validacion cruzada sin fuga de datos, calibracion de probabilidades, tareas desbalanceadas y multilabel, ensembles, GLM regularizados, descomposicion, clustering y deteccion de anomalias, seleccion de caracteristicas, vectorizacion de texto e invariantes de clone(). La seleccion de checkpoint fue estrictamente sobre validacion, con best_epoch=2.

## Capacidades

- Generacion de codigo Python de ingenieria ML con scikit-learn 1.x: pipelines, ColumnTransformer, transformadores y estimadores personalizados.
- Validacion cruzada sin fuga de datos, calibracion de probabilidades, manejo de clases desbalanceadas y tareas multilabel.
- Construccion de ensembles, GLM regularizados (Ridge, Lasso, ElasticNet, regresion logistica), reduccion de dimensionalidad y clustering/deteccion de anomalias.
- Seleccion de caracteristicas y vectorizacion de texto.
- Cumplimiento de invariantes de clone() en estimadores personalizados.
- Restriccion de higiene: solo genera codigo con importaciones reales de sklearn, sin llamadas de red ni dependencias prohibidas.
- Hereda del modelo base las capacidades conversacionales y de razonamiento generales de Gemma-4-E4B-IT (no detalladas en la informacion disponible).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de pipelines de preprocesamiento en produccion: el modelo produce codigo con Pipeline y ColumnTransformer verificados ejecutando contra scikit-learn 1.7.2, reduciendo errores de importacion y de encadenado de transformadores en entornos reales.
- Revision automatizada de codigo ML en CI/CD: dado un script de scikit-learn, el adaptador puede corregirlo para eliminar fugas de datos en validacion cruzada y violaciones de clone(), integrandose como paso de verificacion en pipelines de integracion continua.
- Creacion de estimadores personalizados: genera clases BaseEstimator y TransformerMixin que cumplen el contrato de scikit-learn (fit, transform, get_params, set_params) con invariantes de clone() comprobables.
- Manejo de datasets desbalanceados y multilabel: el modelo genera codigos con estrategias de remuestreo, pesos de clase y metricas adecuadas, verificado contra aserciones ocultas de tareas reales.
- Calibracion de probabilidades y ensembles: produce combinaciones de modelos con calibracion (CalibratedClassifierCV, isotonic, sigmoid) y ensembles (Voting, Stacking) listos para ejecucion.
- Vectorizacion de texto y seleccion de caracteristicas: asiste en la construccion de etapas de vectorizacion (CountVectorizer, TfidfVectorizer) y tecnicas de seleccion (SelectKBest, RFE) dentro de un pipeline reproducible.
- Prototipado rapido de experimentos ML: al ser un adaptador LoRA de 0,3 GB sobre un modelo de 4,5 B, puede desplegarse en infraestructura modesta para generar y validar prototipos de scikit-learn en local.

## Benchmarks y rendimiento

Resultados de hard_test (n=500, entorno identico base frente a entrenado, segun la model card):

| Modelo | All-Sklearn Pass@1 | Higiene | Visible Pass | Hidden Pass | Tokens medios |
|---|---:|---:|---:|---:|---:|
| GPT-OSS-120B (openai/gpt-oss-120b) | 35,60 % | 96,0 % | 64,4 % | 35,6 % | 1144,9 |
| DeepSeek-V3.2 (deepseek/deepseek-v3.2) | 35,40 % | 99,0 % | 64,2 % | 35,4 % | 982,7 |
| Gemma-4-31B-IT (google/gemma-4-31b-it) | 35,00 % | 99,4 % | 64,0 % | 35,0 % | 945,8 |
| Qwen3.6-35B-A3B (qwen/qwen3.6-35b-a3b) | 31,20 % | 93,8 % | 58,2 % | 31,2 % | 1198,9 |
| Qwen3.8-27B (qwen/qwen3.8-27b) | 24,40 % | 71,8 % | 46,6 % | 24,4 % | 1089,0 |
| flintglass/Gemma-4-E4B-PrismSklearn (E4B, 4,5 B efectivos) | 22,80 % | 72,4 % | 56,4 % | 29,4 % | 963,1 |
| Gemma-4-E4B-IT base (google/gemma-4-e4b-it) | 10,80 % | 36,2 % | 20,8 % | 11,6 % | 1277,1 |

El adaptador supera al modelo base en Pass@1 (+12,00 puntos), en tasa de higiene (36,2 % a 72,4 %), en aserciones visibles (20,8 % a 56,4 %) y ocultas (11,6 % a 29,4 %), y reduce los tokens medios generados un 24,6 %. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con un modelo base de 4,5 B de parametros, en cuantizacion de 4 bits se situaria en torno a 3-4 GB, y en fp16 en torno a 9-10 GB (estimacion orientativa, no confirmada en la informacion disponible).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible de forma confirmada; por el tamano del modelo base (4,5 B), cabria en GPUs de consumo con suficiente VRAM en cuantizacion, pero no hay datos confirmados.
- Opciones de despliegue: libreria PEFT (indicada en la model card); el resto de opciones (vLLM, llama.cpp, Ollama, TGI) no estan documentadas en la informacion disponible, aunque el uso de PEFT implica cargar el modelo base junto con el adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Pass@1 en hard_test | Tokens medios | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismSklearn | 4,5 B efectivos (adaptador LoRA) | 22,80 % | 963,1 | Apache-2.0 | Hugging Face (PEFF) |
| Gemma-4-E4B-IT base | 4,5 B efectivos | 10,80 % | 1277,1 | no disponible | Hugging Face |
| Gemma-4-31B-IT | 31 B | 35,00 % | 945,8 | no disponible | Hugging Face |
| Qwen3.8-27B | 27 B | 24,40 % | 1089,0 | no disponible | Hugging Face |
| GPT-OSS-120B | 120 B | 35,60 % | 1144,9 | no disponible | Hugging Face |

El adaptador compite con modelos de decenas de miles de millones de parametros en tareas ML especificas de scikit-learn, con un coste de inferencia inferior al operar sobre un modelo base de 4,5 B. En contexto y otras capacidades generales no hay datos comparativos disponibles.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: persiste; la tasa de higiene es del 72,4 % y el Pass@1 en aserciones ocultas del 29,4 %, por lo que parte del codigo generado puede no cumplir los contratos de scikit-learn ni ejecutar correctamente sin revision.
- Limitacion de contexto e idiomas: no disponible en la informacion proporcionada.
- Restriccion de dominio: el adaptador esta especializado exclusivamente en ingenieria ML con scikit-learn 1.x; fuera de este ambito hereda el comportamiento del modelo base sin mejora garantizada.
- Benchmarks sinteticos: tal y como advierte la model card, las evaluaciones se basan en tareas ML sinteticas y auto-contenidas, por lo que deben interpretarse junto con benchmarks externos.
- Licencia Apache-2.0 para el adaptador; las condiciones del modelo base google/gemma-4-e4b-it deben consultarse por separado, ya que no se detallan en la informacion disponible.
- El modelo se publica como adaptador PEFT: requiere cargar el modelo base junto con el adaptador; no es un modelo autonomo.
- Fecha de creacion reciente (2 de enero de 2027) con cero descargas y cero likes: no hay evidencia de uso en produccion ni validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismSklearn
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismSklearn-Hard-Corpus
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Otros enlaces relevantes: no disponibles en la informacion proporcionada.
