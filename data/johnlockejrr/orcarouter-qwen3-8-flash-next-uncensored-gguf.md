# johnlockejrr/orcarouter-Qwen3.8-Flash-Next-Uncensored-GGUF

## Resumen

orcarouter-Qwen3.8-Flash-Next-Uncensored-GGUF es una cuantizacion GGUF en formato UD-Q4_K_XL del modelo abliterado orcarouter/Qwen3.8-Flash-Next-Uncensored, publicado por el usuario johnlockejrr. Se trata de un checkpoint de tipo Mixture of Experts (MoE) con capacidad vision-language (pipeline image-text-to-text) y aproximadamente 176.900 millones de parametros totales, derivado de la familia Qwen 3.8 Flash-Next. La cuantizacion esta pensada especificamente para el runtime AMD Loom sobre hardware Strix Halo y para el build de llama.cpp con decodificacion especulativa MTP de Unsloth.

El modelo resuelve el problema de ejecutar un MoE de gran tamano con capacidades multimodales en equipos de consumo o estaciones con memoria unificada, manteniendo un mapa de tipos de tensor alineado con el catalogo oficial de Loom. Frente a un Q4_K_M estandar, esta version emplea una mezcla Q4_K/Q5_1 para los expertos, Q8_0/F32/BF16 para atencion, embeddings y expertos compartidos, y promueve las proyecciones del indexer de atencion dispersa a BF16.

La relevancia actual radica en que permite desplegar un modelo de casi 177.000 millones de parametros con vision en un formato de aproximadamente 104 GB, con decodificacion especulativa mediante un cabezal MTP separado y con rendimiento medido en Strix Halo de hasta 40 tok/s en un solo stream. La licencia es Apache-2.0, aunque el caracter abliterated/uncensored limita su uso responsable a investigacion y entornos locales controlados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion dispersa (indexer) y vision-language; derivado de Qwen3.8 Flash-Next |
| Parametros totales | 176.943.899.520 |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens en la configuracion de referencia (`-c 32768`) |
| Tipos de cuantizacion | UD-Q4_K_XL (Q4_K/Q5_1 en expertos MoE; Q8_0/F32/BF16 en atencion, HC, expertos compartidos y embeddings; BF16 en `indexer.{k,q}_proj`; IQ4_NL en `per_layer_token_embd`); proyector visual en F16 |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (checkpoint dividido en 5 partes) + `mmproj` F16 + cabezal MTP Q8_0 separado |

## Arquitectura y entrenamiento

El modelo base es un MoE de la familia Qwen 3.8 Flash-Next, con atencion dispersa implementada mediante un modulo `indexer` con proyecciones `k_proj` y `q_proj`, y con embeddings por capa (`per_layer_token_embd`). La variante publicada aqui es una cuantizacion, no un reentrenamiento: el autor parte de un checkpoint Uncensored en Q8_0, aplica `llama-quantize` con una imatrix de Unsloth y un mapa de tipos UD, y eleva las proyecciones del indexer a BF16 para que los tamanos de byte coincidan con el catalogo de Loom. No es un Q4_K_M reetiquetado; el autor indica explicitamente que un Q4_K_M estandar no encaja con dicho catalogo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. La unica innovacion tecnica documentada en esta ficha es la decodificacion especulativa mediante un cabezal MTP (`mtp-Qwen3.8-Flash-Next-Q8_0.gguf`) que se carga aparte y se activa con `--spec-type draft-mtp --spec-draft-n-max 2` en el build de llama.cpp de Unsloth.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen 3.8 Flash-Next.
- Procesamiento de imagenes: el pipeline es image-text-to-text y se sirve con el proyector `mmproj-Qwen3.8-Flash-Next-Uncensored-F16.gguf`.
- Decodificacion especulativa MTP para acelerar la generacion en llama.cpp.
- Compatibilidad con el runtime AMD Loom y su catalogo Flash-Next en Strix Halo.
- Servido multi-slot con `-np 4` y `--kv-unified` para atender peticiones concurrentes.
- Comportamiento abliterated: se han debilitado los rechazos del modelo original.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Inferencia local multimodal en estaciones Strix Halo: el modelo se sirve con Loom o llama.cpp apuntando a la parte `00001` del checkpoint y al `mmproj` F16, permitiendo describir imagenes y mantener conversaciones sin salir del equipo.
- Procesamiento por lotes de documentos con imagenes: gracias al pipeline image-text-to-text y a la ventana de 32.768 tokens, se pueden extraer descripciones o resumenes de capturas, diagramas y figuras en pipelines automatizados.
- Servicio multiusuario de bajo coste: con `-np 4` y `--kv-unified` se atienden cuatro streams concurrentes con un agregado medido de aproximadamente 76 tok/s en Loom sobre Strix Halo.
- Investigacion sobre alineacion y seguridad: al ser un modelo abliterated, sirve para estudiar como se comporta un MoE grande sin capas de rechazo y para evaluar tecnicas de mitigacion externas.
- Prototipado de asistentes en ingles y chino: el soporte bilingue declarado cubre casos de atencion al cliente o documentacion tecnica en ambos idiomas.
- Evaluacion de decodificacion especulativa: el par checkpoint + cabezal MTP permite medir la ganancia de `draft-mtp` frente a generacion autoregresiva estandar en hardware con memoria unificada.
- Despliegue en pipelines de investigacion que requieran pesos GGUF portables entre llama.cpp y Loom sin recompilar el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor si publica mediciones de throughput en Strix Halo comparando Loom con llama.cpp (build de Unsloth):

