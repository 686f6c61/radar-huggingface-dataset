# DenRakEiw/microduck-songkran-duck-tug14

## Resumen

`DenRakEiw/microduck-songkran-duck-tug14` es una política de control entrenada mediante aprendizaje por refuerzo para el robot bípedo microduck de Pollen Robotics. No es un modelo de lenguaje: se trata de un controlador que recibe una observación de 61 dimensiones y emite 14 acciones a 50 Hz, pensado para ejecutarse de forma perpetua en el robot hasta que se le indique lo contrario.

El modelo se ha entrenado sobre la tarea `Mjlab-TugOfWar-MicroDuck` del repositorio `microduck-challenges`, un entorno de simulación de un juego de tirar de la cuerda entre dos políticas. Se exporta en formato ONNX con el normalizador de observaciones ya integrado en el propio fichero, de modo que el robot puede alimentarlo directamente con observaciones en bruto.

Su relevancia es acotada pero clara: forma parte de una familia de políticas comunitarias para un robot de bajo coste, con un flujo de despliegue muy simple (`robotctl policy load`) y una receta de entrenamiento reproducible (misma semilla, mismo `uv.lock`, mismos hiperparámetros), lo que facilita experimentar con control robótico sin infraestructura propietaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control entrenada con aprendizaje por refuerzo (algoritmo no especificado en la model card); se distribuye como grafo ONNX |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica; ventana de observación de 61 dimensiones por paso, a 50 Hz |
| Tipos de cuantizacion | No disponible (exportación ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | No aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) y manifiesto `manifest.json` conforme al esquema 2 del manifiesto de políticas de microduck |

## Arquitectura y entrenamiento

La model card no describe la topología de la red (número de capas, anchura, tipo de capa). Lo que sí se documenta es la interfaz: 61 dimensiones de observación de entrada, 14 acciones de salida y una frecuencia de control de 50 Hz. El normalizador de observaciones está embebido en `policy.onnx`, por lo que la política consume observaciones sin preprocesado externo.

El entrenamiento se realizó con `mjlab-microduck 0.1.0` (commit `1efd853be`), sobre la tarea `Mjlab-TugOfWar-MicroDuck`, rama `denrakeiw-070`, commit `6c0b5d452`, semilla 111 y checkpoint 23600, iniciado el 2026-12-15. La receta de reproducción usa 2048 entornos paralelos, un máximo de 1500 iteraciones del agente, `entropy-coef` entre 0.001 y 0.003, y un currículo de recompensas que incluye `pit-margin-reward` (peso 2.0), `marker-verdict` (50.0), `settle-gap` (10.0), `back-pull` (2.0), `track-linear-velocity` (1.0), `head-pose-tracking` (0.8), `heading-hold` (0.4) y `exploded-out` (-100.0), además de currículos de rango de centro de masas y de sesgo de pose de cabeza. El entrenamiento parte de un checkpoint anterior (`tw98-w1`, `model_22400.pt`) y emplea un conjunto de políticas oponentes en modo sparring con pesos ponderados. El autor advierte de que el entrenamiento se exportó desde un checkout con cambios sin confirmar y que el RL en GPU no es reproducible bit a bit: repetir la receta da una política comparable, no los mismos pesos.

## Capacidades

- Control locomotor de un robot bípedo microduck: genera una marcha perpetua hasta recibir una orden de parada.
- Ejecución de la tarea de tirar de la cuerda (`TugOfWar`) contra una política oponente, con recompensas específicas de empuje, tracción y control de marcador.
- Interfaz de observación de 61 dimensiones y 14 acciones a 50 Hz, con normalización integrada en el ONNX.
- Carga directa en el robot mediante `robotctl policy load <slot> <repo>`, sin pipeline de preprocesado adicional.
- Compatible con el esquema 2 de manifiesto de políticas de microduck (`docs/policy-manifest.md` del repositorio del daemon).
- No dispone de generación de texto, razonamiento, código, visión, tool calling, capacidades multilingües ni modo de pensamiento: es exclusivamente un controlador motor.

## Casos de uso

