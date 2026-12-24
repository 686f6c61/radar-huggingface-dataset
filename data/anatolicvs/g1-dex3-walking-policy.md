# anatolicvs/g1-dex3-walking-policy

## Resumen

`g1-dex3-walking-policy` es una política de locomoción entrenada con PPO (Proximal Policy Optimization) para el humanoides Unitree G1 equipado con manos Dex3-1. Desarrollada por el usuario anatolicvs, resuelve un problema concreto de robótica: mantener el equilibrio y seguir comandos de marcha (velocidad hacia delante, velocidad lateral, velocidad de giro) mientras los brazos se mueven de forma aleatoria y las manos transportan una carga. Forma parte de la cadena de tareas real2sim2real del autor, donde esta política actúa como base bajo políticas de brazo y mano.

El modelo se distribuye como un único grafo ONNX (`policy.onnx`, 850,3 KB) que recibe observaciones y devuelve consignas articulares. El repositorio completo ocupa 1,2 MB repartidos en 10 archivos, incluyendo archivos de evaluación, benchmarks por GPU, un vídeo de demostración y ficheros de verificación numérica. No es un modelo de propósito general: es un componente de bajo nivel dentro de una pila jerárquica de control.

Su relevancia actual radica en su tamaño reducido inflable a pie de cámara y en que expone un contrato de interfaz claro (observación dentro, targets articulares fuera) verificable mediante `obs_crosscheck.npz`. Fue creado el 19 de diciembre de 2026 y actualizado el 23 de diciembre de 2026, sin descargas ni me gusta registrados en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política PPO exportada a ONNX (arquitectura interna no detallada en la model card) |
| Parametros totales | no disponible (el peso del grafo ONNX es de 850,3 KB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica: no es un modelo de lenguaje, es una política de control con observación fija por paso |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (no es un modelo de lenguaje; la model card indica idiomas no disponibles) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`policy.onnx`) |

Otros metadatos relevantes: librería `onnx`, pipeline `robotics`, tags `robotics`, `reinforcement-learning`, `ppo`, `mujoco`, `unitree-g1`, `humanoid`, `locomotion`, `onnx`. El repositorio incluye 10 archivos en total, con un listado de SHA-256 en `backup.json` (mencionado en la model card aunque no aparece en la tabla de contenido listada).

## Arquitectura y entrenamiento

La política se entrenó con Brax PPO sobre MuJoCo MJX, con 8.192 entornos paralelos y 600 millones de pasos de entrenamiento bajo domain randomization. Se lanzaron cuatro semillas y se seleccionó la mejor (semilla 3) sobre episodios de validación, cuyos resultados se guardan en `eval.json`. La configuración de entrenamiento sigue la tarea G1 joystick de MuJoCo Playground.

La innovación técnica destacable está en el dominio de entrenamiento: el agente aprende a mantener el equilibrio mientras los brazos se mueven de forma aleatoria y las manos soportan una carga (el repositorio incluye el vídeo `media/walk_payload_0.3kg.mp4`, que sugiere una carga de 0,3 kg). Esto convierte la política en una base estable sobre la que se pueden acoplar políticas de brazo y mano en cascada. El artefacto final es un único grafo ONNX exportado con `export.py`, y `obs_crosscheck.npz` contiene observaciones y acciones de referencia que el grafo ONNX debe reproducir, lo que permite validar la exportación de forma numérica.

El código de la tarea y configuración vive en `real2sim2real/robots/g1_loco` (entorno en `env.py`, configuración en `train.py`, exportación en `export.py`, reproductor en `player.py`). El job de entrenamiento en Slurm fue el 26304643, con estado finalizado.

## Capacidades

- Seguimiento de comandos de marcha en un humanoides Unitree G1: velocidad hacia delante, velocidad lateral y velocidad de giro.
- Mantenimiento del equilibrio con perturbaciones en los brazos: los brazos se mueven de forma aleatoria mientras la política mantiene la marcha.
- Locomoción bajo carga: soporta el uso de las manos para transportar carga (vídeo de referencia con 0,3 kg) sin caer.
- Interfaz de control de bajo nivel: entrada de observación según el layout de `real2sim2real/robots/g1_loco/env.py`, salida de consignas articulares.
- Exportación ONNX: el grafo se puede ejecutar en cualquier runtime compatible con ONNX, sin depender de Brax ni MuJoCo en inferencia.
- Control jerárquico: diseñada para operar como capa base bajo políticas de brazo y mano; en el proyecto se integra con `pi0.5 drives a humanoid` y la tarea `Unitree G1 moves a tea tin`.
- Verificación reproducible: `obs_crosscheck.npz` permite comprobar que el grafo ONNX reproduce las acciones esperadas.

No se documentan capacidades de visión, audio, lenguaje natural, tool calling, agentes multi-paso ni razonamiento simbólico. No es un modelo de propósito general.

## Casos de uso

