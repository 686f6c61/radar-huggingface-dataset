# DenRakEiw/microduck-gradient-ascent-v11-own-policy-0706

## Resumen
microduck-gradient-ascent-v11-own-policy-0706 es una política de control para el robot cuadrúpedo microduck de Pollen Robotics, entrenada mediante aprendizaje por refuerzo (PPO) en simulación física. La desarrolla el usuario DenRakEiw como entrada para la "Arena" de competición del proyecto, partiendo de la política base de dafrost22 y refinándola para maximizar la velocidad en cinco posiciones de salida oficiales.

El modelo no es un modelo de lenguaje: es una red neuronal pequeña (dos capas ocultas de 256 neuronas) que recibe observaciones de 61 dimensiones (incluyendo altura, velocidad y distancia) y emite 14 acciones a 50 Hz, exportada a ONNX con el normalizador de observaciones integrado. Su relevancia reside en el ecosistema emergente de políticas robóticas open source distribuidas como artefactos de Hugging Face, donde el mismo canal sirve para compartir y evaluar controladores en simulación.

Se trata de una política perpetuada (ejecuta indefinidamente hasta recibir orden de parada) y estrictamente de simulación: el autor advierte explícitamente que no está pensada para un robot físico. El repositorio ocupa 0.0 GB y no contiene la red entrenada completa, sino una reproducción de cinco carreras grabadas.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal MLP con dos capas ocultas de 256 neuronas (política de control) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de control a 50 Hz; observación de 61 dimensiones, 14 acciones) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (policy.onnx con normalizador integrado) y manifest.json (schema 2) |

## Arquitectura y entrenamiento
La política es una red de dos capas ocultas de 256 neuronas que consume observaciones de 61 dimensiones (incluyendo altura, velocidad y distancia) y produce 14 acciones a 50 Hz. El entrenamiento se realizó en tres fases: primero aprendió a caminar imitando la política incluida en dafrost22/microduck-rosscomp-hill-get-your-own-policy, después se optimizó la velocidad mediante PPO en una copia GPU de la física de la Arena, y finalmente las cinco carreras oficiales se grabaron y aceleraron con una búsqueda propia del autor.

Como referencia de ritmo (distancia sobre tiempo) se usaron tres políticas de jrubiosainz (microduck-hill-d36-own-policy-64d902d3, d46-own-policy-d22fe3a6 y d49-own-policy-9e9856ae), sin emplear sus acciones grabadas. No se utilizó ninguna carrera grabada de dafrost22. El código de entrenamiento se escribió con agentes de IA y proviene del repositorio pollen-robotics/microduck_rl, rama denrakeiw-070, commit 6c0b5d452. El archivo publicado no contiene la red entrenada, sino la reproducción de las cinco carreras grabadas, reconocidas a partir de la pose inicial; desde cualquier otra pose ejecuta una red anterior llamada songkran-duck_6027.

## Capacidades
- Control locomotor cuadrúpedo en simulación a 50 Hz con observaciones de 61 dimensiones y 14 acciones.
- Política perpetua: camina indefinidamente hasta recibir orden de parada.
- Detección de la pose inicial: si reconoce una de las cinco posiciones oficiales, reproduce la carrera grabada optimizada; desde cualquier otra pose, delega en la red songkran-duck_6027.
- Integración en el daemon microduck mediante robotctl y manifest schema 2.
- Observación con altura, velocidad y distancia, lo que permite optimización de ritmo (distancia/tiempo).
- No soporta tool calling, ni agentes, ni capacidades multilingües, ni visión o audio.

