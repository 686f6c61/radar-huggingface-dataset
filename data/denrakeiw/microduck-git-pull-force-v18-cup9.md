# DenRakEiw/microduck-git-pull-force-v18-cup9

## Resumen

`DenRakEiw/microduck-git-pull-force-v18-cup9` es una política de control por refuerzo (reinforcement learning) para el robot educativo **microduck** de Pollen Robotics, publicada por el usuario DenRakEiw. Se trata de una entrada para la competición interna de "tira de la cuerda" (Tug of War) de microduck: una política perpetua que ejecuta una marcha continua a 50 Hz y que, según el autor, obtiene una calificación de 132,8 cm en simulación. El modelo no está pensado para un robot real, sino exclusivamente para simulación.

El artefacto principal es un fichero `policy.onnx` con el normalizador de observaciones integrado, acompañado de un `manifest.json` conforme al esquema 2 del manifiesto de políticas de microduck. La política consume observaciones de 61 dimensiones y produce 14 acciones. El entrenamiento se realizó mediante self-play y contra oponentes publicados usados como sparrings, y el checkpoint final es un promedio de cinco checkpoints propios.

Su relevancia es acotada pero concreta: es un ejemplo reproducible de cómo se empaqueta y despliega una política RL entrenada en `pollen-robotics/microduck_rl` directamente sobre el daemon `robotctl`, con un formato ligero (ONNX) y una integración de una sola línea de comandos. No se dispone de información sobre arquitectura interna de la red, número de parámetros, licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política RL para control robótico; arquitectura interna no disponible (empaquetada como `policy.onnx`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; política perpetua a 50 Hz con observación de 61 dimensiones) |
| Tipos de cuantizacion | no disponible (formato ONNX) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`), más `manifest.json` (esquema 2 de microduck) |

## Arquitectura y entrenamiento

El modelo es una política de aprendizaje por refuerzo para un robot bípedo de Pollen Robotics (microduck). La interfaz es explícita: 61 dimensiones de observación de entrada y 14 dimensiones de acción de salida, ejecutadas a 50 Hz de forma perpetua (la política no termina por sí misma; se mantiene activa hasta que se le indica lo contrario). El normalizador de observaciones está embebido dentro de `policy.onnx`, de modo que el consumidor debe alimentar observaciones en bruto.

El entrenamiento se realizó en el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, según indica la model card. El procedimiento combina self-play y enfrentamiento contra oponentes publicados usados como sparrings. El checkpoint distribuido es el promedio de cinco checkpoints propios. La model card afirma que no contiene "action tapes" y que la calificación de 132,8 cm procede de la propia red. No se detallan hiperparámetros, número de pasos de entrenamiento, algoritmo concreto (PPO, SAC, etc.) ni composición del dataset de simulación.

## Capacidades

- Control robótico de locomoción perpetua para el robot microduck a 50 Hz.
- Política de "Tug of War" (tira de la cuerda) entrenada específicamente para esa tarea.
- Ejecución autónoma de una marcha continua sin supervisión externa, cargada en un slot de política del daemon `robotctl`.
- Observación en bruto con normalización integrada en el propio ONNX.
- No dispone de capacidad de lenguaje natural, visión, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Competición de Tug of War en simulación: la política está entrenada y calibrada para esta tarea concreta y se invoca cargándola en un slot con `sudo robotctl policy load <slot> DenRakEiw/microduck-git-pull-force-v18-cup9`.
- Evaluación comparativa de políticas RL: sirve como oponente de referencia frente a otras entradas del leaderboard de microduck usando su calificación de 132,8 cm.
- Integración de extremo a extremo con el daemon microduck: el `manifest.json` cumple el esquema 2, lo que permite probar el flujo completo de carga y ejecución sin adaptadores adicionales.
- Banco de pruebas de normalización de observaciones: al llevar el normalizador embebido, es útil para validar pipelines de despliegue que asumen observaciones en bruto.
- Reproducción de entrenamiento RL: la model card enlaza repositorio, rama y commit, lo que permite auditar o reconstruir el proceso de entrenamiento (con la salvedad de los cambios sin commitear mencionados por el autor).
- Despliegue de bajo coste en entornos simulados: el formato ONNX y el tamaño reducido del repo (0,0 GB según la ficha) permiten ejecutarlo en CPU o GPU modesta dentro de un simulador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica una calificación de 132,8 cm en la tarea de Tug of War, procedente de la propia red, pero no se ofrecen comparativas, distribuciones ni condiciones de evaluación.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB según la ficha, lo que sugiere un modelo pequeño y ejecutable en CPU.
- GPU recomendadas: no disponibles; para una política tan pequeña en ONNX no debería requerirse GPU, pero no hay datos publicados.
- Consumer GPU: no disponible; por tamaño de repo es probable que quepa en cualquier equipo, pero no se confirma.
- Opciones de despliegue: el daemon `robotctl` de microduck (comando `sudo robotctl policy load <slot> ...`) y cualquier runtime de ONNX Runtime estándar compatible con el formato.
- Latencia y throughput: requisito de ejecución a 50 Hz (periodo de 20 ms por paso); no se publican mediciones reales de latencia ni throughput.

## Comparativa con modelos similares

No se dispone de datos suficientes para construir una comparativa fiable. La única referencia cuantitativa es la propia calificación del autor (132,8 cm) y la mención a "oponentes publicados" sin identificar. No se han encontrado en la información disponible modelos comparables con parámetros, contexto, rendimiento y licencia verificables.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DenRakEiw/microduck-git-pull-force-v18-cup9 | no disponible | no aplica (política 50 Hz) | 132,8 cm (autor) | no disponible | Hugging Face |
| Otras políticas de microduck | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo simulación: la propia model card advierte explícitamente que no debe usarse en un robot real.
- Licencia no especificada: no se indica licencia, por lo que el uso comercial queda sin garantías legales claras.
- Reproducibilidad parcial: la model card indica que el artefacto se exportó desde un checkout con cambios sin commitear; el commit `6c0b5d452` documentado no refleja necesariamente el estado exacto del código de entrenamiento.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero sí existe el riesgo de generalización limitada fuera de la tarea y del entorno de simulación entrenados.
- Evaluación no verificable: la calificación de 132,8 cm no viene acompañada de metodología, número de episodios, semillas ni varianza.
- Sin soporte documentado de idiomas, tool calling ni agentes.
- Sesgos conocidos: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v18-cup9
- Repositorio microduck (referenciado en la model card): https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento citado: `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon (no se proporciona URL directa)
