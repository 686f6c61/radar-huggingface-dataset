# DenRakEiw/microduck-songkran-duck-tug15

## Resumen

microduck-songkran-duck-tug15 es una política de control entrenada mediante aprendizaje por refuerzo para el robot bípedo microduck de Pollen Robotics. El modelo resuelve una tarea concreta de robótica: el juego del tira y afloja (Tug of War), en el que el robot debe mantener el equilibrio, tirar de un oponente y evitar caer a una fosa. Se distribuye como un archivo ONNX con el normalizador de observaciones integrado, listo para cargarse en un slot de política del daemon `robotctl`.

La política opera a 50 Hz con 61 dimensiones de observación y 14 acciones, y está diseñada como política perpetua: se ejecuta de forma continua hasta que se le indique lo contrario. Es relevante ahora porque forma parte del ecosistema de retos comunitarios de microduck (`microduck-challenges`), donde distintas políticas compiten entre sí como sparrings, lo que permite evaluar y comparar controladores entrenados con RL en un entorno físico reproducible.

El modelo se entrenó con PPO sobre el entorno `Mjlab-TugOfWar-MicroDuck` (base `mjlab-microduck 0.1.0`), con 2048 entornos paralelos, 1500 iteraciones máximas y semilla 71, partiendo de un checkpoint previo (`model_19600.pt`) y con un currículo de recompensas y oponentes. No se dispone de información sobre licencia, idiomas ni benchmarks publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política neuronal para control robótico (arquitectura interna no disponible); inferencia vía ONNX |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de control; ventana de observación de 61 dimensiones a 50 Hz) |
| Tipos de cuantización | no disponible (exportado en ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (schema 2 de microduck policy manifest) |

## Arquitectura y entrenamiento

El modelo es una política de control entrenada con aprendizaje por refuerzo (el autor menciona PPO implícitamente en el comando de entrenamiento, con `agent.algorithm.entropy-coef` y `agent.max-iterations`). La tarea es `Mjlab-TugOfWar-MicroDuck` del repositorio `pollen-robotics/microduck-challenges`, rama `denrakeiw-070`, commit `6c0b5d452`, checkpoint `20900`, semilla `71`, sobre la base `mjlab-microduck 0.1.0 @ 1efd853be`. El entrenamiento se inició el 2026-12-10 y se exportó desde un checkout con cambios sin commitear.

El entrenamiento empleó 2048 entornos paralelos, un máximo de 1500 iteraciones, currículo de recompensas (pesos de `action-rate-weight`, `head-pose-bias-weight`, `com-range`, `head-com-range`), recompensas específicas de la tarea (`pit-margin-reward`, `marker-verdict`, `settle-gap`, `back-pull`, `track-linear-velocity`, `heading-hold`, `exploded-out`) y un conjunto de oponentes de sparring en ONNX con pesos de mezcla (por ejemplo, `titan-v1` con 0.38 y `reference` con 0.2). El autor advierte que el entrenamiento no es bit-reproducible entre máquinas: misma semilla y mismo código producen una política comparable, no los mismos pesos.

## Capacidades

- Control robótico continuo a 50 Hz para el robot microduck (61-D observación, 14 acciones).
- Ejecución de una política perpetua: se mantiene activa hasta que se detiene explícitamente.
- Normalización de observaciones integrada en `policy.onnx` (se alimentan observaciones en bruto).
- Comportamiento de tarea específica: tira y afloja (Tug of War), con equilibrio, tracción y evitación de la fosa.
- Carga mediante el daemon `robotctl policy load <slot> DenRakEiw/microduck-songkran-duck-tug15`.
- Compatibilidad con el manifiesto de políticas microduck schema 2.
- No es un modelo de lenguaje: no ofrece generación de texto, razonamiento, código, visión ni tool calling.

## Casos de uso

- Competición de tira y afloja en microduck: cargar la política en un slot del daemon y enfrentarla a otras políticas del reto para evaluar su rendimiento en combate real.
- Sparring para entrenamiento de otras políticas: usar este ONNX como oponente en el entorno `Mjlab-TugOfWar-MicroDuck` (el propio autor lo hace con pesos de mezcla) para generar currículos de entrenamiento más robustos.
- Demostración de control RL en robótica educativa: ejecutar la política en un microduck físico para ilustrar cómo una política entrenada en simulación se despliega en hardware real mediante ONNX.
- Benchmarking de políticas comunitarias: comparar esta política con otras del repositorio `microduck-challenges` bajo las mismas condiciones de escena y oponentes.
- Investigación en sim-to-real: analizar la transferencia de una política entrenada con 2048 entornos paralelos a un robot bípedo de bajo coste.
- Desarrollo de daemons y herramientas de despliegue: validar la carga de manifiestos schema 2 y la integración de normalizadores embebidos en ONNX en el pipeline `robotctl`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0.0 GB y el modelo se distribuye como ONNX, por lo que probablemente es muy ligero, pero no se confirma.
- GPU recomendadas: no disponible; al ser una política de control a 50 Hz con observaciones de 61 dimensiones, es plausible que funcione en CPU, pero no se especifica.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: daemon `robotctl` (carga en slot de política) y runtime ONNX; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles; la política está diseñada para ejecutarse a 50 Hz.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos comparables de la misma categoría (políticas RL para microduck) con datos de parámetros, contexto o rendimiento. El repositorio `microduck-challenges` menciona oponentes de sparring (`titan-v1`, `reference`, `c5-rumezhak`, `c5-suraj-phanindra`, `c5-GinDuck`, `c5-jrubiosainz`, `c5-SSH111111`, `c5-lphatnguyen`, `c5-nootxlm`), pero no se aportan sus especificaciones ni resultados.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido.
- Tarea muy específica: la política está entrenada exclusivamente para `Mjlab-TugOfWar-MicroDuck`; no se garantiza su comportamiento en otras tareas o escenas.
- Reproducibilidad limitada: el autor indica que el entrenamiento RL en GPU no es bit-reproducible entre máquinas; misma semilla y código producen pesos distintos.
- Exportada desde un checkout con cambios sin commitear: puede haber diferencias entre el código publicado y el usado realmente en el entrenamiento.
- Sin benchmarks ni métricas de rendimiento publicadas: no hay evidencia cuantitativa de éxito en combate real.
- Dependencia del hardware y del daemon `robotctl`: requiere el ecosistema microduck y el formato de manifiesto schema 2.
- Sin información sobre sesgos, alucinación o idiomas: no aplica al ser un modelo de control, pero tampoco se documenta nada al respecto.
- El modelo no es un LLM: no debe evaluarse con criterios de modelos de lenguaje (contexto, idiomas, tool calling).

## Enlaces

- Hugging Face: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug15
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos microduck: https://github.com/pollen-robotics/microduck-challenges
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon (no se proporciona URL directa)
