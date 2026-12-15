# herbertyfreire/microduck-sprint-2m

## Resumen

microduck-sprint-2m es una política de control entrenada mediante aprendizaje por refuerzo (RL) para el robot cuadrúpedo microduck de Pollen Robotics. No es un modelo de lenguaje, sino un agente de control motor que recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, pensado para ejecutar una marcha («sprint») de forma perpetua hasta que se le indique lo contrario. Se carga en una ranura («policy slot») del daemon del robot mediante el comando `robotctl policy load`.

El modelo se exporta en formato ONNX con el normalizador de observaciones integrado en `policy.onnx`, de modo que el consumidor solo debe alimentar observaciones en bruto. Se distribuye junto con un `manifest.json` conforme al esquema 2 del manifiesto de políticas de microduck, y se entrenó con el framework mjlab-microduck 0.1.0 sobre el repositorio microduck-challenges (commit `e042d4a56`, checkpoint 1750, semilla 2).

Es relevante como ejemplo de política RL reproducible y desplegable directamente en hardware robótico de bajo coste, con un pipeline de entrenamiento documentado (4096 entornos paralelos, 800 iteraciones máximas) y un formato de artefacto ligero (repo de 0.0 GB) listo para cargarse en el robot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control entrenada con RL (no disponible el detalle de la red; artefacto exportado a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (formato ONNX) |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (schema 2) |

## Arquitectura y entrenamiento

El modelo es una política de control para robótica entrenada con aprendizaje por refuerzo en simulación mediante el framework mjlab-microduck (versión 0.1.0, commit `1efd853be`). La interfaz de entrada/salida está fijada por el robot: 61 dimensiones de observación y 14 acciones emitidas a 50 Hz. El normalizador de observaciones está embebido en el propio `policy.onnx`, por lo que la política consume observaciones sin preprocesado adicional. La arquitectura interna de la red (capas, número de parámetros) no se detalla en la información disponible.

El entrenamiento se ejecutó en el repositorio microduck-challenges (rama `main`, commit `e042d4a56`) con la tarea `Mjlab-Sprint2m-MicroDuck`, semilla 2, checkpoint 1750 y un máximo de 800 iteraciones del agente con 4096 entornos paralelos. El comando de reproducción documentado reanuda desde el checkpoint `model_1250.pt` de una ejecución previa (`.*_colab`). El autor advierte explícitamente de que el entrenamiento RL en GPU no es bit-reproducible entre máquinas: repetir el proceso con el mismo código, `uv.lock`, comando y semilla produce una política comparable, no los mismos pesos.

## Capacidades

- Control motor de marcha («sprint») para el robot cuadrúpedo microduck.
- Política perpetua: ejecuta la marcha de forma continua hasta recibir una orden de parada o cambio.
- Interfaz de 61 observaciones y 14 acciones a 50 Hz.
- Normalización de observaciones integrada en el modelo ONNX (acepta observaciones en bruto).
- Carga directa en una ranura de política del daemon del robot mediante `robotctl policy load`.
- Compatible con el manifiesto de políticas de microduck (schema 2).
- No dispone de capacidades de generación de texto, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Locomoción autónoma del microduck: cargar la política en una ranura con `robotctl policy load <slot> herbertyfreire/microduck-sprint-2m` para que el robot camine de forma continua en tareas de desplazamiento básico.
- Demostraciones de robótica educativa: el artefacto ONNX y el comando de carga permiten mostrar en talleres cómo una política RL entrenada en simulación se ejecuta en hardware real sin reentrenamiento.
- Investigación en RL para locomoción: sirve como política base o punto de partida para comparar marchas, ya que el pipeline de entrenamiento (mjlab-microduck, microduck-challenges) está documentado y es reproducible.
- Integración en el daemon de microduck: el `manifest.json` conforme al schema 2 permite que el daemon descubra y gestione la política como cualquier otra ranura del robot.
- Benchmarking de políticas de marcha: al ser una política perpetua con interfaz fija (61-D / 14 acciones / 50 Hz), puede compararse con otras políticas cargadas en las mismas ranuras bajo condiciones idénticas.
- Prototipado de comportamientos compuestos: combinar esta marcha con otras políticas o capas de control de alto nivel que decidan cuándo activarla o sustituirla en la ranura correspondiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo ocupa 0.0 GB y el artefacto es un ONNX, por lo que la inferencia es ligera y se ejecuta en el propio robot.
- GPU recomendadas: no aplica para inferencia (el modelo corre en el hardware del microduck); para reentrenar, el autor usó 4096 entornos paralelos en GPU, sin especificar el modelo de GPU.
- Cabe en consumer GPU: sí para inferencia (ONNX de tamaño despreciable); el entrenamiento requiere GPU, sin datos concretos de VRAM.
- Opciones de despliegue: runtime ONNX en el daemon de microduck mediante `robotctl policy load`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a una política de control).
- Latencia y throughput: la política opera a 50 Hz según la especificación de la interfaz; no se publican cifras de latencia adicionales.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otras políticas de microduck ni modelos comparables con datos de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de usarlo en producción.
- El entrenamiento RL en GPU no es bit-reproducible: repetir el pipeline produce pesos distintos, aunque comparables.
- El modelo está acoplado a la interfaz exacta del microduck (61 observaciones, 14 acciones, 50 Hz); no es reutilizable en otros robots sin reentrenamiento.
- No hay benchmarks publicados que respalden el rendimiento de la marcha en hardware real (estabilidad, velocidad, consumo).
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria conocida.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma porque no es un modelo lingüístico; los riesgos relevantes son de seguridad física del robot (caídas, marcha inestable) y deben evaluarse en entorno controlado.
- El repo se creó y actualizó en diciembre de 2026 según los metadatos; verificar la vigencia de la versión del daemon y del manifiesto schema 2 antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/herbertyfreire/microduck-sprint-2m
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Documentación del manifiesto de políticas (referenciada en la model card): `docs/policy-manifest.md` en el repositorio del daemon (no se proporciona URL directa)
