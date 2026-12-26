# Jwpqkh/TIC-FM

## Resumen

TIC-FM es un modelo fundacional para clasificacion de series temporales desarrollado por el autor Jwpqkh, que sustituye el pipeline convencional de encoder congelado mas clasificador especifico por tarea por un esquema de inferencia en contexto. En el momento del despliegue, TIC-FM trata el split de entrenamiento etiquetado como contexto y predice las etiquetas del split de test sin ajustar un nuevo clasificador ni actualizar parametros del modelo.

El sistema combina tres componentes: un encoder de series temporales basado en ViT que convierte cada serie en un embedding de instancia a partir de valores crudos, diferencias de primer orden y estadisticos por patch; un adaptador de proyeccion ligero que mapea dichos embeddings al espacio de tokens del clasificador en contexto; y un Transformer con memoria latente y enmascarado por split que condiciona cada consulta sobre los ejemplos etiquetados de contexto, impidiendo el flujo de informacion entre consultas.

Su relevancia radica en que elimina el coste de reentrenamiento por dataset en clasificacion de series temporales: con una longitud de entrada de 512 y capacidad directa de hasta 10 clases, obtiene un 80,01 % de precision media en los 128 datasets del archivo UCR sin ajustar clasificadores especificos. El checkpoint se distribuye bajo licencia MIT y ocupa 0,2 GB en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ViT de series temporales + adaptador de proyeccion + Transformer en contexto con memoria latente y enmascarado por split |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Entrada de series de 512 puntos; tamano de contexto etiquetado configurable (parametro `--support_size`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numerico, no linguistico) |
| Licencia | MIT |
| Formato de pesos | Checkpoint PyTorch (`.pt`) mas JSON de hiperparametros (`TSEncoder_orion_icl_model_hparams.json`) |

Configuracion interna detallada en la model card:

| Componente | Configuracion |
|---|---|
| Longitud de entrada | 512 |
| Dimension del embedding de serie temporal | 512 |
| Encoder de series temporales | 6 capas Transformer |
| Adaptador de proyeccion | 512 -> 1024 -> 512 |
| Transformer en contexto | 12 bloques, 4 cabezas de atencion |
| Memoria latente | 32 tokens latentes; 2 capas de escritura y 2 de lectura |
| Capacidad directa de clases | Hasta 10 clases |

## Arquitectura y entrenamiento

TIC-FM emplea un diseno en tres bloques. El encoder ViT procesa cada serie temporal usando valores crudos, diferencias de primer orden y estadisticos a nivel de patch para generar un embedding de instancia de dimension 512. Un adaptador de proyeccion transforma ese embedding al espacio de tokens del clasificador en contexto. El clasificador es un Transformer de 12 bloques y 4 cabezas con memoria latente de 32 tokens (2 capas de escritura y 2 de lectura) y un mecanismo de enmascarado por split: las consultas atienden a los ejemplos etiquetados de contexto, pero no entre si, lo que permite inferencia paralela contexto-consulta. El checkpoint soporta ademas ensembling ciclico por permutacion de etiquetas.

El entrenamiento se realizo en tres etapas. Primero, el encoder se preentreno durante 100 epocas con objetivo contrastivo sobre 100.000 series temporales sinteticas generadas por CauKer. Segundo, el clasificador en contexto se preentreno con tareas de clasificacion sinteticas muestreadas de un prior de modelo causal estructural. Tercero, con el encoder y el clasificador congelados, se entreno unicamente el adaptador de proyeccion durante 5 epocas sobre los splits de entrenamiento del archivo UCR. Ningun split de test de UCR se uso en el entrenamiento del checkpoint, por lo que este corresponde al modelo TIC-FM principal y no a la variante completamente sintetica TIC-FM (Syn.). Las tareas con mas de 10 clases se abordan mediante un procedimiento jerarquico de extension de clases implementado en el pipeline de evaluacion.

## Capacidades

- Clasificacion de series temporales univariantes mediante inferencia en contexto, sin ajuste de clasificador especifico por dataset.
- Uso del split de entrenamiento etiquetado como contexto en el momento de la inferencia.
- Inferencia paralela contexto-consulta gracias al enmascarado por split.
- Ensembling ciclico por permutacion de etiquetas.
- Capacidad directa de hasta 10 clases; extension jerarquica para tareas con mas clases.
- Parametros de inferencia ajustables: `--support_size`, `--query_batch_size` y `--softmax_temperature`.
- No es un modelo linguistico: no dispone de capacidades de generacion de texto, codigo, tool calling ni agentes.

## Casos de uso

