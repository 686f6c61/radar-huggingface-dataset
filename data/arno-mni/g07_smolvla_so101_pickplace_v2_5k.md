# arno-mni/g07_smolvla_so101_pickplace_v2_5k

## Resumen

SmolVLA SO-101 pick and place v2 (checkpoint 5k) es un modelo de politica visomotora para robotica manipulativa, desarrollado por el usuario arno-mni y publicado en Hugging Face. Se trata de un fine-tuning del modelo arno-mni/g07_smolvla_so101_pickplace_v1_20k sobre el dataset tigrouboom/so101_pickplace_v2, que amplia las demostraciones originales con episodios de recuperacion. El modelo resuelve la tarea concreta de coger un cubo y colocarlo en una caja mediante el brazo robotico SO-101, tomando como entrada imagenes de dos camaras (frontal y de muneca) mas el estado del robot, y produciendo acciones de control.

Tecnicamente es un SmolVLA, la variante ligera de Vision-Language-Action de la familia LeRobot, con 450 millones de parametros en formato safetensors y un tamano de repositorio de 0,9 GB. El checkpoint publicado corresponde al paso 5.000 de un entrenamiento de 20.000 pasos, con solo el experto de acciones y la proyeccion de estado entrenables mientras el codificador visual permanece congelado. La licencia Apache 2.0 y su reducido tamano lo hacen accesible para experimentacion en robotica de bajo coste.

Su relevancia actual radica en que democratiza el fine-tuning de politicas VLA sobre hardware asequible (SO-101) y con datasets pequenos (40 episodios, 20.729 fotogramas a 30 fps), un patron habitual en laboratorios y aficionados que quieren reproducir pipelines de imitacion sin grandes recursos. No obstante, es un checkpoint intermedio de entrenamiento y no cuenta con evaluacion en robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (Vision-Language-Action, familia LeRobot) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instruccion de tarea en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SmolVLA de LeRobot: un backbone vision-lenguaje que procesa las observaciones de camara y la instruccion textual, acoplado a un experto de acciones que genera las trayectorias de control del robot. En este fine-tuning solo se entrenan el experto de acciones y la proyeccion de estado; el codificador visual permanece congelado, lo que reduce coste y riesgo de sobreajuste sobre un dataset pequeno.

El entrenamiento parte del checkpoint arno-mni/g07_smolvla_so101_pickplace_v1_20k y se realiza sobre el dataset tigrouboom/so101_pickplace_v2 (revision 750d59bc), compuesto por 40 episodios y 20.729 fotogramas a 30 fps, que combinan las demostraciones de la v1 con demostraciones de recuperacion. Se usa AdamW con pico de 1e-4, decaimiento coseno sobre 20.000 pasos y 1.000 pasos de warmup, batch de 8 (aproximadamente 1,9 epocas en este checkpoint), sobre una NVIDIA A100 de 80 GB via Modal con LeRobot 0.7.0. El mapeo de camaras es `front` a `camera1` y `wrist` a `camera2`. La perdida de entrenamiento registrada en el ultimo log es 0,082. La instruccion de tarea es `Pick the cube and place it in the box`.

## Capacidades

- Generacion de acciones de control para el brazo robotico SO-101 en tareas de pick and place.
- Percepcion visual multimodal a partir de dos camaras (frontal y de muneca).
- Condicionamiento por instruccion textual en lenguaje natural (ingles) para definir la tarea.
- Integracion de estado del robot como entrada para la proyeccion de estado.
- Ejecucion mediante la herramienta `lerobot-rollout` con estrategia episodica.
- Capacidad de recuperacion ante fallos parciales, gracias a las demostraciones de recuperacion incluidas en el dataset v2.
- No se documentan capacidades de tool calling, agentes multi-paso, vision general, audio ni modo thinking.

## Casos de uso

