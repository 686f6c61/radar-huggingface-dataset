# Modcall/NemoChonk-Nano-95B-A7B-Preview-FITQ-t3

## Resumen

NemoChonk-Nano-95B-A7B-Preview-FITQ-t3 es una cuantización FITQ 1.0 (formato `t3`, 3,0 bits por peso) del modelo MoE `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por el usuario Modcall. El modelo base es un transformer de mezcla de expertos de 95,2B parámetros totales con 6,7B activos, ventana de contexto de 1M tokens, visión Pixtral y predicción multi-token (MTP) de 3 tokens. Esta versión cuantizada está pensada específicamente para ejecutarse en GPUs NVIDIA Ampere (`sm_80`) con vLLM, algo relevante porque el modelo base usa pesos MXFP4 que requieren hardware más moderno.

El paquete ocupa 45,00 GiB e incluye los shards densos en BF16 (12,72 GiB) más 32,25 GiB de expertos MoE cuantizados en FITQ-t3 repartidos en 29 capas. Incorpora además una poda sin pérdida de neuronas muertas (pesos `w2 == 0`) y mantiene en BF16 las capas sensibles (embeddings, `lm_head`, encoder de visión, router, indexer DSA, `conv1d` y normas). La calidad medida en held-out es muy cercana al stock: PPL 4,3977 frente a 4,2980 (+2,32 %) y un Top-1 Match del 93,15 %.

La ficha corresponde a una cuantización de terceros, no al modelo oficial de Mistral. La licencia heredada es la Mistral 5 Ecosystem Open-Weight License (MIT modificada con aviso de atribución), aunque el autor del modelo base es `mistralai`. El runtime necesario (parches SM80 y receta Docker) se distribuye por separado en el repositorio `ToyBox456/vllm-ml5-fitq`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con visión Pixtral, MTP de 3 tokens y atención con indexer DSA |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens (configurado en `vllm serve` a 262.144 en el ejemplo de la model card) |
| Tipos de cuantizacion | FITQ 1.0 `t3` (3,0 bpw) en 29 capas MoE; BF16 en capas sensibles; MXFP8 Marlin opcional para densas; KV cache `fp8_ds_mla` |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, pl, ro, sv, tr, uk, vi, hi, nl, cs, th |
| Licencia | Mistral 5 Ecosystem Open-Weight License (MIT modificada, con aviso de atribución) |
| Formato de pesos | Safetensors (repo de 48,3 GB; 45,00 GiB de pack) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 95,2B parámetros con 6,7B activos, más un encoder de visión Pixtral y un módulo de predicción multi-token (MTP) que permite decodificación especulativa con `k=3`. La atención incorpora un indexer DSA (DeepSeek-style sparse attention) que se mantiene en BF16 en esta cuantización. El formato FITQ 1.0 `t3` aplica cuantización de 3,0 bits por peso con `tp_div=2`, `align=128` y rotaciones `rot=(128, 64, 128)`, calibrada con 131.072 tokens (`default_calib.jsonl.gz`). La poda de neuronas muertas elimina de forma exacta pesos con `w2 == 0`, reduciendo la dimensión intermedia media de 4096 a 4029 (hasta −16,49 % en la capa L3) sin error medible.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO. La model card sí menciona que el modelo soporta modos de razonamiento (`reasoning_effort` con valores `"low"` y `"high"`) y tool calling, lo que sugiere entrenamiento posterior con datos de instrucciones y herramientas, aunque no se detallan las etapas.

## Capacidades

- Generación de texto en 24 idiomas, incluidos español, inglés, francés, alemán, chino, árabe, hindi, vietnamita y tailandés.
- Razonamiento multi-paso con modos `reasoning_effort="low"` y `"high"`.
- Soporte de tool calling y function calling mediante los parsers `mistral` de vLLM (`--tool-call-parser mistral`, `--enable-auto-tool-choice`).
- Modo de razonamiento con parser dedicado (`--reasoning-parser mistral`).
- Capacidades de visión mediante encoder Pixtral (activable o desactivable con `--language-model-only`).
- Decodificación especulativa con MTP de 3 tokens (`--speculative-config '{"method": "mtp", "num_speculative_tokens": 3}'`).
- Ventana de contexto de hasta 1M tokens, con KV cache en `fp8_ds_mla` y prefix caching.
- Compatible con vLLM en GPUs Ampere (`sm_80`) mediante los parches del repositorio `ToyBox456/vllm-ml5-fitq`.

## Casos de uso

- Atención al cliente multi-turno con contexto largo: la ventana de 1M tokens permite mantener historiales extensos o documentación de producto completa en el prompt, y el soporte de tool calling facilita consultar sistemas internos (pedidos, tickets, CRM) sin salir del modelo.
- Agentes de razonamiento multi-paso: los modos `reasoning_effort` y el parser de razonamiento habilitan pipelines de planificación y ejecución de herramientas, útiles en automatización de tareas de oficina o investigación.
- Generación de código asistida en entornos con GPUs Ampere: al ejecutarse en `sm_80` con vLLM, se puede desplegar en flotas existentes de A100 o A800 sin migrar a Hopper, manteniendo tool calling para integración con repositorios y CI/CD.
- Análisis de documentos con imágenes: la visión Pixtral permite extraer información de capturas, diagramas o formularios escaneados, combinada con el contexto largo para procesar informes completos.
- Resumen y extracción de información multilingüe: con 24 idiomas soportados y 1M de contexto, es adecuado para resumir contratos, actas o documentación técnica en varios idiomas en una sola pasada.
- Servicio de chat de baja concurrencia en una sola GPU de 80 GiB: con `TP=1` y visión desactivada, el modelo carga 39,54 GiB de pesos y deja 2.073.077 tokens de pool KV, suficiente para servir decenas de sesiones con prefix caching.
- Evaluación de cuantizaciones y despliegues Ampere: útil como referencia para equipos que quieran medir el impacto de FITQ-t3 frente al stock MXFP4 en tareas propias antes de migrar a producción.

## Benchmarks y rendimiento

Calidad en held-out (16.352 tokens, KLD top-256 + cola frente a stock BF16 Dense + MXFP4 + BF16 KV):

| Configuración | PPL | ΔPPL | KLD | Top-1 Match |
|---|---:|---:|---:|---:|
| Stock Reference (BF16 Dense + MXFP4 + BF16 KV) | 4,2980 | — | — | — |
| Pure FITQ-t3 (BF16 Dense + 28L FITQ-t3 + BF16 KV) | 4,3944 | +2,24 % | 0,03728 | 93,64 % |
| Full SM80 Stack (Marlin MXFP8 Dense + 28L FITQ-t3 + fp8_ds_mla KV) | 4,3977 | +2,32 % | 0,04061 | 93,15 % |

Serving en vivo (29L FITQ-t3 + CUDA Graph + MTP k=3 + Marlin MXFP8 Dense + fp8_ds_mla KV, en CMP 170HX de 80 GiB):

| Configuración | Pesos cargados | Pool KV en GPU | Decode c=1 | Agregado c=4 |
|---|---:|---:|---:|---:|
| TP=1, Vision OFF (`--language-model-only`) | 39,54 GiB | 2.073.077 tok | 136,94 tok/s | 302,64 tok/s |
| TP=1, Vision ON | 42,75 GiB | 1.803.577 tok | 135,81 tok/s | 270,23 tok/s |
| TP=2, Vision OFF | 20,25 GiB/GPU | — | 169,13 tok/s | 357,47 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 39,54 GiB de pesos con visión desactivada y `TP=1`; 42,75 GiB con visión activada. El pack completo ocupa 45,00 GiB en disco.
- GPU recomendadas: NVIDIA Ampere `sm_80` (A100 80 GiB, A800, o GPUs de 80 GiB como la CMP 170HX usada en las pruebas). Con `TP=2` cada GPU carga 20,25 GiB de pesos.
- Cabe en GPUs de consumo: no en configuraciones estándar de 24 GB (RTX 4090, RTX 3090) con `TP=1`; sería necesario `TP` mayor o cuantización adicional no documentada.
- Opciones de despliegue: vLLM con los parches SM80 de `ToyBox456/vllm-ml5-fitq` y `_fitq_C.so` compilado con `scripts/patch_fitq_csrc_relu2.py`. No se documenta soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: 136,94 tok/s en decode `c=1` y 302,64 tok/s agregado con `c=4` en `TP=1` sin visión; 169,13 tok/s y 357,47 tok/s respectivamente con `TP=2`.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-FITQ-t3 | 95,2B | 6,7B | 1M | Mistral 5 Ecosystem Open-Weight | Hugging Face (repo de 48,3 GB) |
| NemoChonk-Nano-95B-A7B-Preview (stock) | 95,2B | 6,7B | 1M | Mistral 5 Ecosystem Open-Weight | Hugging Face, pesos MXFP4 |
| NemoChonk-Flash-422B-A24B-Preview-FITQ-t3 | no disponible | 24B | no disponible | no disponible | Hugging Face (hermano mayor) |
| NemoChonk-Flash-422B-A24B-Preview-abliterated-FITQ-t3 | no disponible | 24B | no disponible | no disponible | Hugging Face (variante abliterada) |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización de terceros: la calidad depende del calibrado y no está respaldada por Mistral. Los resultados de KLD y PPL son del propio autor y no han sido verificados de forma independiente.
- La cuantización FITQ-t3 introduce una degradación medible: +2,32 % de PPL y 93,15 % de Top-1 Match frente al stock. En tareas sensibles a la precisión (código, matemáticas) conviene validar antes de producción.
- La poda de neuronas muertas es sin pérdida según el autor, pero modifica la dimensión intermedia y puede afectar a fine-tunings posteriores.
- Requiere un runtime específico (parches SM80, `_fitq_C.so`, variables de entorno `VLLM_ML5_*`). No es un despliegue estándar de vLLM y no hay soporte documentado en llama.cpp, Ollama o TGI.
- La licencia Mistral 5 Ecosystem Open-Weight permite uso comercial con atribución, pero hay que revisar el archivo `LICENSE.md` y el `NOTICE` del repositorio para obligaciones concretas.
- El autor del modelo base es `mistralai`, pero el modelo aparece publicado bajo el usuario Modcall; conviene verificar la procedencia antes de usarlo en producción.
- No se documentan sesgos, tasas de alucinación ni evaluaciones de seguridad en la información disponible.
- El contexto configurado en el ejemplo de `vllm serve` es 262.144 tokens, no 1M; alcanzar el millón completo requiere ajustar `--max-model-len` y tener memoria KV suficiente.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Modcall/NemoChonk-Nano-95B-A7B-Preview-FITQ-t3
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime SM80 vLLM, parches y receta Docker: https://github.com/ToyBox456/vllm-ml5-fitq
- Formato FITQ 1.0: https://github.com/Morrowmake/fitq
- Hermano Flash-422B stock: https://huggingface.co/Modcall/NemoChonk-Flash-422B-A24B-Preview-FITQ-t3
- Hermano Flash-422B abliterado: https://huggingface.co/Modcall/NemoChonk-Flash-422B-A24B-Preview-abliterated-FITQ-t3
