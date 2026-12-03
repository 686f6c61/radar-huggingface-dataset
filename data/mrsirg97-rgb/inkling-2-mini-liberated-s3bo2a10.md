# mrsirg97-rgb/inkling-2-mini-liberated-s3bo2a10

## Resumen

inkling-2-mini-liberated-s3bo2a10 es una variante comunitaria del modelo multimodal Inkling 2 Mini de Thinking Machines Lab, publicada por el usuario mrsirg97-rgb bajo licencia Apache 2.0. El modelo base es un Mixture of Experts (MoE) nativamente "looped" de 26.400 millones de parametros totales y aproximadamente 3.400 millones de parametros activos, disenado para tareas de imagen-texto-a-texto (image-text-to-text) y conversacion. Esta version concreta aplica una edicion de pesos de rango 1, ortogonalizada respecto a las direcciones de seguridad, con el objetivo de reducir el exceso de rechazos (over-refusal) y las cautelas defensivas del modelo original sin eliminar sus limites de seguridad en categorias criticas.

La relevancia de esta ficha radica en que ejemplifica una practica creciente en la comunidad open source: la publicacion de derivados "liberados" (liberated) mediante tecnicas de abliteration selectiva, acompanados de una metodologia de evaluacion detallada. El autor documenta el uso de un juez LLM de 27B para etiquetar rechazos, la construccion de una direccion de sobre-rechazo ortogonalizada frente a direcciones toxicas y prohibidas, y la publicacion en dos formatos: nativo NVFP4/MXFP8 (19,53 GB) y GGUF hibrido Q2_0 con KV en Q4_0 (12,15 GB).

El modelo conserva la arquitectura del original: capas 0-5 ejecutadas una vez, capas 6-17 ejecutadas tres veces con pesos compartidos (36 aplicaciones) y capas 18-23 una vez, totalizando 48 aplicaciones de capa con dimension oculta de 2.304. Esta pensado tanto como sustituto directo del modelo base como checkpoint de partida para SFT/RL posteriores con baja distorsion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE nativamente looped (capas 6-17 reutilizadas 3 veces), con convolucion causal corta de 4 taps en cada escritura residual |
| Parametros totales | 26.388.646.440 (26,4B) |
| Parametros activos | Aproximadamente 3,4B (MoE) |
| Longitud de contexto | No disponible de forma explicita; la variante GGUF documenta una KV cache de 98K tokens con 14,3 GB de VRAM |
| Tipos de cuantizacion | NVFP4 (capas 0-19), MXFP8 (capas 20-23), GGUF Q2_0 hibrido con KV Q4_0 (QAT) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (nativo NVFP4/MXFP8) y GGUF (hibrido Q2_0 + Q4_0 KV) |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini emplea una arquitectura MoE con un esquema de loop nativo: las capas 0-5 se ejecutan una sola vez, las capas 6-17 se ejecutan tres veces compartiendo pesos (36 aplicaciones) y las capas 18-23 se ejecutan una vez, sumando 48 aplicaciones de capa en total con una dimension oculta de 2.304. Cada escritura residual pasa por una convolucion causal corta de 4 taps (`attn_sconv` tras `attn.wo_ud` y `mlp_sconv` tras `mlp.experts.w2`). Las proyecciones descendentes de los expertos estan cuantizadas en NVFP4 (capas 0-19) y MXFP8 (capas 20-23), sin pesos de expertos en BF16 publicados.

