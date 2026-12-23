# DinoDitto/cup-act-r1r2r3abb2

## Resumen

`cup-act-r1r2r3abb2` es una política de robótica basada en ACT (Action Chunking with Transformers) entrenada con LeRobot para la tarea de apilado de vasos (cup stacking) sobre un brazo Franka Panda simulado en Isaac Sim. Lo desarrolla el usuario DinoDitto como proyecto de curso de Physical AI (TAICA), centrado en aprendizaje robótico a partir de retroalimentación de evaluación. No es un modelo de lenguaje: es un checkpoint de control robótico que consume observaciones visuales y de estado y produce acciones de bajo nivel.

El modelo tiene 51.673.736 parámetros y un repositorio de 0,2 GB en formato safetensors. Se entrenó durante 100.000 pasos con batch size 8 y chunk size 100, a partir de 148 episodios que combinan demostraciones de máquina de estados con segmentos de intervención experta de dos iteraciones de una variante de HG-DAgger con gating automático. El autor reporta una tasa de éxito de 46/50 episodios (92%) con el fichero de evaluación público y semilla 42.

Su relevancia es acotada pero clara: sirve como referencia reproducible de un pipeline completo de imitación con corrección humana iterativa (HG-DAgger) en simulación, con código, dataset y evaluación publicados. No hay información sobre licencia, idiomas ni benchmarks comparativos con otros modelos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parámetros totales | 51.673.736 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: política de control por chunk de 100 acciones) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no aplica: modelo de robótica) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Librería | lerobot |
| Tarea | Apilado de vasos (cup stacking), Franka Panda en Isaac Sim |
| Entrada | Cámaras frontal y de muñeca (480×640) + estado del robot de 9 dimensiones |
| Salida | Acción de 8 dimensiones (7 posiciones articulares + pinza) |
| Chunk size | 100 |
| Pasos de entrenamiento | 100.000 |
| Batch size | 8 |
| Semilla de entrenamiento | 1000 (por defecto de LeRobot) |
| Dataset de entrenamiento | DinoDitto/cup-stacking-r1r2r3abb2 (148 episodios) |
| Tamaño del repositorio | 0,2 GB |
| Descargas | 27 |
| Likes | 0 |
| Fecha de creación | 2026-12-19 |
| Última actualización | 2026-12-19 |

## Arquitectura y entrenamiento

ACT es una política de imitación basada en transformer que predice chunks de acciones futuras en lugar de una sola acción por paso, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación. El modelo consume dos vistas de cámara (frontal y de muñeca, 480×640) más un vector de estado del robot de 9 dimensiones, y emite un vector de acción de 8 dimensiones correspondiente a 7 posiciones articulares del Franka Panda y el estado de la pinza. El chunk size es de 100 acciones.

El entrenamiento se realizó con LeRobot durante 100.000 pasos, con batch size 8 y semilla 1000 (valor por defecto de la librería). Los datos provienen de 148 episodios que mezclan demostraciones generadas por una máquina de estados con segmentos de toma de control experta procedentes de dos iteraciones de una variante de HG-DAgger con gating automático. Este esquema de entrenamiento iterativo con corrección humana es la innovación metodológica principal del proyecto: el agente ejecuta, un mecanismo automático decide cuándo una intervención experta es necesaria, y los segmentos correctivos se incorporan al dataset para reentrenar. No se especifican en la información disponible el número total de tokens ni la composición detallada del dataset más allá de los 148 episodios.

## Capacidades

- Control robótico de manipulación para la tarea específica de apilado de vasos con un Franka Panda en Isaac Sim.
- Política de imitación multimodal: procesa simultáneamente dos cámaras (frontal y de muñeca) y el estado articular del robot.
- Predicción de chunks de 100 acciones, lo que permite ejecutar secuencias de movimiento coherentes sin replanificación paso a paso.
- Aprendizaje por imitación con corrección humana iterativa (HG-DAgger con gating automático) integrado en el pipeline de datos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento explícito ni de capacidades de visión general fuera del dominio de la tarea.

## Casos de uso