| Metrica | Loom | llama.cpp (Unsloth) |
|---|---:|---:|
| Decodificacion (1 stream) | ~40 tok/s | ~29 tok/s |
| Agregado 4 streams | ~76 tok/s | ~40 tok/s |
| Prefill (~6,2k tokens) | ~1450 tok/s | ~530 tok/s |

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint completo ocupa aproximadamente 104 GB, mas unos 0,9 GB del proyector visual F16 y el cabezal MTP Q8_0 adicional; se necesita un sistema con al menos ~110 GB de memoria disponible para cargar todo.
- GPU recomendadas: el caso objetivo declarado es AMD Strix Halo con memoria unificada; en el lado NVIDIA harian falta configuraciones con 128 GB o mas (por ejemplo, multiples A100/H100 o H200), ya que una sola GPU de 80 GB no aloja el checkpoint completo.
- GPU de consumo: no cabe en ninguna GPU consumer actual (RTX 4090 con 24 GB, etc.) por el tamano del checkpoint; solo es viable en equipos con memoria unificada grande como Strix Halo.
- Opciones de despliegue: llama.cpp (build de Unsloth con soporte MTP) y runtime AMD Loom; el autor no menciona vLLM, TGI ni Ollama para este formato.
- Latencia y throughput: medidos en Strix Halo, aproximadamente 40 tok/s en decodificacion de un stream con Loom, 76 tok/s agregados con 4 streams y 1450 tok/s de prefill a ~6,2k tokens.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| orcarouter-Qwen3.8-Flash-Next-Uncensored-GGUF (esta ficha) | 176,9 B | 32.768 | GGUF UD-Q4_K_XL dividido | Apache-2.0 | Abliterated, vision, optimizado para Loom y MTP |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | 176,9 B (heredado) | no disponible | safetensors (base) | Apache-2.0 | Modelo base sin cuantizar, mismo caracter uncensored |
| unsloth/Qwen3.8-Flash-Next-GGUF | 176,9 B (heredado) | no disponible | GGUF UD-Q4_K_XL | Apache-2.0 (heredada) | Version no abliterated; mismo layout de tipos de tensor |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated/uncensored: los rechazos estan debilitados, por lo que puede producir contenido que el modelo original bloquearia; el autor lo restringe a investigacion y uso local.
- No hay evaluaciones de sesgo ni de seguridad publicadas para esta cuantizacion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado tasas de error.
- Idiomas limitados a ingles y chino; el castellano no esta declarado como soportado.
- Ventana de contexto de 32.768 tokens en la configuracion recomendada; no se documenta una extension mayor.
- Requiere hardware con memoria unificada o multi-GPU de gran capacidad; no es desplegable en GPU consumer.
- El checkpoint esta dividido en 5 partes y exige apuntar el runtime a la parte `00001`; un uso incorrecto de las partes produce errores de carga.
- El cabezal MTP es un artefacto separado de Unsloth y debe descargarse aparte para aprovechar la decodificacion especulativa.
- La licencia Apache-2.0 se hereda del modelo base, pero el uso comercial de una variante uncensored exige anadir salvaguardas propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/johnlockejrr/orcarouter-Qwen3.8-Flash-Next-Uncensored-GGUF
- Modelo base: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- Paquete Loom complementario: https://huggingface.co/johnlockejrr/orcarouter-Qwen3.8-Flash-Next-Uncensored-loom
- GGUF de referencia de Unsloth: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Cabezal MTP: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF (archivo `mtp-Qwen3.8-Flash-Next-Q8_0.gguf`)
- Apoyo al autor: https://ko-fi.com/johnlockejrr
