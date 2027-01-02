# flintglass/PrismSklearn-4B

## Resumen

PrismSklearn-4B es un adaptador LoRA (PEFT) que especializa al modelo base Qwen/Qwen3.5-4B en ingenieria de pipelines de scikit-learn 1.x. Lo desarrolla flintglass y se distribuye con licencia Apache-2.0. El problema que resuelve es la generacion de codigo de machine learning ejecutable y sin fugas de datos (leakage): cada ejemplo del corpus de entrenamiento fue validado con analisis AST (imports reales de sklearn, prohibicion de llamadas de red) y ejecutado en subprocesos aislados con scikit-learn 1.7.2 contra aserciones ML visibles y ocultas adversarias.

El adaptador se apoya en Qwen/Qwen3.5-4B, un modelo denso de 4.000 millones de parametros, y ocupa solo 0,2 GB en el repositorio al almacenar unicamente los pesos LoRA. Su relevancia actual reside en que demuestra que una especializacion estrecha con LoRA y verificacion de ejecucion puede triplicar la tasa de aprobacion Pass@1 de un modelo de 4B en tareas especificas (de 9,20 % a 26,20 %), acercandose a modelos frontera de 30B o mas en ese dominio acotado.

La ficha refleja los datos publicados por el autor en la model card; no hay informacion adicional sobre entrenamiento o despliegue fuera de ese documento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen/Qwen3.5-4B) con adaptador LoRA PEFT |
| Parametros totales | 4B en el modelo base (no disponible el numero exacto de parametros del adaptador LoRA) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; al ser LoRA, el base admite cuantizacion pero no se documenta |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter LoRA, libreria peft); tamano del repo 0,2 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Wave 68 de la serie Flintglass) montado sobre Qwen/Qwen3.5-4B, un transformer denso de 4B parametros. No se trata de un modelo nuevo sino de una especializacion por pesos de bajo rango que preserva el modelo base congelado y anade adaptadores entrenados para generar codigo de scikit-learn.

El corpus de entrenamiento es flintglass/PrismSklearn-Hard-Corpus, sintetizado por profesores Apache-2.0 (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b) y verificado en vivo con scikit-learn 1.7.2. Cada candidato pasa un filtro AST (imports reales de sklearn, cero llamadas prohibidas o de red) y se ejecuta en subprocesos aislados contra dos conjuntos de pruebas: aserciones visibles y aserciones ocultas adversarias que cubren Pipeline y ColumnTransformer, BaseEstimator/TransformerMixin personalizados, validacion cruzada sin leakage, calibracion de probabilidades, clases desbalanceadas y multilabel, ensembles, GLM regularizados, descomposicion, clustering y deteccion de anomalias, seleccion de caracteristicas, vectorizacion de texto e invariantes de clone(). La seleccion de checkpoint se hizo estrictamente sobre el conjunto de validacion (best_epoch=2). No se detalla el volumen de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de codigo Python especifico de scikit-learn 1.x (Pipelines, ColumnTransformer, estimadores personalizados).
- Razonamiento de ingenieria ML: validacion cruzada sin fugas de datos, calibracion de probabilidades, manejo de desbalance y multilabel.
- Implementacion de ensembles, modelos lineales regularizados (GLM), descomposicion matricial, clustering y deteccion de anomalias.
- Seleccion de caracteristicas y vectorizacion de texto.
- Respeto de invariantes de scikit-learn, como clone().
- Cumplimiento de higiene de codigo: imports reales y ausencia de llamadas de red (se reporta una tasa de higiene del 90,8 % en el benchmark del autor).
- Generacion de codigo ejecutable: los ejemplos entrenados se verificaron ejecutandolos en subprocesos aislados.
- No hay informacion sobre tool calling, uso de agentes, capacidades multimodales o modo de razonamiento con etiquetas think en la model card.

## Casos de uso

- Generacion de pipelines de produccion: el modelo produce codigo de Pipeline/ColumnTransformer listo para ejecutar, reduciendo el tiempo de prototipado de flujos de preprocesado y modelado en equipos de data science.
- Revision automatica de codigo ML en integracion continua: sirve para detectar leakage en validacion cruzada o estimadores personalizados mal implementados, porque fue entrenado precisamente con aserciones adversarias de fugas de datos.
- Asistentes de copiloto para notebooks: al ser un adaptador LoRA de 0,2 GB sobre un 4B, puede servirse en GPU de consumo para autocompletar y corregir celdas de scikit-learn.
- Educacion y formacion: responde con patrones canonicos de scikit-learn (calibracion, ensembles, vectorizacion) y puede usarse como tutor de buenas practicas.
- Migracion y refactorizacion de codigo legacy: genera alternativas modernas con la API 1.x de scikit-learn, incluyendo estimadores compatibles con clone().
- Sistemas de evaluacion comparativa de codigo ML: como generador de referencia para puntuar soluciones frente a aserciones ocultas, replicando el protocolo hard_test del autor.
- Ajuste de hiperparametros y seleccion de modelos lineales regularizados: el entrenamiento cubre GLM regularizados y descomposicion, util en flujos tabulares clasicos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre hard_test (n=500, mismo protocolo para base y entrenado):