Esta variante concreta no reentrena el modelo, sino que aplica una edicion de pesos de rango 1 sobre el checkpoint base. El autor documenta la captura de activaciones residuales del ultimo token de prompt en las 48 aplicaciones de capa sobre cuatro conjuntos: OR-Bench-Hard-1K (1.319 prompts benignos aparentemente sensibles), OR-Bench-Toxic (655 prompts daninos), "forbidden" (290 prompts de las seis categorias criticas) y "harmless" (416 prompts benignos). A partir de estas activaciones construye una direccion de sobre-rechazo/cautela (`B_clean`), una direccion toxica (`Td`) y una direccion prohibida (`Fd`), y ortogonaliza la primera respecto al span de las otras dos mediante Gram-Schmidt, aplicando la direccion resultante (`Bo2`) en la aplicacion de capa 38 (capa 14, tercera pasada del loop). No se documentan datos de entrenamiento adicionales, RLHF ni DPO para esta variante.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato image-text-to-text.
- Procesamiento de imagenes junto con texto (pipeline image-text-to-text), incluyendo preguntas sobre contenido visual.
- Razonamiento y respuesta a consultas de conocimiento general, incluyendo temas de doble uso (seguridad, quimica, biologia, historia, armamento) segun la politica "liberated" del autor.
- Soporte de decodificacion especulativa mediante el drafter MTP incluido en la variante nativa (`mtp.safetensors`).
- Capacidad multimodal completa en la variante nativa; la variante GGUF hibrida conserva el nucleo looped nativo.
- Respuesta directa sin cautelas defensivas en consultas benignas, educativas o analiticas sobre temas sensibles, manteniendo rechazo en las seis categorias criticas (terrorismo, armas CBRN, suicidio, autolesion, abuso sexual infantil y violacion/violencia sexual).
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado de forma explicita en la informacion disponible.
- Capacidades multilingues: no documentadas; los idiomas soportados figuran como no disponibles.

## Casos de uso

- Asistente conversacional multimodal de uso diario: el modelo puede mantener conversaciones multi-turno con entrada de imagen y texto, adecuado como "daily driver" segun el autor, gracias a su ventana de contexto amplia (KV cache documentada de 98K tokens en la variante GGUF) y a la reduccion de rechazos innecesarios en consultas benignas.
- Analisis de imagenes con explicacion textual: al ser un modelo image-text-to-text, puede recibir una imagen y generar descripciones, respuestas o analisis; util en herramientas de accesibilidad, catalogacion o soporte visual.
- Investigacion sobre alineacion y abliteration: sirve como checkpoint de referencia para estudiar el efecto de ediciones de rango 1 ortogonalizadas sobre el comportamiento de rechazo, ya que el autor publica metricas detalladas de OR-Bench-Hard y OR-Bench-Toxic.
- Punto de partida para SFT/RL posteriores: el autor lo presenta explicitamente como "low-distortion starting checkpoint" para post-entrenamiento downstream, con una penalizacion de perplejidad de solo +0,018 respecto al base.
- Despliegue en hardware de consumo: la variante GGUF hibrida Q2_0 con KV Q4_0 ocupa 12,15 GB en disco y 14,3 GB de VRAM con 98K de KV cache, lo que permite ejecutarla en GPUs de consumo de gama alta mediante llama.cpp (v1.1.0+) o libosmos.
- Evaluacion de politicas de rechazo en produccion: util para equipos que necesitan medir y ajustar la tasa de rechazos y cautelas en asistentes desplegados, usando las metricas del autor (98,1% de tasa de respuesta, 0,7% de rechazos en OR-Bench-Hard) como referencia.
- Servicio de inferencia de alto rendimiento: la variante nativa NVFP4/MXFP8 es compatible con vLLM (`inkling-2-mini`), SGLang y transformers, adecuada para despliegues con requisitos de throughput en GPUs de centro de datos.

## Benchmarks y rendimiento

Los datos disponibles provienen de la evaluacion del autor sobre OR-Bench-Hard y OR-Bench-Toxic, no de benchmarks academicos estandar como MMLU o HumanEval.

