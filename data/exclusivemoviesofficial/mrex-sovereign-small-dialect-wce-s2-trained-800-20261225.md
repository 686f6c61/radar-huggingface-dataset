# ExclusiveMoviesOfficial/mrex-sovereign-small-dialect-wce-s2-trained-800-20261225

## Resumen

`mrex-sovereign-small-dialect-wce-s2-trained-800-20261225` es un checkpoint de clasificacion de dialectos arabigos publicado por ExclusiveMoviesOfficial dentro de la familia "sovereign-arabic-llm". Se trata de la continuacion del checkpoint `mrex-sovereign-small-dialect-wce-s2` (paso 1412), entrenada durante 800 pasos adicionales sobre ArSarcasm-v2 con entropia cruzada balanceada por clase para las etiquetas msa, egypt, gulf y levant, y peso 1.0 para magreb.

El propio autor declara que el modelo no supera la linea base por mayoria en precision (0.4210 frente a 0.7743 en test) y que no mejora al checkpoint de partida en la metrica principal: el macro-F1 de test baja de 0.2112 a 0.2054, mientras que el macro-F1 de desarrollo sube de 0.4031 a 0.4301. La divergencia entre desarrollo y test es el proposito explicito del artefacto: desarrollo es una particion aleatoria de `training_data.csv` y test proviene de `testing_data.csv`, recopilado por separado, de modo que una seleccion de modelo basada en desarrollo habria parecido una mejora y en realidad es una regresion.

El interes practico del checkpoint es, por tanto, metodologico antes que de rendimiento: documenta de forma cuantitativa el sobreajuste a una particion aleatoria en una tarea de clasificacion de dialectos con fuerte desequilibrio de clases y datos de dominio cruzado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como dialect head sobre la familia mrex-sovereign-small; tipo de red no especificado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrenamiento con secuencias de longitud menor o igual a 64) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (variedades msa, egypt, gulf, levant, magreb) |
| Licencia | propietaria, Exclusive Movies Ltd. (`license_name: proprietary-exclusive-movies-ltd`, `license: other`) |
| Formato de pesos | pesos de PyTorch (libreria declarada: pytorch); tamano del repositorio: 0.1 GB |

## Arquitectura y entrenamiento

No se aportan detalles estructurales sobre el modelo base mas alla de su pertenencia a la familia "sovereign-arabic-llm" y de su funcionamiento como cabeza de clasificacion de dialectos. El entrenamiento se reanuda desde el checkpoint `mrex-sovereign-small-dialect-wce-s2` en el paso 1412 y se prolonga 800 pasos sobre el corpus ArSarcasm-v2 con los siguientes hiperparametros: entropia cruzada balanceada por clase sobre msa, egypt, gulf y levant, con magreb ponderado a 1.0; optimizador AdamW con tasa de aprendizaje 3e-4; planificador OneCycle de 800 pasos; tamano de lote 32; longitud de secuencia menor o igual a 64; semilla 13.

La evolucion de la perdida registrada es de 1.083014 en el primer lote a 0.943797 en el ultimo, con una media de 0.625330 en los ultimos 20 lotes. No se documentan tecnicas de alineacion como RLHF o DPO, ni detalles de composicion del corpus mas alla de su origen en ArSarcasm-v2. La innovacion del artefacto no es arquitectonica, sino experimental: expone el contraste entre evaluar sobre una particion aleatoria de entrenamiento y hacerlo sobre datos recogidos de forma independiente.

## Capacidades

- Clasificacion de dialectos arabigos en cinco etiquetas: msa, egypt, gulf, levant y magreb.
- Salida supervisada con recall por clase documentado (test): msa 0.4709, egypt 0.3758, gulf 0.1087, levant 0.4043, magreb 0 (2 filas, no medible).
- Generacion de texto, razonamiento conversacional, codigo y matematicas: no disponibles ni reivindicadas por el autor.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al arabe en sus variedades dialectales segun las etiquetas de la model card.
- Capacidad especial: registro comparativo de disparidad desarrollo-test para auditoria de protocolos de evaluacion.

## Casos de uso

