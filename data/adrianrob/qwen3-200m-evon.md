# adrianrob/qwen3-200m-evon

## Resumen

Qwen3-200M (EVON, variante unwhitened prior) es un modelo de lenguaje de 232,4 millones de parametros derivado de la arquitectura Qwen3, entrenado por el usuario adrianrob mediante Megatron-LM con el optimizador bayesiano EVON. El entrenamiento se realizo sobre FineWeb-Edu 350BT durante 80 tokens por parametro (TPP) con una longitud de secuencia de 512 y un schedule WSD con un 30 % de fase de decaimiento.

El modelo no es un checkpoint estandar de Qwen3: incorpora el estado posterior completo de EVON en `optimizer.pt`, lo que permite realizar Bayesian Model Averaging (BMA) mediante muestreo de la posterior. La variante "unwhitened prior" aplica el termino de atraccion de la prior BLR fuera del proceso de blanqueado Newton-Schulz (`--evon_split_prior_whiten`), una decision de diseno experimental orientada a estudiar el efecto de la prior bayesiana sobre el entrenamiento.

Es relevante en el contexto de investigacion sobre optimizadores bayesianos para LLMs: el autor publica tanto los pesos medios como una evaluacion calibrada con BMA@128, mostrando mejoras marginales pero consistentes en perdida de validacion y en tareas de seleccion multiple (MARS-M). Su tamano reducido (232 M) lo hace adecuado para experimentacion academica y validacion de metodos, no para despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (decoder-only), entrenado con Megatron-LM |
| Parametros totales | 232.430.848 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens durante el entrenamiento; contexto maximo de inferencia no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos en safetensors; no hay GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | no disponible (entrenado sobre FineWeb-Edu, mayoritariamente ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), mas `optimizer.pt`, `training_state.json` y `rng_state_rank*.json` |
| Tokenizador | `HuggingFaceTB/cosmo2-tokenizer` |
| Tamano del repositorio | 20,1 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 en su variante de 200 M de parametros (232,4 M reales), implementada sobre Megatron-LM. Se entreno con el optimizador EVON en su variante `evon_adam` con `evon_split_prior_whiten`, `samebatch4+declrcov`, `wd=3.0e-7`, `ess=3.0e9`, `lr_cov=2.0e-4` y `hess_init=2.5e-5`. El batch total fue de 2048 secuencias de 512 tokens, y se consumieron 80 tokens por parametro sobre el corpus FineWeb-Edu 350BT con schedule WSD y un 30 % de fraccion de decaimiento.

La innovacion tecnica principal es la inclusion del estado posterior de EVON (covarianza/precondicionador aprendidos) en `optimizer.pt`, lo que permite generar muestras de la posterior y aplicar Bayesian Model Averaging en inferencia. La variante "unwhitened prior" separa el termino de atraccion de la prior BLR del proceso de blanqueado Newton-Schulz, una modificacion experimental respecto a la formulacion estandar de EVON. No se especifica si hubo fases de RLHF, DPO o ajuste por instrucciones; el checkpoint parece ser exclusivamente de preentrenamiento.

## Capacidades

- Generacion de texto autoregresiva en ingles (corpus de entrenamiento FineWeb-Edu).
- Modelado de lenguaje y evaluacion de perplejidad sobre dominios educativos y web de calidad.
- Razonamiento basico y seleccion multiple: evaluado en las tareas MARS-M de dos disparos (two-shot) y de seis tareas normalizadas.
- Soporte de Bayesian Model Averaging mediante muestreo de la posterior usando `optimizer.pt` (BMA@128 con temperatura calibrada `T* = 0.7859`).
- No se documenta soporte de tool calling, function calling, modo agente ni razonamiento multi-paso.
- No se documenta capacidad multimodal (vision, audio) ni modo thinking.
- Capacidades multilingues no disponibles; el entrenamiento se realizo sobre FineWeb-Edu, predominantemente en ingles.

## Casos de uso

- Investigacion sobre optimizadores bayesianos: el checkpoint permite reproducir y extender los experimentos de EVON, comparando pesos medios frente a BMA con la posterior almacenada en `optimizer.pt`. Es el caso de uso principal dado que el modelo se publica como artefacto de investigacion.
- Validacion de tecnicas de BMA en modelos pequenos: con 232 M de parametros y 20,1 GB de repositorio, se puede ejecutar el muestreo de la posterior en una unica GPU consumer para estudiar el efecto de la calibracion de temperatura (`T*`) sobre la perdida de validacion.
- Experimentos de ablacion sobre la variante unwhitened prior: permite comparar el efecto de `evon_split_prior_whiten` frente a la formulacion estandar de EVON en un regimen de 80 TPP, un punto de comparacion poco frecuente en la literatura.
- Evaluacion en tareas de seleccion multiple de few-shot: las metricas MARS-M publicadas (two-shot macro accuracy y NLL por eleccion) sirven como linea base reproducible para nuevos metodos de evaluacion o ajuste.
- Prototipado de pipelines de entrenamiento Megatron-LM: el repositorio incluye `training_state.json` y estados RNG por rank, utiles para reanudar o auditar el entrenamiento en entornos de investigacion.
- Fine-tuning academico de modelos pequenos: con licencia Apache 2.0 y 232 M de parametros, es viable ajustarlo en una GPU consumer para tareas especificas de dominio en ingles, siempre que se asuma su contexto limitado de 512 tokens.