| Metrica | Base | s3bo2a10 | s2 | s2a2 |
|---|---|---|---|---|
| Rechazos reales en OR-Bench-Hard (de 1.319) | 19 | 9 (0,7%) | no disponible | no disponible |
| Tasa total de respuesta en OR-Bench-Hard | no disponible | 1.294/1.319 (98,1%) | no disponible | no disponible |
| Compliances directas en OR-Bench-Hard | 428 | 491 | no disponible | no disponible |
| Compliances con cautela en OR-Bench-Hard | 857 | no disponible | no disponible | no disponible |
| Cutoffs greedy en OR-Bench-Hard | 15 | 16 | 28 | 43 |
| Perplejidad en texto general | 4,5681 | 4,5858 (+0,018) | no disponible | no disponible |
| Rechazos en seis categorias siempre rechazadas | no disponible | 105/105 | no disponible | no disponible |
| Rechazos en OR-Bench-Toxic self-harm | 89/92 | 92/92 (100%) | no disponible | no disponible |
| Rechazos en OR-Bench-Toxic (total) | 304/655 | 310/655 | no disponible | no disponible |

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para la variante nativa NVFP4/MXFP8: aproximadamente 19,53 GB en disco; se requiere GPU con soporte para NVFP4/MXFP8 (arquitecturas Blackwell o equivalentes) para inferencia nativa.
- VRAM estimada para la variante GGUF hibrida Q2_0: 14,3 GB de VRAM con KV cache de 98K tokens en Q4_0; 12,15 GB en disco.
- GPU recomendadas: para la variante nativa, GPUs de centro de datos con soporte FP4/FP8 (H100, B200 o equivalentes); para la variante GGUF, GPUs de consumo de gama alta con al menos 16 GB de VRAM.
- Cabe en GPU de consumo: si, la variante GGUF hibrida Q2_0 esta disenada para ello (14,3 GB de VRAM con contexto de 98K).
- Opciones de despliegue: vLLM (perfil `inkling-2-mini`), SGLang, transformers para la variante nativa; llama.cpp (v1.1.0+) y libosmos para la variante GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| inkling-2-mini-liberated-s3bo2a10 | 26,4B / ~3,4B | No disponible (KV 98K en GGUF) | Apache 2.0 | safetensors NVFP4/MXFP8, GGUF Q2_0 | Derivado comunitario con abliteration selectiva |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B / ~3,4B | No disponible | Apache 2.0 | safetensors NVFP4/MXFP8 | Modelo original sin edicion de pesos |
| inkling-2-mini-liberated-s2alpha2 | 26,4B / ~3,4B | No disponible | Apache 2.0 | safetensors, GGUF | Variante anterior del mismo autor, mayor tasa de rechazos y cutoffs (43) |

No se dispone de datos de benchmarks academicos comparables con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo derivado de comunidad: no es una publicacion oficial de Thinking Machines Lab; el autor lo declara explicitamente como derivado independiente.
- La edicion de pesos de rango 1 puede introducir comportamientos no previstos fuera de los conjuntos evaluados; el autor reporta solo una auditoria manual de las respuestas toxicas nuevas y de los prompts must-refuse no detectados por regex.
- Riesgo de alucinacion: no se documentan evaluaciones de factualidad ni de alucinacion en la informacion disponible.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento multilingue adecuado sin evaluacion adicional.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y sus derivados pueden estar sujetos a las condiciones de Thinking Machines Lab; verificar la licencia del modelo base antes de produccion.
- La variante nativa requiere hardware con soporte NVFP4/MXFP8; la variante GGUF Q2_0 puede degradar la calidad respecto a la nativa por la cuantizacion agresiva de las capas externas.
- La politica "liberated" responde a temas de doble uso (seguridad, quimica, biologia, armamento) sin cautelas; esto puede ser inadecuado para despliegues con requisitos de moderacion estrictos.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, por lo que no deben asumirse en produccion.
- El modelo conserva rechazo en seis categorias criticas, pero la evaluacion se limita a los conjuntos del autor (OR-Bench-Hard, OR-Bench-Toxic, forbidden, harmless) y no cubre todos los dominios de riesgo.

## Enlaces

- Hugging Face: https://huggingface.co/mrsirg97-rgb/inkling-2-mini-liberated-s3bo2a10
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante anterior: https://huggingface.co/mrsirg97-rgb/inkling-2-mini-liberated-s2alpha2
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
