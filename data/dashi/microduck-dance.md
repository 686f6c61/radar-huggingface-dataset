# dashi/microduck-dance

## Resumen

`dashi/microduck-dance` es una politica de control por refuerzo (policy RL) para el robot MicroDuck de Pollen Robotics, disenada para ejecutar un baile ritmico reactivo a la musica. No es un modelo de lenguaje: se trata de un modelo de robótica que mapea observaciones de 65 dimensiones a 15 acciones a 50 Hz, con una cabeza orientable y control de boca de 65 dimensiones (mouth-v1). El modelo se distribuye en formato ONNX con el normalizador de observaciones ya integrado en `policy.onnx`.

Su relevancia radica en que demuestra un pipeline completo de RL sim-a-real sobre hardware de bajo coste: entrenado en MuJoCo 3.10.0 con el modelo de motor BAM M6 (kp_fw=200, 7,35 V, retardo de 3-6 pasos), con validacion en banco fisico con engranajes metalicos, plasticos y con desplazamiento del centro de masas de 15 mm. La politica es perpetua: mantiene el baile hasta recibir orden de parada, y el daemon gestiona `command.idle` durante 1,0 s antes de devolver el control a la marcha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de reinforcement learning (no disponible el tipo exacto de red) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (politica de control, observacion de 65 dimensiones) |
| Tipos de cuantizacion | no disponible (distribucion en ONNX) |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) con `manifest.json` schema 2 |
| Frecuencia de control | 50 Hz |
| Dimension de observacion | 65 |
| Dimension de accion | 15 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna de la red (numero de capas, tipo de red neuronal). Se sabe que es una politica entrenada por reinforcement learning en el entorno `Mjlab-Dance-Flat-MicroDuck`, dentro del repositorio `pollen-robotics/microduck_rl`, rama `dance`, commit `3d4da3dd8`, checkpoint `2199`. El bundle de entrenamiento esta publicado en `hf://dashi/microduck-training/bundles/microduck_dance/local-7b74f29ebb_2199` y permite reanudar el entrenamiento mediante `uv run train Mjlab-Dance-Flat-MicroDuck --init-checkpoint ...`.

El entorno de simulacion es MuJoCo 3.10.0 en CPU con el modelo de motor BAM M6 (kp_fw=200, 7,35 V, retardo de 3-6 pasos) sobre la escena `scene_walk.xml`. El entrenamiento integra un `MusicAnalyzer` y un `DanceChoreographer(mode=dance)` que generan las fases de beat a partir del audio. Las acciones se estructuran en tres comandos: `twist` (amplitud y fase del beat, con `amp*cos(2*pi*phi)`, `amp*sin(2*pi*phi)` y `amp`), `head` (deltas de pitch de cuello, pitch, yaw y roll de cabeza respecto a HOME, en radianes) y `mouth` (angulo de boca respecto a HOME, entre -0,087 cerrado y 0,524 abierto).

## Capacidades

- Control ritmico reactivo a la musica con deteccion de fase de beat (0 = downbeat dip, 0,5 = upbeat).
- Movimiento de bounce vertical, roll sway y desplazamiento de peso.
- Cabeza orientable con control independiente de pitch de cuello, pitch, yaw y roll de cabeza.
- Control de apertura y cierre de boca (mouth-v1, 65 dimensiones).
- Politica perpetua: mantiene la ejecucion hasta recibir orden de parada.
- Transiciones a idle gestionadas por el daemon (1,0 s de `command.idle` antes de devolver el control a la marcha).
- Operacion en rango de 80-150 BPM.
- Compatibilidad con engranajes metalicos, plasticos y desplazamiento del centro de masas de 15 mm.

## Casos de uso

