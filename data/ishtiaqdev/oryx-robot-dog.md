# Ishtiaqdev/Oryx-Robot-Dog

## Resumen

Oryx-Robot-Dog es un conjunto de politicas de control para ORYX-1, un cuadrupedo simulado con un brazo manipulador, desarrollado por Ishtiaqdev (Ishtiaq Ahmed). Las politicas se entrenaron desde cero mediante aprendizaje por refuerzo (PPO escrito a mano) sobre el simulador de fisica GPU Genesis, acumulando aproximadamente 2.800 millones de pasos de entrenamiento en 51 horas de GPU en un unico PC. El repositorio incluye varias politicas especializadas: `walk` (trote, carrera, escaleras, pendientes, salto, agacharse, marcha con tres patas y con patas traseras), `getup` (levantarse tras una caida), `bound` y `pronk` (marchas especializadas).

El modelo resuelve el problema de la locomocion y la recuperacion de un cuadrupedo simulado en entornos con obstaculos, sin depender de controladores clasicos ni de trayectorias predefinidas. Es relevante como ejemplo reproducible de entrenamiento de politicas de robotica con RL a gran escala en hardware de consumo, y como referencia para quien quiera replicar o extender pipelines de simulacion a politica.

Cada politica emite 12 offsets de posicion articular de las patas a 50 Hz; el brazo no se aprende, sino que se controla mediante cinematica inversa analitica. El repositorio es de licencia MIT y su tamano es practicamente nulo (0.0 GB), lo que sugiere que los pesos no estan subidos o son minimos en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de red neuronal para control motor (PPO, aprendizaje por refuerzo); arquitectura interna no detallada |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (politica de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica |
| Licencia | MIT |
| Formato de pesos | safetensors (segun el ejemplo de uso: `walk.safetensors`) |

## Arquitectura y entrenamiento

Se trata de un conjunto de politicas de aprendizaje por refuerzo entrenadas con PPO (Proximal Policy Optimization) implementado manualmente, sobre el simulador de fisica GPU Genesis. El entrenamiento se realizo desde cero durante aproximadamente 2.800 millones de pasos, con un coste de 51 horas de GPU en un unico PC. No se detalla la arquitectura interna de la red (capas, dimensiones, funcion de observacion), por lo que no es posible describirla con precision.

Las politicas se dividen por habilidad: `walk` cubre trote, carrera, escaleras, pendientes, salto, agacharse y marchas con tres patas o solo con las traseras; `getup` recupera la postura tras una caida; `bound` y `pronk` son especialistas de marcha. Cada politica produce 12 offsets de posicion articular a 50 Hz. El brazo no forma parte del aprendizaje: se resuelve con cinematica inversa analitica, y la prension se modela como una restriccion de soldadura (weld constraint), no como fisica de contacto. El repositorio incluye `config.json` (ganancias, escala de accion y rangos de comando), `specialists.json` (reglas de conmutacion entre redes de marcha) y `oryx1_arm.xml` (descripcion del robot).

## Capacidades

- Locomocion cuadrupeda simulada: trote, carrera, ascenso de escaleras, pendientes, terreno irregular, salto y agacharse.
- Marcha con tres patas y con patas traseras.
- Recuperacion tras caida (`getup`) y tras empujones fuertes.
- Marchas especializadas `bound` y `pronk`.
- Manipulacion mediante brazo con cinematica inversa analitica (no aprendida).
- Tarea de recoger y lanzar un objeto a una papelera (con prension modelada como weld constraint).
- Salida de control a 50 Hz con 12 offsets articulares.
- No dispone de capacidades de lenguaje, vision, tool calling ni razonamiento multi-paso.

## Casos de uso

- Investigacion en aprendizaje por refuerzo para robotica: sirve como referencia reproducible de un pipeline PPO completo sobre Genesis, con hiperparametros y configuracion incluidos en `config.json`, para comparar curvas de entrenamiento y coste computacional.
- Desarrollo de controladores de locomocion para cuadrupedos simulados: las politicas `walk`, `bound` y `pronk` pueden integrarse directamente en entornos de simulacion para evaluar estrategias de marcha bajo distintos comandos de velocidad (0.4 a 2.8 m/s).
- Validacion de robustez ante perturbaciones: la politica `getup` y los tests de empujon permiten construir bancos de pruebas de recuperacion y estabilidad en simulacion antes de plantear transferencia a hardware.
- Prototipado de tareas de manipulacion movil: el brazo con cinematica inversa analitica y la tarea de recoger y lanzar a una papelera permiten ensayar secuencias de navegacion y manipulacion en un mismo entorno simulado.
- Educacion y divulgacion: el proyecto ilustra de forma autocontenida como entrenar politicas de RL desde cero en un PC con GPU, con codigo de carga minimo (`from policy import load`).
- Benchmarking de simuladores de fisica GPU: los resultados reportados (0 de 64 caidas entre 0.4 y 2.8 m/s, 64/64 en escaleras y terrenos irregulares) pueden usarse como linea base para comparar Genesis frente a otros simuladores.
- Generacion de datos sinteticos de movimiento: las trayectorias a 50 Hz producidas por las politicas pueden alimentar datasets de locomocion para entrenar otros modelos o para analisis biomecanico.

## Benchmarks y rendimiento

Resultados reportados en simulacion (64 robots por test, semilla 154 no usada en entrenamiento):

| Test | Resultado |
|---|---|
| Velocidad 0.4 a 2.8 m/s | 0 de 64 caidas [0-6 %] |
| Escaleras, pendientes, terreno irregular | 64/64 |
| Levantarse tras empujon fuerte | 64/64 |
| Recoger y lanzar a papelera | 60/60 [94-100 %] |
| Bound | 81.4 % [81.3, 81.6] de coincidencia de apoyos (objetivo: 90 %) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) porque el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio es 0.0 GB y no se detalla el tamano de las redes, por lo que la inferencia de las politicas es presumiblemente muy ligera.
- GPU recomendadas: no disponible para inferencia; para entrenamiento se menciona un unico PC con GPU y 51 horas de computo, sin especificar el modelo de GPU.
- Cabe en GPU de consumo: si, segun el autor el entrenamiento se realizo en un unico PC; no se especifica la GPU concreta.
- Opciones de despliegue: carga directa en PyTorch mediante `from policy import load` y ficheros `.safetensors`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a una politica de control).
- Latencia y throughput: la politica emite acciones a 50 Hz (periodo de 20 ms); no se reportan latencias de inferencia medidas.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia cualitativa, existen otros proyectos de politicas RL para cuadrupedos simulados (por ejemplo, entornos de entrenamiento de locomocion en simuladores como Isaac Gym o MuJoCo), pero no se aportan cifras de parametros, contexto ni rendimiento que permitan una comparacion rigurosa. No disponible.

## Limitaciones y advertencias

- Solo simulacion: no hay transferencia a robot real demostrada.
- La prension se modela como weld constraint, no como fisica de contacto, por lo que los resultados de manipulacion no reflejan agarre realista.
- La marcha `pronk` aprendida alcanza como maximo 0.87 m/s.
- El rendimiento de `bound` (81.4 % de coincidencia de apoyos) queda por debajo del objetivo declarado del 90 %.
- El brazo no es aprendido: depende de cinematica inversa analitica y no se adapta a perturbaciones.
- El repositorio tiene 0.0 GB y 0 descargas en el momento de la consulta; los pesos pueden no estar disponibles o estar incompletos.
- No se detalla la arquitectura de red, los hiperparametros de PPO ni la composicion de las observaciones, lo que dificulta la reproduccion exacta.
- Licencia MIT: permite uso comercial y modificacion con atribucion, sin restricciones adicionales conocidas.
- No aplica sesgo linguistico ni riesgo de alucinacion al no ser un modelo de lenguaje, pero si existe riesgo de sobreajuste al simulador y a la distribucion de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Ishtiaqdev/Oryx-Robot-Dog
- GitHub del autor: https://github.com/ishtiaq-ahmed-dev
