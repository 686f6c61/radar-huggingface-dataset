# GinDuck/microduck-gin-sock-b02

## Resumen

`GinDuck/microduck-gin-sock-b02` ("QuackPack Sock b02") es una política de control por refuerzo para el robot microduck de Pollen Robotics. Se distribuye en formato ONNX y se carga en el daemon `robotctl` como una política perpetua que se ejecuta de forma continua a 50 Hz, con 61 dimensiones de observación y 14 acciones.

El modelo no es un LLM ni un sistema multimodal: es un controlador de locomoción entrenado mediante aprendizaje por refuerzo. Según la model card, reproduce la política de jrubiosainz `sock-heist-relay127-remix` y añade una búsqueda propia de GinDuck que acelera el arranque en 5 ms. Un detalle relevante es que el repositorio ocupa 0,0 GB, lo que sugiere un fichero de política muy pequeño; no obstante, no se publcia el recuento de parámetros.

Es relevante ahora por su función operativa: permite desplegar un gait perpetuo en el microduck sin reentrenar y con la normalización de observaciones integrada en el propio `policy.onnx`. La model card deja restringido su uso a simulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de aprendizaje por refuerzo; estructura de red no detallada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de control por refuerzo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (schema 2) |
| Observacion | 61 dimensiones |
| Acciones | 14 |
| Frecuencia de control | 50 Hz |
| Pipeline | robotics |
| Libreria | microduck |

## Arquitectura y entrenamiento

La información disponible no detalla la topología de la red (número de capas, tamaño de las capas ocultas ni tipo de red). Lo que sí consta es la interfaz del controlador: 61-D de observación y 14 salidas de acción, ejecutándose a 50 Hz. El controlador se describe como una "perpetual policy", es decir, una política que no termina por sí misma sino que se ejecuta hasta que se le indique lo contrario, cargada en un slot de política del daemon `robotctl`.

El entrenamiento se realizó con el repositorio `pollen-robotics/microduck_rl`, rama `talent-3`, commit `debcfcae0`, exportado desde un checkout con cambios locales sin confirmar. La model card menciona que GinDuck's propia búsqueda hizo el arranque 5 ms más rápido, y que la política reproduce `jrubiosainz/sock-heist-relay127-remix`. No se especifican el entorno de entrenamiento, el número de pasos, los hiperparámetros de RL ni la composición del dataset de simulación.

## Capacidades

- Política de locomoción perpetua: el controlador mantiene un gait indefinidamente hasta que se detiene externamente.
- Observaciones de 61 dimensiones y 14 acciones a 50 Hz, compatible con el hardware del microduck.
- Normalización de observaciones integrada en `policy.onnx`: se alimenta con observaciones en crudo, sin preprocesado externo.
- Carga directa en el daemon del robot mediante `robotctl policy load <slot> GinDuck/microduck-gin-sock-b02`.
- Metadatos de política con `manifest.json` conforme al schema 2 definido en `docs/policy-manifest.md` del repositorio del daemon.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión, audio ni razonamiento lógico.

## Casos de uso

- Validación de gaits en simulación: la model card indica explícitamente "Simulation only", por lo que su uso inmediato es probar el gait en el simulador del microduck antes de llevarlo a hardware físico.
- Pruebas de carga de políticas en el daemon: sirve para verificar el flujo `robotctl policy load`, el schema 2 de `manifest.json` y la integración con slots de política.
- Benchmark de velocidad de arranque: la mejora de 5 ms en el inicio respecto de la política base permite comparar latencias de inicialización entre variantes del mismo gait.
- Replicación de resultados: al reproducir `jrubiosainz/sock-heist-relay127-remix`, permite comparar de forma controlada las diferencias entre el controlador original y esta versión optimizada en el arranque.
- Investigación en RL para locomoción de robots pequeños: pieza de referencia sobre el pipeline `microduck_rl` (rama `talent-3`) para entrenar y exportar políticas de k pasos de observación fija y acciones de bajo nivel.
- Carreras y competiciones en simulación: la model card menciona el seguimiento de carreras y copas "Arena" en QuackPack, un contexto natural para evaluar la política de forma comparativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato cuantitativo de rendimiento que aparece es la mejora de 5 ms en el tiempo de arranque respecto de la política de referencia; no se ofrecen métricas de recompensa, distancia de seguimiento, estabilidad ni consumo.

## Requisitos de hardware

- VRAM: no disponible. El tamaño del repositorio es 0,0 GB, lo que indica un fichero de política muy pequeño, pero no se publica el número de parámetros ni la memoria de inferencia.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no confirmado. Por el tamaño del repositorio (0,0 GB) es plausible que la política se ejecute en CPU o en una GPU integrada, pero no está documentado.
- Frecuencia de control: 50 Hz, lo que fija el presupuesto de tiempo de inferencia en 20 ms por ciclo; no se publica la latencia real medida.
- Opciones de despliegue: el formato es ONNX y la vía documentada es el daemon `robotctl` del microduck (comando `sudo robotctl policy load <slot> GinDuck/microduck-gin-sock-b02`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Restricción de ejecución: la model card indica "Simulation only"; no hay datos de despliegue en hardware físico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GinDuck/microduck-gin-sock-b02 | no disponible | no aplica | Arranque 5 ms más rápido que la referencia; sin benchmarks públicos | no disponible | Hugging Face (ONNX) |
| jrubiosainz/sock-heist-relay127-remix | no disponible | no aplica | no disponible | no disponible | Referenciada en la model card |
| Otras políticas microduck (microduck_rl, rama talent-3) | no disponible | no aplica | no disponible | no disponible | Repositorio `pollen-robotics/microduck_rl` |

No se dispone de datos comparativos adicionales de parámetros, recompensa ni despliegue para los modelos alternativos.

## Limitaciones y advertencias

- Uso limitado a simulación: la model card establece "Simulation only", de modo que no se garantiza el funcionamiento en el robot físico.
- Licencia no disponible: no se puede asumir permiso para uso comercial, redistribución ni modificación; conviene contactar con el autor antes de integrarlo en un producto.
- Idiomas no disponibles: no aplica como modelo de lenguaje, pero no hay traducción ni documentación multilingüe.
- Trazabilidad limitada del entrenamiento: la política se exportó desde un checkout con cambios sin confirmar, lo que dificulta la reproducibilidad exacta del resultado.
- Ausencia de benchmarks: no hay métricas de recompensa, estabilidad, consumo de energía ni latencia de inferencia.
- Dependencia de terceros: la política reproduce el trabajo de jrubiosainz y de los autores acreditados en su repositorio; la atribución y las condiciones de reutilización de esas fuentes no están detalladas aquí.
- Acoplamiento al daemon: la carga depende de `robotctl` y del schema 2 del `manifest.json`; cambios de versión en el daemon podrían afectar al despliegue.
- Normalización embebida: al integrar la normalización en el ONNX, cualquier modificación externa del pipeline de observaciones puede degradar el comportamiento sin un aviso claro.

## Enlaces

- Hugging Face: https://huggingface.co/GinDuck/microduck-gin-sock-b02
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- QuackPack (carreras y copas): https://www.imundo.ch/quackpack/
