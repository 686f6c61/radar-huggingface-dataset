# jamierytlewski/microduck-sprint-2m-sprint-warm2

## Resumen

microduck-sprint-2m-sprint-warm2 es una politica de control por refuerzo (policy) para el robot cuadrupedo microduck de Pollen Robotics, publicada por el usuario jamierytlewski en Hugging Face bajo el identificador `jamierytlewski/microduck-sprint-2m-sprint-warm2`. No es un modelo de lenguaje: se trata de una politica continua y perpetua que recibe una observacion de 61 dimensiones y emite 14 acciones a 50 Hz, pensada para ser cargada en una ranura de politica del demonio `robotctl` de microduck y ejecutarse de forma indefinida como marcha.

El modelo se entrena con aprendizaje por refuerzo en simulacion fisica, usando el framework `mjlab-microduck 0.1.0` (entorno de simulacion basado en MuJoCo/MJLab) y un total de 4096 entornos paralelos durante 500 iteraciones con la semilla 1. La tarea se denomina `Mjlab-Sprint2m-MicroDuck` y tiene como objetivo desplazarse lo mas rapido posible ("sprint") manteniendo la marcha estable. La descripcion del autor indica que la "warm2" se obtiene usando Neon para intentar ir mas rapido.

Su relevancia es limitada y muy especifica: es una contribucion pequena de la comunidad a la robotica open source, con un repositorio de 0.0 GB que contiene unicamente el artefacto `policy.onnx`, el `manifest.json` con el normalizador de observaciones integrado y los metadatos de entrenamiento. No aporta innovaciones en arquitecturas de IA general ni documentacion comparable a la de modelos fundacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de aprendizaje por refuerzo para control roboticamente continuo (entrada 61-D, salida 14 acciones, 50 Hz); arquitectura de red concreta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica: politica de control por paso de simulacion) |
| Tipos de cuantizacion | no disponible (pesos exportados en ONNX; cuantizacion posterior no documentada) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) |

## Arquitectura y entrenamiento

No se detalla la arquitectura de red de la politica (numero de capas, ancho, tipo de red neuronal). Lo que si esta documentado es la interfaz y el proceso de entrenamiento: la politica observa 61 dimensiones del estado del robot y del entorno, produce 14 salidas de accion a una frecuencia de control de 50 Hz, y se ejecuta de forma perpetua (es decir, como bucle continuo, no como movimiento con finalizacion). El normalizador de observaciones esta integrado dentro del propio `policy.onnx`, por lo que el consumidor debe alimentar observaciones en bruto sin preprocesado adicional.

El entrenamiento se realizo con `mjlab-microduck 0.1.0` (commit `1efd853be`) usando el repositorio `github.com/jamierytlewski/microduck-challenges` en la rama `main` y el commit `c1bdccbd5`, con 4096 entornos paralelos, 500 iteraciones maximas, semilla 1 y TensorBoard como logger. El checkpoint publicado corresponde a la iteracion 499, iniciado el 2026-12-27T17:39:21Z. El autor advierte explicitamente que el entrenamiento por refuerzo con GPU no es reproducible bit a bit: repetir la misma ejecucion con el mismo codigo, `uv.lock`, comando y semilla produce una politica comparable, pero no identica en pesos.

## Capacidades

- Generacion de marcha perpetua ("sprint") para el robot cuadrupedo microduck de Pollen Robotics.
- Control continuo a 50 Hz con observacion de 61 dimensiones y accion de 14 dimensiones.
- Integracion del normalizador de observaciones dentro del artefacto ONNX (recepcion de observaciones en bruto).
- Ejecucion seguida sin condicion de parada impuesta por la politica (perpetua hasta que se le indique lo contrario).
- Carga en una ranura de politica mediante `sudo robotctl policy load <slot> jamierytlewski/microduck-sprint-2m-sprint-warm2`.
- Conformidad con el esquema 2 del manifiesto de politicas de microduck (`docs/policy-manifest.md` en el repositorio del demonio).
- No dispone de capacidades de texto, vision, audio, razonamiento simbolico, tool calling, agentes ni multilingue: no es un modelo de lenguaje ni multimodal.

## Casos de uso