- Control de locomoción en simulación para humanoides Unitree G1: usar `policy.onnx` en MuJoCo con la observación de `env.py` para mover al robot según comandos de velocidad y giro; válido para validar tareas de manipulación antes de portar a hardware.
- Base jerárquica para políticas de brazo y mano: integrar esta política como capa inferior y ejecutar encima políticas como `pi0.5 drives a humanoid`, de modo que el robot camine mientras los brazos ejecutan tareas de manipulación.
- Transporte de carga durante la marcha: entrenada con perturbaciones en brazos y carga en manos, es adecuada para escenarios de transporte en los que la estabilidad del cuerpo no debe depender del estado de los brazos.
- Evaluación de robustez y domain randomization: reutilizar `eval.json` y `obs_crosscheck.npz` como suite reproducible para medir el impacto de cambios en el entorno, en la exportación ONNX o en los parámetros de control.
- Integración en pilas de simulación en tiempo casi real: al ser un grafo ONNX de 850,3 KB, se puede desplegar en un runtime ONNX junto a otros módulos sin arrastrar todo el ecosistema Brax/MuJoCo de entrenamiento.
- Reproducción de benchmarks por GPU: los archivos `bench/bench_gpu0.json` a `bench_gpu3.json` y `bench/code` permiten medir latencia y rendimiento en distintas GPU y comparar con los resultados publicados por el autor.
- Referencia para transferencia sim-to-real: como documento de un flujo real2sim2real con reproductor `G1LocoPlayer`, sirve como plantilla para portar políticas de locomoción a hardware real en fases posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye `eval.json` (1,7 KB), `results/g1_loco.json` (20,8 KB) y cuatro archivos de benchmark por GPU (`bench_gpu0.json` a `bench_gpu3.json`), pero su contenido numérico no figura en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el grafo ONNX pesa 850,3 KB, por lo que la huella en memoria de las variables del modelo es mínima (del orden de kilobytes a unos pocos megabytes de activaciones).
- GPU recomendadas: no disponibles. El repositorio incluye benchmarks para cuatro GPU (`bench_gpu0` a `bench_gpu3`) sin detallar los modelos.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del grafo, aunque no hay datos publicados que lo confirmen.
- Opciones de despliegue: runtime ONNX (la librería declarada es `onnx`), reproductor `real2sim2real.robots.g1_loco.player.G1LocoPlayer`, y evaluación con `real2sim2real.robots.g1_loco.evaluate`. No hay evidencia de soporte para vLLM, llama.cpp, Ollama o TGI, que no son aplicables a una política de control.
- Latencia y throughput estimados: no disponibles en la model card; están en los archivos de `bench/`, pero sus cifras no se han incluido en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `anatolicvs/g1-dex3-walking-policy` | Política de locomoción for Unitree G1 con manos Dex3-1 | no disponible (ONNX de 850,3 KB) | no aplica | No publicado en la model card | Apache-2.0 | Hugging Face, Kaggle y repositorio GitHub |
| `anatolicvs/digit-v3-velocity-flat-ppo` | Política de seguimiento de velocidad para Digit V3 | no disponible | no aplica | No disponible | no disponible | Hugging Face |
| `anatolicvs/pi05-r2s-g1-tabletop-lora` | Política/loRA de manipulación de sobremesa para G1 (pi0.5) | no disponible | no aplica | No disponible | no disponible | Hugging Face |

Este modelo se compara con los dos anteriores según la propia model card ("Compare with"). La diferencia clave es el robot objetivo: la política `g1-dex3-walking-policy` controla el Unitree G1 con manos Dex3-1 y se centra en la marcha, mientras que `digit-v3-velocity-flat-ppo` actúa sobre Digit V3 y `pi05-r2s-g1-tabletop-lora` se centra en manipulación con pi0.5 y se usa como capa superior en la pila del G1.

## Limitaciones y advertencias

- Solo simulación: la política nunca se ha ejecutado en un robot real, según la propia model card.
- Dependencia estricta del layout de observación de `real2sim2real/robots/g1_loco/env.py`; cualquier cambio en el orden o definición de observaciones rompe la política.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no aplica en el sentido habitual (no es un LLM); el riesgo análogo es que la política aplique comandos erróneos o inestables fuera del dominio de entrenamiento.
- Limitación de dominio: entrenada para comandos de velocidad y perturbaciones de brazos en simulación MJX; el comportamiento fuera de ese rango no está garantizado.
- Idiomas: no aplica; la model card no declara idiomas.
- Licencia: Apache-2.0, permisiva para uso comercial y modificación, con los requisitos estándar de atribución y aviso de licencia. Las entradas heredadas (MuJoCo Playground, Apache-2.0; MuJoCo Menagerie, BSD-3-Clause) mantienen sus condiciones en los componentes derivados.
- Caveats de producción: sin datos de latencia, throughput ni comportamiento en hardware real; no debe considerarse lista para despliegue en robot físico sin validación adicional.
- Tamaño del repositorio declarado como 0.0 GB en los metadatos de Hugging Face frente a 1,2 MB listados en la model card; redundancia en la información pero sin implicación práctica.

## Enlaces

- Hugging Face: https://huggingface.co/anatolicvs/g1-dex3-walking-policy
- Kaggle (mismos archivos): https://www.kaggle.com/models/aytacozkan/g1-dex3-walking-policy
- Código y lección: https://github.com/anatolicvs/intelligentmachinevision/tree/main/real2sim2real/robots/g1_loco
- MuJoCo Playground: https://github.com/google-deepmind/mujoco_playground
- MuJoCo Menagerie: https://github.com/google-deepmind/mujoco_menagerie
- Modelo relacionado (capa superior): https://huggingface.co/anatolicvs/pi05-r2s-g1-tabletop-lora
- Dataset de demostraciones: https://huggingface.co/datasets/anatolicvs/r2s-g1-tabletop-demos
- Modelo comparado: https://huggingface.co/anatolicvs/digit-v3-velocity-flat-ppo
