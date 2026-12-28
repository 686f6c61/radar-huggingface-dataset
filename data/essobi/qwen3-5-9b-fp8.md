# essobi/Qwen3.5-9B-FP8

## Resumen

Qwen3.5-9B-FP8 es una cuantizacion en FP8 (formato `e4m3fn` con bloques de 128x128 y escalas dinamicas) del modelo Qwen3.5-9B, publicado por el usuario essobi sobre los pesos originales de Qwen. Se trata de un modelo multimodal de tipo `image-text-to-text` con arquitectura hibrida de 32 capas (24 de atencion lineal recurrente Gated DeltaNet y 8 de atencion completa) y 9,65 mil millones de pesos totales, envuelto en la clase `Qwen3_5ForConditionalGeneration`. Ademas incorpora un proceso de calibracion de temperatura sobre el vocabulario completo (248.320 tokens) frente al profesor en BF16.

El objetivo del checkpoint es reducir el espacio en disco y en VRAM de 17,98 GiB (BF16) a 11,54 GiB, de modo que pueda servirse comodamente en una unica GPU de 24 GiB, manteniendo compatibilidad nativa tanto con vLLM (incluyendo `--enable-lora`) como con la libreria `transformers`. La calibracion aplica un factor de temperatura T* = 1,026498 para aproximar la distribucion de probabilidades del modelo original en BF16.

