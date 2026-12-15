# Hack8org/microduck-sprint-2m-hack8-extreme-speed-v06

## Resumen
`sprint-2m-hack8-extreme-speed-v06` es una política de control por refuerzo (reinforcement learning) para el robot cuadrúpedo microduck de Pollen Robotics, publicada por Hack8org. No es un modelo de lenguaje: se trata de una política perpetua que recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, pensada para ejecutarse en el robot real dentro de un slot de política del daemon `robotctl`.

El modelo se ha entrenado en simulación con mjlab (base `mjlab-microduck 0.1.0`) y representa la sexta iteración de una serie de experimentos de sprint. El autor reporta un tiempo de 1,468 segundos en simulación local, refinando el avance frontal, el seguimiento de velocidad y el tiempo en el aire de los pies sin modificar el modelo de motor. La prueba en hardware real todavía está pendiente.

Su relevancia es acotada pero concreta: muestra el flujo de trabajo completo de entrenamiento y despliegue de políticas RL para un robot de bajo coste, con normalizador de observaciones embebido en `policy.onnx` y un manifiesto conforme al esquema 2 del daemon, lo que permite cargarla directamente en el robot mediante un único comando.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de reinforcement learning (no disponible el detalle de red; se distribuye como ONNX) |
| Parametros totales | no disponible (el nombre sugiere ~2M, sin confirmar en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de control; 61-D observación, 14 acciones, 50 Hz) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX) |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2) |
| Libreria | microduck |
| Pipeline | robotics |
| Tamano del repo | 0,0 GB |

## Arquitectura y entrenamiento
La model card no describe la topología de la red neuronal; solo indica que es una política perpetua para microduck con 61 dimensiones de observación y 14 acciones a 50 Hz, y que el normalizador de observaciones está embebido en `policy.onnx`, por lo que deben alimentarse observaciones en bruto. El entrenamiento se realizó con mjlab sobre la tarea `Mjlab-Sprint2m-MicroDuck`, con 4096 entornos en paralelo, un máximo de 2000 iteraciones, semilla 1 y checkpoint 1500, sobre la base `mjlab-microduck 0.1.0` (commit `1efd853be`). El repositorio de entrenamiento es `hack8-space/microduck-challenges`, rama `hack8/experiment/extreme-speed-v06`, commit `15c81b9a2`.

El autor advierte de que el entrenamiento no es bit-reproducible entre máquinas: repetir el comando con el mismo código, `uv.lock`, comando y semilla produce una política comparable, no los mismos pesos. La model card no menciona datos de entrenamiento en el sentido de datasets supervisados, ni técnicas de RLHF/DPO, ni innovaciones como decodificación especulativa o atención lineal, que no aplican a este tipo de modelo.

## Capacidades
- Control locomotor de sprint en simulación para el robot microduck: avance frontal, seguimiento de velocidad y tiempo en el aire de los pies.
- Política perpetua: se ejecuta de forma continua hasta que se le indica lo contrario, como una marcha cargada en un slot de política.
- Interfaz de observación de 61 dimensiones y 14 acciones a 50 Hz.
- Normalizador de observaciones integrado en el ONNX, de modo que acepta observaciones en bruto.
- Compatible con el manifiesto de políticas de microduck (esquema 2) y con el comando de carga `robotctl policy load`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües.

## Casos de uso
- Validación de pipelines de RL en simulación: reproducir el entrenamiento con el comando documentado (`uv run train Mjlab-Sprint2m-MicroDuck --env.scene.num-envs 4096 ...`) para comparar políticas con la misma configuración y semilla.
- Despliegue en el robot microduck: cargar la política en un slot con `sudo robotctl policy load <slot> Hack8org/microduck-sprint-2m-hack8-extreme-speed-v06` y evaluar la marcha de sprint en hardware real, una vez completada la prueba pendiente.
- Investigación en locomoción de bajo coste: usar la política como línea base para estudiar el efecto de refinar avance frontal, seguimiento de velocidad y tiempo en el aire de los pies sin cambiar el modelo de motor.
- Benchmarking de políticas de sprint: comparar el tiempo de 1,468 segundos en simulación local frente a otras iteraciones de la serie de experimentos HACK8.
- Integración con el daemon de microduck: servir como ejemplo de política conforme al esquema 2 del manifiesto (`docs/policy-manifest.md`), útil para desarrolladores que implementen cargadores de políticas.
- Docencia y prototipado de RL aplicado a robótica: el repositorio de entrenamiento, el `uv.lock` y el comando de reproducción ofrecen un caso completo y acotado de entrenamiento y despliegue.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado por el autor es un tiempo de 1,468 segundos en simulación local tras seis experimentos de sprint, sin métricas comparativas ni evaluación en hardware real.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; el tamaño del repo es de 0,0 GB y la política se distribuye como ONNX, por lo que la huella en memoria es pequeña, pero no se especifica.
- GPU recomendadas: no disponible para inferencia; para el entrenamiento se usó RL en GPU con 4096 entornos en paralelo, sin indicar el modelo de GPU.
- Cabe en GPU de consumo: no disponible (no confirmado).
- Opciones de despliegue: el daemon `robotctl` del robot microduck con `policy load` y el runtime ONNX asociado; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponible; el control opera a 50 Hz (20 ms por paso), pero no se reportan latencias medidas.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye políticas comparables de microduck ni de otros robots cuadrúpedos de bajo coste con las que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias
- La prueba en hardware real está pendiente; el rendimiento de 1,468 segundos procede únicamente de simulación local.
- No se especifica la licencia, por lo que el uso comercial queda sin definir y debe consultarse con el autor.
- El entrenamiento no es bit-reproducible entre máquinas; la misma semilla y configuración producen políticas comparables, no idénticos pesos.
- La model card no detalla la arquitectura de la red ni el número de parámetros; el sufijo "2m" del nombre no está confirmado como recuento de parámetros.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma, que no aplican a una política de control, pero tampoco se documentan límites de robustez ante perturbaciones, cambios de terreno o variaciones del modelo de motor.
- El modelo está acoplado a la interfaz de microduck (61 observaciones, 14 acciones, 50 Hz) y al esquema 2 del manifiesto; no es portable a otros robots sin reentrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia externa de validación por terceros.

## Enlaces
- Hugging Face: https://huggingface.co/Hack8org/microduck-sprint-2m-hack8-extreme-speed-v06
- Repositorio de entrenamiento: https://github.com/hack8-space/microduck-challenges.git (rama `hack8/experiment/extreme-speed-v06`, commit `15c81b9a2`)
- Proyecto microduck: https://github.com/pollen-robotics/microduck
