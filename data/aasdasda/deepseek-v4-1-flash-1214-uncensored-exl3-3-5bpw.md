# aasdasda/DeepSeek-V4.1-Flash-1214-Uncensored-EXL3-3.5bpw

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-EXL3-3.5bpw es una cuantizacion EXL3 (trellis) de 3,5 bits por peso del modelo OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored, una variante "abliterated" y sin censura de DeepSeek-V4.1-Flash-1214 de DeepSeek. El paquete lo publica el usuario aasdasda y se ha generado localmente sobre 4 GPU NVIDIA H100 PCIe de 80 GB, con el objetivo de reducir el peso de un modelo MoE de gran escala (332.000 millones de parametros en los metadatos del Hub) para que pueda servirse con vLLM y decodificacion especulativa en un nodo de 4 H100.

La relevancia de esta ficha radica en que documenta un caso real de despliegue de un modelo MoE de ultima generacion con cuantizacion mixta de expertos enrutados (K=4 en las capas 0-9 y 30-39, K=3 en las capas 10-29) y contexto declarado de 1 millon de tokens, con mediciones de rendimiento publicadas por el autor de la cuantizacion. Es, por tanto, una referencia practica de ingenieria de inferencia mas que una nueva arquitectura.

El modelo conserva la modalidad image-text-to-text del pipeline declarado, aunque la model card no detalla el componente de vision ni los datos de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepseekV41ForCausalLM (`model_type: deepseek_v41`), transformer MoE con 40 capas y 384 expertos enrutados |
| Parametros totales | 332.079.361.234 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M, segun `MAX_MODEL_LEN` usado en el despliegue de referencia) |
| Tipos de cuantizacion | EXL3 trellis, base 3 bits con capas de expertos enrutados a K=4 o K=3 (~3,5 bpw); tensores no enrutados en formato fuente MXFP8/MXFP4/BF16 (`deepseek_v4_fp8`, e4m3, ue8m0, bloque 32x32, `expert_dtype fp4`); codebook `mul1` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors en 48 shards (`model-00001-of-00048.safetensors` a `model-00048-of-00048.safetensors`), ~460 GB (429 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts de 40 capas con 384 expertos enrutados, identificado en los metadatos como `DeepseekV41ForCausalLM`. La cuantizacion EXL3 aplica un esquema mixto: las capas 0-9 y 30-39 usan K=4 bits por peso en los expertos enrutados, mientras que las capas 10-29 usan K=3, lo que da una media de aproximadamente 3,5 bpw. Los tensores no enrutados mantienen el layout de origen (MXFP8/MXFP4/BF16 con bloques 32x32 y `expert_dtype fp4`), y los expertos MTP se conservan en formato fuente desde la capa 40.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. La model card tampoco describe innovaciones tecnicas del modelo original mas alla de la decodificacion especulativa "DSpark" empleada en el servidor de referencia, con `num_speculative_tokens: 5`. El proceso de cuantizacion se realizo con el tooling DeepSeek-V4.1-Flash-EXL3-vLLM-2x-DGX-Spark de sfxnz.

## Capacidades

- Generacion de texto conversacional y tareas de razonamiento propias de un modelo de gran escala.
- Procesamiento de entradas de imagen y texto (`pipeline_tag: image-text-to-text`), segun la declaracion del Hub, aunque sin detalles sobre el encoder de vision.
- Ventana de contexto de hasta 1M tokens, validada por el autor con una prueba de aguja en mitad de texto sobre 482.000 tokens.
- Decodificacion especulativa con DSpark (5 tokens especulativos) para acelerar la generacion.
- Variante "abliterated"/"uncensored": el modelo base ha sido modificado para reducir los rechazos del modelo original.
- Soporte de tool calling y function calling: no disponible (no se menciona en la informacion proporcionada).
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito con etiquetas think: no disponible.

## Casos de uso

- Analisis de documentos extensos: con 1M tokens de contexto y una prueba de aguja correcta a 482k tokens, el modelo permite resumir, buscar y razonar sobre corpus completos (contratos, informes, bases de codigo) en una sola pasada.
- Atencion al cliente automatizada: la ventana de contexto larga permite mantener conversaciones multi-turno con historial extenso y documentos de soporte adjuntos sin truncar.
- Servicio de inferencia en produccion con vLLM: la configuracion de referencia (TP4 + EP4, `--quantization exl3`, `--linear-backend marlin`, KV cache en fp8) sirve de plantilla para desplegar el modelo en un nodo de 4 H100 con ~142 tok/s de decodificacion en flujo unico.
- Investigacion sobre modelos sin censura: util para estudiar el efecto de la "abliteration" en modelos MoE de gran escala y comparar comportamientos frente al modelo original.
- Generacion asistida con entradas multimodales: el pipeline image-text-to-text permite tareas de descripcion, extraccion de informacion o preguntas sobre imagenes, siempre que el componente de vision del modelo base este operativo.
- Evaluacion de cuantizacion: el paquete sirve como caso de estudio de cuantizacion mixta K=3/K=4 en expertos enrutados, con mediciones de prefill (3640 tok/s) y decode (142,4 tok/s) sobre 6220 tokens de prompt y 1024 de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica mediciones de inferencia en el host de referencia (4x NVIDIA H100 PCIe 80GB, vLLM `0.31.1rc1.dev376+g5555a2d8f`, TP4 + EP4, DSpark con 5 tokens especulativos, KV cache fp8, `MAX_MODEL_LEN=1048576`):

| Metrica | Valor |
|---|---|
| Tiempo hasta health check | ~210 s |
| Prueba de aguja (needle) a 482k tokens | correcta |
| Decodificacion en flujo unico | ~100 tok/s (con decodificacion especulativa DSpark) |
| Muestra rapida: prompt | 6220 tokens |
| Muestra rapida: salida | 1024 tokens, temperatura 0,6 |
| Prefill | 3640 tok/s (1,71 s de prefill de vLLM; TTFT 1,73 s) |
| Decode | 142,4 tok/s (7,19 s de decode de vLLM) |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa ~460 GB (429 GiB) en safetensors, por lo que el modelo completo no cabe en una unica GPU de 80 GB; el despliegue de referencia usa 4x H100 PCIe 80GB (320 GB de VRAM total) con paralelismo tensorial y de expertos (TP4 + EP4) y KV cache en fp8.
- GPU recomendadas: 4x NVIDIA H100 PCIe 80GB (configuracion medida), o nodos equivalentes con al menos 4 aceleradores de 80 GB (A100 80GB, H200, etc.).
- GPU de consumo: no cabe en ninguna GPU consumer (RTX 4090, 5090, etc.) por el tamano de los pesos y la necesidad de paralelismo multi-GPU.
- Opciones de despliegue: vLLM con `--quantization exl3` y `--linear-backend marlin` (unica opcion documentada); no se menciona soporte de llama.cpp, Ollama ni TGI para este formato EXL3.
- Latencia y throughput: TTFT de 1,73 s para un prompt de 6220 tokens; prefill de 3640 tok/s; decode de 142,4 tok/s en flujo unico con decodificacion especulativa; ~100 tok/s en la medicion de flujo unico reportada aparte.
- Tiempo de arranque: health check en ~210 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-EXL3-3.5bpw (este) | 332B (metadatos Hub) | 1M | EXL3 ~3,5 bpw | MIT | Hugging Face, 179 descargas |
| OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored | no disponible | no disponible | pesos fuente (MXFP8/MXFP4/BF16) | MIT | Hugging Face (modelo base) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | pesos fuente | no disponible | modelo original de DeepSeek |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos base en la informacion proporcionada, por lo que la comparativa se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- La cuantizacion a ~3,5 bpw introduce perdida de precision frente a los pesos fuente; no se han publicado evaluaciones que cuantifiquen esa degradacion.
- El modelo es una variante "abliterated"/"uncensored": los filtros de seguridad del modelo original estan reducidos, lo que incrementa el riesgo de generar contenido danino o inapropiado y exige controles adicionales en produccion.
- Riesgo de alucinacion propio de los modelos de lenguaje de gran escala; no hay datos especificos para esta cuantizacion.
- Los idiomas soportados no estan documentados.
- El despliegue requiere 4 GPU de 80 GB y vLLM con backend Marlin; no hay soporte documentado para llama.cpp, Ollama o TGI.
- El tiempo de arranque (~210 s) y el tamano del repo (~460 GB) complican el escalado horizontal y el almacenamiento.
- La licencia MIT se hereda del modelo DeepSeek; conviene verificar las condiciones del modelo base y de la variante OpenUncensored antes de uso comercial.
- La model card no documenta el componente de vision ni el entrenamiento del modelo base, por lo que las capacidades multimodales no estan verificadas.
- El modelo se publico en diciembre de 2026 y cuenta con 179 descargas y 0 likes; el ecosistema de validacion independiente es practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/aasdasda/DeepSeek-V4.1-Flash-1214-Uncensored-EXL3-3.5bpw
- Modelo base: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo original de DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Tooling de cuantizacion citado: DeepSeek-V4.1-Flash-EXL3-vLLM-2x-DGX-Spark de sfxnz (sin URL disponible en la informacion proporcionada)
- Papers, blogs, repos y demos adicionales: no disponible
