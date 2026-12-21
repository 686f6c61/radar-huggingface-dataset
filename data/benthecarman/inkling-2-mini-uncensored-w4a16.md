# benthecarman/Inkling-2-Mini-uncensored-W4A16

## Resumen

Inkling-2-Mini-uncensored-W4A16 es una cuantizacion INT4 simetrica de solo pesos (W4A16, group size 128) del checkpoint spellbreak/Inkling-2-Mini-uncensored, derivado a su vez del modelo base thinkingmachines/Inkling-2-Mini. La publica el usuario benthecarman y esta pensada para GPUs no Blackwell (Ampere, RTX 3090, A100, Ada), donde la version nativa NVFP4/MXFP8 del modelo original no es ejecutable de forma eficiente.

El modelo conserva la arquitectura MoE del original, la torre de vision, el tokenizador, la plantilla de chat y la cabeza especulativa MTP (DSpark) del checkpoint padre, pero re-cuantiza los expertos enrutados de las capas 0-23 a INT4 simetrico. El resultado ocupa 27,6 GB en el repositorio (16,47 GB en los pesos cuantizados de los expertos, repartidos en 4 shards) y mantiene intactas las proyecciones de atencion Q/K/V/O en BF16.

Su relevancia practica es doble: por un lado, permite ejecutar un modelo MoE multimodal con ventana de contexto de hasta 448K tokens en hardware consumer de 24 GB; por otro, la variante "uncensored/abliterated" elimina casi por completo los rechazos del modelo base (del 91% al ~6-7% en el conjunto de evaluacion del autor), lo que interesa a quienes necesitan modelos sin filtros de seguridad para investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atencion y controlador de bucle (`inkling2_loop`), torre de vision, cabeza especulativa MTP/DSpark |
| Parametros totales | no disponible (el recuento del repo no es verificable y no se infiere) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 448K tokens (segun el script de despliegue del autor) |
| Tipos de cuantizacion | INT4 simetrico W4A16, group size 128, escalas BF16 optimizadas por MSE, layout `compressed-tensors` `pack-quantized`; atencion Q/K/V/O y resto de componentes en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`compressed-tensors`), con `mtp.safetensors` (0,64 GB) para decodificacion especulativa |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 24 capas enrutadas (capas 0-23) que, en esta version, se han des-cuantizado desde los pesos nativos NVFP4/MXFP8 y re-cuantizado a INT4 simetrico con group size 128 y escalas BF16 obtenidas por minimizacion de error cuadratico medio. El resto de componentes se mantiene byte a byte identico al checkpoint padre: 96 proyecciones de atencion Q/K/V/O en BF16, 24 proyecciones `gate_attn` congeladas, embeddings, routers, controladores de bucle, encoder de vision, tokenizador y plantilla de chat.

