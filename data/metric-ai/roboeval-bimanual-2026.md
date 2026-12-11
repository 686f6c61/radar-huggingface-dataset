# Metric-AI/roboeval-bimanual-2026

## Resumen

Metric-AI/roboeval-bimanual-2026 es el conjunto de pesos de la política final presentada por Metric AI Lab al CoRL 2026 RoboEval Diagnostic Bimanual Challenge (Track 2), donde obtuvo el segundo puesto con una puntuación RDS (RoboEval Diagnostic Score) de 0,982 sobre 1.000 semillas retenidas por tarea. No es un modelo de lenguaje, sino un artefacto de robótica: una colección de redes de política y redes de estimación de pose entrenadas para manipulación bimanual en entornos MuJoCo con brazos Franka Panda.

El repositorio contiene tanto políticas totalmente aprendidas (`policy.pt` y `policy_1.pt` hasta `policy_8.pt`) como siete redes de pose (`pose_*.pt`), cada una compuesta por un codificador de imagen ResNet-18 seguido de un MLP. Un fichero `infer.json` define, por tarea, si se emplea una política aprendida o una red de pose combinada con un controlador programado. En la política final solo la tarea LiftTray utiliza acción aprendida.

Es relevante ahora porque documenta un resultado competitivo en un benchmark diagnóstico de manipulación bimanual y porque publica los pesos bajo licencia Apache 2.0, lo que permite reproducir y auditar la solución. El tamaño del repositorio es de 1,4 GB y la librería declarada es PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 como codificador de imagen + MLP en las redes de pose; políticas totalmente aprendidas (arquitectura no detallada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ficheros `.pt` de PyTorch (`pose_*.pt`, `policy.pt`, `policy_1.pt` a `policy_8.pt`) |

## Arquitectura y entrenamiento

La solución combina dos componentes. Por un lado, siete redes de estimación de pose, cada una con un codificador de imagen ResNet-18 y una cabeza MLP, entrenadas de forma específica por tarea. Por otro, políticas totalmente aprendidas: una política general (`policy.pt`) y ocho políticas por tarea (`policy_1.pt` a `policy_8.pt`), de las que solo la correspondiente a LiftTray actúa en la política final. El fichero `infer.json` actúa como enrutador por tarea, seleccionando entre red de pose más controlador programado o política aprendida.

El entrenamiento se enmarca en aprendizaje por imitación (la etiqueta `imitation-learning` figura en la model card), sobre el simulador MuJoCo y con brazos Franka Panda. No se detallan en la información disponible el número de demostraciones, la composición del dataset ni si hubo etapas de ajuste adicionales. Tampoco se especifican innovaciones como decodificación especulativa o atención lineal, que no aplican a este tipo de artefacto.

## Capacidades

- Manipulación bimanual en simulación: políticas entrenadas para tareas del benchmark RoboEval con dos brazos Franka Panda.
- Estimación de pose a partir de imagen: siete redes ResNet-18 + MLP, una por tarea.
- Aprendizaje por imitación: las políticas aprendidas reproducen comportamientos derivados de demostraciones.
- Control híbrido: combinación de percepción (red de pose) con controladores programados según la tarea.
- Evaluación diagnóstica: el artefacto está diseñado para ser puntuado con la métrica RDS del challenge.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step: no es un modelo de lenguaje.
- Capacidades multilingües: no aplica.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Reproducción del resultado del challenge: descargar los pesos con `scripts/download_weights.sh` y ejecutar la inferencia por tarea según `infer.json` para verificar el RDS de 0,982 sobre las semillas del benchmark.
- Línea base para manipulación bimanual: usar las políticas por tarea como referencia contra la que comparar nuevos métodos en entornos MuJoCo con Franka Panda.
- Estudio de control híbrido: analizar en qué tareas conviene una red de pose con controlador programado frente a una política totalmente aprendida, a partir de la configuración de `infer.json`.
- Reutilización del estimador de pose: las redes `pose_*.pt` (ResNet-18 + MLP) pueden servir como módulo de percepción en pipelines propios que necesiten estimación de pose por tarea.
- Investigación en aprendizaje por imitación: emplear los pesos como punto de partida o como objeto de análisis de generalización entre tareas y semillas.
- Docencia y divulgación en robótica: demostrar un flujo completo de percepción, decisión y control bimanual con pesos abiertos y licencia permisiva.
- Auditoría de robustez: evaluar el comportamiento de las políticas ante variaciones de semilla inicial, dado que el resultado se reporta sobre 1.000 semillas retenidas por tarea.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| CoRL 2026 RoboEval Diagnostic Bimanual Challenge (Track 2) | RoboEval Diagnostic Score (RDS) sobre 1.000 semillas retenidas por tarea | 0,982 |
| CoRL 2026 RoboEval Diagnostic Bimanual Challenge (Track 2) | Clasificación | 2.º puesto |

No se han publicado en la información disponible resultados desglosados por tarea ni comparaciones numéricas con otros participantes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,4 GB, pero no se desglosa el tamaño por fichero ni el pico de memoria en ejecución.
- GPU recomendadas: no disponible. Al tratarse de un codificador ResNet-18 y MLP, la carga por forward es moderada, pero no se confirma en la documentación.
- GPU de consumo: no confirmado; es plausible que quepa en GPUs de consumo por el tamaño del codificador, pero no hay dato oficial.
- Opciones de despliegue: inferencia en PyTorch con los scripts del repositorio de GitHub; el simulador de referencia es MuJoCo. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Metric-AI/roboeval-bimanual-2026 | Políticas de manipulación bimanual + redes de pose | no disponible | no aplica | RDS 0,982; 2.º puesto en Track 2 | Apache 2.0 | Pesos en Hugging Face y código en GitHub |
| Otros participantes del CoRL 2026 RoboEval Bimanual Challenge | Políticas de manipulación bimanual | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de otros equipos ni sobre sus pesos, por lo que la comparación cuantitativa no es posible con los datos proporcionados.

## Limitaciones y advertencias

- Ámbito restringido: es un artefacto de robótica para tareas concretas del benchmark RoboEval, no un modelo de propósito general.
- Dependencia del simulador: el entrenamiento y la evaluación se realizan en MuJoCo con Franka Panda; el comportamiento fuera de ese entorno no está caracterizado.
- Especificidad por tarea: las redes de pose y las políticas están entrenadas por tarea, lo que limita la generalización a tareas no vistas.
- Política final mayoritariamente programada: solo LiftTray usa acción aprendida en la política final, según la model card; el resto se apoya en redes de pose con controladores programados.
- Sin datos de sesgo ni de alucinación: no aplican las categorías habituales de modelos de lenguaje, pero tampoco se documentan análisis de robustez ante perturbaciones visuales o de dinámica.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución y aviso de cambios; conviene revisar las dependencias del código (MuJoCo y otras) por si imponen condiciones adicionales.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: ecosistema de uso todavía muy reducido, con poca validación externa.
- No se documentan requisitos de hardware ni latencias, lo que dificulta planificar un despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Metric-AI/roboeval-bimanual-2026
- Código en GitHub: https://github.com/Metric-AI-Lab/roboeval-bimanual-2026
- Página del challenge CoRL 2026 RoboEval: https://robo-eval.github.io/challenge.html
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
