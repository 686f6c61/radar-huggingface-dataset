# GayunLam/functional-grasping-checkpoints

## Resumen

`GayunLam/functional-grasping-checkpoints` es un repositorio de checkpoints de politicas de aprendizaje por refuerzo (RL) para una tarea de agarre funcional (functional grasping) sobre un robot manipulador FR3 equipado con la mano diestra Sharpa Wave. Lo publica el usuario GayunLam y no contiene un modelo de lenguaje, sino artefactos de entrenamiento (pesos `.pt`, un codificador de forma congelado y un archivo de codigo) generados con IsaacLab y el algoritmo SAPG-PPO, con un actor LSTM D2.

El repositorio ocupa 4,1 GB y agrupa varias lineas de entrenamiento: `aot_fr3_padfric`, `aot_fr3_cumhold_main_r3`, `aot_fr3_T5_nt` (con los checkpoints evaluados en 62,4 % y 63,6 % de exito en evaluacion T50), un codificador de forma de objeto congelado (`frozen_shape_encoder_v2_local.pt`) y un archivo tar.gz con el checkout de Dexonomy usado para generar objetivos de agarre. Su relevancia es practica para investigacion en robotica: documenta que checkpoint corresponde a cada rama de despliegue en robot real y que resultados de exito se obtuvieron en entrenamiento y evaluacion.

La informacion disponible es la model card del autor, sin paper ni resultados de benchmarks estandarizados de IA. No hay datos de idiomas, parametros del modelo en el sentido habitual de LLM, ni cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de RL con actor LSTM D2 y MLP actor/critic de capas [1024, 1024, 512, 512]; entrenada en IsaacLab con SAPG-PPO |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; el actor LSTM tiene estado recurrente) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | other |
| Formato de pesos | `.pt` (PyTorch); el codificador de forma incluye `.pt` y `.json`; el checkout de Dexonomy en `.tar.gz` |

## Arquitectura y entrenamiento

Se trata de una politica de control para robotica entrenada con aprendizaje por refuerzo en simulacion (IsaacLab) mediante SAPG-PPO. El actor es una red LSTM D2 (recurrente) y el par actor/critic usa MLPs de tamano [1024, 1024, 512, 512]. En la linea `aot_fr3_cumhold_main_r3` el actor no recibe las entradas de edad de pose ni progreso de objetivo, aplica LayerNorm sobre la salida de la LSTM y usa acciones unidimensionales recortadas a [-1, 1], sin descarga de fuerza. El factor de descuento gamma es 0,998 en la linea `aot_fr3_padfric`.

El entrenamiento se realiza sobre el robot FR3 con la mano Sharpa Wave y distintos adaptadores de objeto: `V3 AxialNut (S2)` en la linea cumulative-hold y `NoTie (S2)` en la linea T5_nt. La linea `aot_fr3_padfric` usa la mano Sharpa de alta fidelidad con friccion de almohadilla en la carcasa distal cubierta, friccion de objeto 0,5 y torsion de 5 mm, con division de mano rule-B. El codificador de forma congelado (`frozen_shape_encoder_v2_local.pt`) codifica la malla de un objeto nuevo en la entrada `object_shape` de la politica; la tabla de formas que usa cada politica no es necesaria para objetos nuevos. Las lineas de entrenamiento estan en progreso con 20000 actualizaciones planificadas.

## Capacidades

- Control de agarre funcional sobre robot FR3 con mano Sharpa Wave, con politicas desplegables en robot real mediante el paquete `inference/` del repositorio `functional_grasping`.
- Generacion de objetivos de agarre (grasp-target generation) en el PC del robot mediante el checkout de Dexonomy incluido.
- Codificacion de la forma de objetos nuevos a partir de su malla para alimentar la entrada `object_shape` de la politica.
- Ejecucion de politicas SAPG-PPO con actor LSTM recurrente y acciones continuas recortadas.
- Evaluacion T50 documentada para la linea `aot_fr3_T5_nt` (62,4 % en el checkpoint 7000 y 63,6 % en el 7800).
- No se documentan capacidades de generacion de texto, vision, tool calling, agentes ni multilingues, por no ser un modelo de lenguaje.

## Casos de uso