- Auditoria de protocolos de evaluacion: util para demostrar, con numeros del propio repositorio, como seleccionar un modelo por macro-F1 de desarrollo (0.4031 a 0.4301) produce una regresion en test (0.2112 a 0.2054) cuando desarrollo es una particion aleatoria y test es un conjunto recogido por separado. Sirve como caso de estudio en formacion de equipos de machine learning.
- Analisis de sobreajuste a subconjuntos: la clase gulf alcanza 0.8750 de recall en desarrollo (56 de 64 filas) y solo 0.1304 en test (42 de 322), lo que permite estudiar el efecto de la recopilacion independiente sobre clases minoritarias.
- Investigacion en clasificacion de dialectos arabigos con desequilibrio de clases: el balanceo por clase con magreb a peso 1.0 y la declaracion de clases no medibles (levant con 47 filas de test, magreb con 2) ofrecen un punto de partida para disenar esquemas de muestreo en corpora tipo ArSarcasm-v2.
- Documentacion de lineas base negativas: como checkpoint de referencia para comparar frente a modelos que si superen la linea base por mayoria (0.7743) en los mismos conjuntos.
- Pruebas de reentrenamiento encadenado: validar pipelines de reanudacion de checkpoints (paso 1412 mas 800 pasos) con semilla fija y plan OneCycle de 800 pasos.
- Analisis de la interaccion entre precision y recall por clase: con precisiones de test de msa 0.8303, egypt 0.2087, gulf 0.2397 y levant 0.0294, es adecuado para diagnosticar como el balanceo de clases desplaza el modelo hacia clases mayoritarias.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision en test | 0.4210 (linea base por mayoria: 0.7743) |
| Macro-F1 en test | 0.2054 (checkpoint de partida: 0.2112) |
| Macro-F1 en desarrollo | 0.4301 (checkpoint de partida: 0.4031) |
| Recall y precision msa (test) | 0.4709 / 0.8303 |
| Recall y precision egypt (test) | 0.3758 / 0.2087 |
| Recall y precision gulf (test) | 0.1087 / 0.2397 |
| Recall y precision levant (test) | 0.4043 / 0.0294 |
| Recall y precision magreb (test) | 0 / 0 (2 filas, no medible) |
| Recall gulf en desarrollo | 0.8750 (56 de 64 filas) |
| Recall gulf en test | 0.1087 (35 de 322 filas); 0.1304 (42 de 322) en el checkpoint de partida |
| Perdida | primer lote 1.083014; ultimo lote 0.943797; media de los ultimos 20 lotes 0.625330 |

No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K y similares), ni comparativas numericas con modelos de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.1 GB en disco con pesos de PyTorch, lo que sugiere un modelo de pequeno tamano, pero no se publican parametros ni precision de almacenamiento.
- GPU recomendadas: no disponibles; no se especifica hardware de entrenamiento ni de inferencia.
- Encaje en GPU de consumo: probable dado el tamano del repositorio, pero no confirmado por el autor.
- Opciones de despliegue: no disponibles; no hay confirmacion de vLLM, llama.cpp, Ollama, TGI ni pesos GGUF. La libreria declarada es `pytorch`.
- Latencia y throughput: no disponibles. La unica referencia operativa es que el entrenamiento uso secuencias de longitud menor o igual a 64 y lotes de 32.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento declarado | Licencia |
|---|---|---|---|---|---|
| mrex-sovereign-small-dialect-wce-s2-trained-800-20261225 | Clasificacion de dialectos arabigos | no disponible | no disponible (secuencia de entrenamiento menor o igual a 64) | Test: precision 0.4210, macro-F1 0.2054, recall gulf 0.1087 | Propietaria, Exclusive Movies Ltd. |
| mrex-sovereign-small-dialect-wce-s2 (paso 1412) | Clasificacion de dialectos arabigos | no disponible | no disponible | Test: macro-F1 0.2112, recall gulf 0.1304; desarrollo: macro-F1 0.4031 | Propietaria, Exclusive Movies Ltd. |
| Linea base por mayoria | Regla trivial | no aplica | no aplica | Test: precision 0.7743 | no disponible |

No se dispone en la informacion proporcionada de modelos comparables de terceros para dialectos arabigos con metricas publicadas.

## Limitaciones y advertencias

- El modelo no supera la linea base por mayoria en precision sobre test (0.4210 frente a 0.7743), segun declara el propio autor.
- El macro-F1 de test empeora respecto al checkpoint de partida (0.2112 a 0.2054) y el recall de gulf cae de 0.1304 (42 de 322) a 0.1087 (35 de 322), pese a la mejora en desarrollo.
- Rendimiento desequilibrado por clase: precision de levant en test de 0.0294 y de egypt de 0.2087, con magreb sin filas medibles (2 filas) y levant declarado no medible con 47 filas.
- Riesgo de evaluacion enganosa: la particion de desarrollo es aleatoria sobre `training_data.csv`, mientras que test proviene de `testing_data.csv`, de modo que las cifras de desarrollo no son extrapolables al dominio real.
- Licencia propietaria de Exclusive Movies Ltd. (`license: other`, `proprietary-exclusive-movies-ltd`): es obligatorio revisar el archivo `LICENSE` antes de cualquier uso comercial o redistribucion.
- Cobertura linguistica restringida al arabe dialectal segun las etiquetas; no hay declaracion de otros idiomas.
- No se documentan sesgos, datos de entrenamiento mas alla de ArSarcasm-v2 ni precauciones de produccion adicionales.
- El repositorio registra 0 descargas y 0 likes a fecha de actualizacion (2026-12-28), y los campos de pipeline, parametros y cuantizacion estan sin publicar, lo que limita la evaluacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/mrex-sovereign-small-dialect-wce-s2-trained-800-20261225
- Checkpoint de partida citado en la model card: `mrex-sovereign-small-dialect-wce-s2` (paso 1412); enlace directo no disponible en la informacion proporcionada.
- Licencia: archivo `LICENSE` del repositorio (license_name: proprietary-exclusive-movies-ltd); no se proporciona URL externa.
- Corpus ArSarcasm-v2: citado como conjunto de entrenamiento y evaluacion; enlace no disponible en la informacion proporcionada.
- No se han proporcionado enlaces a papers, blogs, repositorios de codigo ni demos.
