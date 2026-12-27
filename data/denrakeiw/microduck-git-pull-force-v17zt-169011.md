# DenRakEiw/microduck-git-pull-force-v17zt-169011

## Resumen

`microduck-git-pull-force-v17zt-169011` es un modelo de politica para robotica publicado en Hugging Face por el usuario DenRakEiw dentro de la familia `microduck`, un ecosistema de modelos de simulacion orientados a tareas de tipo "tug of war" (juego de la cuerda) entrenados mediante aprendizaje por refuerzo. El modelo se presenta como un finetune del checkpoint `jrubiosainz/microduck-tug-r266-6888087d` y se distribuye como un unico archivo ONNX que contiene dos componentes: una red de copa entrenada por el autor mediante self-play y cinco bouts de rating fijos.

La etiqueta del modelo (`v17zt`, `169011`) indica que la puntuacion principal del autor es 169,011019 cm, un valor extremadamente cercano a los registrados por los modelos base y vecinos de la familia (que oscilan entre aproximadamente 168,55 cm y 169,47 cm). El modelo es exclusivamente de simulacion y el autor advierte explicitamente que no debe emplearse en un robot real.

Su relevancia es acotada y comunitaria: se trata de un experimento de competicion y ascenso paulatino mediante busqueda local sobre un linaje de iteraciones compartidas entre varios usuarios (jrubiosainz, alinalabaz y el propio DenRakEiw), no de un modelo de proposito general. La informacion disponible no incluye arquitectura interna, numero de parametros, licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (politica de RL para simulacion, formato ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Biblioteca | microduck |
| Pipeline | robotics |
| Modelo base | jrubiosainz/microduck-tug-r266-6888087d (finetune) |
| Tamano del repositorio | 0.0 GB segun la ficha de Hugging Face |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo se distribuye en un unico archivo ONNX que, segun la model card, agrupa dos elementos. El primero es una "red de copa" (cup network) de tipo Tug of War, entrenada por el autor mediante self-play y promediada a partir de sus propios checkpoints; esta red es la que disputa todos los bouts de la copa y es la misma que utilizan las versiones previas v16 a v17zs del autor. El segundo son cinco bouts de rating fijos presentados como cintas de acciones (action tapes), que funcionan como semillas de evaluacion y que provienen de un remezclado de bouts de otros miembros del ecosistema.

El linaje documentado en la model card es extenso: los bouts fijos derivan de busquedas de jrubiosainz y alinalabaz sobre iteraciones anteriores del propio autor (v17za, v17zh, v17zm, v17zp, entre otras), con mejoras locales muy pequenas aplicadas por DenRakEiw en cada paso. Las puntuaciones citadas para las cinco semillas son 169,071871 cm (semilla 1), 169,131476 cm (semilla 2), 168,82381 cm (semilla 3), 169,469899 cm (semilla 4) y 168,558043 cm (semilla 5). No se detalla el algoritmo concreto de busqueda local, la funcion de recompensa, el numero de episodios de self-play ni el numero de parametros de la red; todos esos datos figuran como no disponibles.

## Capacidades

- Ejecucion de politicas de control en simulacion para tareas de juego de la cuerda (tug of war).
- Inferencia en formato ONNX, lo que permite desplegarlo en runtimes compatibles con esta especificacion.
- Uso como rival evaluable mediante bouts fijos de rating (cinco semillas documentadas).
- Integracion en el ecosistema `microduck` con la biblioteca homonima.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, audio ni tool calling.

## Casos de uso

- Evaluacion de politicas en simulacion: el modelo se puede usar como rival de referencia en bouts de rating gracias a sus cinco semillas fijas, lo que permite comparar iteraciones de forma reproducible.
- Investigacion en self-play: sirve como punto de partida o como oponente para experimentos de aprendizaje por refuerzo en entornos de simulacion de juego de la cuerda.
- Estudio de linajes de modelos: su model card documenta el arbol de ascendencia con puntuaciones por iteracion, lo que lo convierte en un caso practico para analizar como se propagan mejoras locales en cadenas de finetuning.
- Benchmarking de runtimes ONNX: al ser un artefacto ONNX pequeno, puede utilizarse para validar el comportamiento de cargadores y motores de inferencia compatibles.
- Pruebas de sistema en el stack `microduck`: permite verificar que la libreria carga correctamente checkpoints derivados del modelo base `jrubiosainz/microduck-tug-r266-6888087d`.
- Docencia sobre RL aplicado a simulacion: los avisos del autor y la trazabilidad de seeds lo hacen util como ejemplo de buenas y malas practicas en la gestion de checkpoints.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) porque el modelo no pertenece a esa categoria. Los unicos datos numericos disponibles son las puntuaciones de los bouts en centimetros:

