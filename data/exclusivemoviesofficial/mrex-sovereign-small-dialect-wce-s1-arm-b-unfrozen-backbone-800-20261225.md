# ExclusiveMoviesOfficial/mrex-sovereign-small-dialect-wce-s1-arm-b-unfrozen-backbone-800-20261225

## Resumen

El modelo `mrex-sovereign-small-dialect-wce-s1-arm-b-unfrozen-backbone-800-20261225` es un checkpoint de clasificacion de dialectos arabes publicado por ExclusiveMoviesOfficial dentro de la familia "sovereign arabic llm". Corresponde al brazo B de un experimento de ajuste fino: parte del checkpoint ya publicado `mrex-sovereign-small-dialect-wce-s1` (paso 1412) y aplica 800 pasos adicionales sobre el conjunto ArSarcasm-v2 con el mismo split, semilla y funcion de perdida balanceada por clase que los demas brazos del estudio.

La diferencia clave respecto al brazo A es que en este se descongela el backbone (unfrozen backbone) manteniendo la cabeza original de clasificacion, lo que mejora las metricas macro (macro-F1 de cinco clases de 0,2375 y macro-F1 de cuatro clases de 0,2968, las mejores de las cuatro ejecuciones), aunque empeora la deteccion de gulf (81 de 322 casos detectados frente a los 109 del modelo base). El propio autor advierte que el modelo no supera la linea base de mayoria en accuracy, por lo que debe considerarse un artefacto experimental de investigacion mas que un clasificador listo para produccion.

El repositorio ocupa 0,1 GB, usa la libreria PyTorch y se distribuye bajo una licencia propietaria de Exclusive Movies Ltd. La informacion publicada es muy limitada: no se detallan parametros, arquitectura base, contexto ni idiomas soportados, por lo que varias especificaciones quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible; checkpoint de ajuste fino de `mrex-sovereign-small-dialect-wce-s1` con backbone descongelado y cabeza de clasificacion original |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles en metadatos; la tarea se declara sobre variedades del arabe (msa, egypt, gulf, levant, magreb) |
| Licencia | Propietaria: `proprietary-exclusive-movies-ltd` (etiqueta `other`) |
| Formato de pesos | No disponible; libreria `pytorch`, tamano del repositorio 0,1 GB |

## Arquitectura y entrenamiento

No se especifica la arquitectura base del modelo, solo que pertenece a la serie `mrex-sovereign-small` y que se ha continuado el entrenamiento desde el checkpoint `mrex-sovereign-small-dialect-wce-s1` en el paso 1412. El ajuste fine-tuning de este brazo ("arm B") añade 800 pasos sobre el dataset ArSarcasm-v2, manteniendo el mismo split, la misma semilla y la misma perdida balanceada por clase que los otros brazos. En este brazo se descongela el backbone mientras se conserva la cabeza (head) original, y en la model card se etiqueta como "unfrozen backbone with the original head, 800 steps".

La tarea de entrenamiento es clasificacion de dialecto arabe en cinco clases (msa, egypt, gulf, levant y magreb). El estudio compara cuatro ejecuciones; segun el autor, descongelar el backbone aporta las mejores metricas macro de las cuatro, pero degrada la deteccion de gulf. No se indican volumen del dataset, numero total de tokens ni tecnicas de optimizacion especificas mas alla de la perdida balanceada por clase.

## Capacidades

- Clasificacion de dialecto arabe en cinco etiquetas: msa, egypt, gulf, levant y magreb.
- Utilizable como componente de investigacion para estudiar el efecto de descongelar el backbone en tareas de clasificacion dialectal.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni modo de pensamiento.
- No se documentan capacidades multilingues mas alla del arabe dialectal implicito en las etiquetas.
- No se documentan capacidades multimodales, audio ni decodificacion especulativa.

## Casos de uso

- Analisis experimental de ajuste fino: replicar y comparar el brazo B (backbone descongelado) frente al brazo A y al modelo base para medir el impacto en macro-F1 de cinco y cuatro clases.
- Estudio de clasificacion dialectal en tweets y texto social arabe: usar el checkpoint para etiquetar contenido levantado de ArSarcasm-v2 en entornos de investigacion con la precaucion de que no supera la linea base en accuracy.
- Monitorizacion de sistemas de moderacion multidioma en fase de prototipo: emplear las probabilidades de clase para estudiar la distribucion de dialectos en un flujo de texto arabe, asumiendo su baja fiabilidad para levant y magreb.
- Investigacion sobre sesgos y comportamiento de clasificadores: analizar por que el modelo predice levant 10 a 12 veces por cada fila real de levant, como estudio de calibracion y desbalance de clases.
- Comparacion de estrategias de congelacion de capas: generar evidencias empiricas sobre la relacion entre descongelar el backbone y el rendimiento macro frente al rendimiento micro/accuracy.
- Pruebas de regresion en pipelines académicos de dialectologia computacional: usar el checkpoint como referencia de una ejecucion concreta en el marco de un experimento reproducible con semilla fija.
- No se recomienda su uso como clasificador de produccion en atencion al cliente, moderacion automatica a gran escala ni sistemas que exijan accuracy superior a la clase mayoritaria.

