# ExemplumLab/granite-4.1-3b-http-api-lora-v1

## Resumen

`ExemplumLab/granite-4.1-3b-http-api-lora-v1` es un adaptador LoRA de tipo SFT (supervised fine-tuning) publicado por ExemplumLab sobre el modelo base `ibm-granite/granite-4.1-3b` de IBM. El adaptador está especializado en una tarea concreta: la generación y manejo de llamadas a una API HTTP, segun se deduce del slug `http-api` y del pack de evaluacion incluido. No es un modelo completo, sino un conjunto de pesos PEFT que debe cargarse sobre el modelo base fijado.

El release es deliberadamente acotado: incluye únicamente los ficheros del adaptador (`adapter_model.safetensors`, `adapter_config.json`, tokenizer y plantilla de chat), evidencias de evaluacion y checksums de integridad. No se distribuyen pesos fusionados, GGUF ni bundles MLX. El modelo base tiene 3.000 millones de parametros y el adaptador se ha medido en bf16 con vLLM 0.10.2 a 4096 tokens de contexto sobre una RTX 4500 Ada, con una huella de 8,17 GiB no-KV y una recomendación de 10 GB de VRAM para dejar margen a la caché KV.

La relevancia de esta ficha es limitada: se trata de un adaptador de nicho con cero descargas y cero likes en el momento de la consulta, sin resultados de benchmarks generales publicados y sin enlaces externos verificables. Su interes radica en documentar el patron de despliegue de adaptadores LoRA task-scoped sobre modelos Granite pequenos y en la trazabilidad de su evaluacion determinista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Granite 4.1 3B); adaptador LoRA PEFT |
| Parametros totales | 3,0 B (modelo base); tamano del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (medido en la evaluacion del adaptador) |
| Tipos de cuantizacion | bf16 (unico formato reportado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); sin GGUF ni MLX en este release |

## Arquitectura y entrenamiento

El adaptador se entrena mediante `sft_lora` (supervised fine-tuning con LoRA) sobre `ibm-granite/granite-4.1-3b`, un transformer decoder-only de 3.000 millones de parametros. No se especifica en la informacion disponible el rango de LoRA, el alpha, los modulos objetivo, el numero de tokens de entrenamiento ni la composicion del dataset. Tampoco se indica si hubo etapas de RLHF o DPO; el metodo declarado es exclusivamente SFT con LoRA.

La innovacion tecnica destacable no esta en la arquitectura, sino en el formato de release: el autor incluye un `manifest.json` con metadatos y checksums SHA-256, un fichero `SHA256SUMS` para verificar la integridad de todos los artefactos, y un directorio `eval/` con evidencias de evaluacion (`dev-http-api-2027-01.json`, `summary.json`, `training-metrics.json`). La evaluacion reportada es un pack determinista de 30 casos sobre la tarea `http-api` (version `2027-01`), con 30/30 aprobados en estado `verified`. El autor advierte explicitamente que estas puntuaciones son mediciones deterministas de un dev-pack y no constituyen afirmaciones de capacidad general.

## Capacidades

- Generacion de texto y seguimiento de instrucciones heredados del modelo base Granite 4.1 3B.
- Especializacion en tareas de API HTTP: generacion y manejo de llamadas a endpoints HTTP, segun el slug y el pack de evaluacion `http-api`.
- Carga mediante PEFT sobre el modelo base fijado (`ibm-granite/granite-4.1-3b`), con tokenizer y plantilla de chat propios incluidos en el adaptador.
- Capacidades de tool calling, agentes, razonamiento multi-paso, matematicas, codigo o vision: no disponibles en la informacion proporcionada para este adaptador.
- Capacidades multilingues: no disponibles.
- Modo thinking: no disponible.

## Casos de uso

