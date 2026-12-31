# hyu-nlp-eva-tam-66/CriPO

## Resumen

CriPO es un repositorio de investigacion que contiene los puntos de control (checkpoints) resultantes de reproducir el metodo CriPO (*Enhancing Rubric-based RL via Self-Distillation*, Xia et al., arXiv:2607.18082v4), un algoritmo de aprendizaje por refuerzo con auto-destilacion guiada por rubricas. El modelo publicado se obtiene por ajuste fino con RL de Qwen3 en dos tamanos, Qwen3-4B y Qwen3-1.7B, sobre los conjuntos RaR-Medicine y RaR-Science, con 400 pasos de entrenamiento por ejecucion.

El problema que aborda es la mejora del razonamiento en dominios cientificos y medicos mediante recompensas basadas en rubricas: el metodo identifica criterios de evaluacion no explorados en las respuestas de mayor puntuacion y los presenta a un modelo profesor, y aplica un profesor contrafactual a respuestas con ventaja negativa. La publicacion corresponde al usuario hyu-nlp-eva-tam-66 y no cuenta con espacio de modelo convencional documentado en castellano, por lo que la ficha se basa en la model card en coreano del repositorio.

Su relevancia actual es metodologica: documenta de forma reproducible una implementacion de CriPO sin `verl`, usando PyTorch, FlashAttention 2 y vLLM sobre 8 GPU H200 en BF16, e incluye los checkpoints de cuatro experimentos. El repositorio ocupa 64,4 GB y es un artefacto de experimentacion mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3 (causal LM) ajustado con RL mediante CriPO |
| Parametros totales | 1,7B y 4B segun checkpoint (modelos base Qwen3-1.7B y Qwen3-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens de prompt y 5.120 tokens de respuesta durante el entrenamiento; contexto nativo de Qwen3 no disponible en la informacion |
| Tipos de cuantizacion | no disponible (solo se publican pesos BF16 y estados FP32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16; copias FP32 de master y estados AdamW en checkpoints completos) |

## Arquitectura y entrenamiento

Los modelos base son Qwen3-1.7B y Qwen3-4B, transformers causales de atencion completa. El ajuste se realiza con CriPO, un algoritmo de RL tipo PPO con recompensa por rubricas. En cada paso se procesan 64 prompts y 8 respuestas generadas por prompt; el minibatch PPO es de 32 prompts, con tasa de aprendizaje 1e-6, coeficiente KL de referencia 1e-3, temperatura de generacion 1,0 y top-p 1,0 sin restriccion top-k. El recorte PPO es 0,2, el decaimiento de AdamW es 0,01 y la norma maxima de gradiente es 1,0. Se usan 400 pasos por experimento con semilla 42, y politicas y profesores en modo sin razonamiento.

La innovacion de CriPO reside en la destilacion autogenerada: a partir de la respuesta con mayor puntuacion se seleccionan hasta 3 criterios no explorados y de mayor peso para presentarselos a un profesor; la salida del profesor se excluye del retropropagado. La KL directa se calcula con los 64 tokens de mayor probabilidad del estudiante, limitando cada valor a 10 y descartando el 1% de cada extremo hasta acumular el 95% de la contribucion. Para respuestas con ventaja negativa se usa un profesor contrafactual que elige hasta 10 tokens con probabilidad menor que 0,1 y ajusta la ventaja a 0 o +0,1. El coeficiente de destilacion por defecto es 0,05 y se anula en los ultimos 100 pasos. La evaluacion de rubricas se realizo con Qwen3-32B y Qwen3-4B-Instruct-2507 a temperatura 0,1, eliminando preguntas superadas en 0,9 por el modelo Instruct.

## Capacidades

- Generacion de texto y razonamiento en dominios medico y cientifico, objetivo principal del ajuste con RaR-Medicine y RaR-Science.
- Respuestas en modo sin razonamiento (las politicas se entrenan con el modo de pensamiento desactivado).
- Ajuste por RL con recompensa por rubricas y auto-destilacion.
- Capacidades de tool calling y function calling: no disponibles de forma especifica en la informacion; hereda las de Qwen3 base no verificadas.
- Soporte multilingue: no disponible; el repositorio esta documentado en coreano.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma especifica.
- Capacidad especial: no disponible.

## Casos de uso

- Investigacion reproducible en RL basado en rubricas: el repositorio permite relanzar las cuatro condiciones (Qwen3-4B y Qwen3-1.7B sobre RaR-Medicine y RaR-Science) con `scripts/start.sh` y comparar contra el paper, lo que sirve para validar metodologia antes de adaptarla a otros dominios.
- Evaluacion de tecnicas de auto-destilacion: la implementacion (`cripo/core.py`, `cripo/learning.py`) permite aislar el predecesor (`--method grpo`) y medir el efecto de la destilacion con profesor sobre dominios de rubricas.
- Generacion de respuestas tecnicas en medicina y ciencia: con ventanas de hasta 1.024 tokens de prompt y 5.120 de respuesta, los checkpoints de 4B pueden servir como punto de partida para tareas de preguntas de opcion multiple y razonamiento explicativo en esos dominios.
- Aprendizaje por refuerzo con feedback automatico: el flujo de evaluacion con Qwen3-32B (o GPT-4o-mini con API) y el registro de adjudicaciones JSON se puede reutilizar como plantilla para entornos de RL con recompensa por rubricas en otras areas.
- Comparacion de checkpoints de 1,7B y 4B: los cuatro experimentos permiten estudiar el equilibrio coste-calidad entre modelos pequenos y medianos en el mismo entorno de entrenamiento.
- Docencia y formacion en RLHF/RLVR: los logs por paso (`metrics/*.json`), la configuracion (`configs/paper.json`) y el panel de W&B manual con 9 secciones y 60 paneles documentan el ciclo completo de experimentacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio preve evaluar en el paso 400 con conjuntos de validacion por dominio y benchmarks cruzados, y contempla una evaluacion con Qwen3-32B (tabla 6 del paper) y otra con GPT-4o-mini (tabla 1), pero no se proporcionan los valores obtenidos.

## Requisitos de hardware

- Entrenamiento registrado: 8 GPU H200, BF16 con 8 replicas de la politica y pesos maestros FP32 con estado AdamW distribuido; durante la seleccion, las GPU 0 y 1 alojan el modelo Instruct y las GPU 2 a 7 el Qwen3-32B, compartiendo proceso con el entrenamiento.
- VRAM estimada para inferencia: no disponible en la informacion. Por tamano, un 1,7B en BF16 requiere aproximadamente 3,4 GB solo de pesos y un 4B aproximadamente 8 GB; estas son estimaciones derivadas, no datos del repositorio.
- GPU recomendadas: no disponible. Los checkpoints de 1,7B y 4B caben en GPU de consumo de 16-24 GB en BF16, pero no se documenta soporte con cuantizacion.
- Despliegue: el repositorio usa vLLM y FlashAttention 2 en el entrenamiento; no se mencionan llama.cpp, Ollama, TGI ni pesos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CriPO (Qwen3-1.7B / 4B) | 1,7B y 4B | 1.024 prompt / 5.120 respuesta en entrenamiento | no disponible | no disponible | Hugging Face, repo de 64,4 GB |
| Qwen3-1.7B | 1,7B | contexto nativo de Qwen3 no disponible en esta ficha | no disponible | licencia de Qwen3 (consultar) | Hugging Face |
| Qwen3-4B | 4B | contexto nativo de Qwen3 no disponible en esta ficha | no disponible | licencia de Qwen3 (consultar) | Hugging Face |
| Qwen3-32B (profesor en CriPO) | 32B | no disponible | no disponible | licencia de Qwen3 (consultar) | Hugging Face |

No se dispone de datos de rendimiento de ninguno de los modelos en la informacion proporcionada, por lo que la comparativa es estructural.

## Limitaciones y advertencias

- Licencia no declarada: no hay licencia explicitada en los metadatos ni en la model card, lo que impide asumir uso comercial; ademas, hereda las restricciones de los modelos base Qwen3.
- Artefacto de investigacion: el repositorio se describe como reproduccion experimental con checkpoints en `ckpt/<run>/step_XXXX/`, no como un modelo afinado orientado a produccion.
- Idiomas no especificados: los datos de entrenamiento RaR-Medicine y RaR-Science están en coreano, por lo que el comportamento en castellano o ingles no esta documentado.
- Contexto limitado en entrenamiento: prompts de hasta 1.024 tokens y respuestas de hasta 5.120; los prompts que exceden el limite se descartan.
- Riesgo de alucinacion: inherente a modelos generativos de 1,7B y 4B en dominios medicos; no se han publicado evaluaciones de seguridad ni benchmarks.
- Reproducibilidad parcial: el propio repositorio declara que no se pudo confirmar el hardware exacto, los IDs tras la seleccion, parte del preprocesado y los ajustes aleatorios del paper original; se documentan diferencias en `DATA.md` y `artifacts/datasets.json`.
- Requisito de infraestructura elevado: el flujo completo exige 8 H200 y un despliegue con vLLM y FlashAttention 2.
- Los evaluaciones con GPT-4o-mini requieren API key y quedan en estado de espera sin ella.
- No se han publicado resultados de benchmarks de los checkpoints.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hyu-nlp-eva-tam-66/CriPO
- Paper CriPO: https://arxiv.org/pdf/2607.18082v4
- Modelos base: https://huggingface.co/Qwen/Qwen3-1.7B y https://huggingface.co/Qwen/Qwen3-4B
