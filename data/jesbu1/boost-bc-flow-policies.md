# jesbu1/boost-bc-flow-policies

## Resumen

`boost-bc-flow-policies` es una coleccion de 19 politicas de control robotico entrenadas mediante behavior cloning con flow matching, publicadas por el autor `jesbu1` (el README referencia el espacio `boost-tri-uw`) en Hugging Face. Cada politica corresponde a un nivel de exito graduado (en torno al 10, 25, 50, 75 y 90 %) sobre tareas de manipulacion de referencia: MimicGen Stack D0 y D1, MimicGen ThreePieceAssembly D0, robosuite Tool Hang, FurnitureBench one_leg y Adroit Pen y Hammer.

El objetivo declarado es servir como bases fijas de arranque para fine-tuning con aprendizaje por refuerzo: en lugar de partir de un unico checkpoint de alta competencia, se ofrecen politicas con distintos grados de dominio para estudiar como escala el RL segun la calidad inicial de la politica, manteniendo el mismo conjunto de demos. El repositorio incluye, por cada politica, el estado del actor con media exponencial (`ema_actor.pt`), la configuracion resuelta, metadatos de observaciones y acciones, y las evaluaciones crudas de confirmacion.

El proyecto es relevante para investigadores en robotica e imitation learning porque combina una arquitectura generativa (flow matching) con una evaluacion de tasas de exito medida sobre semillas nuevas, con tamanos de muestra de 200 a 500 episodios y errores declarados de ±7 y ±4.5 puntos (2 sigma). No dispone de descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor generativo con backend de flow matching (`GenerativeActor` del codebase `rfm_rl`) |
| Parametros totales | No disponible (el README no indica el numero de parametros; el repo completo ocupa 7.2 GB y las 19 politicas en torno a 1.6 GB) |
| Parametros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; la entrada son observaciones de robot definidas en `deploy_metadata.json`) |
| Tipos de cuantizacion | No disponible (pesos en PyTorch `state_dict`, sin variantes cuantizadas publicadas) |
| Idiomas soportados | No disponible (no es un modelo de texto; sin datos de idiomas) |
| Licencia | Other (etiqueta `license: other`, sin texto de licencia detallado en la informacion disponible) |
| Formato de pesos | PyTorch (`ema_actor.pt`); configuracion en YAML y metadatos en JSON |

## Arquitectura y entrenamiento

Las politicas emplean un actor generativo con backend de flow matching, entrenado con behavior cloning sobre conjuntos de demos de cada tarea. El codigo procede del repositorio `rfm_rl`, donde los detalles experimentales se documentan en `RSS_EXPERIMENTS.md`. Cada carpeta `<task>/sr<level>/` contiene el `state_dict` del actor con pesos EMA, la configuracion completa de entrenamiento (`config.yaml`) y las sobrescrituras de linea de comandos (`train_overrides.yaml`), lo que permite reproducir el entrenamiento.

Los niveles mas debiles corresponden a checkpoints anteriores sobre los mismos demos, y las ejecuciones cortas conservan el calendario completo de learning rate. El nivel Pen del 75 % o superior utiliza demos de experto. En Pen se incluye ademas `norm.npz`, con el marco de normalizacion min-max de estados y acciones. La regla de conjuntos de demos indicada por el autor establece que el RL que parta de una de estas bases debe usar el mismo conjunto de demos con el que se entreno la base, salvo experimentos que fijen deliberadamente otro numero de demos.

No se documenta en la informacion disponible el volumen de tokens o episodios de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO, algo por otra parte poco habitual en este dominio.

## Capacidades

