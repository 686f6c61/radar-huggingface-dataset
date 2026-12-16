# Clevin10/microduck-speed-bonus-x2

## Resumen

`Clevin10/microduck-speed-bonus-x2` es una política de control entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo microduck de Pollen Robotics. No es un modelo de lenguaje, sino un controlador neuronal que mapea observaciones de 61 dimensiones en 14 acciones motoras a 50 Hz, exportado en formato ONNX y empaquetado con la librería `microduck` para su carga directa en un slot de política del daemon `robotctl`.

La política se entrenó con el framework `mjlab` (versión 0.1.0) sobre la tarea `Mjlab-Sprint2m-MicroDuck`, en la que el agente aprende una marcha de sprint continua con una recompensa duplicada por velocidad ("speed-bonus-x2"). El checkpoint publicado corresponde a la iteración 2500 de un entrenamiento con 3072 entornos paralelos y semilla 1, y se describe como una política "perpetual": genera una marcha que se mantiene indefinidamente hasta que se le indica lo contrario.

Su relevancia es acotada pero concreta: sirve como referencia reproducible de una política de locomoción para microduck, con el normalizador de observaciones embebido en el propio `policy.onnx`, lo que permite alimentar observaciones en bruto sin preprocesado adicional. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y un tamaño de 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control robótico (arquitectura interna no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (exportado en ONNX; cuantizaciones no documentadas) |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (schema 2 del manifiesto de políticas microduck) |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Frecuencia de control | 50 Hz |
| Tarea de entrenamiento | `Mjlab-Sprint2m-MicroDuck` |
| Checkpoint | 2500 |
| Semilla | 1 |
| Entornos paralelos | 3072 |
| Iteraciones maximas | 3000 |
| Framework de entrenamiento | mjlab-microduck 0.1.0 @ 1efd853be |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red (capas, activaciones, tamaño de las capas ocultas). Lo que sí se documenta es el pipeline de entrenamiento: aprendizaje por refuerzo con `mjlab` sobre la tarea `Mjlab-Sprint2m-MicroDuck`, ejecutada desde el repositorio `pollen-robotics/microduck-challenges` en la rama `main`, commit `01771e6ce`. El entrenamiento se lanzó el 2026-12-15T23:31:19Z con 3072 entornos simulados en paralelo, un máximo de 3000 iteraciones y semilla 1, y el checkpoint publicado es el 2500.

El autor advierte explícitamente que el entrenamiento no es bit-reproducible entre máquinas: repetir el mismo comando con el mismo `uv.lock` y la misma semilla produce una política comparable, no pesos idénticos. El normalizador de observaciones está integrado en `policy.onnx`, de modo que la política consume observaciones sin normalizar directamente. El nombre "speed-bonus-x2" sugiere una variante de la recompensa de velocidad duplicada respecto a la configuración base de la tarea, aunque la model card no detalla la función de recompensa.

## Capacidades

- Generación de una marcha de locomoción continua ("perpetual") para el robot microduck, mantenida hasta recibir una orden de parada.
- Control en bucle cerrado a 50 Hz a partir de observaciones de 61 dimensiones y salida de 14 acciones.
- Normalización de observaciones embebida en el modelo ONNX, sin necesidad de preprocesado externo.
- Carga directa en un slot de política del daemon mediante `robotctl policy load <slot> Clevin10/microduck-speed-bonus-x2`.
- Compatibilidad con el esquema 2 del manifiesto de políticas de microduck (`docs/policy-manifest.md`).
- No dispone de capacidades de lenguaje, visión, tool calling, agentes ni razonamiento multi-paso: es exclusivamente un controlador motor.

## Casos de uso

- Locomoción básica en microduck: cargar la política en un slot con `robotctl` para que el robot ejecute una marcha de sprint continua en pruebas de laboratorio o demostraciones.
- Benchmark de referencia para tareas de sprint: al estar entrenada sobre `Mjlab-Sprint2m-MicroDuck` con checkpoint y semilla documentados, sirve como línea base para comparar políticas propias entrenadas en la misma tarea.
- Evaluación de recompensas de velocidad: la variante "speed-bonus-x2" permite estudiar el efecto de duplicar el bonus de velocidad sobre la marcha resultante frente a configuraciones base.
- Integración en pipelines de simulación: el formato ONNX y el normalizador embebido facilitan ejecutar la política en un simulador o en el daemon sin dependencias de preprocesado.
- Reproducción de experimentos de RL: el comando de entrenamiento documentado (commit, `uv.lock`, semilla, 3072 entornos) permite regenerar políticas comparables para validar metodología.
- Pruebas de despliegue en robot real: el manifiesto schema 2 y la carga por slot permiten verificar el flujo completo de despliegue de políticas en el daemon de microduck.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de recompensa, velocidad alcanzada, estabilidad de la marcha ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y la política es una red pequeña de control (61 entradas, 14 salidas), por lo que previsiblemente cabe en cualquier dispositivo con CPU, pero no se documentan requisitos.
- GPU recomendadas: no disponible para inferencia. Para reentrenar, la model card indica que se usó RL con GPU (3072 entornos paralelos), sin especificar el modelo de GPU.
- Cabe en GPU consumer: previsiblemente sí dada la naturaleza de la política, aunque no está confirmado en la documentación.
- Opciones de despliegue: runtime `microduck` mediante `robotctl policy load <slot> Clevin10/microduck-speed-bonus-x2`; el artefacto `policy.onnx` puede ejecutarse con cualquier runtime ONNX.
- Latencia y throughput estimados: no disponible; el único dato temporal es la frecuencia de control de 50 Hz (periodo de 20 ms).

## Comparativa con modelos similares

No se dispone de información sobre otras políticas publicadas para microduck en la documentación proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia cualitativa, esta política se distingue por estar entrenada específicamente para la tarea de sprint (`Mjlab-Sprint2m-MicroDuck`) con bonus de velocidad duplicado, mientras que otras políticas del ecosistema microduck podrían cubrir tareas distintas; no hay datos para contrastar parámetros, rendimiento ni licencia.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clevin10/microduck-speed-bonus-x2 | no disponible | no aplica | no disponible | no disponible | Hugging Face (0 descargas) |
| Otras políticas microduck | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia no está especificada: no se puede confirmar si el uso comercial está permitido.
- No hay métricas publicadas de rendimiento, estabilidad ni velocidad alcanzada; no se puede evaluar su calidad sin ejecutarla.
- El entrenamiento no es bit-reproducible: los pesos publicados no pueden regenerarse exactamente, solo políticas comparables.
- Es una política específica para la tarea de sprint en microduck; no se documenta su comportamiento en otras tareas, terrenos o perturbaciones.
- Al ser un modelo de control y no de lenguaje, no tiene capacidades de razonamiento, generación de texto ni multilingüismo; cualquier expectativa en ese sentido es inaplicable.
- El repositorio tiene 0 descargas y 0 likes y fue creado y actualizado en la misma fecha (2026-12-16), sin historial de validación por la comunidad.
- La arquitectura interna y el número de parámetros no están documentados, lo que limita el análisis técnico y la estimación de recursos.
- Riesgo de alucinación: no aplica en el sentido habitual; el riesgo relevante es que la política genere acciones inestables fuera de las condiciones de entrenamiento, algo no cuantificado en la documentación.

## Enlaces

- Hugging Face: https://huggingface.co/Clevin10/microduck-speed-bonus-x2
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon (ruta citada en la model card, sin URL directa disponible)