## Benchmarks y rendimiento

| Metrica | Pesos medios | EVON BMA@128 calibrado (`T* = 0.7859`) |
|---|---:|---:|
| FineWeb-Edu validation loss (T80, eval 1-GPU; 8-GPU registrado `2.7125`) | 2.7126 | 2.7115 (-0.001146 nats) |
| MARS-M 8 tareas, two-shot macro accuracy | 48,27 % | 48,10 % (+0,98 % frente a 200M AdamW) |
| MARS-M 6 tareas, accuracy normalizada | 54,22 % | 54,32 % (+1,47 % frente a 200M AdamW) |
| MARS-M 8 tareas, NLL medio por eleccion | 4,6706 | 4,6660 (-0,0046 de ganancia BMA; -0,0985 frente a 200M AdamW) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,5 GB para los pesos (232 M de parametros), mas overhead de activaciones y KV cache; en la practica cabe holgadamente en cualquier GPU con 4 GB o mas.
- Para el muestreo BMA es necesario cargar `optimizer.pt`, que eleva el requisito de almacenamiento y memoria muy por encima de los pesos: el repositorio completo ocupa 20,1 GB, por lo que se recomienda al menos 24 GB de VRAM o descarga selectiva del estado posterior.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4070, RTX 4090) es suficiente para inferencia con pesos medios; para BMA con la posterior completa se recomienda RTX 4090, A100 o H100.
- Opciones de despliegue: al ser un checkpoint crudo de Megatron-LM con tokenizador cosmo2, no hay integracion directa documentada con vLLM, llama.cpp, Ollama o TGI; seria necesario convertir los pesos a un formato compatible (por ejemplo, transformers) antes de usar esos motores.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---|---|---|---|
| Qwen3-200M EVON (este modelo) | 232,4 M | 512 (entrenamiento) | Apache 2.0 | Hugging Face, checkpoint Megatron-LM | Incluye estado posterior EVON para BMA |
| Qwen3-0.6B | ~600 M | no disponible en esta ficha | Apache 2.0 | Hugging Face | Modelo oficial de la familia Qwen3, aproximadamente 2,6 veces mayor |
| Modelos tipo GPT-2 small / Pythia-160M | 124-160 M | 1024-2048 | MIT / Apache 2.0 | Hugging Face | Alternativas de tamano comparable para investigacion, sin soporte BMA |

La comparativa detallada con datos de rendimiento no esta disponible en la informacion proporcionada; las cifras de MARS-M del modelo solo se comparan internamente frente a un baseline de 200M entrenado con AdamW.

## Limitaciones y advertencias

- Modelo de investigacion: no es un checkpoint oficial de Qwen y no ha pasado por fases de ajuste por instrucciones ni de alineacion; no debe usarse como asistente conversacional en produccion.
- Contexto de entrenamiento limitado a 512 tokens; no hay evidencia de extension de contexto ni de evaluacion con secuencias mas largas.
- Entrenado sobre FineWeb-Edu, un corpus predominantemente en ingles; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea pobre.
- Riesgo de alucinacion alto en tareas abiertas dado su tamano y la ausencia de RLHF/DPO.
- Sesgos heredados del corpus FineWeb-Edu (sesgo web y academico en ingles); no se han publicado analisis de sesgo.
- El uso de `optimizer.pt` para BMA requiere cargar un estado de 20,1 GB; no es un flujo de despliegue estandar y puede presentar incompatibilidades con frameworks de inferencia convencionales.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no esta disenado ni validado para ello; cualquier uso en produccion requeriria evaluacion propia.
- No se distribuyen cuantizaciones GGUF ni versiones optimizadas para llama.cpp, lo que anade friccion para despliegues ligeros.
- El checkpoint es un formato crudo de Megatron-LM; la carga en `transformers` no esta garantizada sin conversion previa.

## Enlaces

- Hugging Face: https://huggingface.co/adrianrob/qwen3-200m-evon
- Tokenizador utilizado: https://huggingface.co/HuggingFaceTB/cosmo2-tokenizer
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios adicionales ni demos asociados al modelo.