- Demostración de tirar de la cuerda con dos microduck: la política se carga en un slot y actúa como oponente o como controlador del robot propio, aprovechando que el entorno de entrenamiento replica exactamente esa tarea.
- Banco de pruebas de políticas comunitarias: sirve como referencia sparring para comparar otras políticas de la misma familia, tal como se hace en la receta con los pesos de oponentes.
- Validación de la cadena de despliegue `robotctl`: útil para verificar que el manifiesto, el slot y la carga de ONNX funcionan de extremo a extremo antes de desplegar políticas propias.
- Punto de partida para ajuste fino: el checkpoint y la receta publicada permiten reanudar el entrenamiento con nuevos pesos de recompensa o nuevos oponentes.
- Investigación en control con RL sim-a-real: la política se entrenó en simulación con 2048 entornos y se ejecuta en hardware real a 50 Hz, lo que permite estudiar la brecha sim-real en un robot de bajo coste.
- Docencia y divulgación en robótica: el flujo completo (clonar, `uv sync`, `uv run train`, exportar ONNX, cargar en el robot) es reproducible con una sola semilla y un `uv.lock` fijado.
- Evaluación comparativa de marchas: al ser una política perpetua, permite medir estabilidad, consumo y velocidad de desplazamiento frente a otras políticas cargadas en el mismo robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de recompensa, tasa de éxito ni comparaciones numéricas con otras políticas.

## Requisitos de hardware

- El modelo es un grafo ONNX de política de control con 61 entradas y 14 salidas; el tamaño del repositorio figura como 0.0 GB, por lo que la huella en disco es mínima.
- VRAM estimada para inferencia: no disponible. Por la naturaleza de la tarea (control a 50 Hz), la inferencia está pensada para ejecutarse en la CPU del propio robot o en un equipo de gama baja, no en GPU de datacenter.
- GPU recomendadas: no aplica para inferencia; para reentrenar, la receta usa RL en GPU con 2048 entornos paralelos, sin especificar modelo de GPU.
- Cabe en cualquier GPU consumer e, incluso, en CPU; no se documentan requisitos mínimos.
- Opciones de despliegue: `robotctl policy load <slot> DenRakEiw/microduck-songkran-duck-tug14` en el robot; el artefacto es `policy.onnx` acompañado de `manifest.json` (esquema 2). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible; la única referencia temporal es la frecuencia de control de 50 Hz (20 ms por paso).

## Comparativa con modelos similares

| Modelo | Tipo | Entrada / salida | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `DenRakEiw/microduck-songkran-duck-tug14` | Política RL para microduck (ONNX) | 61-D / 14 acciones | 50 Hz | No disponible | Hugging Face |
| Políticas sparring citadas en la receta (`titan-v1`, `tw98-w1`, `tw80-u2`, `c7-gin7`, `c7-jrd-a`, `c7-jrd-b`, `c7-jrrocm`, `c7-rum7`, `c6-GinDuck`, `super-v11x`, `c5-rumezhak`, `c5-jrubiosainz`, `c5-SSH111111`, `c5-lphatnguyen`) | Políticas RL para microduck (ONNX) | No disponible | No disponible | No disponible | Referenciadas en la receta de entrenamiento; no se enlazan en la model card |
| Otras políticas de la familia microduck | Políticas RL para microduck | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de parámetros, contexto ni rendimiento de las alternativas, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- La licencia no está declarada en la model card ni en los metadatos de Hugging Face; no se puede asumir uso comercial sin consultar al autor.
- El entrenamiento se exportó desde un checkout con cambios sin confirmar, lo que reduce la trazabilidad exacta de los pesos publicados.
- El RL en GPU no es reproducible bit a bit: la receta produce una política comparable, no idéntica.
- La política está especializada en la tarea `TugOfWar` y en el robot microduck; no se documenta su comportamiento fuera de ese entorno ni su robustez ante perturbaciones no vistas en simulación.
- No se documenta la topología de la red ni el número de parámetros, lo que dificulta auditar el modelo o estimar su coste computacional.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma porque el modelo no procesa lenguaje; los riesgos relevantes son de seguridad física en el robot (caídas, empujes) y deben gestionarse con los límites del daemon `robotctl`.
- El autor no publica métricas de rendimiento ni tasas de éxito, por lo que no hay evidencia cuantitativa de calidad más allá de la receta de entrenamiento.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Rama de entrenamiento: `denrakeiw-070`, commit `6c0b5d452` en `microduck-challenges`
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon (no se proporciona URL directa)
