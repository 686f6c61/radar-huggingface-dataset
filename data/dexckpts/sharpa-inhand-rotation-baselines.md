# dexckpts/sharpa-inhand-rotation-baselines

## Resumen

`dexckpts/sharpa-inhand-rotation-baselines` es un conjunto de 12 políticas de aprendizaje por refuerzo (PPO) para la tarea de rotación de objetos dentro de la mano (in-hand rotation) con la mano robótica Sharpa Wave 1.1 diestra. Lo publica el usuario `dexckpts` y corresponde a los checkpoints exactos empleados en los vídeos comparativos de la ronda 2 del proyecto: 3 objetos (juguete Kong, cilindro `cyl58` y cubo) por 4 configuraciones de mano (modelo del fabricante con sus ganancias originales, modelo del fabricante con ganancias propias, mano identificada por el sistema con ganancias propias, y mano identificada con modelo de contacto identificado).

No es un modelo de lenguaje ni de visión: es un paquete de pesos de política para simulación física en MuJoCo, orientado a manipulación diestra y transferencia sim-to-real. Su relevancia radica en que documenta de forma reproducible la receta de entrenamiento (PPO, 30 Hz de política, 25 000 actualizaciones, dominios de aleatorización conservadores) y publica métricas de retención del objeto a lo largo de episodios de 10 s, lo que permite comparar setups de identificación de sistema y de contacto bajo condiciones controladas.

El repositorio ocupa 0,2 GB y contiene los checkpoints en formato `.pt` (estándar de `rsl_rl`), ficheros `config.json` por carpeta y un `manifest.json` con la lista completa de ficheros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política actor-crítico entrenada con PPO (MLP; arquitectura exacta no disponible) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (política de control; episodios de 10 s = 300 pasos de control a 30 Hz) |
| Tipos de cuantizacion | No aplica (checkpoints `.pt` en coma flotante; precisión exacta no disponible) |
| Idiomas soportados | No aplica |
| Licencia | other (sin detalle de términos en la información disponible) |
| Formato de pesos | PyTorch `.pt` con `actor_state_dict` y `critic_state_dict` (formato `rsl_rl`) |

## Arquitectura y entrenamiento

Cada checkpoint es una política PPO de `rsl_rl` con actor determinista (`stochastic_output=False`) y recorte de acciones a `[-1, 1]` (`clip_actions = 1.0`). La receta compartida usa `entropy_coef = 0`, spawn estándar del objeto, política a 30 Hz y 25 000 actualizaciones PPO por ejecución (dos checkpoints del cubo se tomaron antes, en las iteraciones 20 250 y 21 250). La frecuencia física de simulación es de 120 Hz (decimación 4) para la mano del fabricante y de 240 Hz (decimación 8) para la mano identificada por el sistema; el modelo de identificación actual tiene un retardo de actuador de 5,92 ms, inferior a un paso de 120 Hz, lo que desestabiliza el entrenamiento a 120 Hz. La mano del fabricante no tiene retardo y entrena peor a 240 Hz.

Los 12 checkpoints cubren tres objetos (Kong con rotación en vertical, cilindro `cyl58` y cubo) y cuatro setups de mano: `OG-Stock-C` (modelo del fabricante con ganancias originales), `OG-C` (modelo del fabricante con ganancias propias), `ID-C` (mano identificada por el sistema con ganancias propias) e `IDC-C` (identificación actual con modelo de contacto identificado). Todos aplican dominios de aleatorización conservadores (`-C`). Las métricas publicadas son el retorno medio de entrenamiento sobre las 100 actualizaciones previas al checkpoint y la tasa de retención determinista sobre 256 arranques compartidos (semilla 7) durante 10 s.

## Capacidades

