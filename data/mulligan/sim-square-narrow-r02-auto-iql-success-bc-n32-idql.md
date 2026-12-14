# mulligan/sim-square-narrow-r02-auto-iql-success-bc-n32-idql

## Resumen

sim-square-narrow-r02-auto-iql-success-bc-n32-idql es un agente de aprendizaje por refuerzo offline para robótica, publicado por el usuario mulligan dentro del proyecto Mulligan (una plataforma de evaluacion de politicas de robótica). Implementa un agente IDQL (Implicit Diffusion Q-Learning): un actor de difusion que genera acciones a partir del estado observado, emparejado con un critico escalar IQL (Implicit Q-Learning). El modelo resuelve la tarea simulada `sim-square-narrow`, presumiblemente una variante estrecha de una tarea de insercion de pieza cuadrada en un entorno de simulacion.

El artefacto publicado no es un modelo de lenguaje, sino un checkpoint de politica (`policy.pt`, pickle de PyTorch) acompañado de normalizadores (`stats.json`). El repositorio ocupa 1,4 GB e incluye cinco semillas de entrenamiento (seed-1 a seed-5) en carpetas separadas, todas entrenadas hasta el paso 150.001. La campana corresponde a la ronda R2 y al brazo `auto-iql-success-bc-n32`.

Su relevancia es acotada: se trata de un experimento de investigacion reproducible dentro de una campana sistematica de generacion de datos y entrenamiento de politicas, con evaluaciones publicadas sobre una rejilla de estados iniciales reservada. No es un modelo de proposito general ni tiene aplicacion fuera de su tarea y su simulador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusion con critico escalar IQL (IDQL, aprendizaje por refuerzo offline) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (politica basada en estado, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en punto flotante; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`.pt`) y normalizadores en `stats.json` |

## Arquitectura y entrenamiento

El agente sigue el esquema IDQL: un actor de difusion que modela la distribucion de acciones condicionada al estado y un critico escalar entrenado con IQL para estimar valores Q sin requerir politica de comportamiento explicita. La inferencia consiste en muestrear acciones del actor de difusion y seleccionarlas segun el critico. El checkpoint se acompaña de ficheros `stats.json` con los normalizadores de observaciones y acciones.

El entrenamiento se realizo sobre tres conjuntos de datos: `sim-square-narrow-c00-teleop-baseline` (teleoperacion base), `sim-square-narrow-c01-auto-iql-n32-policy-rollouts` y `sim-square-narrow-c02-auto-iql-success-bc-n32-policy-rollouts` (rollouts de politicas IQL previas, incluidos los exitosos para el brazo de BC). Se entrenaron cinco semillas independientes hasta el paso 150.001. Los ficheros de configuracion de cada ejecucion estan en el repositorio de codigo de Mulligan (`release/run-configs/...`). No se documentan el numero de tokens ni detalles de la funcion de perdida o del proceso de difusion mas alla de la descripcion del autor.

## Capacidades

- Generacion de acciones de control a partir de observaciones de estado en el entorno simulado `sim-square-narrow`.
- Politica de difusion con seleccion de acciones guiada por critico IQL (inferencia offline, sin exploracion en linea).
- Cinco checkpoints independientes (uno por semilla) para evaluar varianza entre ejecuciones.
- Evaluacion reproducible sobre una rejilla de estados iniciales reservada, con resultados por rollout en el dataset `sim-square-narrow-r00-r03-eval`.
- Trazabilidad de procedencia mediante SHA-256 de cada fichero en `release.json`.
- No soporta tool calling, agentes conversacionales, vision, audio ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Investigacion en aprendizaje por refuerzo offline: el checkpoint sirve como referencia reproducible de IDQL sobre una tarea de insercion simulada, con cinco semillas para medir varianza y comparar contra otros brazos de la campana.
- Evaluacion comparativa de politicas en Policy Arena: los resultados por semilla (entre 5.817 y 6.097 exitos sobre 8.000 rollouts) permiten situar este brazo frente a otros metodos de la misma ronda R2.
- Generacion de datos sinteticos de entrenamiento: las politicas entrenadas pueden desplegarse en el simulador para producir nuevos rollouts, como ya se hizo con los datasets c01 y c02.
- Estudio de estabilidad entre semillas: al publicar cinco checkpoints separados, se puede analizar la sensibilidad del metodo a la inicializacion sin reentrenar.
- Reproduccion de experimentos: las configuraciones de ejecucion en el repositorio de Mulligan permiten reentrenar cada checkpoint y verificar los resultados publicados.
- Punto de partida para ajuste en tareas relacionadas: el actor de difusion y los normalizadores pueden servir como inicializacion para tareas de insercion con geometria similar dentro del mismo simulador.

## Benchmarks y rendimiento

Evaluacion sobre la rejilla de estados iniciales reservada `sim-square-narrow-r00-r03-eval` (N = 32 por semilla, 8.000 rollouts por semilla):

| Semilla | Rollouts | Exitos | Tasa de exito |
|---|---|---|---|
| seed-1 | 8.000 | 5.846 | 73,08 % |
| seed-2 | 8.000 | 6.097 | 76,21 % |
| seed-3 | 8.000 | 5.976 | 74,70 % |
| seed-4 | 8.000 | 5.911 | 73,89 % |
| seed-5 | 8.000 | 5.817 | 72,71 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repositorio completo ocupa 1,4 GB, por lo que un solo checkpoint (politica de difusion pequena) cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por el tamano del checkpoint, una GPU consumer (RTX 3060 o superior) es suficiente para inferencia en simulacion.
- Cabe en GPU consumer: si, con alta probabilidad, dado el tamano del artefacto (1,4 GB para cinco semillas).
- Opciones de despliegue: carga directa con PyTorch (`policy.pt` es un pickle de PyTorch; el autor advierte de cargarlo solo en entornos de confianza). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye resultados de otros brazos o metodos de la campana Mulligan que permitan una comparativa cuantitativa. Los brazos mencionados en los datasets (`auto-iql-n32`, `auto-iql-success-bc-n32`) pertenecen a la misma campana, pero no se publican sus tasas de exito en esta ficha.

## Limitaciones y advertencias

- Modelo especifico de una unica tarea (`sim-square-narrow`) en un simulador concreto; no generaliza a otras tareas ni a robots reales sin validacion adicional.
- Los ficheros `.pt` son pickles de PyTorch: cargarlos solo en entornos de confianza, tal como advierte el autor.
- No es un modelo de lenguaje: no tiene capacidades de texto, codigo, vision ni conversacion.
- La evaluacion se realiza sobre estados iniciales de una rejilla reservada del simulador; el rendimiento en el mundo real no esta medido.
- Varianza entre semillas de aproximadamente 3,5 puntos porcentuales (72,71 % a 76,21 %), relevante para interpretar resultados de una sola semilla.
- Licencia MIT: permite uso comercial y modificacion, pero el modelo solo es util dentro de su tarea y simulador.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma porque no aplican a este tipo de artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r02-auto-iql-success-bc-n32-idql
- Proyecto Mulligan: https://mulligan.page
- Policy Arena: https://arena.mulligan.page
- Organizacion en Hugging Face: https://huggingface.co/mulligan
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Dataset de teleoperacion base: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline
- Dataset de rollouts IQL: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-auto-iql-n32-policy-rollouts
- Dataset de rollouts IQL con BC: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-auto-iql-success-bc-n32-policy-rollouts
- Dataset referenciado: https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-auto-iql-success-bc-n32-policy-rollouts
