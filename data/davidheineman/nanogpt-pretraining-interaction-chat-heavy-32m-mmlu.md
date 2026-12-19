# davidheineman/nanogpt-pretraining-interaction-chat-heavy-32m-mmlu

## Resumen

`nanogpt-32m-pretrain.chat-rl.mmlu` es un modelo de lenguaje de 32 millones de parametros desarrollado por davidheineman, construido sobre la arquitectura NanoGPT (transformer decoder-only de GPT-2) en PyTorch. El modelo parte de un preentrenamiento sobre una mezcla de datos conversacionales ("chat mixture") y se somete posteriormente a un ajuste fino con aprendizaje por refuerzo sobre la tarea `hinted-mmlu`, perteneciente al conjunto de datos `davidheineman/hinted-rl-tasks`.

Su relevancia es fundamentalmente experimental y educativa: se trata de una reproduccion a escala minima de un pipeline completo de preentrenamiento y RL, publicada con el codigo de arquitectura (`model.py`) y los pesos finales (`model.pt`) en el repositorio. No es un modelo orientado a produccion, sino a investigacion sobre tecnicas de refuerzo con modelos pequenos y reproducibles.

La model card es extremadamente escueta y no documenta hiperparametros, datos de entrenamiento detallados ni resultados de evaluacion, por lo que gran parte de las especificaciones se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (NanoGPT, estilo GPT-2) |
| Parametros totales | 32M (segun el nombre del modelo) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`model.pt`), con codigo de arquitectura en `model.py` |

## Arquitectura y entrenamiento

El modelo sigue la implementacion NanoGPT de Andrej Karpathy, un transformer decoder-only con atencion causal y capas de normalizacion tipo LayerNorm, disenado para entrenamiento y experimentacion a pequena escala. El sufijo `32m` indica un tamano de aproximadamente 32 millones de parametros, coherente con configuraciones NanoGPT de 6 capas y dimension de embedding de 384, aunque la model card no confirma la configuracion exacta.

El entrenamiento consta de dos fases: un preentrenamiento sobre una "chat mixture" (mezcla de datos conversacionales, sin detallar composicion ni numero de tokens) y un ajuste posterior mediante aprendizaje por refuerzo sobre la tarea `hinted-mmlu` del dataset `hinted-rl-tasks`. La model card indica que "the original model weights are unchanged", lo que sugiere que se conservan los pesos preentrenados originales junto a los pesos finales tras RL. No se documenta si se empleo RLHF, DPO, GRPO u otra variante de RL, ni el numero de pasos de optimizacion.

## Capacidades

- Generacion de texto autoregresiva en un transformer decoder-only de 32M de parametros.
- Resolucion de tareas de opcion multiple del tipo MMLU tras el ajuste con RL sobre `hinted-mmlu`.
- Interaccion conversacional basica, derivada del preentrenamiento sobre la mezcla de chat.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta capacidad multilingue especifica (idiomas no disponibles).
- No se documenta modo de razonamiento extendido, vision ni audio.

## Casos de uso

- Investigacion sobre aprendizaje por refuerzo en modelos pequenos: el modelo sirve como banco de pruebas reproducible para estudiar como afecta el RL a un transformer de 32M en tareas de opcion multiple, con codigo de arquitectura y pesos incluidos en el repositorio.
- Reproduccion de pipelines de preentrenamiento + RL: al publicar `model.py` y `model.pt`, permite reproducir el flujo completo (preentrenamiento con mezcla de chat y ajuste con `hinted-mmlu`) en hardware modesto.
- Evaluacion de tecnicas de "hinting" en RL: el dataset `hinted-rl-tasks` sugiere el uso de pistas en las tareas; el modelo permite medir el efecto de esas pistas en el rendimiento del ajuste.
- Educacion y docencia en IA: adecuado para explicar la arquitectura transformer, el preentrenamiento y el RL en un entorno de bajo coste computacional.
- Experimentos de ablacion sobre datos de preentrenamiento: la mezcla de chat permite comparar el efecto de distintos datasets conversacionales en un modelo de escala controlada.
- Generacion de texto en entornos con recursos muy limitados: con 32M de parametros puede ejecutarse en CPU o en GPU consumer de gama baja, aunque su calidad sera muy inferior a modelos de mayor escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion, pese a que el nombre del modelo hace referencia a MMLU.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,13 GB en fp32 (32M parametros x 4 bytes), unos 64 MB en fp16/bf16 y unos 32 MB en int8. El repositorio ocupa 0,3 GB, lo que incluye pesos y posiblemente artefactos de entrenamiento.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; tambien puede ejecutarse en CPU.
- Cabe en cualquier GPU consumer, incluso en GPUs integradas con poca memoria.
- Opciones de despliegue: al ser un modelo PyTorch con codigo propio (`model.py`), la inferencia se realiza cargando `model.pt` directamente con PyTorch. No se documenta exportacion a GGUF, vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nanogpt-32m-pretrain.chat-rl.mmlu | 32M | No disponible | No disponible | No disponible | Hugging Face |
| GPT-2 small (OpenAI) | 124M | 1024 tokens | No disponible en esta ficha | MIT (segun publicacion original) | Hugging Face |
| NanoGPT base (Karpathy) | ~124M | 1024 tokens | No disponible en esta ficha | MIT (repositorio) | GitHub / Hugging Face |

La comparativa es limitada porque la model card no aporta datos de rendimiento ni de licencia. Frente a GPT-2 small, este modelo es aproximadamente cuatro veces menor en parametros, lo que reduce su calidad general pero facilita experimentos de RL a bajo coste.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre una mezcla de chat sin detallar, es probable que herede sesgos de esos datos, pero no hay informacion al respecto.
- Riesgo de alucinacion: alto en terminos relativos, dado el tamano de 32M de parametros y la ausencia de evaluaciones que cuantifiquen su fiabilidad.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados, lo que impide garantizar su comportamiento fuera del ingles o de contextos cortos.
- Restricciones de licencia para uso comercial: la licencia no esta disponible, por lo que no se puede asumir uso comercial permitido; debe consultarse con el autor antes de cualquier despliegue.
- Caveats para produccion: el modelo esta orientado a investigacion y experimentacion, no a produccion; no hay garantias de calidad, seguridad ni soporte. La model card es minima y no documenta hiperparametros ni datos de entrenamiento, lo que dificulta la reproducibilidad completa.

## Enlaces

- Hugging Face: https://huggingface.co/davidheineman/nanogpt-pretraining-interaction-chat-heavy-32m-mmlu
- Dataset `hinted-rl-tasks` (tarea `hinted-mmlu`): https://huggingface.co/datasets/davidheineman/hinted-rl-tasks
- Repositorio NanoGPT de Karpathy (arquitectura base): https://github.com/karpathy/nanoGPT
