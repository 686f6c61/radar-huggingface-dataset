# hihikk/H2walk-run-cards

## Resumen

H2walk-run-cards no es un modelo de lenguaje, sino un repositorio de artefactos de entrenamiento para politicas de locomocion de un robot cuadrupedo o humanoide Unitree H2. El autor, hihikk, publica tres carpetas con configuraciones, politicas finales y registros de lanzamiento (LAUNCH.md) correspondientes a distintos entornos de simulacion y etapas de curriculum. El objetivo es reproducir el entrenamiento y la ejecucion de politicas de marcha y carrera en simuladores como Isaac Lab y MuJoCo, no la generacion de texto.

El repositorio tiene un tamano de 0.0 GB, cero descargas y cero likes, y no declara licencia, idiomas ni pipeline. No contiene pesos en formato safetensors ni GGUF, ni tarjetas de modelo de IA generativa. La informacion disponible se limita a la tabla de carpetas y a la descripcion de los comandos de lanzamiento, por lo que la mayoria de las especificaciones tecnicas habituales de un modelo de lenguaje no estan disponibles.

Por su naturaleza, esta ficha debe interpretarse como una ficha de artefacto de entrenamiento de robotica, no como una ficha de modelo fundacional. Cualquier dato sobre parametros, contexto o benchmarks de lenguaje no aplica y se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politicas de control para locomocion (entrenamiento en Isaac Lab y MuJoCo + SB3); no es un transformer de lenguaje |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | Politicas `.zip` (SB3) y configuraciones YAML; no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

El repositorio contiene tres conjuntos de artefactos. La carpeta `isaac_walk_bootstrap_20261031/` corresponde a un entrenamiento en Isaac Lab con la tarea `Unitree-H2-Velocity-Walk-Bootstrap` y 4096 entornos paralelos, con los ficheros `params/env.yaml` y `params/agent.yaml` congelados al lanzar el entrenamiento. La carpeta `mujoco_clr_stage3_20cm/` contiene una politica final entrenada con MuJoCo y Stable Baselines3 (SB3) en una etapa 3 de curriculum con escalones fijos de 20 cm, junto con `.curriculum.json` y `LAUNCH.md`. La carpeta `mujoco_clr2_v4/` contiene una politica final de MuJoCo + SB3 con la variante `low_v4` y escalones de 3.5 cm, tambien con `.curriculum.json` y `LAUNCH.md`.

Cada carpeta incluye un `LAUNCH.md` con el comando exacto de ejecucion, el contenedor o entorno virtual utilizado, las rutas de host y de contenedor, y la revision del codigo. No se detalla en la informacion disponible el numero de tokens, la composicion del dataset, ni si hubo RLHF o DPO, ya que no se trata de un modelo de lenguaje. La innovacion tecnica destacable es el uso de curriculum learning (CLR) con etapas progresivas y alturas de escalon crecientes, asi como el entrenamiento masivo en paralelo con 4096 entornos en Isaac Lab.

## Capacidades

- Control de locomocion de un robot Unitree H2 en simulacion, con politicas de marcha y carrera.
- Entrenamiento reproducible mediante configuraciones congeladas (`env.yaml`, `agent.yaml`) y registros de lanzamiento.
- Curriculum learning con etapas progresivas y alturas de escalon configurables (20 cm y 3.5 cm en las carpetas disponibles).
- Ejecucion en dos stacks de simulacion distintos: Isaac Lab y MuJoCo + Stable Baselines3.
- No soporta tool calling, function calling, agentes de texto, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Reproduccion de experimentos de locomocion: usar `LAUNCH.md` y las configuraciones congeladas para relanzar el entrenamiento en Isaac Lab con 4096 entornos y comparar resultados con la politica publicada.
- Evaluacion de politicas en MuJoCo: cargar la politica `.zip` de `mujoco_clr_stage3_20cm/` en un entorno SB3 para medir el rendimiento en escalones de 20 cm antes de transferir a hardware.
- Estudio de curriculum learning: comparar las etapas de `mujoco_clr2_v4/` (escalones de 3.5 cm) con las de `mujoco_clr_stage3_20cm/` (20 cm) para analizar el efecto de la dificultad progresiva en la convergencia.
- Baseline para nuevos entrenamientos: utilizar las politicas y configuraciones como punto de partida para entrenar variantes con distintas alturas de escalon o velocidades objetivo.
- Validacion de pipelines de simulacion: comprobar que el contenedor o venv descrito en `LAUNCH.md` reproduce el entorno de ejecucion y las rutas de host y contenedor.
- Docencia e investigacion en robotica: emplear los artefactos como ejemplo practico de entrenamiento con Isaac Lab y SB3 en cursos o laboratorios de aprendizaje por refuerzo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del simulador y del robot, no de un modelo de lenguaje.
- GPU recomendadas: no disponible; el entrenamiento en Isaac Lab con 4096 entornos suele requerir GPU de datacenter, pero no se especifica en la informacion.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: Isaac Lab y MuJoCo + Stable Baselines3, segun las carpetas del repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada artefactos comparables de locomocion para el Unitree H2 con los que establecer una comparacion de parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni respuestas conversacionales.
- No se declara licencia, lo que impide conocer las restricciones de uso comercial o de redistribucion.
- El repositorio tiene 0.0 GB y cero descargas, por lo que no hay evidencia de validacion por parte de la comunidad.
- Las politicas estan entrenadas en simulacion (Isaac Lab y MuJoCo) y no se documenta su transferencia a hardware real.
- Las alturas de escalon (20 cm y 3.5 cm) son especificas de cada carpeta y no deben generalizarse a otros entornos sin reentrenamiento.
- No se especifican sesgos, riesgo de alucinacion ni limitaciones de contexto o idioma porque no aplican a este tipo de artefacto.
- La informacion disponible es muy escasa; cualquier uso en produccion requiere revisar `LAUNCH.md` y las configuraciones antes de confiar en los resultados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hihikk/H2walk-run-cards
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
