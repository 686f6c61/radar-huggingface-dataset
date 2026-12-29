# anatolicvs/r2s-openarm-lift-ppo

## Resumen

r2s-openarm-lift-ppo es un conjunto de ocho políticas de aprendizaje por refuerzo (PPO) para robótica de manipulación, publicadas por el usuario anatolicvs en Hugging Face. Cada política controla un brazo robótico OpenArm 2.0 en una escena de sobremesa reconstruida a partir de un vídeo (flujo real2sim2real) y tiene como tarea levantar una lata. La entrada son 61 números (juntas, mano, pose del objeto y reloj) y la salida son 8 números que representan cambios en 7 consignas articulares y en la consigna de los dedos.

El interés del recurso es metodológico: documenta cómo varía el éxito de una tarea de manipulación con la fricción de la mano y con la semilla aleatoria del entrenamiento, comparando políticas aprendidas frente a un recogedor programado y un planificador con previsualización. El entrenamiento se realizó en MuJoCo Warp con 8.192 copias de la escena y la evaluación en MuJoCo C sobre 200 posiciones nuevas. No es un modelo de lenguaje ni de visión-lenguaje: es un artefacto de investigación con pesos pequeños (4,8 MB por semilla) y licencia restringida a investigación con procesadores NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal entrenada con PPO (DexRL 1.0.0); dimensiones de red no disponibles |
| Parametros totales | no disponible (checkpoint de 4,8 MB por semilla) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada fija de 61 números, salida de 8) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | other / nvidia-license (solo investigación o evaluación, y solo con procesadores NVIDIA) |
| Formato de pesos | Checkpoint de DexRL (`nn/`), con `policy.json` y `configs/dex_rl_exp.yaml` por semilla |

## Arquitectura y entrenamiento

Las políticas se entrenan con PPO mediante DexRL 1.0.0, simulando 8.192 instancias de la escena de forma paralela en MuJoCo Warp sobre una GPU NVIDIA H200 por semilla. Cada semilla ejecutó 1.000 actualizaciones y 196.608.000 pasos de control, con un coste de 2,1 a 2,6 horas. Se aplicó un currículo de 20 niveles que incrementa la dificultad tras cada éxito: reduce la fricción de la mano hasta 0,04, desplaza el objeto hasta 4 cm y modifica su masa hasta un 30 %. Las cuatro semillas de la receta con descuento 0,98 alcanzaron el nivel 20.

El repositorio distingue dos recetas: `job_26348354` (descuento 0,98) y `job_26348373` (descuento 0,99 y más acciones aleatorias). En esta segunda receta, una de las semillas no llegó a aprender el levantamiento (0 de 200 con fricción 1,0), lo que ilustra la sensibilidad del resultado a la inicialización aleatoria. La observación incluye la pose exacta del objeto del simulador, no leída de cámara. El entrenamiento usó el MJCF y las mallas de OpenArm 2.0 (Apache-2.0) y MuJoCo Warp (Apache-2.0); ninguno de esos ficheros está incluido en el repositorio.

## Capacidades

- Control de manipulacion robótica: levanta una lata con el brazo OpenArm 2.0 en simulación MuJoCo.
- Política reactiva de bucle cerrado a partir de 61 entradas numéricas (juntas, mano, pose del objeto, reloj).
- Salida de 8 acciones: cambios en 7 consignas articulares y en la consigna del dedo.
- Generalización a 200 posiciones nuevas a hasta 3 cm en x e y respecto a la escaneada, sin conocer la fricción.
- No incluye tool calling, capacidades de lenguaje, visión ni agentes multi-paso.
- Sin etiquetas think ni modo de razonamiento explícito.

## Casos de uso

- Evaluación de robustez ante fricción: usar las ocho políticas para medir cuántas caídas de éxito provoca la reducción de fricción de 1,0 a 0,05 (en la receta 0,98 pasan de 800/800 a 692/800), lo que permite cuantificar la sensibilidad del dominio antes de llevar la política a hardware.
- Estudio de varianza por semilla: entrenar o reutilizar las semillas para ilustrar cómo una inicialización fallida produce 0/200 mientras las demás rondan el 100 %, útil para diseñar protocolos de entrenamiento de RL.
- Punto de partida para real2sim2real: la escena está reconstruida de un vídeo, así que las políticas sirven como línea base antes de calibrar el robot físico con los mismos parámetros de escena.
- Comparación frente a líneas base clásicas: las tablas del repositorio enfrentan las políticas aprendidas a un recogedor programado (88/200 con fricción 0,2) y a un planificador con previsualización (195/200), lo que permite evaluar cuándo merece la pena RL frente a planificación.
- Transferencia a otros objetos o escenas: dado que la política lee la pose del objeto del simulador, se puede reutilizar la tubería de entrenamiento y evaluación cambiando la escena convenientemente.
- Docencia y reproducción de experimentos: el repositorio incluye configuraciones, resultados JSON y comandos de descarga y evaluación reproducible.