- Referencia reproducible de un pipeline HG-DAgger: el repositorio incluye dataset, checkpoint y script de evaluación, por lo que se puede reproducir el ciclo completo de entrenamiento iterativo con corrección humana en simulación y usarlo como base para experimentos propios.
- Evaluación de políticas de imitación en Isaac Sim: el fichero `eval/cup_stacking_eval.py` permite medir la tasa de éxito de forma estandarizada (el autor reporta 46/50 con semilla 42), útil como línea base en comparaciones internas.
- Estudio de chunking en ACT: con chunk size 100 y 100.000 pasos, el checkpoint sirve para analizar el efecto del tamaño de chunk y del número de pasos en la estabilidad de la política.
- Generación de datos sintéticos de manipulación: la política entrenada puede ejecutar rollouts en Isaac Sim para recolectar trayectorias adicionales o detectar modos de fallo antes de transferir a hardware.
- Docencia y formación en robot learning: el proyecto está etiquetado como trabajo de curso de Physical AI (TAICA), así que es material didáctico directamente reutilizable para enseñar imitación, DAgger y evaluación en simulación.
- Punto de partida para transferencia a un Franka Panda real: la interfaz de entrada (dos cámaras 480×640 y estado de 9 dimensiones) y de salida (8 dimensiones) es la habitual en stacks de LeRobot, lo que facilita adaptar el checkpoint a un montaje físico con las mismas convenciones.
- Análisis de la contribución de las intervenciones expertas: al combinar demostraciones de máquina de estados con segmentos de takeover de dos iteraciones, el modelo permite estudiar cuánto aporta cada ronda de corrección humana a la tasa de éxito final.

## Benchmarks y rendimiento

| Métrica | Valor | Condiciones |
|---|---|---|
| Tasa de éxito en evaluación | 46/50 (92%) | Script `eval/cup_stacking_eval.py`, semilla 42 |
| Pasos de entrenamiento | 100.000 | Batch size 8, chunk size 100, semilla 1000 |
| Episodios de entrenamiento | 148 | Máquina de estados + HG-DAgger en dos iteraciones |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; no aplican a un modelo de robótica de este tipo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 51,7 millones de parámetros y pesos en safetensors de un repositorio de 0,2 GB, la huella en memoria es pequeña (del orden de cientos de MB en fp32), pero no se especifica el consumo real durante la inferencia con las dos cámaras de entrada.
- GPU recomendadas: no disponible. El entrenamiento y la evaluación se realizan en Isaac Sim, que requiere una GPU con soporte de ray tracing; no se indica el modelo concreto utilizado.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible. Por el tamaño del modelo (51,7 M de parámetros) es plausible que quepa en GPU de consumo, pero Isaac Sim impone sus propios requisitos de VRAM que no se detallan.
- Opciones de despliegue: LeRobot es la librería declarada; el checkpoint está en safetensors y se evalúa con `eval/cup_stacking_eval.py` sobre Isaac Sim. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. La comparación cualitativa posible se limita al propio linaje metodológico:

| Modelo | Arquitectura | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| cup-act-r1r2r3abb2 | ACT | 51,7 M | no aplica | 92% (46/50) en cup stacking | no disponible | Hugging Face, 27 descargas |
| ACT original (Zhao et al.) | ACT | no disponible | no aplica | no disponible | no disponible | paper y código públicos |
| Políticas de imitación comparables en LeRobot | no disponible | no disponible | no aplica | no disponible | no disponible | no disponible |

No se han encontrado en la información disponible otros checkpoints de ACT para la misma tarea de apilado de vasos con los que establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo solo está entrenado para la tarea de apilado de vasos con un Franka Panda en Isaac Sim; no generaliza a otras tareas ni a otros robots sin reentrenamiento.
- Evaluación en simulación: el 92% de éxito se mide en Isaac Sim con una semilla concreta (42); no hay evidencia de transferencia a hardware real ni de robustez frente a variaciones de iluminación, texturas o posiciones iniciales.
- Tamaño de evaluación reducido: 50 episodios y una sola semilla; no se reportan intervalos de confianza ni evaluación con múltiples semillas.
- Licencia no disponible: no se especifica la licencia del checkpoint ni la del dataset, lo que impide confirmar si el uso comercial está permitido.
- Dataset de origen con posible sesgo de recolección: 148 episodios generados por máquina de estados y por un único experto en dos iteraciones de HG-DAgger; la diversidad de comportamiento está acotada por ese proceso.
- Riesgo de sobreajuste al simulador y a las condiciones de la máquina de estados, especialmente en los modos de fallo que el gating automático no llegó a capturar.
- Sin información sobre cuantización ni sobre despliegue fuera de LeRobot, lo que limita las opciones de optimización en producción.
- El modelo no procesa lenguaje ni tiene capacidades de razonamiento simbólico; cualquier uso que requiera interpretación de instrucciones en texto queda fuera de su alcance.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DinoDitto/cup-act-r1r2r3abb2
- Dataset de entrenamiento: https://huggingface.co/datasets/DinoDitto/cup-stacking-r1r2r3abb2
- Código del proyecto: https://github.com/DinoDitto/physical-ai26-course-project
