# dryson/redmask-1-flash

## Resumen

redmask-1-flash es un modelo de lenguaje de aproximadamente 9.653 millones de parametros publicado por el usuario dryson en Hugging Face. Se trata de la version fusionada (merged) de un adaptador QLoRA entrenado sobre el modelo base `Qwen/Qwopus3.5-9B-Coder-Flash-v2`, por lo que no requiere cargar ningun adaptador adicional. El pipeline declarado es `text-generation` y la libreria `transformers`, con pesos en safetensors BF16 distribuidos en cuatro shards (19,3 GB en el repositorio).

El modelo esta orientado a generacion de codigo y, segun sus etiquetas, a escenas Three.js y tareas de conversacion. La model card reporta resultados de evaluacion con `lm-evaluation-harness` sobre muestras pequenas (n=100 y n=50 por tarea) en una unica NVIDIA T4, con mejoras notables frente a las versiones anteriores de la linea redmask en tareas como ARC-e, PIQA y LAMBADA.

Es relevante como ejemplo de fine-tuning ligero (100 pasos de QLoRA, rango 32) sobre un modelo coder de ~9B, con una licencia MIT declarada en la model card. No obstante, la ausencia de datos de contexto, idiomas, cuantizaciones y benchmarks de generacion de codigo (HumanEval, GSM8K) limita seriamente su evaluacion para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (linea Qwen3.5, segun tag `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 9.653.104.368 (~9,65B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; no se listan GGUF ni otras variantes) |
| Idiomas soportados | No disponible |
| Licencia | MIT (segun la model card; licencias upstream aplicables) |
| Formato de pesos | Safetensors BF16 (4 shards) |

## Arquitectura y entrenamiento

La model card indica que el modelo deriva de `Qwen/Qwopus3.5-9B-Coder-Flash-v2` y que la arquitectura corresponde a la familia Qwen3.5 (tag `qwen3_5`), es decir, un transformer decoder-only. No se detallan dimensiones internas como numero de capas, cabezas de atencion, tipo de atencion (estandar o lineal) ni mecanismos de decodificacion especulativa.

El entrenamiento consistio en un fine-tuning con QLoRA de rango 32 y alpha 64, durante 100 pasos, con tasa de aprendizaje 5e-5 y una perdida final de entrenamiento aproximada de 1,43. Los datos provienen de fuentes de instrucciones publicas y internas mezcladas, aunque el autor indica explicitamente que los nombres de los datasets no se listan. No se menciona el uso de RLHF, DPO ni datos de preferencias. Tampoco se especifica el numero de tokens de entrenamiento ni la composicion del dataset. La model card senala que la variante MoE de 35B que estaba planificada no llego a entrenarse.

## Capacidades

- Generacion de texto conversacional con plantilla de chat (`apply_chat_template`).
- Generacion de codigo, con enfasis declarado en escenas Three.js (etiqueta `threejs`).
- Razonamiento y respuesta a preguntas de sentido comun y comprension lectora, segun los benchmarks reportados (ARC-e, HellaSwag, PIQA, WinoGrande, OBQA, TruthfulQA, LAMBADA).
- Procesamiento de entrada imagen-texto segun el tag `image-text-to-text` del Hub, aunque la model card no documenta capacidades de vision ni ejemplos de uso multimodal.
- Compatibilidad con endpoints (`endpoints_compatible` segun tags del Hub).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido (etiquetas think): no documentado en la model card.
- Capacidades de audio: no disponible.

## Casos de uso

- Generacion de escenas Three.js: el modelo esta etiquetado especificamente para Three.js y el ejemplo de la model card pide crear una escena con un cubo rotatorio. Es adecuado para prototipado rapido de visualizaciones 3D en web.
- Asistencia de codigo en entornos de desarrollo: puede integrarse como autocompletado o generacion de fragmentos en editores mediante la API de transformers, aunque la ausencia de benchmarks de generacion de codigo obliga a validar manualmente la calidad.
- Prototipado de chatbots tecnicos: la plantilla de chat y el pipeline `text-generation` permiten desplegar un asistente conversacional de uso interno con prompts cortos.
- Evaluacion comparativa de lineas de modelos: sirve como referencia dentro de la serie redmask/zet del autor para comparar el efecto del fine-tuning QLoRA sobre el modelo base.
- Investigacion sobre fine-tuning ligero: el modelo documenta una receta reproducible (QLoRA r32, alpha 64, 100 pasos, LR 5e-5) util para estudiar el impacto de adaptadores pequenos en modelos coder de ~9B.
- Experimentos academicos de evaluacion con lm-evaluation-harness: los resultados publicados en `dryson/model-benchmarks` permiten reproducir y comparar configuraciones del harness en una T4.
- Generacion de codigo para pipelines internos no criticos: con verificacion obligatoria de la salida, puede usarse en tareas de andamiaje o generacion de boilerplate.

## Benchmarks y rendimiento

Resultados reportados en la model card, evaluados con `lm-evaluation-harness` 0.4.14.dev0 en una NVIDIA T4, con `acc_norm` y n=100 por tarea en las tareas principales:

| Modelo | ARC-e | HellaSwag | PIQA |
|---|---:|---:|---:|
| zet-1 | 0,61 | 0,50 | 0,68 |
| zet-1-granite-v4 | 0,77 | 0,58 | 0,73 |
| zet-1.1-flash | 0,78 | 0,65 | 0,73 |
| zet-1.3-flash | 0,47 | 0,57 | 0,73 |
| redmask-1.0 | 0,29 | 0,28 | 0,50 |
| redmask-1.0-chat | 0,29 | 0,25 | 0,46 |
| redmask-1-flash | 0,80 | 0,68 | 0,84 |

Tareas ampliadas (n=50 por tarea):

| Modelo | WinoGrande | OBQA | TruthfulQA | LAMBADA acc | LAMBADA ppl (menor es mejor) |
|---|---:|---:|---:|---:|---:|
| zet-1 | 0,48 | 0,30 | 0,51 | 0,24 | 78,73 |
| zet-1-granite-v4 | 0,74 | 0,38 | 0,62 | 0,44 | 10,10 |
| zet-1.1-flash | 0,72 | 0,50 | 0,56 | 0,44 | 11,66 |
| zet-1.3-flash | 0,66 | 0,32 | 0,38 | 0,34 | 25,43 |
| redmask-1.0 | 0,50 | 0,26 | 0,46 | 0,00 | 4,41e6 |
| redmask-1.0-chat | 0,52 | 0,28 | 0,43 | 0,00 | 5,59e7 |
| redmask-1-flash | 0,72 | 0,38 | 0,60 | 0,62 | 4,87 |

Notas del autor: el error estandar de estas muestras es aproximadamente 0,04-0,07, por lo que diferencias inferiores a ~0,05 no son significativas. No se ejecutaron TerminalBench, DeepSWE (requieren Docker/contenedores de agente), GSM8K ni HumanEval (por coste de generacion y sandbox). No se reclaman puntuaciones de muestra completa. Los resultados en bruto estan en el dataset `dryson/model-benchmarks`.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, aproximadamente 19-20 GB solo para pesos (9,65B x 2 bytes), mas overhead de activaciones y KV cache; en cuantizacion de 8 bits, ~10-11 GB; en 4 bits, ~5-6 GB (estimaciones derivadas del tamano, no publicadas por el autor).
- GPU recomendadas: NVIDIA A100 40GB, H100, L40S o A10G 24GB para BF16 sin cuantizar; la model card indica que la evaluacion se realizo en una NVIDIA T4 (16 GB), lo que sugiere que con cuantizacion o carga parcial cabe en GPUs de gama media.
- Compatibilidad con GPU de consumo: en BF16 no cabe en RTX 4090 (24 GB) con margen comodo para contexto largo; en cuantizacion 8 o 4 bits si cabe en RTX 4090, RTX 3090 y, con 4 bits, potencialmente en GPUs de 8-12 GB.
- Opciones de despliegue: transformers (documentado en la model card con `device_map="auto"`), vLLM, TGI y llama.cpp/Ollama (estos ultimos solo si se generan conversiones GGUF, no publicadas).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (ARC-e / HellaSwag / PIQA) | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| redmask-1-flash | ~9,65B | No disponible | 0,80 / 0,68 / 0,84 | MIT (model card) | Hugging Face |
| zet-1.1-flash | No disponible | No disponible | 0,78 / 0,65 / 0,73 | No disponible | Hugging Face (mismo autor) |
| zet-1-granite-v4 | No disponible | No disponible | 0,77 / 0,58 / 0,73 | No disponible | Hugging Face (mismo autor) |
| redmask-1.0 | No disponible | No disponible | 0,29 / 0,28 / 0,50 | No disponible | Hugging Face (mismo autor) |

La comparativa se limita a los modelos de la misma serie evaluados con el mismo harness y configuracion. No se dispone de datos para comparar con alternativas externas de tamano similar (por ejemplo, modelos coder de ~7-9B de otros autores) dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Evaluado unicamente con prompts cortos y muestras pequenas de benchmark (n=100 y n=50); el autor no reclama resultados representativos de uso en produccion.
- No se han publicado resultados de HumanEval, GSM8K, TerminalBench ni DeepSWE, por lo que el rendimiento real en generacion de codigo y agentes no esta cuantificado.
- La variante MoE de 35B planificada no se entreno; este release es la linea coder de 9B ya fine-tuneada.
- El autor recomienda verificar todo el codigo y los comandos generados.
- Licencia MIT declarada en la model card, pero las licencias del modelo base (`Qwen/Qwopus3.5-9B-Coder-Flash-v2`) y de los datasets de entrenamiento siguen aplicando; conviene revisarlas antes de uso comercial.
- Longitud de contexto, idiomas soportados y esquemas de cuantizacion no documentados.
- Riesgo de alucinacion no evaluado de forma especifica (TruthfulQA 0,60 con n=50).
- Sesgos conocidos: no disponibles.
- El error estandar de los benchmarks (~0,04-0,07) implica que varias diferencias frente a modelos comparables no son estadisticamente significativas.
- El tag `image-text-to-text` del Hub sugiere capacidad multimodal no documentada en la model card; no debe asumirse soporte de vision sin verificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dryson/redmask-1-flash
- Dataset de resultados en bruto: https://huggingface.co/datasets/dryson/model-benchmarks
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- Modelo base referenciado: `Qwen/Qwopus3.5-9B-Coder-Flash-v2` (sin URL directa en la informacion proporcionada)
