# herbertyfreire/microduck-sprint-2m-auto7

## Resumen

microduck-sprint-2m-auto7 es una política de control para robots cuadrúpedos de la plataforma microduck, desarrollada por el usuario herbertyfreire y publicada en Hugging Face. Se trata de un modelo de reinforcement learning entrenado en simulación con el entorno Mjlab (basado en MuJoCo) para la tarea `Mjlab-Sprint2m-MicroDuck`, que genera una marcha perpetua ("sprint") a 50 Hz a partir de observaciones de 61 dimensiones y 14 acciones.

El modelo se distribuye como un archivo ONNX (`policy.onnx`) con el normalizador de observaciones ya integrado, junto con un `manifest.json` conforme al esquema 2 del manifiesto de políticas de microduck. No es un modelo de lenguaje ni un transformer: es una política de control entrenada con RL (probablemente PPO, aunque no se especifica el algoritmo en la información disponible) y pensada para cargarse en un slot de política del daemon `robotctl` de un robot físico microduck.

Su relevancia es acotada al ecosistema microduck y a la investigación en locomoción robótica: permite reproducir un entrenamiento con semilla y commit concretos, aunque el propio autor advierte que el entrenamiento con RL en GPU no es bit-reproducible entre máquinas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de reinforcement learning (arquitectura de red no especificada); observación de 61 dimensiones, 14 acciones, 50 Hz |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2 del manifiesto de políticas microduck) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red (capas, tamaño, activaciones). Lo que sí se especifica es la interfaz: entrada de 61 dimensiones (observación), salida de 14 acciones, frecuencia de control de 50 Hz, y un normalizador de observaciones embebido en el propio `policy.onnx`, de modo que el despliegue espera observaciones en bruto. El modelo se describe como una política "perpetua": se ejecuta de forma continua hasta que se le indique lo contrario, funcionando como una marcha cargada en un slot de política.

El entrenamiento se realizó con el entorno `mjlab-microduck 0.1.0` (commit `1efd853be`) sobre el repositorio `pollen-robotics/microduck-challenges` (rama `main`, commit `faed0076e`). Los hiperparámetros registrados son: `task_id` `Mjlab-Sprint2m-MicroDuck`, 4096 entornos en paralelo (`--env.scene.num-envs 4096`), 250 iteraciones máximas del agente, semilla 17, checkpoint 3244, y reanudación desde el run `auto6` en el checkpoint `model_2995.pt`. El autor indica que reentrenar con el mismo código, `uv.lock`, comando y semilla produce una política comparable pero no idéntica, porque el RL en GPU no es bit-reproducible entre máquinas. No se especifica el algoritmo de RL, la composición del dataset (al ser simulación, no aplica un dataset de texto) ni si hubo fases adicionales de ajuste.

## Capacidades

- Control de locomoción cuadrúpeda: genera una marcha de "sprint" perpetua para el robot microduck a 50 Hz.
- Interfaz de observación/acción fija: 61 dimensiones de observación y 14 acciones.
- Normalización integrada: el normalizador de observaciones está embebido en `policy.onnx`, por lo que se alimentan observaciones en bruto.
- Ejecución continua: la política corre indefinidamente hasta que se detiene o se sustituye en el slot.
- Despliegue en robot real: se carga mediante `robotctl policy load <slot> <repo>` en el daemon de microduck.
- Reproducibilidad parcial: entrenamiento reproducible a nivel de código, configuración y semilla, no a nivel de pesos exactos.
- No dispone de capacidades de generación de texto, razonamiento, código, visión, audio, tool calling ni multilingüismo: no es un modelo de lenguaje.

## Casos de uso

