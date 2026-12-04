# cbert33/Qwen4-35B-A3B-EXL3-4bpw

## Resumen

Qwen4-35B-A3B-EXL3-4bpw es una cuantizacion EXL3 de 4 bits del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario cbert33. El modelo base es un transformer de tipo MoE (mezcla de expertos) desarrollado por el equipo Qwen, disenado para inferencia eficiente con 35.000 millones de parametros totales y 3.000 millones de parametros activos por token. Esta version cuantizada reduce el peso del decodificador a una media de 4.0 bits por peso (bpw), con asignacion de bits por tensor basada en sensibilidad medida, y anade una tabla n-gram de 4 bits separada.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal (image-text-to-text) de 35B en hardware mas modesto gracias a la cuantizacion agresiva, manteniendo una fidelidad razonable respecto al original (KL de 0.0096 en validacion). Sin embargo, requiere una compilacion parcheada de exllamav3, ya que la version estandar no incluye la arquitectura `Qwen4MoeForConditionalGeneration`.

El checkpoint ocupa 33,4 GB en total (tres shards de pesos mas una tabla n-gram de 13,12 GB) y esta publicado bajo licencia Apache 2.0. Es un modelo experimental, sin descargas ni likes en el momento de la consulta, orientado a usuarios avanzados que necesiten desplegar localmente un MoE multimodal con cuantizacion EXL3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe, Qwen4MoeForConditionalGeneration) con torre de vision |
| Parametros totales | 10.083.360.384 (segun safetensors; el nombre del modelo indica 35B-A3B, discrepancia no aclarada en la informacion) |
| Parametros activos | 3B (indicado en el nombre del modelo, no verificado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 4.0 bpw media (routed experts 3.90 bpw, attention 6.20 bpw, shared experts 7.50 bpw, vision 6 bpw, lm_head 6 bpw, MTP 4 bpw, tabla n-gram ~4.1 bpw) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (exllamav3), 3 shards + ngram_embedding.safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con atencion y componentes GDN (probablemente gated delta network o similar), segun se deduce de los nombres de modulos en la tabla de asignacion de bits (GDN qkv/z, GDN out_proj, QSA indexer). Incluye una torre de vision (`qwen4_moe_vision`) que lo habilita para tareas image-text-to-text, y una cabeza MTP (multi-token prediction). La cuantizacion EXL3 asigna bits por tensor mediante un proceso de medida de sensibilidad (`sc_measure`) y un solver de presupuesto exacto (`sc_optimize`), con codebook mul1 y LDLQ con escalas de salida automaticas. La calibracion uso 250 filas de 2048 tokens de una mezcla wikitext-2.

No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO en la model card proporcionada. La model card del autor de la cuantizacion menciona que el pipeline de receta medida esta marcado como experimental upstream y no probado en modelos dispersos (sparse), por lo que la asignacion es una estimacion del solver, no un optimo probado.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline image-text-to-text, etiquetas de chat tipo ChatML con `<|im_start|>`).
- Procesamiento de imagenes y texto combinados (torre de vision integrada).
- Razonamiento y codigo: la validacion incluye comprobaciones de siguiente token en prompts de codigo (`def add(a, b): return` → ` a`).
- Prediccion multi-token (cabeza MTP a 4 bpw).
- Tabla n-gram de 4 bits para mejora de decodificacion (embedding n-gram de 13,12 GB).
- Soporte de tool calling y agentes: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking: no mencionado en la informacion disponible.

## Casos de uso

