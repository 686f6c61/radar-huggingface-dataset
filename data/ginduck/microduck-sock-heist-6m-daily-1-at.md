# GinDuck/microduck-sock-heist-6m-daily-1-at

## Resumen

`GinDuck/microduck-sock-heist-6m-daily-1-at` es una política de control entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo microduck de Pollen Robotics. El modelo resuelve la tarea `Mjlab-SockHeist6m-MicroDuck`, que consiste en que el robot camine de forma continua (perpetua) manteniendo una marcha estable, y se publica como un checkpoint intermedio (iteración 460) de una campaña de entrenamiento diaria con semilla 3.

El artefacto se distribuye en formato ONNX con el normalizador de observaciones ya integrado en `policy.onnx`, de modo que el robot puede consumir observaciones sin procesar. La interfaz es de 61 dimensiones de observación y 14 acciones a 50 Hz, y la política está pensada para cargarse en una ranura de política del daemon `robotctl` del microduck. Por su naturaleza (política de RL para robótica, no un modelo de lenguaje), no dispone de contexto textual, idiomas ni licencia declarada en la información disponible.

Su relevancia es acotada pero concreta: forma parte de un ecosistema reproducible de retos de robótica (`microduck-challenges`) donde cualquier persona con el hardware y el repositorio puede cargar la política en el robot o reproducir el entrenamiento con los mismos hiperparámetros y semilla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control entrenada con aprendizaje por refuerzo (detalles de red no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de control en tiempo real a 50 Hz) |
| Tipos de cuantizacion | no disponible (distribución en ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` con esquema 2 del manifiesto de políticas de microduck |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Frecuencia de control | 50 Hz |
| Checkpoint | 460 |
| Semilla de entrenamiento | 3 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red (capas, tamaño de capas ocultas ni función de activación). Lo que sí se especifica es el entorno de entrenamiento: el simulador `mjlab-microduck 0.1.0` (commit `1efd853be`), sobre la tarea `Mjlab-SockHeist6m-MicroDuck` del repositorio `pollen-robotics/microduck-challenges`, rama `daily-1`, commit `32c69bc64`.

El entrenamiento se realizó con 4096 entornos paralelos, un máximo de 600 iteraciones, semilla 3 y registro en TensorBoard con el nombre de ejecución `daily-1`. El checkpoint publicado corresponde a la iteración 460 y se inició el 15 de diciembre de 2026 a las 07:43:15 UTC. El autor advierte explícitamente de que el entrenamiento con RL sobre GPU no es reproducible bit a bit entre máquinas: repetir el comando con la misma semilla produce una política comparable, no los mismos pesos. No se mencionan técnicas de RLHF, DPO ni innovaciones de decodificación, ya que no aplican a este tipo de modelo.

## Capacidades

- Control de locomoción cuadrúpeda: genera una marcha continua ("perpetua") para el robot microduck, ejecutándose hasta que se le indique lo contrario.
- Política cargable en ranura: se integra en el daemon del robot mediante `robotctl policy load <slot> GinDuck/microduck-sock-heist-6m-daily-1-at`.
- Normalización integrada: `policy.onnx` incluye el normalizador de observaciones, por lo que acepta observaciones en bruto de 61 dimensiones.
- Salida de 14 acciones a 50 Hz, compatible con el esquema de manifiesto de políticas (schema 2) del daemon.
- No dispone de generación de texto, razonamiento, código, visión, tool calling, capacidades de agente ni multilingüismo.

## Casos de uso

- Locomoción base en el robot microduck: cargar la política en una ranura y usar la marcha como comportamiento por defecto para desplazamientos continuos en el entorno de pruebas.
- Investigación en RL para robótica: usar el checkpoint 460 como línea base reproducible (mismo código, `uv.lock`, comando y semilla) para comparar variantes de entrenamiento.
- Competiciones y retos de la Arena: el autor menciona seguimiento de carreras y copas en la app QuackPack; la política sirve como participante o referencia en dichos retos.
- Desarrollo de pipelines de políticas: validar el flujo `manifest.json` + `policy.onnx` y la carga de políticas en el daemon antes de desplegar checkpoints propios.
- Experimentación con semillas y checkpoints: comparar el efecto de la semilla 3 y la iteración 460 frente a otros checkpoints de la misma campaña `daily-1`.
- Docencia y demostraciones de simulación a realidad: mostrar el ciclo completo entrenamiento en `mjlab` con 4096 entornos paralelos y despliegue en hardware microduck.

## Benchmarks y rendimiento

La única métrica publicada en la model card es cualitativa y aproximada: el autor describe la política como un caminante de la tarea sock-heist entrenado "un poco más" con una semilla nueva, que tarda aproximadamente 10 segundos en recorrer 6 metros. No hay tabla de benchmarks ni comparación numérica con otras políticas.

## Requisitos de hardware

- Inferencia en el robot: la política se ejecuta en el propio microduck a 50 Hz; los requisitos exactos de cómputo a bordo no están disponibles.
- Inferencia en PC: al ser un artefacto ONNX de tamaño de repositorio 0.0 GB (red pequeña), debería poder ejecutarse en CPU; no se especifican requisitos de VRAM.
- GPU recomendadas: no disponibles. El entrenamiento se realizó con RL sobre GPU con 4096 entornos paralelos, pero no se indica el modelo de GPU utilizado.
- Despliegue: daemon `robotctl` del microduck (comando `robotctl policy load`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: frecuencia de control fijada en 50 Hz; no se publican latencias medidas.

## Comparativa con modelos similares

No se dispone de información sobre otras políticas comparables en la búsqueda proporcionada. El único resultado web encontrado trata sobre criptomonedas y no es relevante. Por tanto, la comparativa con alternativas de la misma categoría (otras políticas de microduck u otros checkpoints de `microduck-challenges`) no está disponible.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica si se permite uso comercial, modificación o redistribución; conviene consultar al autor antes de cualquier uso fuera de investigación.
- Reproducibilidad: el entrenamiento con RL en GPU no es bit a bit reproducible; la misma semilla produce políticas comparables, no idénticas.
- Rendimiento aproximado: la métrica de "10 s sobre 6 m" es una descripción del autor, no un benchmark controlado.
- Alcance muy específico: es una política de marcha para una tarea y un robot concretos (microduck, tarea sock-heist); no es transferible sin reentrenamiento a otros robots o tareas.
- Sin información sobre sesgos, alucinación o idiomas: no aplica al no ser un modelo de lenguaje, pero tampoco se documentan fallos de control, estabilidad ni condiciones de borde.
- Artefacto sin métricas de descargas ni likes (0 en ambos), lo que sugiere un uso muy limitado o reciente; no hay evidencia externa de validación.
- El esquema del manifiesto (`schema 2`) y el daemon asociado pueden cambiar; la compatibilidad con versiones futuras de `robotctl` no está garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-sock-heist-6m-daily-1-at
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- App QuackPack (seguimiento de la Arena): https://www.imundo.ch/quackpack/
- Resultado web encontrado (no relevante, temática cripto): https://cryptonews.com/news/whats-happening-in-crypto-today-daily-crypto-news-digest/
