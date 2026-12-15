# Clevin10/microduck-mov0

## Resumen

`Clevin10/microduck-mov0` es una política de control entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo microduck de Pollen Robotics. No es un modelo de lenguaje: se trata de un artefacto de robótica que mapea observaciones de 61 dimensiones a 14 acciones discretas/continuas a 50 Hz, pensado para ejecutarse en un bucle de control en tiempo real sobre el robot físico o en simulación.

La política se exporta en formato ONNX (`policy.onnx`) con el normalizador de observaciones integrado en el propio grafo, de modo que el consumidor puede alimentar observaciones en bruto. Se acompaña de un `manifest.json` conforme al esquema 2 del manifiesto de políticas de microduck, lo que permite cargarla directamente en un slot de política del daemon `robotctl`.

Su relevancia es acotada pero concreta: forma parte de los retos de entrenamiento `microduck-challenges` de Pollen Robotics y sirve como ejemplo reproducible de un pipeline de RL (mjlab) para generar marchas ("gaits") perpetuas que corren hasta que se les indica lo contrario. El repositorio ocupa 0.0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control entrenada por RL (red neuronal exportada a ONNX); arquitectura interna de la red no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2) |

## Arquitectura y entrenamiento

La política se entrenó con el framework `mjlab` (base `mjlab-microduck 0.1.0 @ 1efd853be`) sobre la tarea `Mjlab-Sprint2m-MicroDuck`, dentro del repositorio `pollen-robotics/microduck-challenges` (rama `main`, commit `421b43e93`). El entrenamiento se ejecutó con 3072 entornos paralelos, un máximo de 3000 iteraciones del agente, semilla 1 y registro en TensorBoard bajo el nombre de ejecución `mov0`. El checkpoint publicado corresponde a la iteración 1000.

La interfaz de la política es fija: 61 dimensiones de observación como entrada y 14 acciones como salida, a una frecuencia de control de 50 Hz. El normalizador de observaciones está embebido en `policy.onnx`, por lo que no es necesario preprocesar las observaciones antes de la inferencia. La model card advierte explícitamente de que el entrenamiento con RL sobre GPU no es reproducible bit a bit entre máquinas: repetir el comando con la misma semilla produce una política comparable, no los mismos pesos.

## Capacidades

- Generación de una marcha ("gait") perpetua para el robot microduck: la política corre de forma continua hasta que se le ordena detenerse.
- Control locomotor a 50 Hz con 14 acciones de salida a partir de 61 observaciones.
- Carga directa en un slot de política del daemon mediante `robotctl policy load <slot> Clevin10/microduck-mov0`.
- Inferencia en formato ONNX con normalización de observaciones integrada en el grafo.
- Compatibilidad con el esquema 2 del manifiesto de políticas de microduck (`docs/policy-manifest.md` en el repositorio del daemon).
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: es una política de control, no un modelo generativo.

## Casos de uso

- Locomoción por defecto en el robot microduck: cargar la política en un slot con `robotctl policy load` para disponer de una marcha continua sin necesidad de entrenar una política propia.
- Punto de partida para experimentos de RL en robótica: usar el pipeline `microduck-challenges` con la tarea `Mjlab-Sprint2m-MicroDuck` como línea base reproducible (mismos entornos, iteraciones y semilla) para comparar variantes de recompensa o de escena.
- Validación de la cadena de despliegue: comprobar que el daemon `robotctl`, el manifiesto esquema 2 y el runtime ONNX funcionan de extremo a extremo antes de desplegar políticas propias.
- Benchmark interno de rendimiento de inferencia: medir latencia de `policy.onnx` a 50 Hz en el hardware objetivo del robot para fijar presupuestos de cómputo.
- Docencia y formación en RL aplicado a robótica: ejemplo completo y de bajo coste (repositorio de 0.0 GB) que cubre entrenamiento, exportación a ONNX y despliegue en un robot real.
- Base para ajuste fino o destilación: partir del checkpoint 1000 como inicialización para tareas derivadas de locomoción en el mismo robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0.0 GB, lo que sugiere un modelo muy pequeño, pero no se publican parámetros ni huella de memoria.
- GPU recomendadas: no disponible. Al ser una política de control a 50 Hz con 61 entradas y 14 salidas, es previsible que pueda ejecutarse en CPU, pero no hay datos confirmados en la información proporcionada.
- Cabe en GPU de consumo: no disponible (no confirmado).
- Opciones de despliegue: runtime ONNX dentro del daemon de microduck, cargado vía `robotctl policy load <slot> Clevin10/microduck-mov0`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput estimados: no disponible; el único dato temporal es la frecuencia de control de 50 Hz (20 ms por paso).

## Comparativa con modelos similares

No se dispone de información sobre políticas comparables en la documentación proporcionada. La única referencia del mismo ecosistema es la tarea `Mjlab-Sprint2m-MicroDuck` del repositorio `microduck-challenges`, que actúa como origen del entrenamiento y no como modelo alternativo.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clevin10/microduck-mov0 | no disponible | no aplica | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no especificada: no hay información sobre condiciones de uso comercial o redistribución; conviene contactar con el autor antes de cualquier uso en producción.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no aplica (no es un modelo de lenguaje), pero sí existe riesgo de fallo de la política fuera de la distribución de entrenamiento, que no está documentada.
- La política está acoplada a una interfaz concreta (61 observaciones, 14 acciones, 50 Hz) y al robot microduck; no es transferible a otras plataformas sin reentrenamiento.
- El normalizador está embebido en `policy.onnx`: alimentar observaciones ya normalizadas produciría un comportamiento incorrecto.
- El entrenamiento con RL en GPU no es reproducible bit a bit; los pesos publicados no se pueden regenerar exactamente.
- El checkpoint publicado corresponde a la iteración 1000 de un máximo de 3000, por lo que no se garantiza convergencia completa de la tarea.
- El repositorio no registra descargas ni likes, y la fecha de creación indicada (2026-12-15) es posterior a la fecha habitual de consulta; verificar la vigencia de los enlaces antes de citarlos.
- No se documentan métricas de éxito de la marcha (velocidad, estabilidad, consumo) en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Clevin10/microduck-mov0
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos de entrenamiento: https://github.com/pollen-robotics/microduck-challenges