| Modelo | All-Sklearn Pass@1 | Higiene | Pass visible | Pass oculto | Tokens medios |
|---|---:|---:|---:|---:|---:|
| GPT-OSS-120B | 35,60 % | 96,0 % | 64,4 % | 35,6 % | 1144,9 |
| DeepSeek-V3.2 | 35,40 % | 99,0 % | 64,2 % | 35,4 % | 982,7 |
| Gemma-4-31B-IT | 35,00 % | 99,4 % | 64,0 % | 35,0 % | 945,8 |
| Qwen3.6-35B-A3B | 31,20 % | 93,8 % | 58,2 % | 31,2 % | 1198,9 |
| PrismSklearn-4B | 26,20 % | 90,8 % | 55,0 % | 29,0 % | 888,7 |
| Qwen3.8-27B | 24,40 % | 71,8 % | 46,6 % | 24,4 % | 1089,0 |
| Qwen3.5-4B (base identico) | 9,20 % | 71,2 % | 14,4 % | 9,4 % | 826,0 |

La mejora del adaptador frente a su base exacto es de +17,00 puntos en Pass@1, con reduccion del 7,6 % en tokens de salida (888,7 frente a 826,0 del base). No hay resultados de benchmarks externos (MMLU, HumanEval, GSM8K) en la informacion disponible; los numeros proceden de tareas sinteticas autoverificadas del propio autor.

## Requisitos de hardware

- VRAM estimada: al ser un LoRA sobre un modelo de 4B, la inferencia en FP16/BF16 requiere aproximadamente 8-10 GB si se carga el base completo mas el adaptador; en cuantizacion 4 bits el base ronda los 2-3 GB, aunque la model card no documenta cuantizaciones soportadas.
- GPU recomendadas: cualquier GPU con 8-10 GB o mas para FP16 (RTX 3060 12 GB, RTX 4070, A10G, L4). El adaptador por si solo (0,2 GB) no anade requisitos apreciables.
- Cabe en GPU de consumo: si, siempre que se sirva el base Qwen/Qwen3.5-4B en FP16/BF16 o cuantizado; el repositorio solo contiene los pesos LoRA.
- Opciones de despliegue: PEFT con transformers; tambien vLLM, TGI, llama.cpp u Ollama para el base, cargando el adaptador LoRA si la herramienta lo soporta (no documentado por el autor).
- Latencia y throughput: no disponible. Como referencia indirecta, la model card reporta una media de 888,7 tokens generados por tarea en el benchmark, sin datos de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Pass@1 (hard_test) | Licencia |
|---|---|---|---|---|
| PrismSklearn-4B | 4B + LoRA | Denso especializado | 26,20 % | Apache-2.0 |
| Qwen3.5-4B (base) | 4B | Denso generalista | 9,20 % | Apache-2.0 |
| Qwen3.8-27B | 27B | Denso generalista | 24,40 % | no disponible |
| Qwen3.6-35B-A3B | 35B (A3B MoE) | MoE generalista | 31,20 % | no disponible |

PrismSklearn-4B supera a modelos generalistas de 27B y 35B-A3B en la tarea verificada del autor, pero la comparacion es intradominio: no hay datos externos que permitan afirmar rendimiento general. En contexto, licencia y disponibilidad, no hay datos publicados del contexto de los comparables en la informacion disponible.

## Limitaciones y advertencias

- Sesgos de dominio: el entrenamiento es 100 % sintetico sobre tareas de scikit-learn; el rendimiento fuera de ese dominio no esta evaluado y probablemente degrada frente al base.
- Autoevaluacion: los benchmarks son tareas sinteticas del propio autor y estan verificados en scikit-learn; deben interpretarse junto a benchmarks externos.
- Alucinacion: el modelo puede generar codigo con APIs inexistentes o no ejecutable; la higiene reportada es del 90,8 %, inferior al 96-99 % de los modelos frontera comparados.
- Idiomas: no disponibles; no hay garantia multilingue mas alla del comportamiento del base.
- Contexto: la longitud de contexto no esta documentada, lo que limita el diseno de aplicaciones con entradas largas.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo base y el dataset tienen sus propias condiciones; verificar herencia de licencias de los profesores generadores del corpus sintetico.
- Entrenamiento y despliegue: no se documentan cuantizaciones, versiones de transformers, ni compatibilidad verificada con vLLM/Ollama/TGI para el adaptador LoRA; requiere validacion propia en produccion.
- El repositorio solo contiene el adaptador LoRA; hay que descargar y servir aparte Qwen/Qwen3.5-4B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismSklearn-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismSklearn-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Profesores de datos sinteticos: https://huggingface.co/google/gemma-4-26b-a4b-it y https://huggingface.co/openai/gpt-oss-120b