## Casos de uso
- Evaluación comparativa en la Arena de microduck: cargar la política en un slot con `robotctl policy load` y medir el tiempo de carrera en las cinco salidas oficiales (el autor reporta 0.706 s).
- Investigación en RL para robótica de bajo coste: usar la política como línea base o punto de partida para nuevas iteraciones de PPO en la réplica GPU de la física.
- Docencia en aprendizaje por refuerzo: estudiar un caso real de entrenamiento multi-fase (imitación, optimización de velocidad, búsqueda de trayectorias) con código disponible en microduck_rl.
- Generación de datos de locomoción sintética: las grabaciones de carreras pueden servir como dataset de demostración para entrenar redes más grandes.
- Desarrollo de pipelines de competición: integrar policy.onnx con manifest.json en sistemas automáticos de registro y puntuación de entradas.
- Investigación en políticas perpetuas: analizar estabilidad de la marcha continua en simuladores de física con hardware modesto.
- Validación de formatos ONNX con normalizador integrado: ejemplo práctico de despliegue de políticas ligeras en el daemon de Pollen Robotics.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado es un tiempo de 0.706 s en las cinco salidas oficiales de la Arena, obtenido en simulación.

## Requisitos de hardware
- VRAM estimada: no disponible; la red es muy pequeña (dos capas de 256) y cabe holgadamente en cualquier GPU consumer, aunque no se indican cifras.
- GPU recomendadas: no disponible; el entrenamiento se hizo en una copia GPU de la física de la Arena sin especificar modelo.
- Cabe en GPU consumer: sí, por el tamaño reducido de la red, aunque no se confirma el modelo mínimo.
- Opciones de despliegue: ONNX Runtime (inferencia directa de policy.onnx) e integración en el daemon microduck mediante robotctl; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles; la política opera a 50 Hz en el bucle de control.

## Comparativa con modelos similares
| Modelo | Tipo | Observación/acciones | Licencia | Disponibilidad |
|---|---|---|---|---|
| DenRakEiw/microduck-gradient-ascent-v11-own-policy-0706 | Política MLP 2x256, PPO | 61-D / 14 acciones, 50 Hz | no disponible | ONNX en HF |
| dafrost22/microduck-rosscomp-hill-get-your-own-policy | Política base (entrenable) | no disponible | no disponible | HF |
| jrubiosainz/microduck-hill-d36-own-policy-64d902d3 | Política de referencia | no disponible | no disponible | HF |
| jrubiosainz/microduck-hill-d46-own-policy-d22fe3a6 | Política de referencia | no disponible | no disponible | HF |
| jrubiosainz/microduck-hill-d49-own-policy-9e9856ae | Política de referencia | no disponible | no disponible | HF |

La comparación de rendimiento entre estas políticas no está disponible en los datos proporcionados salvo el tiempo de 0.706 s reportado para esta entrada.

## Limitaciones y advertencias
- Uso exclusivo en simulación: el autor advierte explícitamente que no está pensada para un robot real.
- El archivo publicado no contiene la red entrenada, sino la reproducción de cinco carreras grabadas reconocidas por pose inicial; no generaliza a poses arbitrarias (usa songkran-duck_6027 en ese caso).
- Licencia no disponible: no se puede determinar si el uso comercial está permitido.
- Restricción de honor del autor: si se modifica o empalma las carreras grabadas, la nueva política debe llamarse "DenRakEiw's Unpaid Intern".
- La red se entrenó parcialmente con agentes de IA y desde un checkout con cambios sin confirmar (commit 6c0b5d452), lo que afecta a la reproducibilidad.
- Sesgos conocidos y riesgo de alucinación: no aplica de forma directa, pero el comportamiento fuera de las cinco poses oficiales no está validado.
- No se dispone de datos sobre idiomas, cuantizaciones ni robustez ante perturbaciones físicas.

## Enlaces
- Hugging Face: https://huggingface.co/DenRakEiw/microduck-gradient-ascent-v11-own-policy-0706
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Modelo base: https://huggingface.co/dafrost22/microduck-rosscomp-hill-get-your-own-policy
- Políticas de referencia: https://huggingface.co/jrubiosainz/microduck-hill-d36-own-policy-64d902d3, https://huggingface.co/jrubiosainz/microduck-hill-d46-own-policy-d22fe3a6 y https://huggingface.co/jrubiosainz/microduck-hill-d49-own-policy-9e9856ae
- Repositorio de entrenamiento: pollen-robotics/microduck_rl (rama denrakeiw-070, commit 6c0b5d452)
- Documentación del manifest: docs/policy-manifest.md en el repositorio del daemon