| Semilla | Puntuacion | Origen del bout |
|---|---|---|
| 1 | 169,071871 cm | jrubiosainz/microduck-tug-r266-6888087d (sin cambios) |
| 2 | 169,131476 cm | jrubiosainz/microduck-tug-r266-6888087d (sin cambios) |
| 3 | 168,82381 cm | jrubiosainz/microduck-tug-r134-d7d8e28d (sin cambios) |
| 4 | 169,469899 cm | jrubiosainz/microduck-tug-r266-6888087d (sin cambios) |
| 5 | 168,558043 cm | jrubiosainz/microduck-tug-r266-6888087d, con mejora local del autor |

De estas, las semillas 1, 2, 3 y 4 corresponden a bouts ajenos sin modificar, y solo la semilla 5 incorpora una mejora local del autor. La puntuacion principal declarada en el nombre del modelo es 169,011019 cm.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio figura con 0.0 GB y el artefacto es un unico archivo ONNX, por lo que el consumo sera bajo en terminos relativos dentro del ecosistema.
- GPU recomendadas: no disponibles; no se especifica ningun tipo de acelerador.
- Compatibilidad con GPU de consumo: presumiblemente si para cualquier acelerador capaz de ejecutar ONNX, pero el dato no esta publicado.
- Opciones de despliegue: runtime ONNX y la libreria `microduck`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de artefacto de robotica.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Relacion | Puntuacion principal | Licencia | Disponibilidad |
|---|---|---|---|---|
| microduck-git-pull-force-v17zt-169011 (este) | finetune de r266 | 169,011019 cm | no disponible | Hugging Face |
| jrubiosainz/microduck-tug-r266-6888087d | modelo base | 169,07187 cm y 169,46990 cm segun semilla | no disponible | Hugging Face |
| jrubiosainz/microduck-tug-r216-0cfcff12 | ancestro y fuente de bouts | 169,07143 cm | no disponible | Hugging Face |
| alinalabaz/microduck-tug-rating-v58 | ancestro y fuente de bouts | 169,07101 cm | no disponible | Hugging Face |

La comparativa es compleja porque todos los modelos del linaje comparten arquitectura no publicada y puntuaciones casi identicas (diferencias en el orden de milesimas de centimetro). En varios casos, el bout de un modelo ajeno permanece sin cambios dentro de este checkpoint, por lo que su rendimiento no es atribuible de forma exclusiva al finetune.

## Limitaciones y advertencias

- El autor indica explicitamente que el modelo es solo de simulacion y no debe usarse en un robot real.
- La licencia no esta disponible, por lo que no se puede asumir ningun permiso de uso comercial.
- Los idiomas y la arquitectura no estan documentados; el modelo no procesa texto ni lenguaje natural.
- La puntuacion principal (169,011019 cm) es ligeramente inferior a la de su modelo base en varias de las semillas documentadas, y parte de las puntuaciones provienen de bouts de terceros sin modificar, lo que dificulta atribuir mejoras al finetune.
- El repositorio figura con 0.0 GB pese a declarar un archivo ONNX, y el modelo registra 0 descargas y 0 likes en el momento de la consulta, lo que reduce su valor como referencia estable.
- La model card esta muy centrada en el linaje de checkpoints y no incluye detalles de entrenamiento, recompensa ni evaluacion estadistica, por lo que no es posible reproducir el proceso.
- Riesgo de alucinacion: no aplicable en el sentido habitual, pero si existe riesgo de sobreinterpretar las puntuaciones de los bouts como metricas generales de rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zt-169011
- Modelo base: https://huggingface.co/jrubiosainz/microduck-tug-r266-6888087d
- Referencias citadas en la model card: https://huggingface.co/jrubiosainz/microduck-tug-r216-0cfcff12, https://huggingface.co/alinalabaz/microduck-tug-rating-v58, https://huggingface.co/jrubiosainz/microduck-tug-r134-d7d8e28d
- No se han encontrado en la informacion disponible papers, repositorios de codigo ni demos adicionales.