- Generacion de acciones de control robotico mediante politicas de flow matching condicionadas por observaciones.
- Ejecucion de tareas de manipulacion de referencia: apilar cubos (Stack D0 y D1), ensamblaje de tres piezas (ThreePieceAssembly D0), colgar una herramienta (Tool Hang), montaje de una pata de mueble (FurnitureBench one_leg) y manipulacion diestra con Pen y Hammer.
- Niveles de competencia graduados: checkpoints con tasas de exito confirmadas en torno al 10, 25, 50, 75 y 90 %, mas checkpoints `srmax` cuando el objetivo no se alcanzo.
- Punto de partida para fine-tuning con RL, con configuracion y metadatos de despliegue adjuntos (`deploy_metadata.json` con claves y formas de observacion y accion).
- Evaluaciones reproducibles incluidas: ficheros `eval/*.json` y `eval_summary.json` con la tasa de exito agregada.
- Soporte de tool calling, agentes, razonamiento multi-paso, vision, audio y capacidades multilingues: no disponible (no es un modelo de lenguaje).

## Casos de uso

- Investigacion sobre escalado del RL segun la calidad de la politica inicial: se parte de checkpoints al 10, 25, 50 o 75 % sobre la misma tarea y se compara la curva de mejora, aprovechando que todos comparten conjunto de demos y configuracion.
- Reproduccion de experimentos de imitation learning: los ficheros `config.yaml`, `train_overrides.yaml` y el calendario completo de learning rate en ejecuciones cortas permiten replicar el entrenamiento de cada nivel.
- Comparativa de metodos de RL con punto de partida fijo: al ofrecer checkpoints intermedios, se puede evaluar si un algoritmo de RL rinde mejor desde una base debil o desde una fuerte en tareas como Tool Hang o Adroit Pen.
- Validacion de politicas en simulacion con protocolo de evaluacion definido: cada carpeta incluye evaluaciones crudas sobre semillas nuevas no usadas para seleccionar el checkpoint, con tamanos de muestra de 200 o 500 episodios.
- Estudio de tareas de manipulacion diestra: las politicas de Adroit Pen y Hammer (estadisticas con n=500 episodios) permiten analizar el comportamiento en entornos con manos multi-dedo y recompensas dispersas.
- Integracion en pipelines de simulacion robosuite, MimicGen y FurnitureBench: el `deploy_metadata.json` documenta claves y formas de observacion y accion necesarias para conectar el actor con el entorno.
- Analisis de robustez ante inicializaciones amplias: el checkpoint Stack D1 al 55 % (n=200) esta orientado a una tarea con rango de inicializacion amplio, util para estudiar generalizacion.

## Benchmarks y rendimiento

Tasas de exito confirmadas por el autor (medidas en semillas nuevas; ±7 puntos a n=200 y ±4.5 a n=500, 2 sigma):

| Tarea | 10 % | 25 % | 50 % | 75 % | 90 % |
|---|---|---|---|---|---|
| MimicGen Stack_D0 (2 cubos) | 13.0 % (n=200) | 22.5 % (n=200) | 47.0 % (n=500) | 72.0 % (n=200) | 89.0 % (n=200) |
| MimicGen Stack_D1 (2 cubos, init amplia) | — | — | 55.0 % (n=200) | — | — |
| MimicGen ThreePieceAssembly_D0 | 11.0 % (n=200) | 26.0 % (n=200) | 49.0 % (n=200) | 66.0 % (n=200) | — |
| robosuite Tool Hang | 11.5 % (n=200) | 25.0 % (n=200) | 49.5 % (n=200) | 73.5 % (n=200) | no alcanzado (mejor confirmado: checkpoint 75 %) |
| FurnitureBench one_leg (sim, baja aleatoriedad) | 12.5 % (n=200) | 25.0 % (n=200) | 50.0 % (n=200) | no alcanzado; mejor 56.0 % (n=200) | no alcanzado |
| Adroit Pen (AdroitHandPenSparse-v1) | 10.0 % (n=500) | 26.2 % (n=500) | 51.8 % (n=500) | 75.6 % (n=500) | no alcanzado; mejor 83.6 % (n=500) |
| Adroit Hammer (AdroitHandHammerSparse) | 6.6 % (n=500) | 26.6 % (n=500) | 50.0 % (n=500) | 76.8 % (n=500) | no disponible en la informacion proporcionada |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el conjunto completo de 19 politicas ocupa unos 1.6 GB y el repositorio 7.2 GB, por lo que cada politica individual es de tamano reducido y cabe con holgura en GPU de consumo.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano de los pesos y el tipo de tarea (simulacion robotica), cualquier GPU consumer reciente deberia ser suficiente.
- Cabe en GPU consumer: si, segun el tamano de los ficheros publicados (el README no lista GPU concretas).
- Opciones de despliegue: carga directa del `state_dict` de PyTorch (`ema_actor.pt`) junto con `config.yaml` y `deploy_metadata.json`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. Los entornos objetivo son simuladores (robosuite, MimicGen, FurnitureBench).