- Clasificacion de ECG en entornos clinicos: el modelo permite clasificar latidos o segmentos a partir de un conjunto etiquetado de referencia, sin reentrenar por hospital, lo que encaja con datasets del tipo ECG200 del archivo UCR.
- Monitorizacion industrial de sensores: diagnosticar estados de maquinaria comparando lecturas nuevas con ejemplos etiquetados de fallo y operacion normal, con inferencia en contexto y sin ciclo de reentrenamiento.
- Protocolos few-shot de investigacion: evaluar clasificacion con pocas etiquetas reduciendo el `support_size` de contexto, gracias a que el modelo no necesita ajustar parametros.
- Reproduccion y extension de experimentos academicos: el checkpoint permite replicar los resultados del paper arXiv 2602.00620 sobre los 128 datasets de UCR con los scripts oficiales.
- Evaluacion comparativa en benchmarks: integracion en el benchmark TSC-FM para comparar TIC-FM con otros modelos fundacionales de clasificacion de series temporales bajo el protocolo estandar y few-shot.
- Pipelines de analisis de series financieras o de consumo: clasificar patrones temporales de ventanas de 512 puntos usando ejemplos etiquetados como contexto en lugar de mantener un modelo por modo de fallo.

## Benchmarks y rendimiento

Resultados publicados en la model card (version 2 del paper de arXiv) sobre los 128 datasets del archivo UCR, con splits oficiales de entrenamiento y test:

| Modelo | Ajuste de clasificador por tarea | Precision media | Rango medio |
|---|---:|---:|---:|
| TIC-FM | No | 80,01 % | 3,59 |

La model card remite al paper para lineas base, resultados por dataset, protocolos con pocas etiquetas y analisis estadistico; esos datos no estan incluidos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio ocupa 0,2 GB, lo que sugiere requisitos modestos para el checkpoint en precision completa, pero no se detalla la huella de memoria en inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada, si bien el tamano de 0,2 GB hace plausible su ejecucion en GPU de consumo; no hay datos que lo verifiquen.
- Opciones de despliegue: el flujo oficial usa el repositorio de codigo (entorno conda `TICFS`) y scripts de evaluacion `eval_TSEncoder_orion_icl_classifier_ucr_full.py`; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

La model card no incluye comparativas frente a modelos concretos; remite al benchmark TSC-FM, al paper y a la tabla de lineas base de la publicacion, cuyos valores no estan en la informacion disponible.

| Modelo | Parametros | Contexto | Precision media UCR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TIC-FM | no disponible | entrada 512 puntos; contexto etiquetado configurable | 80,01 % | MIT | Checkpoint en Hugging Face y codigo en GitHub |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Evaluado principalmente sobre el archivo UCR univariante; el rendimiento en otros dominios, datasets multicanal o datos con muestreo irregular no esta caracterizado en la informacion disponible.
- La model card aparece truncada al final del apartado de limitaciones, por lo que pueden existir advertencias adicionales del autor no recogidas aqui.
- Riesgo de alucinacion no aplica en el sentido linguistico, pero la clasificacion depende de la calidad y representatividad del contexto etiquetado; un contexto sesgado o reducido puede degradar las predicciones.
- Capacidad directa de 10 clases: las tareas con mas clases dependen del procedimiento jerarquico de extension, que anade complejidad al pipeline.
- El repositorio de Hugging Face solo contiene pesos y configuracion; es imprescindible el codigo oficial para definiciones de modelo, carga de datos, preprocesado y evaluacion.
- Licencia MIT: sin restricciones conocidas para uso comercial, aunque el modelo esta orientado a investigacion.
- El checkpoint corresponde al modelo principal TIC-FM, no a la variante totalmente sintetica TIC-FM (Syn.), por lo que su entrenamiento final toca splits de entrenamiento de UCR.
- Sin datos publicados de cuantizacion, latencia ni consumo de memoria, la planificacion de produccion requiere mediciones propias.

## Enlaces

- Hugging Face: https://huggingface.co/Jwpqkh/TIC-FM
- Paper arXiv: https://arxiv.org/abs/2602.00620
- Codigo: https://github.com/fangjuntao/TIC-FM
- Paper del workshop ICML FMSD 2026: https://openreview.net/forum?id=HVvARHEA9M
- Benchmark TSC-FM: https://tsc-fm.github.io/
- Configuracion y resultados de TIC-FM en el benchmark: https://tsc-fm.github.io/methods/tic-fm/
- Leaderboard de clasificacion de series temporales: https://tsc-fm.github.io/leaderboard/
- Protocolo de evaluacion estandar y few-shot: https://tsc-fm.github.io/evaluation/
