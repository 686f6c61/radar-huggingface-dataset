# GinDuck/microduck-sock-heist-6m-daily-1-k

## Resumen

`sock-heist-6m-daily-1-k` es una política de control entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo microduck de Pollen Robotics. El modelo, publicado por el usuario GinDuck, resuelve una tarea concreta de locomoción: desplazarse aproximadamente 6 metros en unos 10 segundos dentro del entorno de simulación `Mjlab-SockHeist6m-MicroDuck`. No es un modelo de lenguaje, sino una política perpetua (se ejecuta de forma continua hasta recibir una orden de parada) que consume observaciones de 61 dimensiones y produce 14 acciones a 50 Hz.

El artefacto se distribuye en formato ONNX con el normalizador de observaciones ya integrado en `policy.onnx`, de modo que el robot puede alimentarse directamente con observaciones en bruto. Se acompaña de un `manifest.json` conforme al esquema 2 del manifiesto de políticas de microduck. El repositorio ocupa 0.0 GB y no registra descargas ni likes en el momento de la consulta.

Su relevancia es acotada pero específica: forma parte de una serie de checkpoints diarios (`daily-1`, checkpoint 110, semilla 3) orientados a competiciones de la Arena de microduck, y sirve como referencia reproducible para quienes entrenan políticas de locomoción con `microduck-challenges`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo para control robótico (arquitectura de red no detallada en la información disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de 61 dimensiones a 50 Hz |
| Tipos de cuantizacion | no disponible (distribución en ONNX) |
| Idiomas soportados | no aplica (modelo de robótica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2) |

## Arquitectura y entrenamiento

La política se entrenó con aprendizaje por refuerzo en el entorno `Mjlab-SockHeist6m-MicroDuck`, perteneciente al repositorio `pollen-robotics/microduck-challenges` (rama `daily-1`, commit `32c69bc64`). La configuración de entrenamiento utilizó 4096 entornos paralelos, un máximo de 600 iteraciones del agente, semilla 3 y registro en TensorBoard con el nombre de ejecución `daily-1`. La base del entorno es `mjlab-microduck 0.1.0` en el commit `1efd853be`, y el entrenamiento comenzó el 2026-12-15T07:43:15Z.

El modelo corresponde al checkpoint 110, descrito por el autor como un refinamiento del caminante `sock-heist` entrenado con una semilla nueva, que alcanza unos 10 segundos para recorrer 6 metros. La reproducción con el mismo código, `uv.lock`, comando y semilla produce una política comparable pero no idéntica, ya que el aprendizaje por refuerzo sobre GPU no es bit-reproducible entre máquinas. No se detalla la arquitectura interna de la red (número de capas, tipo de capa, función de activación) en la información disponible.

## Capacidades

- Locomoción cuadrúpeda perpetua: ejecuta una marcha continua hasta recibir orden de parada, cargada en una ranura de política del robot.
- Consumo de observaciones de 61 dimensiones y emisión de 14 acciones a 50 Hz.
- Normalización de observaciones integrada en `policy.onnx`, permitiendo alimentar observaciones en bruto.
- Compatible con el sistema `robotctl` de microduck mediante `robotctl policy load <slot> GinDuck/microduck-sock-heist-6m-daily-1-k`.
- Metadatos de política conformes al esquema 2 del manifiesto de microduck.
- No dispone de capacidades de lenguaje, visión, tool calling, razonamiento multi-paso ni multilingüismo, por tratarse de un modelo de robótica.

## Casos de uso

- Competiciones de la Arena de microduck: la política puede cargarse en una ranura del robot para participar en carreras de la tarea `SockHeist6m`, donde el objetivo es recorrer 6 metros en el menor tiempo posible; el checkpoint 110 reporta unos 10 segundos.
- Investigación en locomoción con RL: sirve como punto de partida reproducible para comparar configuraciones de entrenamiento (semillas, número de entornos, iteraciones) sobre el mismo entorno `Mjlab-SockHeist6m-MicroDuck`.
- Validación de pipelines de despliegue en robot real: al incluir el normalizador dentro del ONNX y un manifiesto conforme al esquema 2, permite verificar el flujo completo `robotctl policy load` sin pasos de preprocesado adicionales.
- Benchmarking de políticas diarias: al formar parte de una serie `daily-1` con checkpoints sucesivos, facilita el seguimiento de la evolución del rendimiento entre checkpoints y semillas.
- Docencia y demostraciones de RL aplicado a robótica: el comando de reproducción completo con `uv sync` y `uv run train` permite reproducir el entrenamiento en un entorno controlado.
- Integración en la aplicación QuackPack: el autor enlaza la app de iPhone para seguir carreras y copas de la Arena, por lo que la política puede emplearse como contenido de seguimiento de resultados en competiciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento aportado por el autor es cualitativo y específico de la tarea: aproximadamente 10 segundos para recorrer 6 metros en `SockHeist6m`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.0 GB y la política se ejecuta sobre el controlador del robot microduck, no sobre GPU de escritorio.
- GPU recomendadas: no aplica para inferencia en robot; para reentrenamiento se requiere una GPU capaz de simular 4096 entornos en paralelo (modelo concreto no disponible).
- Cabe en GPU de consumo: no disponible para entrenamiento; para inferencia, la política ONNX está pensada para ejecutarse en el hardware del microduck a 50 Hz.
- Opciones de despliegue: `robotctl policy load <slot>` sobre el daemon de microduck; el artefacto es un ONNX estándar y podría ejecutarse con cualquier runtime ONNX, aunque no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de robótica).
- Latencia y throughput: 50 Hz de frecuencia de control según la model card; no se proporcionan cifras de latencia adicionales.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros checkpoints de la serie `daily-1` ni políticas comparables de microduck con datos de parámetros, contexto o rendimiento que permitan una comparación cuantitativa. El propio autor menciona que el checkpoint 110 es un refinamiento del caminante `sock-heist` con una semilla nueva, pero no se aportan métricas de los checkpoints anteriores.

## Limitaciones y advertencias

- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- Tarea muy específica: la política está entrenada únicamente para `Mjlab-SockHeist6m-MicroDuck`; no se garantiza su transferencia a otras tareas, terrenos o morfologías.
- Reproducibilidad limitada: el propio autor advierte que el entrenamiento en GPU no es bit-reproducible entre máquinas, por lo que no se obtendrán los mismos pesos.
- Sin datos de robustez: no se documentan pruebas ante perturbaciones, cambios de fricción, carga o condiciones fuera de distribución.
- Sesgos y alucinación: no aplican en el sentido habitual de modelos de lenguaje, pero sí existe el riesgo de fallos de locomoción no caracterizados en la información disponible.
- Metadatos incompletos: no se especifican parámetros totales, arquitectura de red ni tipo de cuantización, lo que dificulta la evaluación técnica independiente.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin evidencia externa de validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-sock-heist-6m-daily-1-k
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Aplicación QuackPack: https://www.imundo.ch/quackpack/
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon (ruta citada en la model card, sin URL directa disponible)
