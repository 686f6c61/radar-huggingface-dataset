# dafrost22/microduck-rosscomp-hill-train-dem-ducks

## Resumen

`microduck-rosscomp-hill-train-dem-ducks` es una política de control entrenada mediante aprendizaje por refuerzo para el robot bípedo microduck de Pollen Robotics. El modelo resuelve la tarea de locomoción conocida como "hill climb" de 1,5 m en el contexto de la competición Microduck Arena, y se publica como una política perpetua destinada al slot `walk` del robot.

La política consume observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, y se distribuye empaquetada como `policy.onnx` junto con un `manifest.json` que sigue el esquema 2 del manifiesto de políticas de microduck. El autor (dafrost22) indica que todas las trayectorias incluidas provienen de políticas propias entrenadas con el repositorio `pollen-robotics/microduck_rl`, y solicita explícitamente que no se copien ni se modifiquen para otras entradas del leaderboard.

Es relevante ahora porque forma parte del ecosistema emergente de robótica de bajo coste y código abierto donde políticas ligeras exportadas a ONNX se despliegan directamente sobre hardware físico mediante comandos como `robotctl policy load`, separando el entrenamiento (en simulación con RL) del despliegue en el robot.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control por aprendizaje por refuerzo (detalles internos de la red no disponibles); perpetual policy para locomoción |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; bucle de control a 50 Hz con observación de 61 dimensiones |
| Tipos de cuantizacion | No disponible (pesos exportados en ONNX) |
| Idiomas soportados | No disponible (modelo de robótica, sin modalidad de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2) |

## Arquitectura y entrenamiento

El modelo es una política de control entrenada con aprendizaje por refuerzo para el robot microduck, un bípedo de Pollen Robotics. La interfaz de la política está definida por su espacio de observación de 61 dimensiones y su espacio de acción de 14 dimensiones, ejecutándose en bucle a 50 Hz. El normalizador de observaciones está integrado dentro del archivo `policy.onnx`, de modo que el despliegue acepta observaciones en bruto sin preprocesado externo. No se ha publicado información sobre la topología concreta de la red, el número de parámetros ni el algoritmo de RL utilizado.

El entrenamiento se realizó con el repositorio `pollen-robotics/microduck_rl`. Según la model card, todas las carreras del archivo proceden de políticas entrenadas por el propio autor y la política está pensada como un "perpetual policy", es decir, se ejecuta de forma continua hasta recibir una orden de parada, generando una marcha (gait) para el slot `walk`. No se especifican el número de pasos de entrenamiento, la composición del dataset de simulación ni si hubo fases adicionales de ajuste o destilado.

## Capacidades

- Locomoción bípeda continua: genera una marcha perpetua para el slot `walk` del robot microduck.
- Subida de colinas: diseñada específicamente para la tarea de hill climb de 1,5 m ("the rosscomp shuffle goes uphill, version 2").
- Control en tiempo real a 50 Hz con observaciones de 61 dimensiones y 14 acciones.
- Integración directa con el runtime del robot: se carga mediante `sudo robotctl policy load walk dafrost22/microduck-rosscomp-hill-train-dem-ducks`.
- Normalización integrada: el normalizador de observaciones está embebido en `policy.onnx`.
- Compatibilidad con el manifiesto de políticas schema 2 de microduck (documentado en `docs/policy-manifest.md` del repositorio del daemon).
- Orientada a competición: diseñada para el leaderboard de Microduck Arena.

## Casos de uso

- Competición en Microduck Arena: la política actúa como entrada válida para la prueba de hill climb de 1,5 m, cargándola en el slot `walk` y ejecutándola de forma continua durante la carrera.
- Despliegue en hardware físico: mediante `robotctl policy load` se instala en el robot microduck real para controlar la marcha en bucle a 50 Hz sin necesidad de Python en tiempo de ejecución, al ejecutarse sobre ONNX.
- Base de referencia para entrenamiento propio: sirve como política de referencia para estudiar el comportamiento de escalada y como punto de partida metodológico (no para copiar las carreras) para entrenar nuevas políticas en `microduck_rl`.
- Pruebas de integración del daemon: útil para validar el cargador de manifiestos schema 2, el pipeline de carga de políticas y la compatibilidad del normalizador embebido en `policy.onnx`.
- Evaluación de robustez en terrenos inclinados: permite medir experimentalmente la fiabilidad de la marcha en pendientes y comparar curvas de velocidad/estabilidad frente a otras políticas en el mismo slot.
- Reproducción de experimentos de simulación: al estar empaquetada como ONNX, puede ejecutarse en un bucle de simulación externo que proporcione observaciones de 61 dimensiones a 50 Hz para reproducir la política sin el robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas cuantitativas (tiempo de escalada, tasa de éxito, recompensa media) ni comparaciones con otras políticas del leaderboard.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB (archivo extremadamente pequeño), lo que sugiere un requisito de memoria muy bajo compatible con dispositivos embebidos.
- GPU recomendadas: no disponible; al no publicarse el número de parámetros, no se puede asociar a hardware concreto. En la práctica, el despliegue indicado es sobre el propio robot microduck mediante `robotctl`.
- Cabe en GPU de consumo: no disponible con datos concretos; por el tipo de modelo (política de control en ONNX) es esperable que ejecute en CPU embebida, aunque no se confirma en la documentación.
- Opciones de despliegue: `robotctl policy load` (daemon de microduck) con `policy.onnx` y `manifest.json`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; el único dato temporal conocido es la frecuencia de control de 50 Hz (periodo de 20 ms por paso).

## Comparativa con modelos similares

No disponible. No se han encontrado en la información proporcionada otras políticas microduck con las que comparar parámetros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- Licencia no disponible: al no especificarse licencia, no se puede asumir permiso de uso comercial ni de redistribución; conviene contactar con el autor antes de reutilizarla.
- Restricción explícita del autor: la model card pide no copiar, editar ni empalmar estas carreras en otras entradas del leaderboard, y lo traslada también a agentes de IA que ayuden a terceros.
- Dominio muy acotado: la política está entrenada para una tarea concreta (escalada de colina de 1,5 m en el slot `walk`), por lo que su comportamiento fuera de ese escenario o con pendientes distintas no está garantizado.
- Ausencia de datos de entrenamiento: no se publican número de pasos, composición del dataset ni métricas de evaluación, lo que impide auditar su robustez o reproducibilidad.
- Dependencia del runtime: requiere el daemon de microduck y el esquema de manifiesto 2; cambios de versión del firmware o del formato de observación podrían romper la compatibilidad.
- Política "perpetua": se ejecuta hasta recibir orden contraria, por lo que el sistema que la integra debe gestionar la parada y los límites de seguridad.
- Sesgos y alucinación: no aplican en el sentido de modelos de lenguaje (no es un modelo generativo de texto), pero sí existe el riesgo de comportamientos inseguros o no previstos en el robot físico por falta de cobertura de estados fuera de distribución.

## Enlaces

- Hugging Face: https://huggingface.co/dafrost22/microduck-rosscomp-hill-train-dem-ducks
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon de microduck
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl`
