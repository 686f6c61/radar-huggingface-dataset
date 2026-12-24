# hf-index-slots/tool-calling-sft-r1db99bd0

## Resumen

El modelo `hf-index-slots/tool-calling-sft-r1db99bd0` es un ajuste fino (SFT, supervised fine-tuning) del modelo Qwen2.5-3B de Alibaba Cloud, publicado por el usuario `hf-index-slots` en Hugging Face. Por su nombre y sus etiquetas (`chat`, `conversational`, `tool-calling`), el ajuste esta orientado a conversacion y a la generacion de llamadas a herramientas (tool calling / function calling) sobre una base ya instruida. El repositorio contiene los pesos en formato safetensors con 3.085.938.688 parametros y un tamano total de 6,2 GB.

La relevancia de este modelo radica en que parte de un checkpoint pequeno (3B) con una ventana de contexto declarada de 32.768 tokens en su model card de referencia, lo que permite ejecutarlo en hardware modesto y en GPUs de consumo, a la vez que se especializa en flujos de agentes y uso de herramientas. Es un modelo de texto, causal, monolingue en ingles segun los metadatos del Hub, aunque la model card heredada de Qwen2.5-3B-Instruct hace referencia a 29 idiomas.

Conviene tratar esta ficha con cautela: el autor no ha publicado detalles propios del proceso de ajuste (dataset, hiperparametros, hiperparametros de SFT) ni resultados de evaluacion especificos del checkpoint, por lo que gran parte de la informacion tecnica proviene de la model card de Qwen2.5-3B-Instruct que el repositorio reproduce y debe considerarse heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2) con RoPE, SwiGLU, RMSNorm, atencion QKV con bias, GQA (16 Q / 2 KV) y embeddings atados |
| Parametros totales | 3.085.938.688 (3,09B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens segun la model card heredada; 128.000 tokens en la documentacion general de Qwen2.5 (no confirmado para este checkpoint) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; al ser un checkpoint transformers safetensors, admite cuantizacion a 8 y 4 bits mediante herramientas externas |
| Idiomas soportados | Ingles segun los metadatos del Hub; la model card heredada de Qwen2.5-3B-Instruct declara mas de 29 idiomas |
| Licencia | `qwen-research` (canal `other`, enlazada a la licencia del modelo base Qwen2.5-3B-Instruct) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es una variante de Qwen2 (transformers con RoPE, SwiGLU, RMSNorm, sesgo en QKV y embeddings atados) de 3,09B parametros totales (2,77B sin contar los embeddings), 36 capas y atencion con Grouped Query Attention configurada a 16 cabezas de consulta y 2 de clave-valor. Su model card de referencia corresponde a la fase de preentrenamiento y post-entrenamiento de Qwen2.5-3B-Instruct, que incluye el ajuste por instrucciones y alineamiento del modelo base.

Sin embargo, el repositorio aqui descrito es un ajuste fino adicional denominado `tool-calling-sft`, supervisado sobre `Qwen/Qwen2.5-3B`. No se ha publicado informacion sobre el volumen de tokens, la composicion del dataset de SFT, el numero de pasos ni si se aplico DPO, RLHF o cualquier tecnica de alineamiento adicional por parte del autor. Tampoco hay datos sobre innovaciones especificas del ajuste (por ejemplo, formatos concretos de llamada a funciones). La model card heredada menciona mejoras generales de Qwen2.5 en codigo, matematicas, seguimiento de instrucciones, generacion de texto largo (mas de 8K tokens), comprension de datos estructurados y generacion de salidas JSON, asi como resistencia a la diversidad de system prompts.

## Capacidades

- Generacion de texto causal y conversacional en formato chat con plantilla `apply_chat_template`.
- Orientacion especifica a tool calling / function calling segun la denominacion del checkpoint y la etiqueta `chat`.
- Capacidades de programacion y matematicas heredadas de Qwen2.5-3B-Instruct (segun la documentacion de Qwen2.5).
- Seguimiento de instrucciones y resistencia a diversos system prompts (heredado).
- Generacion de texto largo de hasta 8K tokens y contexto de hasta 32K tokens (segun la model card de Qwen2.5-3B-Instruct).
- Capacidad multilingue declarada en la model card general (mas de 29 idiomas), aunque los metadatos del Hub limitan a `en`.
- No se ha confirmado soporte de vision, audio ni modo de razonamiento extendido (thinking) para este checkpoint.

## Casos de uso

- Agentes de conversacion con uso de herramientas: el modelo puede emitir llamadas a funciones estructuradas encadenadas a lo largo de una conversacion, lo que facilita construir asistentes que consultan APIs externas o ejecutan acciones.
- Asistentes de atencion al cliente con contexto medio: al soportar ventanas de 32K tokens, se puede cargar historial y politicas de negocio extensas sin truncar la conversacion.
- Automatizacion de pipelines de codigo con function calling: integrable en CI/CD o en runners locales para invocar comandos, analizar resultados y devolver resumenes estructurados.
- Extraccion de informacion estructurada: por su orientacion a salidas tipo JSON heredada de Qwen2.5, es adecuado para convertir texto libre o tablas en esquemas JSON validables.
- Generacion asistida de codigo en entornos con recursos limitados: con tan solo 3B parametros puede ejecutarse en una GPU de consumo y servir para autocompletar codigo o generar tests sin depender de servicios en la nube.
- Chatbots locales con privacidad de datos: su tamano permite despliegue on-premise en portatiles o estaciones modestas, evitando que los datos del usuario salgan de la organizacion.
- Prototipado rapido de asistentes multilingues (en ingles como idioma principal, ampliable a otros segun la documentacion de Qwen2.5): util para demo de agentes antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este checkpoint especifico (`hf-index-slots/tool-calling-sft-r1db99bd0`). La model card apunta a los resultados generales de Qwen2.5-3B-Instruct publicados en su blog oficial, pero no se dispone de cifras concretas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: al cargarse en FP16/BF16 ocupa aproximadamente 6,2 GB de pesos mas overhead de activaciones y cache KV; en cuantizacion de 8 bits bajaria a ~3,3 GB y en 4 bits a ~1,8 GB, aunque estos valores son estimaciones no verificadas en la informacion proporcionada.
- GPU recomendadas: una tarjeta con al menos 8 GB de VRAM (por ejemplo, RTX 4060 o RTX 3070) permite inferencia en BF16/FP16; tarjetas de 16-24 GB (RTX 4090, RTX A5000) ofrecen margen para contextos largos y mayor throughput. En entornos de servidor, GPUs como A100 o H100 sobre dimensionadas para este tamano, pero utiles para despliegue por lotes.
- Cabe en GPUs de consumo: si, con 8 GB o mas en precision media/alta, y en 4-6 GB en cuantizacion de 4 bits.
- Opciones de despliegue: transformers (referencia en la model card), text-generation-inference (etiquetado en el Hub como `endpoints_compatible`), y por compatibilidad con arquitectura Qwen2 tambien vLLM, llama.cpp (tras conversion a GGUF) y Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card de Qwen2.5 redirige a su pagina de benchmarks de velocidad, pero no se ha extractado aquie cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Orientacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hf-index-slots/tool-calling-sft-r1db99bd0` | 3,09B | 32.768 (heredado) | Chat + tool calling SFT | qwen-research | Hugging Face |
| Qwen/Qwen2.5-3B-Instruct | 3,09B | 32.768 | Instrucciones generales | qwen-research | Hugging Face |
| Llama-3.2-3B-Instruct | ~3,2B | 128.000 | Instrucciones generales, multilingue, tool calling nativo | Llama Community License | Hugging Face / Meta |
| Phi-3-mini-4K-Instruct | ~3,8B | 4.096 | Instrucciones, razonamiento | MIT | Hugging Face / Microsoft |

Los datos de Llama-3.2-3B-Instruct y Phi-3-mini corresponden a informacion publica general y no se han obtenido de la fuente proporcionada; se incluyen como referencia contextual. Para el modelo `tool-calling-sft` no hay cifras propias de evaluacion comparativa disponibles.

## Limitaciones y advertencias

- Sesgos: no hay evaluacion publicada de sesgos para este checkpoint; al derivar de Qwen2.5-3B-Instruct hereda los sesgos del modelo base y de los datos de entrenamiento usados por HfIndex-Slots, que no se detallan.
- Riesgo de alucinacion: como todo modelo de 3B, la probabilidad de inventar hechos, citas o llamadas a funciones inexactas es mayor que en modelos mas grandes; conviene validar las salidas estructuradas antes de ejecutarlas.
- Limitaciones de idioma: los metadatos del Hub restringen el idioma a `en`, aunque la model card heredada menciona mas de 29 idiomas; para castellano conviene evaluar el modelo antes de usarlo en produccion.
- Restricciones de licencia: la licencia es `qwen-research` (canal `other`). Es un uso de investigacion; el uso comercial puede estar restringido o sujeto a condiciones especificas, y el usuario debe consultar la licencia enlazada en el repositorio base.
- Caveats de produccion: el autor no ha publicado detalles del SFT (datos, hiperparametros, formato de llamada a funciones esperado), por lo que la fiabilidad del tool calling no esta verificada. El checkpoint no tiene descargas ni likes, lo que indica ausencia de validacion por la comunidad.
- Contexto: aunque la model card heredada menciona 32K (y la documentacion general 128K), el contexto efectivo de este ajuste no ha sido validado independientemente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hf-index-slots/tool-calling-sft-r1db99bd0
- Model base: https://huggingface.co/Qwen/Qwen2.5-3B
- Model card de referencia (Qwen2.5-3B-Instruct): https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia Qwen Research: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Repositorio GitHub de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Benchmarks de velocidad de Qwen: https://qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html
- Paper Qwen2 (arXiv:2407.10671): https://arxiv.org/abs/2407.10671
