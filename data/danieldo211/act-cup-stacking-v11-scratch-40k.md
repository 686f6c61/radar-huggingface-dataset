# DanielDo211/act-cup-stacking-v11-scratch-40k

## Resumen

ACT V11 — Scratch 40K es una política de robótica basada en la arquitectura ACT (Action Chunking Transformer) desarrollada por el usuario DanielDo211 y publicada en Hugging Face. El modelo resuelve la tarea de apilamiento de vasos (cup stacking) con un brazo robótico Franka Panda en entorno simulado, y ha sido entrenado durante 40.000 actualizaciones con una cabeza ACT nueva y un backbone ResNet18 preentrenado en ImageNet.

Se trata de un modelo de imitación (behavior cloning) de tamaño reducido —51,7 millones de parámetros— orientado a la investigación en manipulación robótica y no a tareas de lenguaje. Su relevancia radica en que sirve como referencia reproducible de entrenamiento desde cero sobre el dataset Cup Stacking V11, con resultados de evaluación publicados (87 éxitos en 100 episodios simulados) que permiten comparar configuraciones de entrenamiento.

El checkpoint se distribuye en formato safetensors dentro del ecosistema LeRobot, junto con configuración, preprocesador y postprocesador con estadísticas de normalización. No hay información sobre licencia ni idiomas, y el rendimiento en robots reales no está establecido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) con backbone ResNet18 preentrenado en ImageNet |
| Parametros totales | 51.673.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica / no disponible (modelo de política robótica, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (LeRobot) |
| Libreria | lerobot |
| Pipeline | robotics |
| Tamano del repositorio | 0,2 GB |
| Dataset de entrenamiento | DanielDo211/cup-stacking-v11-full |
| Seed de entrenamiento | 42 |
| Batch size | 4 |
| Learning rate | 1e-5 (política y backbone) |
| Actualizaciones de entrenamiento | 40.000 |
| Chunk size / action horizon | 100 |
| SHA-256 del modelo | 8ca6a7e522bae4bf3e9a48f026f02883e9221eddda047b7bae982e4f5338971f |

## Arquitectura y entrenamiento

El modelo implementa la arquitectura ACT (Action Chunking Transformer), un enfoque de aprendizaje por imitación que predice bloques de acciones futuras (chunks) en lugar de acciones individuales, lo que reduce el error de acumulación en tareas de manipulación de precisión. El backbone visual es una ResNet18 preentrenada en ImageNet, y la cabeza ACT se inicializó desde cero ("scratch"). La entrada combina dos cámaras: una frontal y otra en la muñeca del robot.

El entrenamiento se realizó sobre el dataset Cup Stacking V11 durante 40.000 actualizaciones, con seed 42, batch size 4 y una tasa de aprendizaje de 1e-5 tanto para la política como para el backbone. El checkpoint publicado excluye el estado del optimizador. El repositorio incluye el preprocesador y el postprocesador con las estadísticas de normalización necesarias para la inferencia, y los metadatos de entrenamiento conservan rutas relativas del espacio de trabajo original.

## Capacidades

- Generación de acciones de manipulación robótica en chunks de hasta 100 pasos (action horizon 100).
- Control de un brazo Franka Panda en simulación para la tarea específica de apilamiento de vasos.
- Procesamiento de observaciones multimodales: cámara frontal y cámara de muñeca.
- Ejecución con ensamblado temporal (temporal ensembling) opcional; en la evaluación publicada se desactivó.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, razonamiento simbólico, código, matemáticas ni tool calling.
- No dispone de modo de razonamiento (thinking), visión generalista, audio ni capacidades multilingües.

## Casos de uso

- Investigación en aprendizaje por imitación: el modelo sirve como punto de partida reproducible (seed 42, hiperparámetros documentados) para estudiar el efecto del número de actualizaciones, el tamaño de chunk o el backbone en tareas de manipulación.
- Benchmark de políticas robóticas en simulación: al reportar 87/100 éxitos en Public-CupStacking-Eval-v0, permite comparar variantes de ACT o de otros métodos de behavior cloning bajo las mismas condiciones de evaluación.
- Desarrollo de pipelines de evaluación con LeRobot: el repositorio incluye preprocesador y postprocesador con estadísticas de normalización, lo que facilita integrar el modelo en scripts de rollout paralelo (la evaluación usó cuatro entornos en paralelo).
- Estudio de transferencia sim-to-real: aunque el rendimiento en robots reales no está establecido, el modelo puede emplearse como política inicial para experimentos de fine-tuning en un Franka Panda físico.
- Docencia y formación en robótica: el tamaño reducido (51,7 M de parámetros, 0,2 GB) y la ausencia de estado del optimizador hacen del checkpoint un ejemplo ligero y manejable para explicar action chunking y ensamblado temporal.
- Análisis de sensibilidad a la horizonte de acción: con chunk size y action horizon de 100, es un caso práctico para medir cómo varía la tasa de éxito al reducir o ampliar el horizonte de predicción.
- Reproducción de experimentos: la inclusión de rutas relativas y metadatos de entrenamiento permite reconstruir el flujo de entrenamiento original para auditoría o replicación.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| Public-CupStacking-Eval-v0 | 87 éxitos / 100 episodios simulados | Seed 42, cuatro entornos en paralelo, cámaras frontal y de muñeca, chunk size y action horizon 100, temporal ensembling desactivado |

El checkpoint fue seleccionado utilizando estos mismos resultados de desarrollo, por lo que la métrica puede estar sesgada por la selección. El rendimiento en otras seeds y en robots reales no está establecido por esta puntuación. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros en safetensors (0,2 GB de repositorio), el peso en precisión completa ronda los 200 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU con al menos 2-4 GB de VRAM sería suficiente para la política, aunque el rendimiento real depende del simulador y de los renderizados de cámara.
- Cabe en GPU consumer: sí, previsiblemente en cualquier RTX o equivalente moderna; no hay requisitos publicados que lo contradigan.
- Opciones de despliegue: LeRobot (librería declarada en el repositorio); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. La evaluación se realizó con cuatro entornos en paralelo, pero no se publican tiempos por episodio ni FPS.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo pertenece a la categoría de políticas ACT para manipulación robótica en simulación, pero no se incluyen referencias a alternativas concretas (otras variantes de ACT, Diffusion Policy u otros métodos de behavior cloning) ni datos comparativos de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documentan sesgos específicos más allá de los inherentes al dataset de simulación Cup Stacking V11.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de generalización deficiente fuera de la distribución de entrenamiento (otras seeds, posiciones de vasos no vistas, iluminación distinta).
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto ni tiene ventana de contexto lingüística.
- Restricciones de licencia: la licencia no está disponible, por lo que no puede asumirse uso comercial sin consultar al autor.
- El rendimiento en robots reales no está establecido; la métrica de 87/100 corresponde únicamente a simulación y a una seed concreta.
- El checkpoint fue seleccionado con los mismos resultados de evaluación reportados, lo que introduce un sesgo de selección en la métrica publicada.
- El estado del optimizador está excluido, por lo que no es posible reanudar el entrenamiento exactamente desde este checkpoint.
- Los metadatos de entrenamiento conservan rutas relativas del espacio de trabajo original, lo que puede requerir ajustes al reproducir el flujo.
- No se proporcionan tipos de cuantización ni guías de despliegue fuera de LeRobot.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DanielDo211/act-cup-stacking-v11-scratch-40k
- Dataset de entrenamiento: https://huggingface.co/datasets/DanielDo211/cup-stacking-v11-full
