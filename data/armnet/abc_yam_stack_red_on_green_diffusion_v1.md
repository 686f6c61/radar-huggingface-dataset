# armnet/abc_yam_stack_red_on_green_diffusion_v1

## Resumen

`armnet/abc_yam_stack_red_on_green_diffusion_v1` es un conjunto de politicas de control robotico para simulacion, desarrollado por armnet sobre el entorno ABC-Sim (fork de Amazon FAR). Resuelve una tarea concreta de manipulacion bimanual: el brazo derecho YAM apila un cubo rojo sobre uno verde mientras la muneca izquierda se mueve para aportar un segundo punto de vista. Ambas extremidades se controlan desde la pose inicial mediante una politica de difusion entrenada por clonacion de comportamiento (BC) y refinada con aprendizaje por refuerzo (DSRL).

El artefacto combina dos componentes: un modelo de difusion congelado en el paso 6.000 de entrenamiento (directorio `bc/`) y un actor SAC de 100 episodios (`actor.safetensors`) que actua como perturbacion de ruido sobre la politica base. La relevancia es metodologica: muestra como un actor de ruido entrenado con recompensa binaria terminal puede multiplicar la tasa de exito de una politica BC en simulacion, con resultados reportados de 2/70 a 33/70 en rollouts de 12 segundos. No hay pruebas en robot real ni transferencia sim-to-real declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de difusion (DDIM, 10 pasos) con actor SAC de ruido; plugin LeRobot personalizado |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (politica de control; ventana de 2 observaciones a 20 Hz) |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 0,4 GB) |

## Arquitectura y entrenamiento

La politica base es un modelo de difusion de comportamiento clonado (behavior cloning) que genera trayectorias de accion de 16 pasos mediante muestreo DDIM con 10 pasos de denoising. Las entradas son dos observaciones a 20 Hz compuestas por imagenes RGB de 224 x 168 desde tres camaras (superior, izquierda y derecha) y 14 coordenadas medidas, con el brazo izquierdo primero. Se ejecutan ocho comandos antes de replanificar. Los objetivos articulares son relativos a la ultima pose medida con escalado min/max por offset, y los grippers se expresan como fracciones absolutas.

El entrenamiento BC utilizo 50 demostraciones guionizadas del dataset `armnet/abc_yam_stack_red_on_green_sim_scripted_v1`. Sobre esa base, DSRL entreno exclusivamente el actor de ruido durante 100 episodios de simulador: sus 14 salidas se repiten 16 veces, se permutan sobre las 224 entradas y se proyectan a norma raiz de 224 para salidas no nulas. La recompensa fue -1 por decision y 0 en exito terminal, sin prefijos expertos ni recompensas intermedias. El actor requiere exactamente este modelo base y no genera comandos por si solo; son pesos de inferencia, no un checkpoint reanudable.

## Capacidades

- Generacion de acciones de control articular para dos brazos YAM en simulacion MuJoCo/ABC-Sim.
- Apilado bimanual: transporte y colocacion de un cubo rojo sobre uno verde con el brazo derecho mientras la muneca izquierda reorienta la vista.
- Control desde la pose inicial (home) sin prefijo experto en tiempo de inferencia.
- Muestreo estocastico de trayectorias mediante difusion (16 pasos, 10 DDIM) con replanificacion cada 8 comandos.
- Refinamiento por RL con un actor de ruido que modula la politica base sin reentrenarla.
- No soporta tool calling, agentes, vision general, audio ni capacidades multilingues: es una politica de control especifica de tarea.

## Casos de uso