- Locomoción básica en robot microduck: cargar la política en un slot con `robotctl policy load` para que el robot ejecute una marcha de sprint continua a 50 Hz. Es adecuado porque la política está entrenada específicamente para la tarea `Mjlab-Sprint2m-MicroDuck` y el formato de observación/acción del robot.
- Investigación en locomoción con RL: usar el modelo como línea base o punto de partida para comparar políticas entrenadas con distintas semillas, hiperparámetros o entornos gracias a los metadatos de entrenamiento (commit, seed, checkpoint) incluidos en la model card.
- Reproducción de experimentos: seguir el comando documentado con `uv sync` y `uv run train` para regenerar una política comparable y validar la tubería de entrenamiento `microduck-challenges`.
- Integración en pipelines de simulación: evaluar la política en el simulador Mjlab antes de desplegarla en hardware, comprobando que la marcha se mantiene en el entorno simulado.
- Benchmarking de políticas de control: servir como referencia de rendimiento (marcha perpetua a 50 Hz) frente a otras políticas del mismo repositorio o de la comunidad microduck.
- Prototipado de aplicaciones robóticas educativas: al ser una política perpetua y de carga sencilla en un slot, permite demostraciones de locomoción en talleres o entornos docentes con el robot microduck.
- Sustitución en caliente de comportamientos: cargar esta política en un slot distinto para cambiar el comportamiento del robot sin reiniciar el daemon, útil en pruebas de comparación de marchas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0.0 GB y el artefacto principal es un `policy.onnx` de política de control, por lo que el modelo es muy pequeño, pero no se publica el número de parámetros ni el tamaño exacto del archivo.
- GPU recomendadas: no disponible para inferencia. Para el entrenamiento documentado se usaron 4096 entornos en paralelo en GPU (`--env.scene.num-envs 4096`), lo que implica una GPU de gama alta, aunque no se especifica el modelo concreto.
- Cabe en GPU de consumo: no disponible (no se indica el tamaño del ONNX; por la naturaleza de la tarea es probable que sí, pero no hay dato confirmado).
- Opciones de despliegue: el despliegue previsto es en el robot microduck mediante el daemon `robotctl` (`robotctl policy load <slot> herbertyfreire/microduck-sprint-2m-auto7`). Para inferencia ONNX genérica se podría usar ONNX Runtime, aunque no se documenta en la información disponible. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible. La frecuencia de control de la política es de 50 Hz, lo que fija el periodo de ejecución en 20 ms por paso, pero no se publican cifras de latencia real.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia del ecosistema, la model card menciona el repositorio `pollen-robotics/microduck-challenges` y el entorno `mjlab-microduck 0.1.0`, pero no se aportan otras políticas con las que comparar parámetros, contexto, rendimiento o licencia.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-sprint-2m-auto7 | no disponible | no aplica | no disponible | no disponible | Hugging Face (0 descargas, 1 like) |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no especificada: no se indica licencia en la model card ni en los metadatos, por lo que el uso comercial queda sin autorización explícita y debe consultarse con el autor.
- Sesgos conocidos: no disponibles. Al ser una política entrenada en simulación, existe el riesgo habitual de brecha simulación-real (sim-to-real gap), aunque no se documenta en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero la política puede fallar o comportarse de forma no prevista fuera de las condiciones de entrenamiento; no se publican métricas de robustez.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto ni lenguaje. Su interfaz está fijada a 61 observaciones y 14 acciones a 50 Hz.
- Reproducibilidad: el autor advierte explícitamente de que el reentrenamiento con la misma semilla y configuración produce una política comparable, no los mismos pesos, por la no determinismo del RL en GPU.
- Dependencia del ecosistema: el despliegue requiere el daemon `robotctl` y el formato de manifiesto esquema 2 de microduck; fuera de ese ecosistema no hay instrucciones de uso.
- Metadatos incompletos: no se publican número de parámetros, arquitectura de red, algoritmo de RL, ni resultados de evaluación, lo que dificulta la comparación rigurosa con otras políticas.
- Popularidad mínima: 0 descargas y 1 like en el momento de la consulta, sin evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/herbertyfreire/microduck-sprint-2m-auto7
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos de entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon (referenciado en la model card, sin URL directa disponible)
