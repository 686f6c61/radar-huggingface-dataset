# GinDuck/microduck-sock-heist-6m-daily-1-p

## Resumen

`GinDuck/microduck-sock-heist-6m-daily-1-p` es una política de control entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo microduck de Pollen Robotics. El modelo resuelve una tarea de locomoción concreta denominada "sock-heist": desplazarse aproximadamente 6 metros en unos 10 segundos mediante una marcha estable. Se distribuye como un archivo ONNX autocontenido (`policy.onnx`) junto con un `manifest.json` conforme al esquema 2 del manifiesto de políticas de microduck.

El modelo es una política perpetua ("perpetual policy") que se ejecuta de forma continua hasta que se le indique lo contrario, a una frecuencia de control de 50 Hz, con 61 dimensiones de observación y 14 acciones. Su relevancia radica en que ejemplifica el flujo de trabajo moderno de robótica con IA open source: entrenamiento en simulación con mjlab (4096 entornos paralelos, 600 iteraciones), exportación a ONNX y despliegue directo en hardware mediante una herramienta de línea de comandos (`robotctl`).

Se trata de un checkpoint concreto (checkpoint 160, semilla 3) de una campaña de entrenamiento diario identificada como `daily-1`, con un tamaño de repositorio de 0,0 GB, lo que indica un artefacto muy ligero orientado a inferencia embebida más que a un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo para control robótico (red neuronal exportada a ONNX); arquitectura interna de la red no disponible |
| Parametros totales | No disponible (tamaño de repo 0,0 GB, artefacto muy ligero) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; política perpetua a 50 Hz con observación de 61 dimensiones y 14 acciones |
| Tipos de cuantizacion | No disponible (se distribuye en ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | No aplica (modelo de robótica, no de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) con normalizador de observaciones integrado; manifiesto en `manifest.json` (esquema 2) |

## Arquitectura y entrenamiento

La política se entrenó con aprendizaje por refuerzo en simulación usando el framework mjlab (versión `mjlab-microduck 0.1.0`, commit `1efd853be`) sobre la tarea `Mjlab-SockHeist6m-MicroDuck`, definida en el repositorio `pollen-robotics/microduck-challenges` (rama `daily-1`, commit `32c69bc64`). El entrenamiento empleó 4096 entornos paralelos, un máximo de 600 iteraciones, semilla 3 y registro en TensorBoard, con inicio el 2026-12-15. El checkpoint resultante es el 160, descrito como un entrenamiento adicional con nueva semilla que logra recorrer unos 6 metros en aproximadamente 10 segundos.

El artefacto exportado es un `policy.onnx` que incorpora el normalizador de observaciones, de modo que la política consume observaciones en bruto sin preprocesado externo. El autor advierte que el entrenamiento con RL en GPU no es reproducible bit a bit entre máquinas: repetir el mismo comando con la misma semilla produce una política comparable, no los mismos pesos. La arquitectura interna de la red (capas, neuronas, función de activación) no se detalla en la información disponible.

## Capacidades

- Control locomotor de un robot cuadrúpedo microduck: genera una marcha perpetua que se ejecuta de forma continua hasta recibir una orden de parada.
- Tarea específica de desplazamiento: recorrido de aproximadamente 6 metros en unos 10 segundos (tarea "sock-heist").
- Inferencia a 50 Hz con observación de 61 dimensiones y salida de 14 acciones.
- Normalización de observaciones integrada en el propio archivo ONNX: acepta observaciones en bruto.
- Despliegue directo en hardware mediante `robotctl policy load <slot> GinDuck/microduck-sock-heist-6m-daily-1-p`.
- Compatibilidad con el manifiesto de políticas de microduck (esquema 2).
- No dispone de capacidades de lenguaje, visión, tool calling, agentes ni razonamiento multi-paso: es exclusivamente una política de control motor.

## Casos de uso

- Locomoción autónoma en el robot microduck: cargar la política en un slot mediante `robotctl` para que el robot ejecute una marcha estable de forma continua en entornos de laboratorio o demostraciones.
- Investigación en aprendizaje por refuerzo para robótica: usar el checkpoint como punto de partida o referencia reproducible para experimentos de locomoción con mjlab.
- Competiciones y carreras de robots: la model card menciona carreras y copas de la Arena de microduck, por lo que la política sirve como participante en pruebas cronometradas de desplazamiento.
- Benchmarking de pipelines de simulación a realidad: comparar el rendimiento simulado (6 m en ~10 s) con el comportamiento real del robot para evaluar la brecha sim-to-real.
- Desarrollo de infraestructura de despliegue de políticas: validar el flujo `policy.onnx` + `manifest.json` + `robotctl` en el daemon de microduck antes de entrenar políticas propias.
- Educación y divulgación en robótica open source: demostrar el ciclo completo de entrenamiento RL (4096 entornos, 600 iteraciones), exportación a ONNX y ejecución en hardware con un artefacto ligero.
- Integración en aplicaciones de seguimiento: el autor enlaza la app QuackPack para seguir carreras y copas en iPhone, lo que permite usar la política como contenido de demostración en dicha aplicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento aportado por el autor es cualitativo y específico de la tarea: aproximadamente 6 metros recorridos en unos 10 segundos (checkpoint 160, semilla 3, entrenamiento adicional sobre `daily-1`).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y el artefacto es un ONNX ligero, por lo que se espera que quepa en hardware embebido del propio robot o en cualquier GPU consumer.
- GPU recomendadas: no se especifican; para el entrenamiento se usó RL en GPU con 4096 entornos paralelos (modelo de GPU no disponible).
- Compatibilidad con GPU consumer: altamente probable por el tamaño del artefacto, aunque no se documenta hardware mínimo.
- Opciones de despliegue: `robotctl` (daemon de microduck) con carga de política por slot; ejecución del `policy.onnx` mediante runtime ONNX. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: control a 50 Hz (periodo de 20 ms por paso de inferencia); no se aportan mediciones de latencia real ni throughput.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros checkpoints de microduck ni políticas comparables con datos de parámetros, contexto o rendimiento. El propio repositorio `microduck-challenges` y la rama `daily-1` sugieren la existencia de políticas hermanas (otros checkpoints y semillas de la misma campaña), pero no se ofrecen sus especificaciones para una comparación cuantitativa.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene consultar al autor antes de integrarlo en productos.
- Tarea muy específica: la política está entrenada para una única tarea ("sock-heist", ~6 m en ~10 s) y no se documenta generalización a otros terrenos, velocidades u objetivos.
- Política perpetua: se ejecuta hasta que se le indica lo contrario; no se describen mecanismos de parada segura ni de recuperación ante caídas.
- Reproducibilidad limitada: el entrenamiento RL en GPU no es reproducible bit a bit; repetir el comando con la misma semilla produce pesos distintos aunque comparables.
- Sin datos de sim-to-real: no se aportan métricas de rendimiento en el robot físico frente a la simulación.
- Sin información sobre sesgos, alucinación o idiomas: no aplica al ser un modelo de control motor, pero tampoco se documentan modos de fallo.
- Artefacto sin documentación de arquitectura interna ni de cuantizaciones: dificulta auditoría y optimización del despliegue.
- El repositorio no tiene descargas ni likes y fue creado y actualizado el mismo día (2026-12-21), lo que indica un artefacto reciente y sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-sock-heist-6m-daily-1-p
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos de entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- App QuackPack (seguimiento de carreras): https://www.imundo.ch/quackpack/
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon de microduck (no se proporciona URL directa)
