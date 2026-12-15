# mrharm/gyrogearloose-v2

## Resumen

gyrogearloose-v2 es una política de control robótico entrenada mediante aprendizaje por refuerzo para el robot bípedo microduck de Pollen Robotics. El modelo recibe observaciones de 61 dimensiones y produce 14 acciones a una frecuencia de control de 50 Hz, con el objetivo de generar una marcha perpetua que se ejecuta de forma continua hasta que se le indica lo contrario. Se distribuye como un archivo ONNX con el normalizador de observaciones integrado, de modo que la política consume observaciones en bruto sin preprocesado externo.

El modelo se enmarca en la categoría de políticas de locomoción para robótica de bajo coste, un nicho donde el despliegue en hardware real exige modelos ligeros y deterministas. La librería asociada, microduck, y el repositorio de entrenamiento microduck_rl pertenecen al ecosistema de Pollen Robotics. La ficha se publica sin datos de licencia, idiomas ni métricas de rendimiento, y el repositorio ocupa 0.0 GB en el momento de la consulta, lo que sugiere que los pesos pueden no estar materializados o que el artefacto es de tamaño mínimo.

La relevancia actual radica en que demuestra un flujo completo de entrenamiento RL a despliegue embebido mediante un manifiesto de política versionado (schema 2) y una carga directa por línea de comandos en el daemon del robot.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo para control robótico (detalles de red no disponibles) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantización | no disponible (distribución en ONNX) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) con normalizador de observaciones integrado; manifiesto en `manifest.json` (schema 2) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red (número de capas, tipo de capas, función de activación ni tamaño). Se sabe que el modelo es una política entrenada con aprendizaje por refuerzo en el repositorio `pollen-robotics/microduck_rl`, rama `main`, commit `5cee942d8`. La interfaz de la política está definida por su espacio de observación de 61 dimensiones y su espacio de acción de 14 dimensiones, operando a 50 Hz.

Un detalle técnico destacable es que el normalizador de observaciones está embebido dentro de `policy.onnx`, por lo que la política acepta observaciones sin normalizar directamente desde el robot. El artefacto se acompaña de un `manifest.json` que sigue el schema 2 del manifiesto de políticas de microduck, definido en `docs/policy-manifest.md` del repositorio del daemon. No se dispone de información sobre el algoritmo RL empleado, el número de pasos de entrenamiento, la composición del dataset ni el uso de técnicas como domain randomization.

## Capacidades

- Generación de una marcha perpetua para el robot bípedo microduck, ejecutada de forma continua hasta recibir una orden de parada.
- Control en bucle cerrado a 50 Hz con observaciones de 61 dimensiones y 14 acciones.
- Consumo de observaciones en bruto gracias al normalizador integrado en el ONNX.
- Carga dinámica en una ranura de política del robot mediante `robotctl policy load <slot> mrharm/gyrogearloose-v2`.
- Compatibilidad con el manifiesto de políticas schema 2 del daemon de microduck.
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingües, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Locomoción autónoma de microduck en demostraciones: la política se carga en una ranura y ejecuta una marcha continua, adecuada para exhibiciones donde se requiere que el robot camine sin intervención durante periodos prolongados.
- Investigación en aprendizaje por refuerzo para robótica: sirve como política de referencia entrenada con el repositorio microduck_rl, útil para comparar curvas de recompensa y políticas alternativas en el mismo entorno simulado.
- Validación de pipelines de despliegue sim-a-real: al distribuirse como ONNX con normalizador integrado, permite verificar el flujo completo desde el entrenamiento hasta la ejecución en el daemon del robot sin código de preprocesado adicional.
- Pruebas de integración del daemon robotctl: el manifiesto schema 2 y la carga por ranura convierten al modelo en un artefacto de prueba para validar la gestión de políticas del daemon.
- Benchmarking de control a 50 Hz en hardware embebido: la política permite medir latencia de inferencia ONNX y estabilidad de la marcha en el robot real, dado su reducido tamaño de artefacto.
- Educación y prototipado en robótica de bajo coste: el flujo de carga por línea de comandos y la naturaleza perpetua de la marcha facilitan talleres y prácticas donde el objetivo es observar locomoción RL sin entrenar desde cero.
- Base para ajuste fino o destilación: al estar asociada a un repositorio de entrenamiento público, puede emplearse como punto de partida para políticas derivadas con objetivos de marcha distintos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.0 GB, lo que indica un artefacto de tamaño mínimo compatible con ejecución en CPU.
- GPU recomendadas: no disponible; por la naturaleza de política de control a 50 Hz y formato ONNX, no se requiere GPU dedicada.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo e incluso en CPU embebida, aunque no hay datos oficiales que lo confirmen.
- Opciones de despliegue: ONNX Runtime sobre el daemon de microduck mediante `robotctl policy load`; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; la frecuencia de control objetivo es de 50 Hz (periodo de 20 ms), pero no se publican mediciones reales.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gyrogearloose-v2 | no disponible | no aplica | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| Alternativas de políticas RL para microduck | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se especifica licencia, por lo que el uso comercial y la redistribución quedan sin marco legal explícito.
- El repositorio figura con 0.0 GB de tamaño y 0 descargas; conviene verificar que `policy.onnx` y `manifest.json` estén realmente presentes antes de desplegar.
- La política está entrenada específicamente para microduck (61 observaciones, 14 acciones, 50 Hz); no es transferible a otras plataformas sin reentrenamiento.
- Al ser una marcha perpetua, no se documentan mecanismos de parada segura, recuperación de caídas ni transiciones entre marchas.
- No hay información sobre sesgos, robustez ante perturbaciones, dominio de entrenamiento (simulación pura o sim-a-real) ni evaluación en hardware.
- La ausencia de benchmarks impide comparar su rendimiento con otras políticas del mismo robot.
- El commit de entrenamiento (`5cee942d8`) y la rama (`main`) se citan sin fecha ni versión de dependencias, lo que dificulta la reproducibilidad exacta.
- No se documentan requisitos de versión del daemon ni del schema 2 del manifiesto más allá de la referencia a `docs/policy-manifest.md`.

## Enlaces

- Hugging Face: https://huggingface.co/mrharm/gyrogearloose-v2
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `main`, commit `5cee942d8`); no se proporciona URL directa en la información disponible.
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon de microduck; no se proporciona URL directa en la información disponible.