- Investigacion en clonacion de comportamiento con difusion: sirve como referencia reproducible para estudiar como el muestreo DDIM y el horizonte de accion afectan la tasa de exito en tareas de apilado.
- Estudio de RL residual sobre politicas BC: el actor de ruido de 100 episodios es un caso concreto para evaluar aprendizaje por refuerzo con recompensa binaria terminal y sin recompensas intermedias.
- Benchmark interno de manipulacion bimanual en simulacion: la tarea red-on-green con dos brazos y tres camaras permite comparar politicas bajo un protocolo fijo de 12 segundos desde home.
- Validacion de pipelines LeRobot: el repo incluye configuracion, procesadores y plugin personalizado, util para probar integracion de politicas de difusion en LeRobot.
- Experimentos de robustez a cambios de layout: los resultados reportados (5/10 en layouts nuevos, 0/10 desplazados -45 mm en Y) sirven como linea base para medir generalizacion espacial.
- Docencia y prototipado en robotica simulada: el flujo `hf download` + `run.py --mode bc` permite reproducir la politica base sin infraestructura de entrenamiento.

## Benchmarks y rendimiento

Resultados de la evaluacion original (rollouts completos de 12 segundos desde home; apilado estable con error horizontal <= 10 mm durante el ultimo segundo continuo; BC -> DSRL determinista):

| Escenario | BC | DSRL |
|---|---|---|
| Layouts usados en BC | 1/50 | 28/50 |
| Layouts nuevos en el mismo rango | 1/10 | 5/10 |
| Mismos layouts nuevos desplazados -45 mm en Y | 0/10 | 0/10 |
| Total | 2/70 | 33/70 |

Un unico seed de aprendiz; BC uso una secuencia de ruido gaussiano con seed por layout; DSRL entreno con resets separados. Son resultados del run original, no un benchmark oficial de ABC. Los layouts desplazados siguen sin resolverse.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; el repo pesa 0,4 GB, por lo que la inferencia cabe en GPUs consumer modestas, pero no se especifica el pico de memoria.
- GPU recomendadas: no disponible; el README exige un entorno CUDA para el fork de ABC.
- GPU consumer: probablemente compatible con RTX 3060 o superiores por el tamano del repo, aunque no confirmado.
- Despliegue: no usa vLLM, llama.cpp, Ollama ni TGI; se ejecuta con el plugin LeRobot personalizado y `run.py` del fork `armnet-dev/abc` en `dsrl_sim2real_experiments/`.
- Latencia y throughput: no disponibles; la politica opera a 20 Hz con replanificacion cada 8 comandos.

## Comparativa con modelos similares

No se han identificado en la informacion disponible modelos comparables de la misma tarea (apilado bimanual red-on-green en ABC-Sim con BC + DSRL). Como referencia generica de la categoria de politicas de difusion para robotica en LeRobot, existirian alternativas como Diffusion Policy original, pero no se dispone de datos de parametros, contexto ni rendimiento para establecer una comparativa rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| abc_yam_stack_red_on_green_diffusion_v1 | no disponible | no aplica | 33/70 (DSRL) | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo simulacion: no hay pruebas en robot real ni transferencia sim-to-real declarada.
- Tarea unica y muy especifica: apilado red-on-green con dos brazos YAM; no generaliza a otras tareas.
- Generalizacion espacial limitada: 0/10 en layouts desplazados -45 mm en Y.
- El actor `actor.safetensors` no funciona sin el modelo base exacto y no es un checkpoint reanudable.
- Requiere un plugin LeRobot personalizado y un fork concreto de ABC-Sim; no es plug-and-play en LeRobot estandar.
- Licencia no disponible: no se puede asumir uso comercial.
- Un solo seed de aprendiz y una sola secuencia de ruido por layout en BC; pequenas diferencias numericas pueden cambiar el resultado de contacto.
- Riesgo de sobreajuste a los 50 layouts de entrenamiento (1/50 -> 28/50 frente a 1/10 -> 5/10 en nuevos).
- Sin datos de sesgos, alucinacion ni idioma porque no aplica a una politica de control.

## Enlaces

- Hugging Face: https://huggingface.co/armnet/abc_yam_stack_red_on_green_diffusion_v1
- Dataset: https://huggingface.co/datasets/armnet/abc_yam_stack_red_on_green_sim_scripted_v1
- Fork ABC con instrucciones: https://github.com/armnet-dev/abc/tree/main/dsrl_sim2real_experiments
- ABC-Sim original: https://github.com/amazon-far/abc