Resulta relevante para desarrolladores que quieran desplegar un modelo multimodal de ~9.600 millones de parametros con atencion hibrida y vocabulario muy amplio en hardware de 24 GiB, a costa de una perdida minima de precision estadistica (KL de 0,0504 nats frente al profesor BF16) y con proteccion explicita de los modulos sensibles (puertas de la Gated DeltaNet, `lm_head`, embeddings, codificador visual y cabeza MTP) en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido 32 capas: 24 capas Gated DeltaNet (atencion lineal recurrente) + 8 capas de atencion completa con puertas; `d_model = 4096`, `d_ff = 12288`, `vocab_size = 248320`; multimodal (`Qwen3_5ForConditionalGeneration`) |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no es MoE; el checkpoint no indica parametros activos) |
| Longitud de contexto | no disponible en la model card (el ejemplo de vLLM usa `max_model_len=16384`) |
| Tipos de cuantizacion | FP8 por bloques (`block-128`, `e4m3fn`), activaciones con esquema dinamico, escalas `float32` por bloque de 128x128; 169 modulos 2D y el codificador visual/mtp se mantienen en BF16 |
| Idiomas soportados | no disponible (los metadatos no listan idiomas) |
| Licencia | Apache-2.0 (heredada de `Qwen/Qwen3.5-9B`) |
| Formato de pesos | safetensors en FP8; repo de 12,4 GB (huella del checkpoint: 11,54 GiB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer hibrido de 32 capas con relacion 3:1 entre capas Gated DeltaNet y capas de atencion completa con puertas. Las 24 capas Gated DeltaNet actuan como atencion lineal recurrente con estado, y las 8 restantes (capas 3, 7, 11, 15, 19, 23, 27 y 31) son de atencion completa. El modelo incluye un codificador visual (`model.visual.*`, 111 modulos) y una cabeza MTP (`mtp.*`, 8 modulos), lo que confirma su naturaleza multimodal con prediccion multi-token.

La cuantizacion se aplica a 200 modulos lineales: `q_proj`, `k_proj`, `v_proj` y `o_proj` en las 8 capas de atencion completa; `in_proj_qkv`, `in_proj_z` y `out_proj` en las 24 capas Gated DeltaNet; y `gate_proj`, `up_proj` y `down_proj` en los 32 bloques MLP SwiGLU. Se excluyen de la cuantizacion 169 modulos 2D en BF16: las puertas `linear_attn.in_proj_a` e `in_proj_b` (48 modulos de forma `[32, 4096]`, que controlan los horizontes de memoria de la DeltaNet y que se empaquetan en `in_proj_ba` en vLLM), `lm_head` y `model.language_model.embed_tokens` (`[248320, 4096]`), el codificador visual y los modulos `mtp.*`.

Tras la cuantizacion se realiza una calibracion de temperatura escalar mediante busqueda convexa por biseccion de 100 pasos sobre beta = 1/T, minimizando la KL exacta sobre todo el vocabulario de 248.320 tokens entre la distribucion BF16 y la FP8, sobre 1.024 tokens de retencion estratificados en 64 secuencias tecnicas y de razonamiento. El resultado es T* = 1,026498. La model card no reporta detalles sobre el corpus de preentrenamiento original ni sobre tecnicas de RLHF o DPO aplicadas al modelo base; esa informacion no esta disponible en la fuente proporcionada.

## Capacidades

- Generacion de texto multimodal: el pipeline declarado es `image-text-to-text`, con codificador visual incluido y mantenido en BF16.
- Modo razonamiento e instruct: la model card describe el modelo base como "instruct & thinking model" (etiquetas think activadas por prompt).
- Generacion de codigo y contenido tecnico, segun los dominios usados en la validacion de calibracion.
- Formato conversacional nativo (`pipeline_tag` conversacional) con plantilla de chat.
- Compatibilidad con vLLM, incluido soporte de LoRA (`--enable-lora`) y modo solo texto (`language_model_only=True`).
- Prediccion multi-token mediante la cabeza `mtp` presente en el checkpoint.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Soporte multilingue: no disponible (no se listan idiomas).

## Casos de uso

- Servicio de chat multimodal en una unica GPU de 24 GiB: con una huella de 11,54 GiB, el modelo deja margen para KV cache y batching en tarjetas RTX 4090, L40S o A10, gestionando conversaciones que combinan texto e imagenes.
- Atencion al cliente con entrada de imagenes: el pipeline `image-text-to-text` permite recibir capturas o fotos del usuario junto con la consulta textual y mantener contexto multi-turno (hasta 16.384 tokens en el ejemplo de vLLM).
- Generacion de codigo asistida: el modelo base esta orientado a instruct y razonamiento; la calibracion se evaluo sobre secuencias tecnicas, lo que respalda su uso en asistentes de programacion con temperatura ajustada (T_eff = 0,6 * 1,026498 = 0,6159).
- Produccion con adaptadores LoRA: vLLM lo soporta con `--enable-lora`, permitiendo especializaciones por dominio sin duplicar los pesos de 11,54 GiB.
- Despliegue en pipelines de `transformers`: integracion directa en aplicaciones Python mediante `Qwen3_5ForConditionalGeneration.from_pretrained(..., dtype=torch.bfloat16)`, util en laboratorios con GPUs Ada (SM 8.9) o superiores.
- Extraccion de informacion de documentos con imagenes: combinando codificador visual y ventana de 16K tokens se pueden procesar facturas, capturas de pantalla o graficos con prompts estructurados.
- Servicio solo texto con ahorro de memoria: la opcion `language_model_only=True` descarta el codificador visual y libera aproximadamente 1 GiB de VRAM para aumentar el batch o el largo de contexto.

## Benchmarks y rendimiento

La model card no incluye resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar. Los unicos datos publicados son metricas de fidelidad de la cuantizacion frente al modelo BF16 sobre 1.024 tokens de retencion:

| Metrica | FP8 sin calibrar (T = 1,0) | FP8 calibrado (T* = 1,026498) | Referencia BF16 |
|---|---:|---:|---:|
| Temperatura ajustada (T*) | 1,000000 | 1,026498 | 1,000000 |
| KL de vocabulario completo BF16 vs FP8 (nats) | 0,051062 | 0,050404 | 0,000000 |
| NLL del siguiente token dorado | 1,839475 | 1,820320 | 1,831792 |
| Concordancia Top-1 argmax con BF16 | 95,21 % | 95,21 % | 100,00 % |
| Recall Top-5 del Top-1 de BF16 | 99,80 % | 99,80 % | 100,00 % |
| MAE de probabilidad Top-1 frente a BF16 | 0,024204 | 0,025320 | 0,000000 |
| ECE en 15 bins frente al profesor BF16 | 0,008116 | 0,005693 | 0,000000 |

No se han publicado resultados de benchmarks de calidad de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: el checkpoint ocupa 11,54 GiB en FP8 frente a 17,98 GiB en BF16; el ejemplo de vLLM usa `gpu_memory_utilization=0.85` sobre una GPU de 24 GiB.
- GPU recomendadas: cualquier GPU con soporte FP8 nativo y SM 8.9 o superior (Ada Lovelace, Hopper, Blackwell), como RTX 4090, L40S, H100 o B200. La carga mediante `transformers` requiere SM 8.9+.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GiB) y, con menor margen para KV cache, en tarjetas de 24 GiB equivalentes. No cabe holgadamente en GPUs de 16 GiB con el codificador visual completo.
- Opciones de despliegue: vLLM (con `language_model_only=True` y `--enable-lora`), libreria `transformers`; no se menciona soporte GGUF ni llama.cpp.
- Latencia y throughput: no disponible en la informacion proporcionada.
- Ahorro opcional: `language_model_only=True` libera aproximadamente 1 GiB de VRAM en cargas solo texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| essobi/Qwen3.5-9B-FP8 | 9.653.104.368 | no disponible (ejemplo vLLM 16.384) | FP8 block-128 calibrado con temperatura | Apache-2.0 | Hugging Face, vLLM y transformers |
| Qwen/Qwen3.5-9B (BF16) | 9.653.104.368 | no disponible | BF16 (17,98 GiB) | Apache-2.0 | Hugging Face |
| Otros modelos de ~9B multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre Qwen3.5-9B-FP8 y el modelo base BF16 mas alla de las metricas de KL y concordancia Top-1 recogidas en la seccion de benchmarks.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al heredar los pesos de Qwen3.5-9B, los sesgos del modelo base se conservan.
- Riesgo de alucinacion: el modelo genera texto autoregresivo sin mecanismo de citacion verificado; con T_eff ajustada la distribucion se aproxima a BF16, pero la concordancia Top-1 es del 95,21 %, por lo que aproximadamente 1 de cada 20 predicciones greedy puede diferir del modelo original.
- Restricciones de licencia: Apache-2.0, permite uso comercial con atribucion y conservacion de avisos; no obstante, conviene verificar las condiciones del modelo base Qwen/Qwen3.5-9B.
- Compatibilidad de hardware: la carga en `transformers` exige SM 8.9+ (Ada, Hopper, Blackwell); GPUs Ampere o anteriores pueden no ejecutar las operaciones FP8.
- Modulos sensibles en BF16: los modulos `in_proj_a`/`in_proj_b` de la Gated DeltaNet, `lm_head`, embeddings, vision encoder y `mtp` no estan cuantizados, lo que limita el ahorro maximo de VRAM.
- Escalado de temperatura: para reproducir la calibracion hay que multiplicar la temperatura de muestreo por T* = 1,026498; con decodificacion greedy (T = 0) el efecto es nulo por invariancia al argmax.
- Idiomas: no se especifican idiomas soportados; no se puede garantizar cobertura multilingue distinta de la del modelo base.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; el checkpoint no cuenta con validacion de la comunidad.
- Ambiguedad de parametros: los metadatos del Hub indican 9.653.104.368 parametros, pero el repo pesa 12,4 GB, por lo que el tama\u00f1o en disco no refleja solo pesos FP8; no se detalla el desglose de pesos del codificador visual y `mtp`.

## Enlaces

- Hugging Face: https://huggingface.co/essobi/Qwen3.5-9B-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Archivo de calibracion (calibration.json, dentro del repo): https://huggingface.co/essobi/Qwen3.5-9B-FP8/blob/main/calibration.json
- Documentacion de vLLM: https://docs.vllm.ai
- Documentacion de transformers: https://huggingface.co/docs/transformers