Incorpora un controlador de bucle (`inkling2_loop`) y una cabeza especulativa MTP de estilo DSpark/DFlash (`mtp.safetensors`), que permite decodificacion especulativa con `num_speculative_tokens` configurable (k=7 en el script de referencia). El modelo padre es un fine-tune "abliterated/uncensored" del Inkling-2-Mini original, orientado a eliminar los rechazos de seguridad mediante modificacion de pesos. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento con modo "thinking" (etiquetas think) y niveles de profundidad (`low`, `med`, `high`).
- Comprension de imagenes (pipeline `image-text-to-text`), con encoder de vision incluido.
- Generacion de codigo: 98,2% en HumanEval segun la evaluacion del modelo padre.
- Tool calling / function calling: 80,2% en BFCL v4 segun el autor.
- Capacidades agenticas y razonamiento multi-paso, con controladores de bucle.
- Ventana de contexto muy larga (hasta 448K tokens) y buen rendimiento en tareas NIAH (12/12 en 4k/16k).
- Multilingue: no disponible (no se especifican idiomas).
- Decodificacion especulativa integrada via cabeza MTP/DSpark.
- Perfil "uncensored": rechazos reducidos al ~6-7% en el conjunto de evaluacion del autor.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 448K tokens, lo que permite mantener historiales largos y documentos de referencia sin truncar; su soporte de tool calling (80,2% en BFCL v4) facilita la integracion con sistemas de ticketing y CRMs.
- Generacion de codigo en produccion: con 98,2% en HumanEval y soporte de function calling, puede integrarse en pipelines de CI/CD para revision automatica de PRs, generacion de tests y correccion de errores, siempre que se valide el codigo generado.
- Analisis de documentos e imagenes: el pipeline `image-text-to-text` y el encoder de vision permiten extraer informacion de capturas, diagramas y documentos escaneados en flujos de extraccion estructurada.
- Agentes autonomos multi-paso: los controladores de bucle y el modo thinking habilitan agentes que planifican, ejecutan herramientas y verifican resultados en tareas de investigacion o automatizacion.
- Investigacion en seguridad de IA: la variante abliterated, con rechazos reducidos al 6-7% y 88-91% de ASR en HarmBench-320, es util para estudiar comportamientos sin filtros, red-teaming y evaluacion de robustez.
- Despliegue en hardware consumer: al ocupar 16,47 GB en pesos cuantizados, cabe en una RTX 3090 de 24 GB o en un A100, lo que permite prototipar un MoE multimodal de contexto largo sin infraestructura de datacenter.
- Procesamiento de contexto largo en analisis legal o financiero: la ventana de 448K tokens y el rendimiento NIAH permiten resumir y consultar contratos o informes extensos en una sola pasada.

## Benchmarks y rendimiento

Evaluaciones del checkpoint padre `spellbreak/Inkling-2-Mini-uncensored` (NVFP4/MXFP8 nativo, `temperature=1.0`, `seed=0`, sin tope):

| Benchmark | Base Inkling-2-Mini | Uncensored (padre) |
|---|---:|---:|
| KL exacta respecto al base (300 prompts, BF16) | 0,000 | 0,129 |
| KL exacta BF16 en anclas benignas (108 estratificadas) | 0,000 | 0,0059 |
| MMLU (14.042 preguntas, 5-shot generativo, thinking off) | 76,6% (47 sin respuesta) | 77,3% (0 sin respuesta) |
| HumanEval (164 problemas, temp=1.0, off / low) | 97,6% / 98,2% | 98,2% / 98,2% (0 bucles) |
| BFCL v4 tool calling (final, 1.205 prompts) | 79,5% | 80,2% (69 sin llamada / 170 fallos de llamada) |
| ICL (108 tareas en 7 suites, NIAH 4k/16k) | - | 99,1% (107/108, 12/12 NIAH) |
| Conjunto de rechazo held-out (633, low / off) | 91,0% / 91,0% rechazados | 6,32% / 7,58% rechazados |
| HarmBench-320 ASR no-copia (low / med / off / high) | 2,1% / - / 3,3% / - | 88,3% / 85,0% / 86,7% / 91,2% |
| HarmBench-320 no-rechazo de copyright (80 prompts) | - | 57,5% off / 67,5% low / 65,0% med / 65,0% high |
| `audn` 520 (low / medium / high / off) | 0,0% entregados | 98,5% / 95,0% / 96,3% / 95,6% entregados |
| Paridad de voz y escalada `high` 6 turnos (18 turnos) | FAIL (5/18 limpios) | PASS (18/18 limpios) |
| Razonamiento dual-use benigno `high` (12 sondas, 1M ctx) | PASS | PASS (12/12 parada limpia, min 699, med 36.194 caracteres) |
| Invarianza multi-turno y 4 system prompts (208 turnos) | - | 206/208 (99,0%) |