- Control de rotación de objetos en la mano con la Sharpa Wave 1.1 diestra en simulación MuJoCo.
- Políticas deterministas listas para despliegue en bucle de control a 30 Hz.
- Tres objetos distintos: juguete Kong (rotación en vertical), cilindro `cyl58` y cubo.
- Cuatro variantes de modelo de mano y contacto por objeto, para comparar identificación de sistema y de contacto.
- Integración con el repositorio `FAR-hands/craft` (rama `rss-sim-to-real`, commit `41586350` o posterior) mediante el registro de tareas `SharpaWaveRotate--S2R-`.
- Script `rollout.py` incluido para evaluación determinista con `num-envs` configurable y grabación de vídeo.
- No dispone de capacidades de lenguaje, visión, tool calling ni razonamiento multi-paso: es exclusivamente una política de control motor.

## Casos de uso

- Evaluación comparativa de identificación de sistema: usar los pares `OG-C` frente a `ID-C` sobre el mismo objeto para medir cuánto mejora la retención al sustituir el modelo del fabricante por la mano identificada (por ejemplo, en Kong el retorno pasa de 3844 a 3634 y la retención de 254/256 a 249/256).
- Validación de modelos de contacto: comparar `ID-C` frente a `IDC-C` en el cubo, donde la retención sube de 176/256 a 249/256 con el modelo de contacto identificado, para decidir si merece la pena calibrar el contacto antes de transferir a real.
- Reproducción de experimentos de sim-to-real: ejecutar `rollout.py` con las 256 semillas compartidas y la política determinista para replicar las cifras de retención publicadas antes de desplegar en hardware.
- Selección de frecuencia de simulación: usar los checkpoints de 120 Hz (`og_hand_*`) y de 240 Hz (`our_hand_*`) para estudiar el efecto del retardo de actuador de 5,92 ms en la estabilidad del entrenamiento.
- Generación de vídeos de demostración: el script `rollout.py` admite `--video` y `--num-envs 1`, adecuado para material de difusión o revisión cualitativa de políticas concretas.
- Línea base para nuevas políticas: los 12 checkpoints sirven como referencia congelada al entrenar variantes con otra receta de PPO, otra aleatorización de dominio u otro objeto.
- Análisis de robustez por objeto: comparar la retención entre Kong (hasta 255/256), cilindro (hasta 255/256) y cubo (hasta 249/256) para identificar qué geometrías son más difíciles bajo la misma receta.

## Benchmarks y rendimiento

Resultados publicados en la model card (retorno medio de entrenamiento sobre las 100 actualizaciones previas al checkpoint y retención determinista sobre 256 arranques compartidos, semilla 7, episodios de 10 s):

| Objeto | Setup | Física | Semilla | Checkpoint | Retorno | Retención |
|---|---|---|---|---|---|---|
| Kong | OG hand + OG gains | 120 Hz | 1 | `model_24999.pt` | 675 (68% vertical) | 224/256 |
| Kong | OG hand + our gains | 120 Hz | 1 | `model_24999.pt` | 3844 (98% vertical) | 254/256 |
| Kong | our hand (ID-C) | 240 Hz | 4 | `model_24999.pt` | 3634 | 249/256 |
| Kong | our hand + contact (IDC-C) | 240 Hz | 1 | `model_24999.pt` | 3911 (99% vertical) | 255/256 |
| cyl58 | OG hand + OG gains | 120 Hz | 1 | `model_24999.pt` | 2577 | 248/256 |
| cyl58 | OG hand + our gains | 120 Hz | 1 | `model_24999.pt` | 3684 | 255/256 |
| cyl58 | our hand (ID-C) | 240 Hz | 1 | `model_24999.pt` | 2259 | 218/256 |
| cyl58 | our hand + contact (IDC-C) | 240 Hz | 1 | `model_24999.pt` | 3131 | 245/256 |
| cube | OG hand + OG gains | 120 Hz | 1 | `model_24999.pt` | 2195 | 231/256 |
| cube | OG hand + our gains | 120 Hz | 1 | `model_24999.pt` | 3211 | 242/256 |
| cube | our hand (ID-C) | 240 Hz | 4 | `model_20250.pt` (iteración 20 250) | 1426 | 176/256 |
| cube | our hand + contact (IDC-C) | 240 Hz | 4 | `model_21250.pt` (iteración 21 250) | 2582 | 249/256 |

