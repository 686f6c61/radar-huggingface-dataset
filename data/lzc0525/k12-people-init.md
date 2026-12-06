# lzc0525/k12-people-init

## Resumen

k12-people-init es un repositorio de inicializaciones de modulos para el sistema k12 (rama `k12` del proyecto `zichuan-liu/languageWM`, commit `7ec843280`), aplicado a la tarea People sobre el backbone Qwen/Qwen3-1.7B en su revision `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`, con inyeccion en la capa 8. No es un modelo de lenguaje entrenado de forma convencional, sino un conjunto de pesos parciales (componentes Ground y Graph/Selector) que se acoplan a un backbone congelado para resolver una tarea de recuperacion de entidades mediante un grafo de slots.

El autor, lzc0525, publica un fichero por vocabulario de entidades: `names` (96 slots, los 96 nombres de People), `name_tokens` (30 slots, tokens del backbone dentro de los nombres), `people_tokens` (105 slots, tokens del backbone del texto People) y `full_tokens` (32.000 slots, los 32.000 tokens mas frecuentes de un corpus general). El repositorio ocupa 0,5 GB y esta bajo licencia Apache 2.0.

Su relevancia es acotada pero tecnica: documenta con metricas de validacion el proceso de entrenamiento de una arquitectura de memoria/grafo sobre un transformer pequeno, lo que interesa a quien investigue inyeccion de conocimiento estructurado, memorizacion de entidades o arquitecturas de working memory sobre LLMs. No es un modelo listo para produccion ni para uso generativo general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modulos Ground y Graph/Selector inyectados en la capa 8 de un backbone transformer Qwen3-1.7B congelado |
| Parametros totales | No disponible (el backbone Qwen3-1.7B tiene 1.700 millones; los modulos anadidos no se cuantifican en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en formato PyTorch `.pt`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`), un fichero por vocabulario |

## Arquitectura y entrenamiento

El sistema se compone de dos etapas. La primera, Ground (`run_k12_ground`), entrena conjuntamente los parametros E_G, W_q, b, W_mq y W_mk partiendo de las embeddings y de la identidad, con los terminos de token y de fin de pregunta, usando Adam con learning rate 1e-3, 32 filas por paso, 10 epocas, recorte de gradiente 1 y conservando la ultima epoca. La segunda, Graph (`run_k12_graph`), calienta el grafo y el selector sobre el Ground final congelado durante 128 epocas, con profesor Ground en cada token, sin normalizacion de grafo, recorte 5, learning rate de Graph 3e-3 y de Selector 1e-4, sparsity 0,001, edge 0,004 y semilla 7310.

Las metricas de validacion publicadas son: en Ground (epoca 10), top-1 de token de 1,0 para `names` y `name_tokens`, 0,988 para `people_tokens` y 0,976 para `full_tokens`; top-1 de pregunta de 1,0 en `names` y `people_tokens`, 0,41 en `name_tokens` y 0,89 en `full_tokens`; y F1/EM del profesor F al final de la pregunta de 99,9/96,8, 100/100, 100/99,9 y 99,3/94,2 respectivamente. En Graph (epoca 128), el F1/EM de la p del grafo al final de la pregunta es 92,0/83,0 para `names` frente a los nombres de respuesta gold, 41,2/12,7 para `name_tokens` y 46,0/15,2 para `people_tokens` frente a los slots de los tokens posteriores del nombre (22,2/0,0 frente a cualquier token posterior). El autor advierte que las cifras de vocabularios de tokens no son comparables con las de `names` por tratarse de otro conjunto objetivo, y que el Graph de `full_tokens` no esta terminado.

## Capacidades

- Recuperacion de entidades tipo People mediante un grafo de slots sobre el backbone Qwen3-1.7B.
- Representacion de vocabularios de entidades en cuatro granularidades: nombres completos, tokens de nombres, tokens del texto People y tokens frecuentes de corpus general.
- Prediccion de token y de final de pregunta en la etapa Ground con precision cercana a 1,0 en varios vocabularios.
- Seleccion de slots relevantes mediante el Selector del grafo con sparsity configurada.
- No incluye generacion de texto autonoma, razonamiento general, codigo, matematicas, vision, tool calling, agentes ni capacidades multilingues declaradas.
- No incorpora modo thinking ni etiquetas think.

## Casos de uso

- Investigacion en memorizacion de entidades: usar los pesos Ground y Graph como referencia reproducible para estudiar como un backbone de 1.700 millones codifica nombres de personas en una capa intermedia concreta (capa 8).
- Experimentos de inyeccion de conocimiento estructurado: acoplar los modulos al Qwen3-1.7B congelado para evaluar tecnicas de adaptacion sin reentrenar el modelo base.
- Reproduccion de resultados: el repositorio permite replicar las cifras de validacion de Ground y Graph con la semilla, hiperparametros y commit documentados.
- Analisis de granularidad de vocabulario: comparar el comportamiento del mismo esquema sobre `names`, `name_tokens`, `people_tokens` y `full_tokens` para estudiar el efecto del tamano y la naturaleza del vocabulario (de 30 a 32.000 slots).
- Base para arquitecturas de working memory: servir de punto de partida para quien investigue grafos de slots y selectores sobre transformers pequenos en tareas de recuperacion.
- Docencia y formacion: material didactico para explicar etapas de entrenamiento con profesor congelado, calentamiento de grafos y metricas F1/EM en tareas de entidades.

## Benchmarks y rendimiento

Resultados de validacion publicados en la model card (no son benchmarks estandar como MMLU o HumanEval):

| Etapa | Vocabulario | Token top-1 | Pregunta top-1 / masa | F1 / EM |
|---|---|---|---|---|
| Ground (ep. 10) | names | 1,0 | 1,0 / 1,0 | 99,9 / 96,8 |
| Ground (ep. 10) | name_tokens | 1,0 | 0,41 / 0,75 | 100 / 100 |
| Ground (ep. 10) | people_tokens | 0,988 | 1,0 / 1,0 | 100 / 99,9 |
| Ground (ep. 10) | full_tokens | 0,976 | 0,89 / 0,65 | 99,3 / 94,2 |
| Graph (ep. 128) | names | No aplica | No aplica | 92,0 / 83,0 |
| Graph (ep. 128) | name_tokens | No aplica | No aplica | 41,2 / 12,7 |
| Graph (ep. 128) | people_tokens | No aplica | No aplica | 46,0 / 15,2 |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,5 GB; sumado al backbone Qwen3-1.7B en precision completa (unos 3,4 GB en fp16), la inferencia requeriria aproximadamente 4 GB de VRAM, aunque la model card no detalla el consumo exacto de los modulos.
- GPU recomendadas: no disponible en la model card; por tamano, una RTX 4090 (24 GB) o una A100/H100 serian suficientes, pero no hay datos oficiales.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del backbone y del repositorio, aunque no se confirma en la documentacion.
- Opciones de despliegue: no disponible; los pesos estan en formato PyTorch (`.pt`) y no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| k12-people-init | Backbone 1.700 M + modulos no cuantificados | No disponible | Inicializaciones Ground/Graph sobre Qwen3-1.7B | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B | 1.700 M | No disponible en esta ficha | LLM generativo base | Apache 2.0 | Hugging Face |
| Modelos comparables de memoria/grafos sobre LLM | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos directamente comparables en la misma categoria (inicializaciones de modulos de memoria sobre un backbone concreto).

## Limitaciones y advertencias

- No es un modelo generativo: solo contiene inicializaciones de modulos para una tarea especifica (People) sobre un backbone concreto y una capa concreta (8).
- El Graph de `full_tokens` no esta terminado y no se incluye en el repositorio.
- Las inicializaciones Read sobre estos Grounds (32 epocas) aun estaban en entrenamiento en el momento de publicar la model card.
- Las cifras de `name_tokens` y `people_tokens` no son comparables con las de `names` porque el conjunto objetivo es distinto.
- Dependencia estricta de la revision del backbone (`70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`) y del commit del proyecto (`7ec843280`); cambios en cualquiera de los dos pueden invalidar los pesos.
- Sin datos sobre sesgos, alucinacion, idiomas o contexto; no apto para uso en produccion sin validacion propia.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-1.7B tiene sus propias condiciones que deben verificarse.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso o validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/lzc0525/k12-people-init
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio del proyecto (referenciado en la model card): rama `k12` de `zichuan-liu/languageWM`, commit `7ec843280` (no se proporciona URL directa en la informacion disponible)
