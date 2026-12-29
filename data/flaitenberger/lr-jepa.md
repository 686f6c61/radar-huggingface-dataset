# flaitenberger/lr-jepa

## Resumen

LR-JEPA (Language-Reasoning JEPA) es una coleccion de checkpoints de un modelo del mundo latente orientado a la planificacion sobre lenguaje, desarrollado por Filipe Laitenberger, Patrick Haller y Alan Akbik y publicado en ICLR 2027. En lugar de predecir tokens o recompensas directamente, el modelo aprende representaciones latentes de estados de un problema y puntua la distancia al objetivo, lo que permite buscar planes sobre el espacio latente antes de emitir una secuencia de acciones.

El repositorio no contiene un unico modelo, sino 124 ficheros (7,2 GB) con un checkpoint por combinacion de variante y semilla. Las variantes cubren el modelo principal (`fsa_lrjepa`, `igsm_lrjepa`), la cabeza de diferencia temporal (`_td`), cabezas de ranking a distintos tamanos (`_20m`, `_50m`, `_90m`), ablaciones (`no_sigreg`, `no_prediction`, TD sobre modelo congelado) y lineas base de lenguaje a nivel de token (`_lm`) y modelo del mundo semantico.

Es relevante ahora porque propone una alternativa a la planificacion por cadena de pensamiento en modelos de lenguaje: separar el modelo del mundo en espacio latente de la decodificacion linguistica, con resultados medidos en dos familias sinteticas de problemas, FSA (aplicacion de reglas) e iGSM (aritmetica modulo 23).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo del mundo latente JEPA (arquitectura interna no detallada en la informacion disponible) |
| Parametros totales | No disponible (las variantes de ranking incluyen versiones de 20M, 50M y 90M; el resto no especifica) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoints en PyTorch `.pt`, sin versiones GGUF ni cuantizadas publicadas) |
| Idiomas soportados | No disponible (entrenado desde cero sobre dos familias sinteticas: FSA e iGSM) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`), con configuracion y numero de pasos de entrenamiento embebidos en cada fichero |

## Arquitectura y entrenamiento

El modelo sigue el paradigma JEPA (Joint Embedding Predictive Architecture): se entrena un modelo del mundo sobre representaciones latentes en lugar de sobre tokens. La variante principal planifica por distancia al objetivo en ese espacio latente; la variante `_td` anade una cabeza de diferencia temporal y las variantes `_ranking` sustituyen la prediccion por una cabeza de ordenacion entre estados candidatos. Las ablaciones (`no_sigreg`, `no_prediction`, TD sobre modelo congelado o aleatorio) aislando el efecto de cada componente, y las lineas base `_lm` son modelos de lenguaje a nivel de token entrenados para comparar.

Todos los modelos se entrenan desde cero sobre dos familias de problemas sinteticos: FSA (aplicacion de reglas sobre automatas finitos) e iGSM (aritmetica modulo 23 con un numero configurable de variables). No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO. Cada checkpoint almacena los pesos, la configuracion y el numero de pasos de entrenamiento. El repositorio referencia el codigo en `github.com/Thiggel/lr-jepa`, donde la evaluacion se realiza con los modulos `lrjepa.planning.evaluate` (busqueda `icem` en FSA y paseos muestreados con puntuaciones de lookahead en iGSM), `lrjepa.baselines.token_lm` y `lrjepa.baselines.semantic_world_model`.

## Capacidades

- Modelado latente del mundo para planificacion: puntua estados y distancias al objetivo en espacio latente.
- Planificacion por busqueda: soporta busqueda `icem` (en FSA) y busqueda por paseos muestreados con agregacion lookahead (en iGSM).
- Razonamiento sobre aplicacion de reglas (familia FSA) y aritmetica modular (familia iGSM con hasta 32-48 variables).
- Cabeza de diferencia temporal (TD) en las variantes `_td`.
- Cabeza de ranking para ordenar estados candidatos en las variantes `_ranking`.
- Evaluacion comparable frente a lineas base de lenguaje token a token (`_lm`) y modelo del mundo semantico.
- No se ha documentado capacidad de generacion de texto libre, tool calling, agentes, vision ni audio.

## Casos de uso

- Investigacion en planificacion latente: el modelo sirve como implementacion reproducible de referencia para comparar JEPA frente a cadenas de pensamiento en tareas de razonamiento symbolicamente verificables.
- Evaluacion de busqueda en espacio latente: con `lrjepa.planning.evaluate --search icem --depth 4 --steps 11 16 --n-episodes 100` se pueden reproducir experimentos de FSA y medir la tasa de exito de la planificacion.
- Aritmetica modular a escala: la variante iGSM permite evaluar hasta 48 variables con paseos muestreados (`--population 256 --depth 4 --n-vars 32 48`), util para estudiar limite de generalizacion en profundidad.
- Ablaciones controladas: las variantes `no_sigreg`, `no_prediction` y TD sobre modelo congelado permiten a investigadores aislar el efecto de regularizacion, prediccion y cabeza TD sin reentrenar.
- Estudio de escalado: las variantes `fsa_ranking_20m`, `_50m` y `_90m` resultan adecuadas para analisis de leyes de escalado con la cabeza de ranking.
- Comparacion de arquitecturas: los `_lm` y `fsa_semantic_world_model` actuan como lineas base para contrastar modelado latente frente a modelado token a token y semantico en las mismas familias sinteticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 7,2 GB en 124 ficheros; el tamano por checkpoint no se especifica, pero las variantes de ranking indican hasta 90M de parametros. Si el modelo principal es del orden de decenas de millones de parametros, la inferencia cabe sin cuantizar en GPUs consumer con 8-16 GB de VRAM.
- GPU recomendadas: no disponible; el entrenamiento de las variantes de 90M es compatible con GPUs de gama alta consumer o profesional (RTX 4090, A100), pero el autor no publica requisitos.
- Cabe en GPU consumer: previsiblemente si, dado el tamano de las variantes documentadas; no confirmado en la informacion disponible.
- Opciones de despliegue: PyTorch nativo mediante el paquete `lrjepa` y `huggingface_hub` (`load_checkpoint`). No se documentan soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. Los scripts de evaluacion requieren ejecucion con parametros explicitos de profundidad y poblacion (por ejemplo `--population 256 --depth 4`), lo que sugiere coste de busqueda no trivial por episodio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LR-JEPA (este repo) | Hasta 90M en variantes de ranking; resto no disponible | No disponible | Modelo del mundo latente JEPA para planificacion sobre lenguaje | MIT | Hugging Face + codigo en GitHub |
| Lineas base `_lm` (mismo repo) | Hasta 90M en variantes de ranking | No disponible | Modelo de lenguaje a nivel de token | MIT | Incluido en el mismo repo |
| `fsa_semantic_world_model` (mismo repo) | No disponible | No disponible | Modelo del mundo semantico | MIT | Incluido en el mismo repo |

No se dispone de modelos comparables externos documentados en la informacion proporcionada, por lo que las comparaciones se limitan a las lineas base internas del propio repositorio.

## Limitaciones y advertencias

- Dominio sintetico: los modelos se entrenan desde cero sobre dos familias artificiales (FSA e iGSM), por lo que no se ha demostrado generalizacion a lenguaje natural ni a tareas fuera de esas familias.
- Idiomas no documentados: no se especifican idiomas soportados; el entrenamiento no usa datos linguisticos convencionales, por lo que el uso como modelo de generacion de texto no esta respaldado.
- Riesgo de alucinacion en planificacion: al predecir en espacio latente, una distancia al objetivo mal calibrada puede producir planes invalidos; conviene validar las trayectorias con el simulador de la tarea.
- Número de semillas limitado: muchas variantes solo se publican con 3 semillas (7 en `fsa_lrjepa` e `igsm_lrjepa`, 6 en `fsa_ranking`), lo que limita el analisis de varianza entre entrenamientos.
- Sin informacion sobre datos de entrenamiento: no se detalla el numero de tokens ni el proceso de generacion de datos sinteticos, lo que dificulta la reproducibilidad exacta del regimen de entrenamiento.
- Licencia MIT: permite uso comercial y modificacion sin restricciones explicitas, pero el modelo es de investigacion y no se ha validado en produccion.
- Ausencia de soporte de despliegue estandar: no hay pesos GGUF, cuantizaciones ni integracion con servidores de inferencia, por lo que la puesta en produccion requeriria trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flaitenberger/lr-jepa
- Codigo del proyecto: https://github.com/Thiggel/lr-jepa
- Paper (ICLR 2027): *Language-Reasoning JEPA: A Latent World Model for Planning over Language*, Filipe Laitenberger, Patrick Haller y Alan Akbik (referencia BibTeX incluida en la model card; URL del paper no disponible en la informacion proporcionada)
