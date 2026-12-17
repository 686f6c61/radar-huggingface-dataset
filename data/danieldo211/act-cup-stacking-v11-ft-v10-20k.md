# DanielDo211/act-cup-stacking-v11-ft-v10-20k

## Resumen

ACT V11 — FT-V10 20K es un checkpoint de política robótica basado en la arquitectura ACT (Action Chunking Transformer) del ecosistema LeRobot, desarrollado por el usuario DanielDo211. El modelo está entrenado para la tarea de apilamiento de vasos (cup stacking) con un brazo robótico Franka Panda en entorno simulado. No es un modelo de lenguaje: se trata de un policy de imitación que mapea observaciones visuales (cámaras frontal y de muñeca) a secuencias de acciones motoras.

El checkpoint parte de un fine-tune previo (V10, 10K actualizaciones) y se selecciona tras 20.000 actualizaciones adicionales de un run de 30.000. Con 51.673.736 parámetros y un tamaño de repositorio de 0,2 GB, es un modelo compacto orientado a investigación en robótica y aprendizaje por imitación. Su relevancia radica en ser un ejemplo reproducible de entrenamiento de políticas visuomotoras con LeRobot, con métricas de evaluación explícitas en simulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), política de imitación visuomotora |
| Parametros totales | 51.673.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; chunk size y action horizon de 100) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; modelo de robótica) |
| Licencia | no disponible |
| Formato de pesos | safetensors (LeRobot ACT policy, con configuración y pre/postprocesadores) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT (Action Chunking Transformer), un transformer que predice chunks de acciones futuras a partir de observaciones visuales y de estado del robot. La configuración de evaluación indica el uso de dos cámaras (frontal y de muñeca), chunk size y action horizon de 100, y ensamblado temporal desactivado durante la evaluación.

El entrenamiento se realizó sobre el dataset Cup Stacking V11 (`DanielDo211/cup-stacking-v11-full`), con semilla 42, batch size 4 y learning rate 1e-5 tanto para la política como para el backbone. El checkpoint se inicializó desde el fine-tune V10 (10K actualizaciones) y se seleccionó a las 20.000 actualizaciones adicionales de un run de 30.000. El estado del optimizador no se incluye en el repositorio. No se dispone de información sobre el número total de tokens, composición del dataset ni uso de RLHF/DPO (no aplica a un policy de imitación).

## Capacidades

- Generación de acciones motoras para un brazo Franka Panda en tareas de apilamiento de vasos en simulación.
- Procesamiento de observaciones multimodales: cámara frontal y cámara de muñeca.
- Predicción de chunks de acciones con horizonte de 100 pasos.
- Integración con el ecosistema LeRobot (preprocesador, postprocesador y estadísticas de normalización incluidas).
- Ejecución en entornos paralelos de simulación (evaluado con cuatro entornos paralelos).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no aplica).

## Casos de uso

- Investigación en aprendizaje por imitación: el modelo sirve como referencia reproducible para comparar políticas ACT en tareas de manipulación, dado que el checkpoint, la configuración y las estadísticas de normalización están incluidos en el repositorio.
- Evaluación de pipelines de simulación: puede cargarse en Public-CupStacking-Eval-v0 con cuatro entornos paralelos para medir tasa de éxito de forma consistente con la metodología del autor.
- Desarrollo de políticas robóticas con LeRobot: el modelo se carga directamente mediante el ID del repositorio y puede servir como punto de partida para fine-tuning en tareas relacionadas de manipulación.
- Benchmarking de arquitecturas de chunking: al usar chunk size y action horizon de 100 con ensamblado temporal desactivado, es útil para estudiar el efecto del horizonte de predicción en tareas de apilamiento.
- Prototipado de control visuomotor: permite validar el flujo completo de observación (dos cámaras) a acción en un entorno simulado antes de transferir a hardware real.
- Estudio de transferencia sim-a-real: aunque el rendimiento en robots reales no está establecido, el checkpoint puede usarse como base para experimentos de transferencia y ajuste fino con datos reales.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tasa de exito en Public-CupStacking-Eval-v0 (seed 42) | 87/100 episodios simulados |
| Configuracion de evaluacion | 4 entornos paralelos, camaras frontal y de muñeca, chunk size y action horizon 100, ensamblado temporal desactivado |

El checkpoint fue seleccionado usando estos resultados de desarrollo, por lo que la métrica puede estar sesgada hacia la selección. El rendimiento en otras semillas y en robots reales no está establecido por esta puntuación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 millones de parámetros en safetensors (repo de 0,2 GB), la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM es suficiente.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU moderna de consumo (por ejemplo, RTX 3060 o superior), aunque no hay datos oficiales.
- Opciones de despliegue: LeRobot (carga mediante el ID del repositorio); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia conceptual, otros checkpoints ACT del ecosistema LeRobot podrían ser alternativas, pero no se han encontrado datos concretos para comparar parámetros, contexto, rendimiento, licencia ni disponibilidad.

## Limitaciones y advertencias

- El rendimiento de 87/100 se obtuvo en una única semilla (42) y con selección del checkpoint sobre esos mismos resultados de desarrollo; no hay garantía de generalización a otras semillas.
- El rendimiento en robots reales no está establecido; el modelo está entrenado y evaluado en simulación.
- La licencia no está disponible, lo que impide confirmar si se permite uso comercial.
- No se incluye el estado del optimizador, por lo que no es directamente reanudable para continuar el entrenamiento desde el punto exacto.
- Los metadatos de entrenamiento conservan rutas relativas del espacio de trabajo original, lo que puede requerir ajustes al cargar el modelo en otro entorno.
- No hay información sobre sesgos, alucinación o limitaciones de idioma (no aplican a un policy robótico), pero sí existe el riesgo inherente de fallos en la ejecución motora fuera de la distribución de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/DanielDo211/act-cup-stacking-v11-ft-v10-20k
- Dataset: https://huggingface.co/datasets/DanielDo211/cup-stacking-v11-full
