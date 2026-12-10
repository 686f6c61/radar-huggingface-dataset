# GinDuck/microduck-sock-heist-6m-continue-2-b

## Resumen

microduck-sock-heist-6m-continue-2-b es una política de control entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo de bajo coste microduck, desarrollado por Pollen Robotics. El modelo resuelve una tarea concreta de manipulación locomotora denominada sock heist, en la que el robot debe desplazarse, esquivar obstáculos y recoger un calcetín sin ser interceptado, completando cada episodio en aproximadamente 9,5 segundos. Lo publica el usuario GinDuck dentro del ecosistema de retos microduck-challenges.

Se trata de una política perpetua, es decir, se ejecuta de forma continua hasta que se le indica lo contrario, y se carga en una ranura de política del demonio robotctl del robot. La observación tiene 61 dimensiones a 50 Hz y el espacio de acciones es de 14 dimensiones, lo que la sitúa como una política de control reactivo de baja latencia y no como un modelo de lenguaje.

El checkpoint corresponde a la iteración 999 de un entrenamiento con 4096 entornos paralelos, semilla 1 y base mjlab-microduck 0.1.0. Su relevancia es la de un artefacto reproducible de investigación en robótica con RL, distribuido en formato ONNX con normalizador de observaciones embebido, lo que simplifica el despliegue en hardware real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control entrenada con aprendizaje por refuerzo (mjlab); topología de red no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política reactiva; observación de 61 dimensiones por paso) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | no aplica (modelo de robótica, sin entrada de texto) |
| Licencia | no disponible |
| Formato de pesos | ONNX (policy.onnx) + manifest.json (schema 2 del manifiesto de políticas microduck) |

## Arquitectura y entrenamiento

La política se entrena con el framework mjlab sobre la tarea Mjlab-SockHeist6m-MicroDuck del repositorio microduck-challenges (rama sock-continue-2, commit 10ba3a426). El entrenamiento parte de la base mjlab-microduck 0.1.0 (commit 1efd853be), arranca el 2026-11-01T07:12:53Z y utiliza 4096 entornos simulados en paralelo, un máximo de 1000 iteraciones y semilla 1, con registro en TensorBoard bajo el nombre continue-2. El checkpoint publicado es el 999, el último de la ejecución.

El modelo opera a 50 Hz con observaciones crudas de 61 dimensiones y 14 acciones; el normalizador de observaciones está integrado dentro de policy.onnx, de modo que el consumidor no necesita aplicar preprocesado adicional. El autor advierte que el entrenamiento por RL en GPU no es reproducible bit a bit entre máquinas: repetir el comando con el mismo código, uv.lock y semilla produce una política comparable, no los mismos pesos. No se detalla la composición del dataset ni si se emplearon técnicas de RLHF o DPO, algo que no aplica a este tipo de política.

## Capacidades

- Control locomotor reactivo del robot microduck a 50 Hz con 14 acciones.
- Ejecución de una política perpetua: se mantiene activa hasta recibir una orden de parada o cambio.
- Navegación evasiva para esquivar guardias u obstáculos en el escenario de la tarea.
- Recogida del objeto objetivo (calcetín) dentro del episodio, con finalización en unos 9,5 segundos.
- Integración directa con el demonio robotctl mediante carga en una ranura de política.
- Inferencia en formato ONNX con observaciones crudas, sin preprocesado externo.
- No dispone de tool calling, razonamiento multi-paso simbólico, capacidades multilingües, visión, audio ni modo de pensamiento.

## Casos de uso

- Investigación en aprendizaje por refuerzo: sirve como referencia reproducible de un entrenamiento con 4096 entornos y 1000 iteraciones para estudiar la variabilidad entre ejecuciones.
- Despliegue en el robot microduck: se carga con `sudo robotctl policy load <slot> GinDuck/microduck-sock-heist-6m-continue-2-b` y el robot ejecuta la política de forma continua.
- Evaluación comparativa en la Microduck Arena: permite medir tiempos de finalización frente a otras políticas del mismo reto.
- Docencia en robótica de bajo coste: ilustra el ciclo completo de simulación a hardware real con un artefacto ONNX autocontenido.
- Pruebas de integración del demonio robotctl: valida el esquema 2 del manifiesto de políticas y la carga de políticas en ranuras.
- Base para fine-tuning o continuación de entrenamiento: el propio autor la publica como punto de partida de la rama sock-continue-2 para experimentos posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento declarado por el autor es el tiempo de finalización de cada episodio, de aproximadamente 9,5 segundos, sin métricas de tasa de éxito ni comparación numérica con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB, lo que sugiere un modelo muy ligero apto para ejecución en CPU.
- GPU recomendadas: no disponible; por la naturaleza del artefacto (ONNX, 61 entradas y 14 salidas), no requiere GPU dedicada.
- Cabe en GPU de consumo: previsiblemente sí, en cualquier GPU de consumo e incluso en CPU, aunque no se especifica el cómputo exacto.
- Opciones de despliegue: ONNX Runtime a través del demonio robotctl del microduck; otros runtimes ONNX no están documentados.
- Latencia y throughput estimados: no disponible; el único requisito conocido es el ciclo de control a 50 Hz.

## Comparativa con modelos similares

| Modelo | Tipo | Observación / acciones | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-sock-heist-6m-continue-2-b | Política RL (ONNX) | 61 / 14 | 50 Hz | no disponible | Hugging Face |
| Otras políticas de microduck-challenges | Política RL | no disponible | no disponible | no disponible | Repositorio microduck-challenges |
| Políticas de locomotion para cuadrúpedos (genéricas) | Política RL | no disponible | no disponible | variable | no disponible |

No se dispone de datos numéricos de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada para una única tarea (sock heist) y no generaliza a otras tareas sin reentrenamiento.
- Sin información de licencia: no se puede confirmar el uso comercial; conviene contactar con el autor antes de integrarla en productos.
- Sin métricas de robustez: no se publican tasas de éxito, varianza entre episodios ni comportamiento ante perturbaciones.
- No reproducibilidad bit a bit: el propio autor advierte que repetir el entrenamiento produce pesos distintos.
- Dependencia del ecosistema microduck: requiere el demonio robotctl y el esquema 2 del manifiesto de políticas; no es portable directamente a otras plataformas sin adaptación.
- Sin datos de sesgos, alucinación o idioma, ya que no es un modelo de lenguaje.
- Número de descargas muy bajo (18) y ausencia de likes, lo que indica escasa validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-sock-heist-6m-continue-2-b
- Repositorio microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio de retos microduck-challenges: https://github.com/pollen-robotics/microduck-challenges
- Aplicación QuackPack (Microduck Arena): https://www.imundo.ch/quackpack/
