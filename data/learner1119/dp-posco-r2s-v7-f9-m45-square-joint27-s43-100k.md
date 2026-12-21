# learner1119/dp-posco-r2s-v7-f9-m45-square-joint27-s43-100k

## Resumen

`learner1119/dp-posco-r2s-v7-f9-m45-square-joint27-s43-100k` es un checkpoint de Diffusion Policy (DP) entrenado durante 100 000 pasos por el usuario `learner1119` para una tarea de manipulacion robotica concreta: la tarea "square" del entorno POSCO R2S v7, con 27 articulaciones (joint27). No es un modelo de lenguaje: no tiene parametros de transformer de texto, ni ventana de contexto, ni capacidades de generacion de lenguaje, codigo o vision general. Es una politica de control (policy) que mapea observaciones (2 observaciones por paso, segun la model card) a acciones motoras.

El entrenamiento se realizo sobre un dataset propio con 45 layouts reales, en la variante v7 set 9, que introduce un "approach funnel" (embudo de aproximacion): waypoints por encima del agarre, en el levantamiento, por encima de la colocacion y en el retroceso, dibujados por demostracion y unidos mediante curvas sin paradas. Ademas, el agarre se hace de 0 a 1,1 cm mas profundo, la senal GRP se fija solo mientras la mano se cierra y se abre, se eliminan las paradas y se aplica una escala temporal aleatoria por fase.

El repo pesa 2,1 GB y cuenta con 0 descargas y 0 likes en el momento de la consulta. Su relevancia es limitada fuera del contexto del proyecto POSCO: se trata de un artefacto de investigacion reproducible de un pipeline de imitation learning para robotica, no de un modelo de proposito general. No hay informacion publicada sobre licencia, idiomas, benchmarks ni formato de pesos mas alla del propio checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (politica de difusion para control robotico) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de control, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | no disponible (checkpoint de Diffusion Policy; tamano del repo 2,1 GB) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma Diffusion Policy: una red neuronal que aprende a generar trayectorias de accion mediante un proceso de difusion condicionado por observaciones del entorno. La model card indica explicitamente "Diffusion Policy 100k with 2 observation(s), seed 43", lo que confirma 100 000 pasos de entrenamiento, dos observaciones de entrada y semilla 43. No se especifica el backbone (por ejemplo, U-Net o transformer), el numero de pasos de difusion, ni el numero total de parametros.

Los datos de entrenamiento provienen del dataset `learner1119 posco_r2s_v7_f9_m45_square_joint27`, con 45 layouts reales de la tarea "square" en la variante v7 set 9. Las modificaciones del dataset respecto a versiones previas incluyen: waypoints de aproximacion por encima del agarre, en el levantamiento, por encima de la colocacion y en el retroceso, unidos por curvas sin paradas; un agarre entre 0 y 1,1 cm mas profundo; la senal GRP fijada solo durante el cierre y la apertura de la mano; eliminacion de paradas; y escala temporal aleatoria por fase. El codigo de entrenamiento referenciado es `posco_act/code posco_act_task_train.py` (fork `rim_v6`, ruta `temp/v7_collect_20261219/b200/queue_v9.sh`). No se menciona RLHF, DPO ni tecnicas de alineacion, que no aplican a este tipo de modelo.

## Capacidades

- Generacion de trayectorias de accion para control robotico en la tarea "square" del entorno POSCO R2S v7 con 27 articulaciones.
- Aprendizaje por imitacion a partir de 45 demostraciones reales con aumentos temporales y geometricos.
- Control de agarre con profundidad calibrada (0 a 1,1 cm mas profundo que en versiones previas).
- Ejecucion de fases de aproximacion, agarre, levantamiento, colocacion y retroceso sin paradas intermedias, segun el diseno del dataset v7 set 9.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, generacion de texto, codigo, matematicas, vision general ni capacidades multilingues.

## Casos de uso

- Investigacion en imitation learning robotico: el checkpoint sirve como punto de partida reproducible para comparar variantes de Diffusion Policy sobre la misma tarea "square" con 27 articulaciones y 45 layouts.
- Reproduccion de experimentos POSCO R2S v7: permite replicar el entrenamiento con semilla 43 y 100 000 pasos para validar los cambios del dataset v7 set 9 (approach funnel, agarre mas profundo, sin paradas).
- Evaluacion de politicas de manipulacion en simulacion o banco real: util para medir tasas de exito en la tarea "square" antes de desplegar una politica en un robot fisico.
- Ablacion de tecnicas de aumento temporal: la escala temporal aleatoria por fase del dataset permite estudiar su efecto en la robustez de la politica.
- Generacion de datos sinteticos de trayectorias: la politica puede usarse para rodar rollouts y analizar la distribucion de acciones generadas en el entorno POSCO.
- Benchmark interno de pipelines de entrenamiento: el script `posco_act_task_train.py` y la cola `queue_v9.sh` sirven como referencia para configurar jobs de entrenamiento con el mismo esquema.
- No se recomienda su uso fuera del dominio robotico POSCO ni como modelo de proposito general.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repo (2,1 GB) sugiere un checkpoint de politica de tamano moderado, pero no se especifica el numero de parametros ni la precision de los pesos.
- GPU recomendadas: no disponible. La ruta de entrenamiento referenciada menciona `b200/queue_v9.sh`, lo que apunta a GPU NVIDIA B200 para el entrenamiento, pero no se detalla el hardware de inferencia.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: no disponible. No se menciona vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de control robotico.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la informacion recibida. Como referencia cualitativa del mismo paradigma, Diffusion Policy (Chi et al., 2023) es la familia de metodos a la que pertenece este checkpoint, pero no se dispone de datos de rendimiento de este modelo concreto para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al entrenarse con solo 45 layouts reales, es previsible una limitada generalizacion a configuraciones no vistas, aunque no se aportan datos al respecto.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto; en control robotico el riesgo equivalente es la generacion de trayectorias fuera de distribucion, no medida en la informacion disponible.
- Limitaciones de contexto o idioma: no aplica (modelo de control, no de lenguaje).
- Restricciones de licencia para uso comercial: la licencia no esta disponible, por lo que no puede asumirse ningun permiso de uso comercial.
- Caveats para produccion: el modelo esta atado a una tarea ("square"), un entorno (POSCO R2S v7) y una configuracion de 27 articulaciones; no es un modelo de proposito general. El repo tiene 0 descargas y 0 likes, y no se ha publicado evaluacion de rendimiento. La fecha de creacion indicada (2026-12-21) debe verificarse antes de citar el artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/dp-posco-r2s-v7-f9-m45-square-joint27-s43-100k
- Dataset referenciado en la model card: `learner1119 posco_r2s_v7_f9_m45_square_joint27` (no se proporciona URL directa)
- Codigo referenciado: `posco_act/code posco_act_task_train.py`, fork `rim_v6`, ruta `temp/v7_collect_20261219/b200/queue_v9.sh` (no se proporciona URL directa)
- Paper de referencia de Diffusion Policy (no citado en la model card, solo como contexto de la familia): no disponible en la informacion proporcionada