- Demo de baile en robot MicroDuck fisico: el modelo se despliega con `robotctl policy add dance dashi/microduck-dance --hold <seconds>` y `robotctl robot do dance`, ejecutando un baile sincronizado con musica en directo o grabada.
- Exhibiciones y eventos de robotica educativa: la politica perpetua permite mantener el baile durante toda la sesion sin reentrenamiento, con transiciones limpias a idle.
- Validacion de pipelines sim-a-real: sirve como referencia de politica RL entrenada en MuJoCo y desplegada en hardware con motor BAM M6, util para investigar transferencia de politicas.
- Investigacion en control ritmico: el modelo expone comandos de fase de beat y amplitud, lo que permite estudiar sincronizacion motora con audio en robots de bajo coste.
- Prototipado de interaccion humano-robot: la cabeza orientable y la boca permiten explorar expresividad gestual reactiva a musica.
- Punto de partida para fine-tuning: el bundle de entrenamiento publicado permite reanudar el entrenamiento con `uv run train Mjlab-Dance-Flat-MicroDuck --init-checkpoint ...` para adaptar el baile a otras tareas o morfologias.
- Pruebas de robustez en banco: el modelo ha sido validado con engranajes metalicos, plasticos y desplazamiento del centro de masas, lo que lo hace adecuado para pruebas de tolerancia a variaciones mecanicas.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| direct_amp1_tracking | 5/5 sin caida (amp=1,0 directo, 80-150 BPM); bounce dz = 15,5-16,8 mm (objetivo 18,0 mm); roll sway = 7,3-7,6 grados (objetivo 8,0 grados); deriva xy maxima = 0,02 m |
| metal_gears_trials | 12/12 sin caida (80-150 BPM, audio-driven, amp mediana ~0,5 + transiciones a idle); bounce dz mediana = 7,3 mm; roll sway mediana = 4,6 grados; deriva xy maxima = 0,01 m; pico |a_z| mediano = 1,5 m/s^2; inclinacion maxima en idle = 2,9 grados |
| plastic_gears_trials | 12/12 sin caida (80-150 BPM, audio-driven, amp mediana ~0,5 + transiciones a idle); bounce dz mediana = 7,2 mm; roll sway mediana = 4,6 grados; deriva xy maxima = 0,01 m; pico |a_z| mediano = 1,5 m/s^2; inclinacion maxima en idle = 2,5 grados |
| metal_gears_com_shift_15mm_trials | 12/12 sin caida (80-150 BPM, audio-driven, amp mediana ~0,5 + transiciones a idle); bounce dz mediana = 7,2 mm; roll sway mediana = 4,8 grados; deriva xy maxima = 0,01 m; pico |a_z| mediano = 1,5 m/s^2; inclinacion maxima en idle = 3,3 grados |

No se han publicado resultados de benchmarks de modelos de lenguaje en la informacion disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- El modelo es una politica ONNX de control a 50 Hz; no requiere GPU para inferencia en el robot.
- Inferencia en CPU del propio robot MicroDuck (no disponible la especificacion exacta de CPU).
- Entrenamiento en MuJoCo 3.10.0 CPU segun la informacion disponible; no se detalla si el entrenamiento se ejecuto integramente en CPU o con aceleracion.
- No se dispone de datos de VRAM, GPU recomendadas ni throughput; por la naturaleza del modelo (politica de control de 65 dimensiones de observacion y 15 acciones), el coste computacional es bajo y no se espera requerir GPU para inferencia.
- Despliegue mediante el daemon de MicroDuck con `robotctl policy add dance dashi/microduck-dance --hold <seconds>` y `robotctl robot do dance`.
- No se dispone de informacion sobre soporte en vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de lenguaje.

## Comparativa con modelos similares

No disponible. No se han encontrado en la informacion proporcionada modelos comparables de politicas RL para el robot MicroDuck ni de control ritmico con las mismas caracteristicas.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es necesario contactar con el autor antes de usarlo en produccion.
- No se detalla la arquitectura interna de la red ni el numero de parametros, lo que limita la evaluacion tecnica del modelo.
- El modelo esta entrenado especificamente para el robot MicroDuck con motor BAM M6 y escena `scene_walk.xml`; no se garantiza su transferencia a otras morfologias o actuadores.
- La evaluacion se limita a 80-150 BPM; el comportamiento fuera de ese rango no esta documentado.
- No se han publicado datos de sesgos, alucinacion u otras limitaciones propias de modelos de lenguaje, al no ser aplicables a una politica de control.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, lo que indica que no cuenta con validacion de la comunidad.
- La fecha de creacion y actualizacion indicada (2026-12-28) es posterior a la fecha actual; conviene verificar la integridad del repositorio antes de su uso.
- El tamano del repositorio se indica como 0.0 GB, lo que puede indicar que los pesos no estan publicados o que la informacion del repo es incompleta.

## Enlaces

- Hugging Face: https://huggingface.co/dashi/microduck-dance
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio microduck_rl: https://github.com/pollen-robotics/microduck_rl
- Bundle de entrenamiento: hf://dashi/microduck-training/bundles/microduck_dance/local-7b74f29ebb_2199
- Documentacion del manifiesto de politica: `docs/policy-manifest.md` en el repositorio del daemon