- Despliegue en robot real de agarre funcional: usar `aot_fr3_T5_nt/model_7000.pt` en la rama `feat/real-inference-t5nt-20261208` con el paquete `inference/` para ejecutar la politica evaluada (62,4 % de exito T50) sobre el FR3 y la mano Sharpa Wave.
- Comparacion de checkpoints de una misma linea: evaluar `model_7000.pt` frente a `model_7800.pt` de `aot_fr3_T5_nt` para medir la ganancia de exito T50 (62,4 % frente a 63,6 %) antes de fijar la version de despliegue.
- Generacion de objetivos de agarre para objetos nuevos: descargar `dexonomy_sharpa_05b6fac.tar.gz` en el PC del robot con `inference/grasp_target/setup_top_pc.sh` y generar objetivos de agarre con las 33 plantillas de mano Sharpa incluidas.
- Generalizacion a objetos no vistos: usar `frozen_shape_encoder_v2_local.pt` para codificar la malla de un objeto nuevo en la entrada `object_shape` de la politica sin reentrenar la tabla de formas.
- Reproduccion de entrenamiento: reanudar o reproducir la linea `aot_fr3_cumhold_main_r3` en el runner de entrenamiento con el commit 436c133bc, aplicando la correccion 29a6f0947 para el resume/playback.
- Analisis de robustez de friccion: usar la linea `aot_fr3_padfric` (friccion de almohadilla, friccion de objeto 0,5, torsion de 5 mm) para estudiar el efecto de la friccion de contacto en el exito de agarre (bloques 0-3 con 48,2 %, 48,3 %, 45,8 % y 44,9 % de exito en entrenamiento).
- Integracion en pipelines de investigacion en robotica: cargar los `.pt` directamente en el runtime de inferencia (el runtime carga el estado del actor directamente) para experimentos de evaluacion T50 con ruido de pose (`gt_noise`).

## Benchmarks y rendimiento

Los resultados disponibles son metricas de exito de las propias lineas de entrenamiento y evaluacion, no benchmarks estandarizados de IA. El autor advierte explicitamente que los datos de entrenamiento no son evaluaciones T50 y que las cifras de la linea cumulative-hold no son comparables con las de T5_nt.

| Checkpoint | Metrica | Valor | Notas |
|---|---|---|---|
| `aot_fr3_padfric/model_4900.pt` | Exito en entrenamiento, updates 4850-4949 | bloque 0: 48,2 %; bloque 1: 48,3 %; bloque 2: 45,8 %; bloque 3: 44,9 % | Exito lado entrenamiento, no evaluacion T50 |
| `aot_fr3_cumhold_main_r3/model_6000.pt` | Exito final en entrenamiento, updates 5969-6068 | 75,2 % (bloque 1: 74,7 %; bloque 3: 73,0 %) | Exito final 77,9 % sobre todas las lineas con la regla cumulative lift-hold; no comparable con T5_nt |
| `aot_fr3_T5_nt/model_7000.pt` | Evaluacion T50 (bloque 1, gt_noise) | 62,4 % | Checkpoint desplegado |
| `aot_fr3_T5_nt/model_7800.pt` | Evaluacion T50 (bloque 1, gt_noise) | 63,6 % | Checkpoint final, no desplegado |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 4,1 GB en disco, pero no se detalla el tamano de cada checkpoint ni el consumo en GPU.
- GPU recomendadas: no disponible. El entrenamiento se realiza en IsaacLab y el despliegue en el PC del robot con el paquete `inference/`, pero no se especifican modelos de GPU.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: paquete `inference/` del repositorio `functional_grasping` (runtime que carga el estado del actor directamente); generacion de objetivos de agarre via `inference/grasp_target/setup_top_pc.sh`; reanudacion/playback mediante el runner de entrenamiento en el commit 436c133bc con la correccion 29a6f0947.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (politicas de RL para agarre funcional en FR3 con mano Sharpa Wave) ni datos de terceros.

## Limitaciones y advertencias

- Licencia `other`: no se detallan los terminos; hay que revisar el archivo de licencia del repositorio antes de cualquier uso comercial o redistribucion.
- Los resultados de exito de entrenamiento no son evaluaciones T50 y no deben presentarse como rendimiento de despliegue.
- Las cifras de la linea `aot_fr3_cumhold_main_r3` usan una regla de exito cumulative lift-hold distinta y no son comparables con las de `aot_fr3_T5_nt`.
- La linea `aot_fr3_cumhold_main_r3` tiene el port del runtime de inferencia en progreso; el resume/playback en el runner de entrenamiento con el commit 436c133bc requiere la correccion 29a6f0947.
- La linea `aot_fr3_padfric` esta en progreso (4900 de 20000 actualizaciones) y su checkpoint no es una evaluacion T50.
- El checkpoint `aot_fr3_T5_nt/model_7800.pt` no esta desplegado; el desplegado es `model_7000.pt`.
- Los checkpoints estan ligados a un robot y una mano concretos (FR3 + Sharpa Wave) y a adaptadores de objeto especificos (`V3 AxialNut (S2)`, `NoTie (S2)`); no se documenta transferencia a otros robots o manos.
- El archivo `dexonomy_sharpa_05b6fac.tar.gz` excluye `.git`, `assets/object`, `output` y `third_party/BODex`, por lo que no es un checkout completo.
- No hay datos de sesgos, alucinacion ni idiomas por no tratarse de un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/GayunLam/functional-grasping-checkpoints
- Repositorio `functional_grasping` (paquete `inference/` y rama `feat/real-inference-t5nt-20261208`): no se proporciona URL en la informacion disponible.
- Paper, blog o demo: no disponible.