- Despliegue directo en un robot microduck fisico: cargar la politica en una ranura con `robotctl` y dejar que el robot camine de forma continua a mayor velocidad durante sesiones de laboratorio o demostraciones.
- Evaluacion comparativa de marchas: situar esta politica junto a otras politicas publicadas para el mismo robot (mismos 61-D de observacion y 14 acciones a 50 Hz) y medir velocidad y estabilidad en el simulador `mjlab-microduck`.
- Banco de pruebas de daemon y firmware: verificar que `robotctl` y el pipeline de carga de politicas ONNX funcionan correctamente con un manifiesto de esquema 2 real.
- Reproduccion de pipelines de RL para robotica: seguir las instrucciones de reproduccion (repositorio, commit, `uv.lock`, semilla 1, 4096 entornos y 500 iteraciones) para validar el entorno `mjlab-microduck` en una maquina propria.
- Investigacion en entrenamiento con entornos masivos paralelos: usar la configuracion documentada (4096 envs, TensorBoard) como punto de partida para estudiar escalado de entorno y su efecto sobre la marcha resultante.
- Docencia en robotica con refuerzo: mostrar el ciclo completo simulacion-entrenamiento-exportacion ONNX-despliegue en una criatura libre como microduck, sin depender de modelos propietarios ni hardware GPUs de gama alta declarado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica cualitativamente que la variante "warm2" intenta ir mas rapido usando Neon, pero no se aportan metricas de velocidad, estabilidad, tracking ni recompensa media.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Una politica de control con 61 entradas y 14 salidas temeia que ocupar mucho menos que 1 GB en formato ONNX, pero el tamano de parametros no esta publicado, asi que la cifra deberia tomarse con cautela.
- Memorias y GPUs recomendadas: no disponible. La inferencia en el robot en tiempo real a 50 Hz es viable incluso en CPU, segun el uso previsto de microduck; no se recomienda GPU dedicada para su explotacion.
- ¿Cabe en GPU de consumo?: practicamente con seguridad si, dado el tamano reducido del artefacto documentado (repo de 0.0 GB), pero no hay una medicion publicada.
- Opciones de despliegue: `robotctl` (demonio de microduck para cargar politicas en ranuras) y cualquier runtime ONNX para pruebas en simulado. No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI, que no aplican a una politica de control.
- Latencia y throughput: no disponibles; el unico dato temporal es la frecuencia de control a 50 Hz y la duracion documentada de entrenamiento (500 iteraciones sobre 4096 entornos), sin medir throughput ni latencia de inferencia en robot.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada / salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| microduck-sprint-2m-sprint-warm2 (`jamierytlewski`) | Politica RL para microduck | 61-D obs, 14 acciones a 50 Hz | no disponible | ONNX en Hugging Face |
| Otras politicas `microduck` de la comunidad en Hugging Face | Politicas RL para microduck | 61-D obs, 14 acciones a 50 Hz | no disponible | no disponible en esta busqueda |
| Politicas propias de Pollen Robotics para microduck | Politicas RL para microduck | misma interfaz de microduck | no disponible | no disponible en esta busqueda |

No se han identificado en la informacion proporcionada modelos comparables concretos ni cifras de rendimiento de alternativas para construir una comparativa sustantiva.

## Limitaciones y advertencias

- No hay licencia publicada: no se garantiza el uso comercial ni la redistribucion del artefacto.
- Reproducibilidad: el propio autor advierte que el entrenamiento por RL con GPU no es reproducible bit a bit, por lo que repetir la ejecucion produce una politica comparable pero no identica.
- Entrenado solo para la tarea `Mjlab-Sprint2m-MicroDuck`: no se documenta robustez ante cambios de terreno, cargas utiles, perturbaciones ni nuevos sensores.
- El modelo depende del esquema 2 del manifiesto de politicas y de la version del demonio de microduck; cambios de interfaz en `robotctl` o en `microduck` pueden invalidar su funcionamiento.
- Riesgo de politica perpetua sin mecanismo de parada propio: es responsabilidad del consumidor decidir cuando detenerla.
- No se ha validado ni documentado el comportamiento en hardware fisico en la informacion disponible.
- Al ser un modelo de 0 descargas y 0 "likes", no existe evidencia publica de uso ni de evaluacion independiente.
- No aplica a tareas de lenguaje, vision ni agentes: no debe contrastarse con modelos fundacionales en ese sentido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jamierytlewski/microduck-sprint-2m-sprint-warm2
- Repositorio base de microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: https://github.com/jamierytlewski/microduck-challenges (rama `main`, commit `c1bdccbd5`)
- Documentacion del manifiesto de politicas (`docs/policy-manifest.md` en el repositorio del demonio de microduck): no disponible como URL directa en la informacion proporcionada.
- Paper: no disponible.
- Demo: no disponible.