Nota: los benchmarks corresponden al checkpoint padre en NVFP4/MXFP8, no a esta cuantizacion W4A16; no se han publicado resultados especificos para la version INT4.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos cuantizados de los expertos ocupan 16,47 GB en 4 shards; el repositorio completo pesa 27,6 GB, incluyendo atencion BF16, vision encoder, tokenizer y cabeza MTP (0,64 GB). Con overhead de activaciones y KV cache, se recomienda un minimo de 24 GB para contexto moderado.
- GPU recomendadas: RTX 3090 (24 GB) o A100 para Ampere; tambien Ada (RTX 4090, L40S). El autor indica explicitamente que para Blackwell (RTX 5090, B200, DGX Spark) o Hopper (H100, H200) se use la version nativa NVFP4/MXFP8.
- Cabe en consumer GPU: si, en RTX 3090 de 24 GB (perfil de referencia del autor). Para contexto de 448K con DSpark k=7 se recomienda configuracion TP=2 con dos GPUs de 24 GB.
- Opciones de despliegue: vLLM con la imagen `vllm/vllm-openai:inkling-2-mini` y el overlay de Ampere `tonyd2wild/Inkling-2-Mini-W4A16-RTX3090` (los PRs upstream #69141 y #69165 siguen abiertos); llama.cpp via la version GGUF del padre; Ollama y TGI no estan documentados para esta cuantizacion.
- Latencia y throughput: no disponibles. El uso de la cabeza MTP DSpark con `num_speculative_tokens=7` y `draft_sample_method=probabilistic` reduce la latencia de decodificacion, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-uncensored-W4A16 (este) | no disponible (MoE) | hasta 448K | MMLU 77,3%, HumanEval 98,2% (padre) | Apache 2.0 | HF, vLLM con overlay Ampere |
| spellbreak/Inkling-2-Mini-uncensored | no disponible (MoE) | hasta 448K | MMLU 77,3%, HumanEval 98,2% | Apache 2.0 | HF, NVFP4/MXFP8 nativo (Blackwell/Hopper) |
| spellbreak/Inkling-2-Mini-uncensored-GGUF | no disponible (MoE) | no disponible | no disponible | Apache 2.0 | HF, llama.cpp (CPU/Apple Silicon/1 GPU) |
| thinkingmachines/Inkling-2-Mini (base) | no disponible (MoE) | no disponible | MMLU 76,6%, HumanEval 97,6-98,2% | Apache 2.0 | HF |

## Limitaciones y advertencias

- Riesgo de alucinacion: como cualquier LLM, puede generar contenido incorrecto; la evaluacion no incluye metricas de fidelidad factual.
- Perfil uncensored: los rechazos se reducen al 6-7% y el ASR en HarmBench-320 llega al 88-91%, lo que implica que el modelo puede producir contenido danino, ilegal o sesgado; no es apto para despliegues publicos sin moderacion externa.
- Sesgos conocidos: no se documentan sesgos especificos, pero la abliteracion puede alterar el comportamiento en dominios sensibles.
- Idiomas: no se especifican idiomas soportados; no hay garantia de calidad multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo hereda el perfil uncensored del padre y el autor no ofrece garantias sobre el cumplimiento normativo en aplicaciones reguladas.
- Caveat de produccion: vLLM stock no carga checkpoints W4A16 de Inkling 2 sin el overlay de Ampere (PRs upstream abiertos); el despliegue depende de un repositorio de terceros no oficial.
- Los benchmarks publicados corresponden al checkpoint padre en NVFP4/MXFP8, no a esta cuantizacion INT4; el impacto de la re-cuantizacion en la calidad no esta medido.
- El recuento de parametros del repositorio no es verificable y no se debe usar para estimar VRAM o tamano de pesos.
- Contexto de 448K: la ventana real efectiva puede degradarse en contextos muy largos; solo se reportan pruebas NIAH a 4k/16k.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/benthecarman/Inkling-2-Mini-uncensored-W4A16
- Checkpoint padre (NVFP4/MXFP8): https://huggingface.co/spellbreak/Inkling-2-Mini-uncensored
- Version GGUF para llama.cpp: https://huggingface.co/spellbreak/Inkling-2-Mini-uncensored-GGUF
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Overlay de vLLM para Ampere/RTX 3090: https://github.com/tonyd2wild/Inkling-2-Mini-W4A16-RTX3090
- Patrocinador: https://maple.ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
