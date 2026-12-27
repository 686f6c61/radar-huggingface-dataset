# jamierytlewski/microduck-sprint-warm2

## Resumen

`jamierytlewski/microduck-sprint-warm2` es una política de control por refuerzo (RL) entrenada para el robot cuadrúpedo microduck de Pollen Robotics. El artefacto se distribuye en formato ONNX dentro del ecosistema `microduck` y corresponde a una política "perpetua" de marcha a 50 Hz: el robot ejecuta la marcha de forma continua hasta que se le indica lo contrario, cargándola en una ranura de política del demonio `robotctl`.

La ficha no describe un modelo de lenguaje, sino un controlador de robótica: recibe observaciones de 61 dimensiones y produce 14 acciones. El entrenamiento se realizó con `mjlab-microduck` (entorno de simulación tipo MuJoCo/MJLab) sobre la tarea `Mjlab-Sprint2m-MicroDuck`, con 4096 entornos paralelos, 500 iteraciones y semilla 1, en la rama `main` del repositorio `jamierytlewski/microduck-challenges` (commit `c1bdccbd5`).

Su relevancia es acotada pero concreta: es un ejemplo reproducible y de código abierto del flujo completo de entrenamiento de políticas RL para robots de bajo coste, con el normalizador de observaciones incrustado en el propio `policy.onnx`, de modo que el despliegue en el robot solo requiere cargar el archivo. El repositorio tiene un tamaño de 0.0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de red neuronal para RL (arquitectura interna no especificada en la model card); observaciones de 61 dimensiones, 14 acciones, control a 50 Hz |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (política de control por paso, sin contexto textual) |
| Tipos de cuantizacion | No disponible; el artefacto publicado es ONNX (`policy.onnx`) con normalizador de observaciones integrado |
| Idiomas soportados | No disponible (no es un modelo lingüístico) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` conforme al esquema 2 del manifiesto de políticas de microduck |

Metadatos adicionales de entrenamiento: `task_id` = `Mjlab-Sprint2m-MicroDuck`, `seed` = 1, `checkpoint` = 499, base `mjlab-microduck 0.1.0 @ 1efd853be`, inicio `2026-12-27T17:39:21Z`.

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna de la red (capas, activaciones ni número de parámetros). Lo que sí se especifica es la interfaz de la política: 61 dimensiones de observación de entrada y 14 dimensiones de acción de salida, ejecutándose a 50 Hz como política perpetua de marcha ("sprint") sobre el robot microduck. El normalizador de observaciones está incrustado en `policy.onnx`, por lo que la política consume observaciones en crudo y no requiere preprocesado externo.

El entrenamiento se llevó a cabo con aprendizaje por refuerzo en el entorno `mjlab-microduck` 0.1.0 (commit `1efd853be`), usando 4096 entornos paralelos, un máximo de 500 iteraciones, semilla 1 y registro en TensorBoard con el nombre de ejecución `sprint-warm2`. El autor advierte explícitamente de que el entrenamiento RL en GPU no es reproducible bit a bit entre máquinas: repetir el comando con el mismo código, `uv.lock` y semilla produce una política comparable, no los mismos pesos. No se mencionan RLHF, DPO ni técnicas de decodificación o atención, al no tratarse de un modelo generativo de texto.

## Capacidades

- Locomoción continua ("perpetua") del cuadrúpedo microduck: la política sigue ejecutándose hasta que se le indica lo contrario.
- Control a 50 Hz con 14 acciones y 61 observaciones por paso.
- Integración directa con el demonio `robotctl` del robot mediante ranuras de política (`robotctl policy load`).
- Normalización de observaciones autocontenida en el artefacto ONNX, sin dependencias de preprocesado en el host.
- Despliegue declarativo mediante `manifest.json` (esquema 2 del manifiesto de políticas de microduck).
- Ejecución embebida vía ONNX Runtime en el propio robot.
- No dispone de capacidades de generación de texto, razonamiento, código, visión ni tool calling: no es un modelo de lenguaje.

## Casos de uso

- **Demostración de marcha en el microduck real**: cargar la política en una ranura con `sudo robotctl policy load <slot> jamierytlewski/microduck-sprint-warm2` para que el robot ejecute una marcha continua. Es adecuado porque el normalizador está integrado en el ONNX y el manifiesto cumple el esquema esperado por el demonio, sin pasos intermedios.
- **Base para transferencia a robots físicos en investigación**: servir como política inicial para experimentos de sim-to-real en un cuadrúpedo de bajo coste, validando primero la marcha en simulación con `mjlab-microduck` y después en hardware.
- **Evaluación de entornos de RL para robótica**: reproducir la tarea `Mjlab-Sprint2m-MicroDuck` con 4096 entornos paralelos y 500 iteraciones mediante `uv run train` para medir el coste de entrenamiento y comparar resultados entre semillas.
- **Punto de partida para ajuste fino**: partir del checkpoint 499 y la tarea existente para entrenar variantes (cambios de velocidad, terreno o carga) reutilizando el mismo pipeline `uv sync` + `uv run train`.
- **Pruebas de integración del ecosistema `microduck`**: validar el cargador de políticas, el esquema 2 de `manifest.json` y el formato ONNX en pipelines de CI del demonio `robotctl` sin necesidad de hardware GPU.
- **Referencia para el desarrollo de otras políticas**: el commit y la semilla permiten documentar el flujo completo (clone, checkout `c1bdccbd5`, `uv sync`, entrenamiento) como plantilla para contribuir políticas al repositorio `microduck-challenges`.
- **Educación en RL aplicado a robótica**: ilustrar el ciclo simulación-entrenamiento-despliegue con un stack ligero (ONNX + `robotctl`) y una política de 61→14 dimensiones, más fácil de acotar que un modelo generativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye métricas de recompensa, tasa de éxito de la marcha, distancia recorrida, ni comparaciones con otras políticas. Tampoco se indica la latencia ni el rendimiento en hardware real.

## Requisitos de hardware

- **Inferencia**: no se especifica VRAM ni memoria necesaria. Al ser una política ONNX de interfaz 61→14 pensada para ejecutarse a 50 Hz en un cuadrúpedo de bajo coste, lo esperable es que funcione en CPU embebida, pero no hay datos confiables en la información proporcionada.
- **GPU recomendadas para entrenamiento**: la model card no indica la GPU utilizada. El comando de reproducción usa `uv run train Mjlab-Sprint2m-MicroDuck --env.scene.num-envs 4096 --agent.max-iterations 500`, lo que implica un entorno GPU-capaz; el modelo concreto no está documentado.
- **GPU de consumo**: no disponible.
- **Opciones de despliegue**: ONNX Runtime sobre el robot mediante `robotctl` (demonio de microduck); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- **Latencia y throughput**: no disponibles; el único dato temporal es la frecuencia de control declarada de 50 Hz. El entrenamiento se inició en `2026-12-27T17:39:21Z` y el checkpoint publicado es el 499.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye políticas RL comparables para el microduck ni referencias a otros artefactos de la misma tarea (`Mjlab-Sprint2m-MicroDuck`) con los que contrastar parámetros, contexto, licencia o rendimiento.

| Modelo | Tarea | Observaciones / acciones | Frecuencia | Licencia | Datos disponibles |
|---|---|---|---|---|---|
| `jamierytlewski/microduck-sprint-warm2` | Marcha perpetua microduck | 61 / 14 | 50 Hz | No disponible | Checkpoint 499, semilla 1, 4096 entornos |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- **Licencia no especificada**: el campo de licencia figura como "no disponible"; no se puede asumir uso comercial o redistribución sin contacto con el autor.
- **Sin métricas de rendimiento**: no hay recompensa, tasa de éxito ni validación sim-to-real publicada, por lo que el funcionamiento en el robot físico no está verificado en los datos disponibles.
- **Arquitectura opaca**: no se documentan el número de parámetros ni la topología de la red, lo que impide estimar requisitos de cómputo o de memoria con rigor.
- **Reproducibilidad limitada**: el propio autor indica que el entrenamiento RL en GPU no es reproducible bit a bit entre máquinas; repetir la configuración da como resultado pesos distintos.
- **Alcance muy estrecho**: la política está especializada en una única tarea ("sprint") sobre una plataforma concreta; no debe extrapolarse a otros robots sin reentrenamiento.
- **Dependencia de versión**: el artefacto está ligado a `mjlab-microduck 0.1.0 @ 1efd853be`, al commit `c1bdccbd5` del repositorio de entrenamiento y al esquema 2 del manifiesto; cambios de versión en el daemon o en el entorno pueden romper la compatibilidad.
- **Normalización integrada**: el ONNX espera observaciones en crudo; aplicar cualquier normalización adicional en el host distorsionaría las entradas.
- **Huella social del repositorio**: 0 descargas y 0 likes en el momento de la consulta, sin evidencia comunitaria de uso ni revisión independiente.
- **Sin sesgos lingüísticos ni de contenido aplicables**: no es un modelo de lenguaje, por lo que no procede evaluar sesgos de texto; el riesgo relevante es el de comportamiento físico imprevisto del robot al cargar la política.

## Enlaces

- [Modelo en Hugging Face: jamierytlewski/microduck-sprint-warm2](https://huggingface.co/jamierytlewski/microduck-sprint-warm2)
- [Repositorio de entrenamiento: jamierytlewski/microduck-challenges](https://github.com/jamierytlewski/microduck-challenges)
- [Repositorio del robot: pollen-robotics/microduck](https://github.com/pollen-robotics/microduck)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon de microduck (enlace directo no disponible)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