## Benchmarks y rendimiento

Resultados de la receta `job_26348354` (descuento 0,98), número de levantamientos logrados sobre 200 posiciones nuevas por política:

| Fricción de la mano | Recogedor programado | Planificador con previsualización | Cuatro políticas aprendidas |
|---|---|---|---|
| 1,0 | 157 de 200 | 200 de 200 | 800 de 800 |
| 0,2 | 88 de 200 | 195 de 200 | 800 de 800 |
| 0,1 | 32 de 200 | 80 de 200 | 800 de 800 |
| 0,05 | 0 de 200 | 33 de 200 | 692 de 800 |
| 0,02 | 0 de 200 | 0 de 200 | 0 de 800 |

En la receta `job_26348373` (descuento 0,99), una semilla no aprendió el levantamiento (0 de 200 con fricción 1,0) y las cuatro en conjunto lograron 600 de 800 en ese mismo escenario. No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K); no son aplicables a este artefacto.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los checkpoints pesan 4,8 MB cada uno y la red es pequeña, por lo que cabe en cualquier GPU.
- Entrenamiento: documentado con una NVIDIA H200 por semilla, 2,1 a 2,6 horas por semilla con 8.192 entornos en MuJoCo Warp.
- Evaluación: ejecutada en MuJoCo C (CPU) sobre 200 posiciones.
- Opciones de despliegue: scripts propios del repositorio de código (`real2sim2real.rl.evaluate`) con DexRL; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo de texto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| r2s-openarm-lift-ppo | 8 políticas PPO para levantar una lata en OpenArm/MuJoCo | checkpoints de 4,8 MB | no aplica (61 entradas) | Tabla anterior: 692–800 de 800 según fricción | NVIDIA License, solo investigación | Hugging Face |
| Recogedor programado (línea base del mismo repo) | Script heurístico | no aplica | no aplica | 157/200 con fricción 1,0; 0/200 con 0,05 | propio (Apache-2.0) | incluido en el repositorio |
| Planificador con previsualización (línea base del mismo repo) | Planificación con conocimiento de la fricción | no aplica | no aplica | 200/200 con fricción 1,0; 33/200 con 0,05 | propio (Apache-2.0) | incluido en el repositorio |

No se han identificado en la información disponible otros modelos públicos comparables de políticas para OpenArm 2.0.

## Limitaciones y advertencias

- Solo simulación: ningún brazo real participó en la evaluación.
- Se ha validado en una única escena y con un único objeto; no hay pruebas de que las políticas funcionen en otra escena.
- La política lee la pose exacta del objeto desde el simulador, no desde una cámara, por lo que no es directamente desplegable con percepción real.
- La regla de éxito evalúa el último instante del episodio y el brazo sigue moviendo la lata en el aire tras el levantamiento.
- Con fricción 0,02 todas las variantes obtienen 0 de 800: el dominio queda fuera de lo que el método logra resolver.
- Alta varianza entre semillas: una de las semillas de la receta 0,99 no aprendió el levantamiento.
- Restricción de licencia: NVIDIA License permite solo investigación o evaluación y solo con procesadores NVIDIA; se deben propagar los términos a terceros.
- El repo no incluye ficheros de DexRL 1.0.0, OpenArm 2.0 ni MuJoCo Warp; hay que descargarlos aparte y respetar sus licencias (NVIDIA License y Apache-2.0).
- Sin datos de idiomas ni sesgos sociales: no es un modelo de lenguaje.

## Enlaces

- Repositorio en Hugging Face: <https://huggingface.co/anatolicvs/r2s-openarm-lift-ppo>
- Dataset de escenas: <https://huggingface.co/datasets/anatolicvs/openarm-r2s-scenes>
- Código de RL (real2sim2real/rl): <https://github.com/anatolicvs/intelligentmachinevision/tree/main/real2sim2real/rl>
- DexRL (NVIDIA): <https://github.com/NVlabs/DexRL>
- OpenArm MJCF y mallas (Apache-2.0): <https://github.com/enactic/openarm_mujoco>
- MuJoCo Warp (Apache-2.0): <https://github.com/google-deepmind/mujoco_warp>
