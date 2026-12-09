# GinDuck/microduck-duck-rock-2

## Resumen

duck-rock-2 es una política de control motriz entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo de código abierto microduck, desarrollado por Pollen Robotics. El modelo no es un modelo de lenguaje ni un sistema generativo de propósito general: es un controlador de locomoción que traduce observaciones del robot (61 dimensiones) en acciones de actuadores (14 dimensiones) a una frecuencia de 50 Hz, ejecutándose de forma continua hasta que se le indique lo contrario. Lo publica el usuario GinDuck bajo el identificador GinDuck/microduck-duck-rock-2.

La política ejecuta una secuencia acrobática ("rock") que incluye una voltereta hacia delante, patadas, movimientos de "plumps" y una reverencia profunda, aprendida a partir de las políticas abiertas de Pollen. Está pensada para cargarse en una ranura de política del demonio microduck mediante el comando `robotctl policy load` y distribuirse como un artefacto ONNX con el normalizador de observaciones ya incorporado.

Es relevante ahora porque forma parte del ecosistema de retos microduck-challenges, que permite reproducir el entrenamiento con código, entorno y semilla fijos, y porque ejemplifica el flujo de trabajo de políticas de refuerzo portables para robótica de bajo coste. El repositorio es de tamaño 0.0 GB y acumula 21 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control motriz entrenada con aprendizaje por refuerzo (no se especifica la red concreta; artefacto ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; observación de 61 dimensiones por paso |
| Tipos de cuantizacion | no disponible (se distribuye como ONNX, presumiblemente sin cuantizar) |
| Idiomas soportados | no aplica (modelo robótico, no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y manifiesto `manifest.json` (schema 2) |

## Arquitectura y entrenamiento

El modelo es una política de refuerzo entrenada con el framework mjlab-microduck (versión 0.1.0, commit 1efd853be) sobre el entorno de retos microduck-challenges. El entrenamiento se ejecutó con 4096 entornos paralelos, 3000 iteraciones máximas del agente, semilla 1 y registro en TensorBoard bajo el nombre de ejecución run-1031-1415. La tarea se identifica como `Mjlab-GotATalent-MicroDuck`, con commit dc73b9237 en la rama main y checkpoint 5, iniciado el 2026-10-31T13:18:19Z.

La interfaz del modelo es de tipo perpetual: recibe una observación de 61 dimensiones y emite 14 acciones a 50 Hz, sin condición de terminación intrínseca. El normalizador de observaciones está integrado en el propio `policy.onnx`, de modo que el consumidor debe alimentar observaciones en crudo. La reproducibilidad no es bit a bit: el propio autor advierte que repetir el entrenamiento con el mismo código, `uv.lock`, comando y semilla produce una política comparable, pero no idéntica, porque el aprendizaje por refuerzo en GPU no es determinista entre máquinas. No se dispone de información sobre la topología exacta de la red (capas, activaciones) ni sobre el volumen de datos de entrenamiento más allá de la simulación.

## Capacidades

- Locomoción y control motriz del microduck a 50 Hz con observaciones crudas de 61 dimensiones.
- Ejecución de una secuencia acrobática continua: voltereta hacia delante, patadas, "plumps" y reverencia profunda.
- Comportamiento perpetual: la política se ejecuta indefinidamente hasta que se detiene o se sustituye.
- Carga en una ranura de política del demonio microduck mediante `robotctl policy load`.
- Compatibilidad con el manifiesto de políticas schema 2 del ecosistema microduck.
- Integración con el flujo de entrenamiento mjlab-microduck y el repositorio microduck-challenges.
- No dispone de tool calling, function calling, razonamiento multi-paso, capacidades multilingües, visión ni audio.

## Casos de uso

- Demostración acrobática en el microduck: cargar la política en una ranura y reproducir la secuencia de voltereta, patadas y reverencia como exhibición de las capacidades del robot en ferias, aulas o vídeos de divulgación.
- Evaluación comparativa en la Microduck Arena: usar la política como participante en los leaderboards y replays 3D que ofrece QuackPack, comparando su comportamiento con otras políticas del ecosistema.
- Base para experimentos de aprendizaje por refuerzo: servir de punto de partida reproducible (misma tarea, semilla y comando) para estudiar variaciones de hiperparámetros, número de entornos o recompensas.
- Docencia en robótica y RL: ilustrar el ciclo completo de entrenamiento en simulación, exportación a ONNX y despliegue en hardware real con un robot de bajo coste.
- Pruebas de integración del demonio microduck: validar la carga de políticas, el esquema de manifiesto y la interfaz de observación/acción en pipelines de CI del ecosistema.
- Investigación en control continuo: analizar cómo una política perpetual de 14 acciones mantiene estabilidad postural y transiciones entre gestos sin condición de terminación explícita.
- Prototipado de coreografías: combinar o encadenar políticas como esta para construir secuencias de movimiento más largas en demostraciones públicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto es un `policy.onnx` de un repositorio de 0.0 GB, por lo que la huella en memoria es reducida, pero no se especifica.
- GPU recomendadas: no disponible para inferencia; para reentrenar, el autor emplea aprendizaje por refuerzo en GPU con 4096 entornos paralelos, lo que requiere hardware de datacenter (no se detalla el modelo concreto).
- Compatibilidad con GPU de consumo: no confirmada; la inferencia ONNX a 50 Hz es plausible en CPU o GPU modesta, pero no hay datos publicados.
- Opciones de despliegue: demonio microduck con `robotctl policy load` y runtime ONNX; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables).
- Latencia y throughput: la política opera a 50 Hz (periodo de 20 ms por paso); no se publican cifras de latencia adicionales.

## Comparativa con modelos similares

| Modelo | Tipo | Observación / acción | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| duck-rock-2 (GinDuck) | Política RL acrobática | 61-D / 14 acciones | 50 Hz | no disponible | Hugging Face, 21 descargas |
| Políticas abiertas de Pollen (base) | Políticas RL de referencia | no disponible | no disponible | según repositorio Pollen | Repositorio microduck |
| Otras políticas de microduck-challenges | Políticas RL de retos | no disponible | no disponible | según repositorio | Repositorio microduck-challenges |

No se dispone de datos de rendimiento comparado entre estas políticas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa texto, no razona y no admite instrucciones en lenguaje natural.
- Entrenado en simulación; el rendimiento en hardware real puede degradarse por diferencias de dinámica, fricción o calibración de sensores.
- La reproducibilidad no es bit a bit: reentrenar con la misma semilla produce pesos distintos, lo que complica la auditoría exacta del comportamiento.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución; conviene contactar con el autor antes de integrarlo en productos.
- El modelo card menciona "Guest tricks by JacoCronje, dashi y ElectricShaka", sin detallar la autoría o licencia de esos componentes.
- Comportamiento perpetual sin condición de terminación: requiere supervisión y un mecanismo externo de parada para evitar ejecuciones indefinidas no deseadas.
- No se documentan sesgos, alucinaciones ni limitaciones idiomáticas por no ser aplicables; el riesgo principal es de seguridad física en el robot.
- El repositorio tiene 0 likes y 21 descargas, por lo que la validación comunitaria es mínima.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-duck-rock-2
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos microduck-challenges: https://github.com/pollen-robotics/microduck-challenges
- Aplicación QuackPack (iMundo): https://www.imundo.ch/quackpack/
