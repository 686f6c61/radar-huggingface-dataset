# Autobrik/ecse552-act-idm-E

## Resumen

Autobrik/ecse552-act-idm-E es un modelo de política robótica basado en ACT (Action Chunking with Transformers) entrenado para el proyecto de la asignatura ECSE 552 de la Universidad McGill, titulado *Learning to Manipulate a New Object from Action-Free Videos*. El modelo aprende a manipular un objeto nuevo a partir de vídeos sin acciones, un escenario de imitación donde las demostraciones no incluyen las etiquetas de acción del robot. Se trata de una implementación sin modificar del ACT original de tonyzhaozh, adaptada al conjunto de datos Autobrik/ecse552-ocbench-block.

El modelo resuelve la predicción de acciones de control robótico (objetivos de articulación absolutos, 7 dimensiones) a partir únicamente de imágenes de cámara, sin estado del robot (el estado se pone a cero). Emplea una arquitectura transformer con troceado de acciones (chunk 20 a 10 Hz, es decir, 2 segundos de horizonte), en lugar de los 100 pasos a 50 Hz del ACT original.

Es relevante como artefacto de investigación reproducible: incluye varios entrenamientos por número de demostraciones y semilla, con checkpoints de validación y selección, estadísticas del conjunto de datos y metadatos de procedencia. No es un modelo de lenguaje ni un modelo generalista; su alcance es estrictamente la política de manipulación robótica dentro del entorno de benchmark ocbench-block.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con troceado de acciones |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (horizonte de acción: chunk 20 a 10 Hz, 2 s) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | checkpoints PyTorch (`.ckpt`), más `dataset_stats.pkl` y JSON de metadatos |

## Arquitectura y entrenamiento

El modelo es una copia sin modificar del ACT original (tonyzhaozh/act), un transformer que predice secuencias de acciones (chunks) a partir de observaciones visuales. Las diferencias respecto al ACT estándar son: entrada solo de imágenes (el estado del robot se pone a cero), 7 dimensiones de acción rellenadas con ceros hasta las 14 del upstream, episodios de longitud variable y un chunk de 20 pasos a 10 Hz (2 segundos), frente a los 100 pasos a 50 Hz del original. Las acciones son objetivos de articulación absolutos.

El entrenamiento se realizó sobre el conjunto de datos Autobrik/ecse552-ocbench-block en la revisión `d78127c54822c93b135ceb3aac5ae56e9f9030fa`. El proyecto aborda el aprendizaje de manipulación a partir de vídeos sin acciones, por lo que se emplean colecciones con etiquetas oracle (d) y objetivos pseudo-etiquetados para (b)/(c), listadas en `act_run.json` (`data.collections`). No se dispone de información sobre el número de tokens, composición exacta del dataset ni uso de RLHF/DPO.

## Capacidades

- Predicción de acciones de control robótico (objetivos de articulación absolutos, 7 dimensiones) a partir de imágenes.
- Aprendizaje por imitación con troceado de acciones (chunk 20 a 10 Hz).
- Funcionamiento sin estado del robot (entrada solo visual).
- Soporte de episodios de longitud variable.
- Entrenamiento sobre múltiples colecciones de datos (oracle y pseudo-etiquetadas).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales fuera de la política robótica.

## Casos de uso

- Manipulación de objetos nuevos en laboratorio: el modelo predice objetivos de articulación a partir de vídeos de demostración sin acciones, adecuado para experimentos de imitación en el benchmark ocbench-block.
- Investigación en aprendizaje por imitación: sirve como referencia reproducible con múltiples semillas y números de demostraciones para comparar métodos de etiquetado pseudo-supervisado.
- Evaluación de políticas en simulación: los checkpoints `selected.ckpt` permiten ejecutar rollouts de validación y test sobre el entorno de benchmark.
- Estudio de robustez ante ausencia de estado: al poner el estado del robot a cero, el modelo permite analizar cuánto depende la política de la información visual.
- Reproducción de experimentos académicos: la estructura `n<demos>/seed<k>/` facilita repetir configuraciones y comparar pérdidas de validación.
- Docencia y formación: útil como ejemplo práctico de ACT adaptado a un dominio concreto en un curso de robótica o aprendizaje automático.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 2,0 GB, lo que da una orientación del orden de magnitud de los checkpoints.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante `action_free.act_original.ActPolicy("n300/seed0/selected.ckpt", device)`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Autobrik/ecse552-act-idm-E | no disponible | no disponible (chunk 20 a 10 Hz) | no disponible | MIT | Hugging Face |
| ACT original (tonyzhaozh/act) | no disponible | chunk 100 a 50 Hz | no disponible | no disponible en la información | GitHub |
| Otros modelos de imitación robótica | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo específico para el benchmark ocbench-block; no generaliza a otras tareas o entornos sin reentrenamiento.
- Entrada solo visual con estado del robot a cero: puede degradarse en escenarios donde el estado sea informativo.
- Acciones limitadas a 7 dimensiones rellenadas a 14; no cubre configuraciones de robot distintas.
- Sin datos de benchmarks ni métricas de éxito publicadas; el rendimiento real es desconocido.
- Riesgo de sobreajuste a las colecciones de entrenamiento y a las pseudo-etiquetas.
- Licencia MIT permite uso comercial, pero no se documentan restricciones adicionales ni garantías.
- No es un modelo de lenguaje: no admite prompts en lenguaje natural ni capacidades conversacionales.
- Fecha de creación y actualización en 2026; el artefacto puede quedar obsoleto frente a versiones posteriores.

## Enlaces

- Hugging Face: https://huggingface.co/Autobrik/ecse552-act-idm-E
- Dataset: https://huggingface.co/datasets/Autobrik/ecse552-ocbench-block
- Repositorio ACT original: https://github.com/tonyzhaozh/act
- Código del proyecto: https://github.com/BrikHMP18/ecse-552-project