## Comparativa con modelos similares

No se proporcionan en la informacion disponible modelos comparables de la misma categoria (politicas de flow matching con niveles graduados de exito para las mismas tareas). Como referencia del propio proyecto, la comparativa interna entre niveles es la siguiente:

| Aspecto | Nivel bajo (10-25 %) | Nivel medio (50 %) | Nivel alto (75-90 %) |
|---|---|---|---|
| Origen | Checkpoints tempranos sobre los mismos demos | Checkpoint intermedio | Checkpoint avanzado; en Pen 75 %+ usa demos de experto |
| Uso previsto | Arranque para RL desde politica debil | Punto medio de comparacion | Arranque para RL desde politica fuerte o evaluacion directa |
| Cobertura de tareas | Stack D0, ThreePieceAssembly, Tool Hang, one_leg, Pen, Hammer | Stack D0, Stack D1, ThreePieceAssembly, Tool Hang, one_leg, Pen, Hammer | Stack D0, ThreePieceAssembly, Tool Hang, Pen, Hammer (one_leg sin nivel 75 % alcanzado) |

## Limitaciones y advertencias

- Licencia `other`: no se incluye el texto de la licencia en la informacion disponible, por lo que las condiciones de uso comercial deben verificarse en el repositorio antes de cualquier despliegue.
- Las tasas de exito son especificas de simulacion y de las tareas listadas; no hay evidencia en la informacion disponible de transferencia a robot real.
- Las metricas tienen incertidumbre declarada (±7 puntos a n=200, ±4.5 a n=500, 2 sigma); diferencias pequenas entre checkpoints o metodos pueden no ser significativas.
- Algunos niveles objetivo no se alcanzaron: Tool Hang y one_leg no tienen nivel 90 %, one_leg no alcanza el 75 % y Pen no alcanza el 90 %; en esos casos se publica un checkpoint `srmax` con la mejor tasa confirmada.
- El nivel Pen del 75 % o superior usa demos de experto, a diferencia del resto de niveles; esto rompe la comparabilidad estricta de la regla de conjunto de demos si se mezclan niveles.
- El RL que parta de estas bases debe usar el mismo conjunto de demos con el que se entreno la base, salvo experimento que fije otro numero de demos de forma deliberada.
- Las politicas de one_leg corresponden a simulacion con baja aleatoriedad, lo que limita la extrapolacion a condiciones mas variables.
- El autor del espacio de Hugging Face (`jesbu1`) y el espacio referenciado en el README (`boost-tri-uw`) no coinciden, lo que puede afectar a los comandos de descarga literales del README.
- No hay informacion sobre sesgos, alucinacion o limitaciones de idioma, por no ser un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/jesbu1/boost-bc-flow-policies
- Espacio referenciado en el README: https://huggingface.co/boost-tri-uw/boost-bc-flow-policies
- Ficheros de ejemplo (checkpoints): https://huggingface.co/boost-tri-uw/boost-bc-flow-policies/resolve/main/stack_d0/sr10/ema_actor.pt
- Codebase `rfm_rl` (referenciado en el README, con `RSS_EXPERIMENTS.md`): no disponible como enlace en la informacion proporcionada
- Paper, blog o demo: no disponibles en la informacion proporcionada