## Benchmarks y rendimiento

El autor publica resultados sobre el conjunto de test de ArSarcasm-v2, comparando principalmente el brazo A y el brazo B con la linea base de mayoria ("predecir msa en todas las filas").

| Metrica | Brazo A | Brazo B (este modelo) | Linea base de mayoria (todo msa) |
|---|---|---|---|
| Accuracy | 0,3560 | 0,4403 | 0,7743 |
| Macro-F1 (cinco clases) | 0,2118 | 0,2375 | 0,174563 |
| Macro-F1 (cuatro clases) | 0,2648 | 0,2968 | 0,218204 |

Recall / precision por clase en el conjunto de test:

| Clase | Brazo A (recall/precision) | Brazo B (recall/precision) |
|---|---|---|
| msa | 0,3590 / 0,9368 | 0,4757 / 0,8500 |
| egypt | 0,6405 / 0,2121 | 0,6405 / 0,2121 |
| gulf | 0,2640 / 0,2591 | 0,2516 / 0,2605 |
| levant | 0,2979 / 0,0203 | 0,2553 / 0,0264 |
| magreb | 0 / 0 (2 filas de test, no medible) | no disponible |

En la model card se indica que el brazo B detecta 81 de 322 casos de gulf frente a los 109 del modelo base, y que la clase levant se declara no medible con 47 filas de test porque todas las ejecuciones predicen levant entre 10 y 12 veces por cada fila real. Se explicita tambien que el modelo no supera la linea base de mayoria en accuracy.

## Requisitos de hardware

- No se publican requisitos de hardware ni estimaciones de VRAM en la informacion disponible.
- El tamano del repositorio es de 0,1 GB, lo que sugiere que el checkpoint cabe holgadamente en la mayoria de GPU de consumo actuales, pero no se especifica cuantizacion ni precision de los pesos.
- No se indican GPU recomendadas (A100, H100, RTX 4090 u otras).
- No se detallan opciones de despliegue (vLLM, llama.cpp, Ollama, TGI) ni se confirma compatibilidad con formatos GGUF.
- No se publican datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mrex-sovereign-small-dialect-wce-s1-arm-b-unfrozen-backbone-800 (este modelo) | No disponible | No disponible | Accuracy 0,4403; macro-F1 5 clases 0,2375; macro-F1 4 clases 0,2968 | Propietaria Exclusive Movies Ltd | Hugging Face, 0 descargas, 0 likes |
| mrex-sovereign-small-dialect-wce-s1 (modelo base, paso 1412) | No disponible | No disponible | Accuracy no disponible; detecta 109 de 322 gulf | Propietaria (serie mrex-sovereign) | Hugging Face (referenciado en la model card) |
| Brazo A (frozen backbone) | No disponible | No disponible | Accuracy 0,3560; macro-F1 5 clases 0,2118; macro-F1 4 clases 0,2648 | No disponible | No disponible como repo independiente en la informacion proporcionada |
| Clasificadores de dialecto arabe publicos sobre ArSarcasm-v2 | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

No hay datos comparativos frente a modelos externos al estudio; la unica comparacion disponible es interna a los cuatro brazos del experimento.

## Limitaciones y advertencias

- No supera la linea base de mayoria en accuracy (0,4403 frente a 0,7743 prediciendo msa en todas las filas), por lo que un uso ingenuo empeora un clasificador trivial.
- La clase magreb solo tiene 2 filas en test y no es medible (0 de recall en el brazo A); no hay evidencia de que el modelo la detecte.
- La clase levant se declara no medible con 47 filas de test: el modelo predice levant entre 10 y 12 veces por cada fila real (precision 0,0264 en el brazo B).
- La deteccion de gulf se degrada al descongelar el backbone: 81 de 322 casos detectados frente a los 109 del modelo base.
- La precision de msa es alta (0,8500 en el brazo B) pero a costa de un recall bajo (0,4757), lo que sugiere un sesgo hacia la clase mayoritaria.
- Riesgo de alucinacion no aplicable en su sentido usual al ser un clasificador, pero si existe un riesgo claro de sobreconfianza en etiquetas erroneous, especialmente en clases minoritarias.
- Licencia propietaria de Exclusive Movies Ltd con la etiqueta `other`; las condiciones comerciales no se detallan mas alla de la referencia al archivo `LICENSE`, y debe revisarse antes de cualquier uso.
- No se especifican idiomas soportados ni rango de contexto; el modelo esta entrenado especificamente sobre ArSarcasm-v2 y su generalizacion a otros corpus de arabe dialectal no esta validada.
- El repositorio registra 0 descargas y 0 likes, sin uso comunitario conocido; no hay informes independientes de validacion.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/mrex-sovereign-small-dialect-wce-s1-arm-b-unfrozen-backbone-800-20261225
- Checkpoint base referenciado en la model card: `mrex-sovereign-small-dialect-wce-s1` (no se proporciona URL directa en la informacion disponible)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