- Despliegue local de un modelo multimodal en una sola GPU de 48 GB (A6000, L40S) o en configuracion multi-GPU: la cuantizacion a 4 bpw reduce el peso a 33,4 GB, permitiendo inferencia con exllamav3 en hardware de gama alta de consumo profesional.
- Asistente conversacional con imagenes: el pipeline image-text-to-text permite integrar el modelo en aplicaciones de descripcion de imagenes, respuesta a preguntas visuales o analisis de documentos escaneados, con la ventaja de un MoE que activa solo ~3B parametros por token.
- Generacion de codigo asistida: la validacion del autor confirma coherencia en prompts de codigo; puede usarse en entornos de desarrollo integrado (IDE) con exllamav3 para autocompletado y generacion de funciones.
- Investigacion en cuantizacion: el checkpoint sirve como caso de estudio de asignacion de bits por sensibilidad (86,2% a 4 bpw, 9,6% a 3 bpw, 4,2% a 5-8 bpw) y permite comparar la fidelidad KL (0,0096) frente a baselines de mismo presupuesto (0,188).
- Prototipado de agentes multimodales: aunque no se confirma tool calling, la arquitectura MoE con contexto de chat y vision permite experimentar con pipelines de razonamiento multi-paso en entornos de investigacion.
- Evaluacion comparativa de arquitecturas Qwen4: util para equipos que quieran medir el rendimiento de la arquitectura Qwen4 MoE en tareas de texto e imagen sin acceso a los pesos originales en bf16 (que requeririan mucho mas VRAM).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card del autor incluye metricas de validacion de la cuantizacion:

| Metrica | Valor |
|---|---|
| KL(cuantizado ‖ original) | 0,009574 |
| Similitud coseno media de logits | 0,985260 |
| Solapamiento top-5 de tokens | 90% |
| SQNR por modulo durante conversion | 44-53 dB |
| KLD estimado por optimizador | 0,085 (vs 0,188 baseline ends-first) |

## Requisitos de hardware

- VRAM estimada: 33,4 GB para los pesos completos en EXL3 4 bpw; se necesita margen adicional para cache KV y contexto (el ejemplo de uso configura cache de 8192 tokens).
- GPU recomendadas: una sola GPU de 48 GB (A6000, L40S, RTX 6000 Ada) o superior; en GPUs de 24 GB (RTX 4090) no cabe sin offload o tensor-parallel, rutas que el autor indica que no fueron probadas en esta release.
- Cabe en consumer GPU: solo en modelos con 48 GB o mas; en 24 GB requiere offload no validado.
- Opciones de despliegue: exllamav3 (unica libreria soportada, con parche `exllamav3-qwen4moe-support.patch`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta cuantizacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-4bpw (este) | 35B totales / 3B activos (segun nombre) | no disponible | EXL3 4 bpw | Apache 2.0 | Hugging Face, requiere parche exllamav3 |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | bf16 | Apache 2.0 | Hugging Face, compatible con Transformers, vLLM, SGLang, TokenSpeed |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | API Qwen Cloud (modelo propietario) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La arquitectura `Qwen4MoeForConditionalGeneration` no esta incluida en exllamav3 v1.6.6 estandar; es obligatorio aplicar el parche del repositorio, lo que anade complejidad de despliegue y riesgo de incompatibilidad.
- El pipeline de receta medida esta marcado como experimental upstream y no probado en modelos dispersos; la asignacion de bits es una estimacion del solver, no un optimo probado.
- Discrepancia entre el nombre del modelo (35B-A3B) y los parametros reales en safetensors (10.083.360.384); no se aclara en la informacion disponible, lo que puede indicar un error de etiquetado o una arquitectura con parametros no contabilizados.
- La tabla n-gram almacena filas de 128 dimensiones como anillos trellis de 160 (con relleno de ceros), lo que altera la tasa efectiva (~4,1 bpw) y puede introducir artefactos.
- No se han publicado benchmarks estandar; las metricas de validacion (KL, similitud coseno) son comprobaciones de cordura, no evaluaciones de capacidad.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible; aplican los riesgos habituales de modelos cuantizados a 4 bpw.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y la cuantizacion no incluyen garantias; verificar terminos del modelo original Qwen4-35B-A3B.
- Sin descargas ni likes en el momento de la consulta, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face (cuantizacion): https://huggingface.co/cbert33/Qwen4-35B-A3B-EXL3-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio API): https://www.qwencloud.com
- Overview Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