- Integracion en pipelines de automatizacion de API HTTP: el adaptador puede cargarse sobre el modelo base para generar y estructurar llamadas a endpoints REST a partir de instrucciones en lenguaje natural, aprovechando la especializacion `http-api` medida en el dev-pack de 30 casos.
- Prototipado rapido de clientes HTTP asistidos por LLM: al ser un adaptador LoRA de 0,1 GB de repo, se puede superponer a una instancia existente del modelo base en vLLM sin duplicar los pesos completos, lo que facilita experimentar con la tarea HTTP en entornos de desarrollo.
- Evaluacion reproducible de adaptadores task-scoped: el release incluye `manifest.json`, `SHA256SUMS` y un pack de evaluacion determinista, lo que lo convierte en un caso de estudio util para equipos que quieran auditar la trazabilidad de un adaptador antes de desplegarlo.
- Despliegue en GPU de gama media: con una huella medida de 8,17 GiB no-KV en bf16 a 4096 tokens sobre RTX 4500 Ada y una recomendacion de 10 GB de VRAM, el adaptador cabe en GPU profesionales de 16 GB o superiores para tareas de inferencia acotadas.
- Servicio interno de bajo trafico: para un endpoint interno que traduzca peticiones de usuario en llamadas HTTP, el coste de servir un modelo de 3B con un adaptador LoRA es inferior al de un modelo mayor, y la especializacion reduce la necesidad de prompting extenso.
- Base para fine-tuning incremental: el adaptador puede servir como punto de partida para nuevos ajustes sobre la misma tarea HTTP sin partir de cero, siempre que se respete la licencia Apache 2.0 y el modelo base identificado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica evaluacion reportada es la del pack especifico de la tarea:

| Pack | Version | Aprobados | Total | Estado |
|---|---|---:|---:|---|
| `http-api` | `2027-01` | 30 | 30 | verified |

El autor indica que estas puntuaciones son mediciones deterministas de un dev-pack y no deben interpretarse como capacidad general del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: 8,17 GiB no-KV medidos en bf16 a 4096 tokens de contexto con vLLM 0.10.2 (pesos 6,44 GiB, activacion pico 0,93 GiB, no-torch 0,02 GiB, CUDA graph 0,78 GiB); el autor recomienda 10 GB para dejar margen a la cache KV.
- GPU recomendadas: RTX 4500 Ada es la plataforma medida; por huella de memoria, cabria en cualquier GPU con 10 GB o mas de VRAM en bf16.
- Cabe en GPU consumer: si, en tarjetas con al menos 10-12 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090) siempre que se respete el margen de cache KV.
- Opciones de despliegue: vLLM 0.10.2 es la unica verificada en la informacion disponible; carga del adaptador mediante PEFT y Transformers (`PeftModel.from_pretrained`). No se distribuyen GGUF ni MLX en este release, por lo que llama.cpp, Ollama y MLX no son aplicables sin fusionar y convertir previamente los pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del adaptador frente a alternativas, y el modelo base Granite 4.1 3B no cuenta con metricas publicadas en la informacion proporcionada. La comparativa se limita a caracteristicas estructurales:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `ExemplumLab/granite-4.1-3b-http-api-lora-v1` | 3,0 B (base) + LoRA | 4096 (medido) | Apache 2.0 | safetensors (adaptador PEFT) | Task-scoped `http-api`, 30/30 en dev-pack |
| `ibm-granite/granite-4.1-3b` | 3,0 B | no disponible | Apache 2.0 | safetensors | Modelo base sin especializacion |
| Otros adaptadores LoRA sobre Granite 3B | no disponible | no disponible | no disponible | no disponible | No se han identificado alternativas comparables en la informacion disponible |

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: requiere cargar `ibm-granite/granite-4.1-3b` y respetar su licencia Apache 2.0.
- La evaluacion de 30/30 corresponde a un dev-pack determinista de la tarea `http-api`; no debe extrapolarse a capacidad general ni a otras tareas.
- No se distribuyen pesos fusionados, GGUF ni MLX, lo que limita el despliegue a entornos con PEFT y, segun la evidencia disponible, vLLM.
- No hay informacion sobre sesgos, idiomas soportados, riesgo de alucinacion ni comportamiento fuera de la tarea HTTP.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de mantenimiento continuado.
- La fecha de creacion y actualizacion (2026-12-22) y la version del pack de evaluacion (`2027-01`) son posteriores a la fecha habitual de consulta; conviene verificar la vigencia de los artefactos con `sha256sum -c SHA256SUMS` antes de usarlos.
- Los resultados de busqueda web proporcionados no contienen informacion relevante sobre el modelo (se refieren a anuncios inmobiliarios de un barrio de Écully), por lo que no se han podido contrastar datos externos.

## Enlaces

- Hugging Face: https://huggingface.co/ExemplumLab/granite-4.1-3b-http-api-lora-v1
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-3b
- No se han encontrado otros enlaces relevantes (papers, blogs, repositorios o demos) en la informacion disponible.
