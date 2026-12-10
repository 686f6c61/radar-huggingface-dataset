# GinDuck/microduck-roller-sprint-2m-roller-2-b

## Resumen

roller-sprint-2m-roller-2-b es una política de control entrenada por refuerzo (reinforcement learning) para el robot cuadrúpedo de bajo coste microduck de Pollen Robotics. No es un modelo de lenguaje: es un controlador neuronal que mapea observaciones proprioceptivas del robot a acciones de las articulaciones, empaquetado en formato ONNX para su ejecución directa sobre el hardware. El autor, GinDuck, lo publica como parte de la iniciativa microduck-challenges, un conjunto de retos de locomoción con leaderboard público.

El modelo corresponde a la segunda iteración de la receta "roller" del autor, reentrenada desde cero con una receta compartida por TheSauceman. A diferencia de la primera versión, que priorizaba un desplazamiento tipo patinaje, esta variante está optimizada para velocidad pura: completa cada carrera en aproximadamente 1,5 segundos sobre ruedas (rollers). La política es perpetua, es decir, se ejecuta de forma continua hasta que se le indique lo contrario, y se carga en una ranura de política del daemon del robot.

La relevancia es acotada pero concreta: se trata de un artefacto de investigación en robótica de locomoción, con un pipeline de entrenamiento reproducible documentado (mjlab, commit y semilla incluidos) y un formato de despliegue estandarizado mediante manifiesto de política. Su tamaño de repositorio es de 0,0 GB, coherente con una red neuronal pequeña típica de control motor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control motor (RL), exportada a ONNX; arquitectura interna no detallada |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantización | no disponible (pesos en ONNX; normalizador de observaciones incluido en el propio fichero) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` con esquema 2 del manifiesto de políticas microduck |

## Arquitectura y entrenamiento

La política opera sobre el robot microduck con una observación de 61 dimensiones y 14 acciones, a una frecuencia de control de 50 Hz, sobre un chasis con ruedas (rollers). El entrenamiento se realizó con el framework mjlab (versión 0.1.0, commit 1efd853be), dentro del repositorio microduck-challenges, rama race-2, commit b44f7ffc9. Se usaron 2048 entornos paralelos, un máximo de 6000 iteraciones y semilla 1, partiendo del checkpoint 5999. La tarea se identifica como Mjlab-RollerSprint2m-MicroDuck.

El autor advierte explícitamente que el entrenamiento no es bit-reproducible entre máquinas: repetir el mismo comando con el mismo `uv.lock` y la misma semilla produce una política comparable, no idéntica. El normalizador de observaciones está embebido en el propio `policy.onnx`, de modo que el robot debe alimentar observaciones en crudo. El despliegue se realiza cargando la política en una ranura mediante el comando `robotctl policy load <slot> GinDuck/microduck-roller-sprint-2m-roller-2-b`.

## Capacidades

- Locomoción perpetua sobre ruedas: ejecuta una marcha continua hasta recibir instrucción de parada.
- Desplazamiento orientado a velocidad: completa cada carrera en aproximadamente 1,5 segundos.
- Control a 50 Hz con 61 dimensiones de observación y 14 acciones articulares.
- Integración con el daemon del robot mediante manifiesto de política (esquema 2).
- Normalización de observaciones integrada en el modelo, sin preprocesado externo.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües ni visión.

## Casos de uso

- Investigación en locomoción con RL: sirve como política de referencia para comparar recetas de entrenamiento en el leaderboard de microduck-challenges, gracias a la trazabilidad completa de commit, semilla y checkpoint.
- Demostración de velocidad en competición: adecuada para pruebas cronometradas de sprint sobre ruedas, donde el objetivo es minimizar el tiempo de carrera.
- Reproducción de experimentos: el comando de entrenamiento documentado permite regenerar políticas comparables para estudiar la varianza entre ejecuciones.
- Base para fine-tuning o destilación: al ser una política pequeña en ONNX, puede servir de punto de partida para entrenar variantes con objetivos distintos (terrenos, cargas, velocidades).
- Validación de pipelines de despliegue: útil para probar el flujo `robotctl policy load` y el manifiesto de política en entornos de integración continua del daemon.
- Educación y divulgación en robótica: un ejemplo compacto y reproducible de cómo se entrena y despliega una política de control en un cuadrúpedo de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento aportado es cualitativo y específico de la tarea: cada carrera se completa en aproximadamente 1,5 segundos.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; el repositorio ocupa 0,0 GB y la política es una red de control de pequeño tamaño, aunque no se especifica el número exacto de parámetros.
- GPU recomendadas: no disponible; para inferencia en el robot no se requiere GPU, basta con la CPU del propio microduck.
- Cabe en GPU de consumo: sí, con total seguridad, dado el tamaño del artefacto, aunque no se detallan requisitos concretos.
- Opciones de despliegue: ONNX Runtime a través del daemon microduck (`robotctl policy load`); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: control a 50 Hz (20 ms por ciclo); no se publican cifras adicionales de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Observaciones / acciones | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| roller-sprint-2m-roller-2-b (GinDuck) | Política RL para microduck, ONNX | 61 / 14 | 50 Hz | no disponible | Hugging Face |
| Primera iteración "roller" del mismo autor | Política RL para microduck | no disponible | no disponible | no disponible | Referenciada en la model card, sin enlace directo |
| Otras políticas del leaderboard microduck-challenges | Políticas RL para microduck | variable | 50 Hz (entorno) | variable | Repositorio microduck-challenges |

No se dispone de datos de benchmarks ni de especificaciones detalladas de las alternativas como para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar el uso comercial ni la redistribución; conviene contactar con el autor antes de usarla en producción.
- Entrenada exclusivamente para el robot microduck sobre ruedas; no es transferible a otras plataformas sin reentrenamiento.
- Política perpetua: no incorpora lógica de parada propia; la gestión del ciclo de ejecución recae en el daemon.
- No reproducible bit a bit: el propio autor advierte que el reentrenamiento produce pesos distintos aunque la política sea comparable.
- Sin datos de robustez: no se documentan comportamientos ante terrenos irregulares, cargas, empujes o fallos de sensor.
- Sin información sobre sesgos ni alucinación en el sentido de modelos de lenguaje; no aplica, pero tampoco hay evaluación de seguridad del controlador.
- Descargas muy bajas (25) y ningún "like": adopción y validación comunitaria mínimas.
- Fecha de creación y actualización en 2026, posteriores a la fecha de referencia habitual; verificar la vigencia de los enlaces y del repositorio antes de usarla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-roller-sprint-2m-roller-2-b
- Repositorio microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio microduck-challenges: https://github.com/pollen-robotics/microduck-challenges
- Aplicación QuackPack (leaderboard y replays): https://www.imundo.ch/quackpack/