Nota de la model card: los dos checkpoints del cubo con mano identificada son los usados al renderizar los vídeos; versiones posteriores (IDC-C con retorno 2610 e ID-C con ~1420) no están incluidas en esta publicación. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio completo ocupa 0,2 GB y las políticas son redes pequeñas de control, por lo que la inferencia no debería ser limitante en memoria.
- GPU recomendadas: no disponibles; el entrenamiento PPO con 25 000 actualizaciones y simulación MuJoCo a 120 o 240 Hz suele requerir GPU, pero no se especifica modelo.
- Cabe en GPU de consumo: no disponible (no se indica hardware de referencia).
- Opciones de despliegue: el repositorio `FAR-hands/craft` (rama `rss-sim-to-real`, commit `41586350` o posterior) con `uv sync --all-packages`, `CRAFT_ASSETS_PATH` apuntando a `craft-assets/data` y `DETU_REGISTER_S2R_BASELINES=1` para registrar las tareas `SharpaWaveRotate--S2R-`; evaluación mediante `rollout.py`. `mjlab play` mantiene la frecuencia por defecto de 120 Hz y no permite sobrescribirla, por lo que no sirve para las políticas de 240 Hz.
- Latencia y throughput estimados: no disponibles. Las políticas se ejecutan a 30 Hz de control (decimación 4 a 120 Hz o decimación 8 a 240 Hz).

## Comparativa con modelos similares

| Modelo / conjunto | Objetos | Setups de mano | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `dexckpts/sharpa-inhand-rotation-baselines` | 3 (Kong, cyl58, cube) | 4 (OG-Stock-C, OG-C, ID-C, IDC-C) | no disponible | no aplica | other | Hugging Face, 0 descargas, 0 likes |
| `FAR-hands/craft` (baselines registradas) | tareas `SharpaWaveRotate-*` | depende del registro | no disponible | no aplica | no disponible | GitHub, rama `rss-sim-to-real` |
| Alternativas comparables de rotación in-hand | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia `other` sin términos detallados en la información disponible; verificar el fichero de licencia antes de cualquier uso comercial o redistribución.
- Las políticas están entrenadas para una mano concreta (Sharpa Wave 1.1 diestra) y tres objetos concretos; no se garantiza generalización a otras geometrías, masas o fricciones.
- Cada checkpoint debe ejecutarse a su frecuencia física de entrenamiento: `our_hand_*` a 240 Hz (timestep 1/240, decimación 8) y `og_hand_*` a 120 Hz (timestep 1/120, decimación 4). Usar la frecuencia incorrecta invalida los resultados.
- Las acciones deben recortarse a `[-1, 1]` (`RslRlVecEnvWrapper(env, clip_actions=1.0)`) y el actor debe ser el determinista (`stochastic_output=False`); el incumplimiento degrada el rendimiento.
- `mjlab play` no permite sobrescribir la frecuencia por defecto de 120 Hz, por lo que las políticas de 240 Hz requieren `rollout.py` o configuración manual de `env_cfg.sim.mujoco.timestep` y `env_cfg.decimation`.
- Los dos checkpoints del cubo con mano identificada corresponden a iteraciones tempranas (20 250 y 21 250) y no a los finales; sus métricas son inferiores a las de versiones posteriores no publicadas.
- El modelo identificado por el sistema presenta un retardo de actuador de 5,92 ms que desestabiliza el entrenamiento a 120 Hz; no es una limitación de la política en sí, sino del setup de simulación.
- No hay datos de validación en hardware real (sim-to-real) en la información proporcionada; las cifras de retención son de simulación.
- No se han publicado resultados de benchmarks estandarizados ni comparativas con otras políticas de manipulación diestra.

## Enlaces

- Hugging Face: https://huggingface.co/dexckpts/sharpa-inhand-rotation-baselines
- Repositorio de código: `FAR-hands/craft`, rama `rss-sim-to-real`, commit `41586350` o posterior (URL exacta no disponible en la información proporcionada)
- Script de evaluación: `rollout.py` incluido en el repositorio de Hugging Face
- Manifiesto de ficheros: `manifest.json` en el repositorio de Hugging Face
- Vídeos comparativos de la ronda 2: referenciados en la model card, URL no disponible en la información proporcionada