- Manipulacion pick and place en laboratorio: el modelo ejecuta la tarea de coger un cubo y depositarlo en una caja sobre el SO-101, util como base reproducible para experimentos de imitacion con hardware de bajo coste.
- Fine-tuning incremental: al ser un checkpoint intermedio, sirve como punto de partida para nuevos entrenamientos sobre datasets ampliados o tareas relacionadas, aprovechando que solo se entrena el experto de acciones.
- Investigacion en recuperacion de errores: las demostraciones de recuperacion del dataset v2 permiten estudiar politicas que se reenganchan tras un fallo de agarre o colocacion.
- Evaluacion de pipelines LeRobot: el modelo permite probar el flujo completo de `lerobot-rollout` con estrategia episodica y validar la integracion de camaras y mapeo de observaciones.
- Docencia y prototipado en robotica: su tamano de 450 M de parametros y 0,9 GB facilita el despliegue en entornos academicos con recursos limitados.
- Benchmark interno de politicas VLA: sirve como referencia de un checkpoint a 5.000 pasos frente a la version completa de 20.000 pasos para medir la curva de aprendizaje.
- Reproduccion de experimentos: la configuracion de entrenamiento documentada (LR, batch, warmup, mapeo de camaras) permite replicar el proceso en otros datasets de pick and place.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay evaluacion en robot real para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 450 M de parametros en precision completa el peso ronda los 1,8 GB en FP32 y unos 0,9 GB en FP16/BF16, mas el coste de activaciones y procesamiento visual.
- GPU de entrenamiento documentada: NVIDIA A100 de 80 GB (Modal).
- GPU recomendadas para inferencia: no documentadas; por tamano, una GPU consumer moderna (RTX 3060 12 GB o superior) deberia ser suficiente, aunque no hay confirmacion oficial.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del modelo, aunque no se aporta medicion.
- Opciones de despliegue: `lerobot-rollout` con estrategia episodica y `policy.path` apuntando al repositorio; otras opciones (vLLM, llama.cpp, Ollama, TGI) no estan documentadas para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arno-mni/g07_smolvla_so101_pickplace_v2_5k | 450 M | no disponible | Pick and place SO-101 | Apache 2.0 | Hugging Face |
| arno-mni/g07_smolvla_so101_pickplace_v1_20k | no disponible | no disponible | Pick and place SO-101 | no disponible | Hugging Face |
| SmolVLA base (LeRobot) | no disponible | no disponible | Politica VLA generalista | no disponible | Hugging Face / LeRobot |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 5.000 de 20.000) publicado automaticamente durante el entrenamiento; no representa el modelo final.
- No hay evaluacion en robot real, por lo que se desconoce su tasa de exito en la tarea.
- Entrenado sobre un unico dataset pequeno (40 episodios) y una unica tarea; la generalizacion a otras tareas, objetos o entornos es limitada.
- La instruccion de tarea esta en ingles y el modelo no declara soporte multilingue.
- Riesgo de sobreajuste a las condiciones de iluminacion, posiciones y camaras del dataset de entrenamiento.
- Riesgo de alucinacion en el sentido de generar acciones plausibles pero incorrectas ante observaciones fuera de distribucion.
- El mapeo de camaras es fijo (`front` a `camera1`, `wrist` a `camera2`); un montaje distinto puede degradar el rendimiento.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluacion real desaconseja su uso en produccion sin validacion previa.
- No se documentan sesgos especificos, pero al ser un modelo entrenado con datos limitados puede heredar sesgos de las demostraciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arno-mni/g07_smolvla_so101_pickplace_v2_5k
- Modelo base: https://huggingface.co/arno-mni/g07_smolvla_so101_pickplace_v1_20k
- Dataset de entrenamiento: https://huggingface.co/datasets/tigrouboom/so101_pickplace_v2
- Libreria LeRobot: https://github.com/huggingface/lerobot
- Paper de SmolVLA: no disponible en la informacion proporcionada
- Demo o blog del autor: no disponible en la informacion proporcionada
