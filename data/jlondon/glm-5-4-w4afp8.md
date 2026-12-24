# jlondon/GLM-5.4-W4AFP8

## Resumen

GLM-5.4-W4AFP8 es una cuantizacion del modelo base zai-org/GLM-5.4-BF16, publicada por el usuario jlondon en el formato nativo `w4afp8` de SGLang (estilo DeepSeek). El modelo conserva la arquitectura MoE del original, con 391.597.995.010 parametros totales segun los metadatos del Hub, y reduce el peso del checkpoint a 426,6 GB mediante cuantizacion INT4 en los expertos enrutados y FP8 en las capas densas.

La relevancia de esta ficha radica en que permite ejecutar GLM-5.4 en configuraciones de 8 GPU Hopper (H200 con TP=8) usando los kernels CUTLASS W4A8 grouped GEMM de SGLang, con decodificacion especulativa EAGLE mediante la capa MTP incluida en BF16. Es una cuantizacion de un solo paso desde el maestro BF16, sin doble cuantizacion intermedia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con atencion MLA y 256 expertos enrutados por capa) |
| Parametros totales | 391.597.995.010 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 group-128 simetrico (expertos), FP8 E4M3 con escalas de bloque 128x128 (lineales densas), FP8 con escalas estaticas por tensor calibradas (activaciones MoE), FP8 dinamico (activaciones densas), BF16 (MTP draft, embed, lm_head, router, loop gates) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (formato nativo SGLang `w4afp8`) |

## Arquitectura y entrenamiento

El checkpoint deriva del maestro BF16 de GLM-5.4 mediante una cuantizacion de un solo paso (sin cuantizacion doble a traves de una release FP8). Los expertos enrutados de las capas MoE (256 expertos, gate/up/down) se cuantizan a INT4 simetrico con grupo de 128 y empaquetado en int8 `[N, K/2]` mediante RTN. Las lineales densas (atencion MLA, FFN densa/compartida) pasan a FP8 E4M3 con escalas de bloque 128x128. Las activaciones MoE usan FP8 con escalas estaticas por tensor calibradas con 128 secuencias x 2048 tokens; las activaciones densas usan FP8 dinamico. La capa MTP draft, los embeddings, lm_head, router y loop gates se mantienen en BF16 mediante `modules_to_not_convert`.

El formato, la convencion de empaquetado y la semantica de escalas se verificaron contra `W4AFp8Config` / `cutlass_w4a8_moe` de SGLang y los kernels de referencia de DeepSeek-V3. El pipeline de construccion es streaming (calibracion y empaquetado por shards con memoria constante, sin materializacion via `save_pretrained`). El modelo declara el tag `glm_loop`, lo que sugiere mecanismos de bucle en la arquitectura, aunque no se detallan en la informacion disponible.

## Capacidades

- Generacion de texto y conversacional (pipeline `text-generation`).
- Razonamiento con parser dedicado (`--reasoning-parser glm45`), lo que implica soporte de etiquetas think.
- Tool calling y function calling con parser propio (`--tool-call-parser glm47`).
- Decodificacion especulativa EAGLE mediante la capa MTP incluida en BF16.
- Arquitectura MoE con 256 expertos enrutados por capa.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Inferencia de alto rendimiento en cluster: desplegar el modelo en 8x H200 con TP=8 y SGLang para servir peticiones de generacion de texto con el kernel CUTLASS W4A8, reduciendo el peso del checkpoint a 426,6 GB frente al BF16 original.
- Razonamiento con modo think: integrar el modelo en pipelines que requieran cadenas de razonamiento extensas, usando `--reasoning-parser glm45` para separar el razonamiento de la respuesta final.
- Agentes con tool calling: construir agentes multi-paso que invoquen herramientas externas, aprovechando `--tool-call-parser glm47` para el parseo estructurado de llamadas.
- Generacion de codigo en produccion: usar el modelo como backend de asistentes de codigo en entornos con GPU Hopper, con EAGLE activado para reducir la latencia de decodificacion (`--speculative-num-steps 3 --speculative-eagle-topk 1 --speculative-num-draft-tokens 4`).
- Evaluacion de cuantizacion: comparar el rendimiento del checkpoint W4AFP8 frente al BF16 maestro en tareas de razonamiento (el formato hermano GLM-5.3-Flash-W4AFP8 reporta GPQA-Diamond 90.9 frente a 91.2 en BF16).
- Servicio conversacional multi-turno: desplegar el modelo con `--mem-fraction-static 0.85` en SGLang para atender conversaciones con el parser de razonamiento y tool calling activados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks propios de GLM-5.4-W4AFP8 en la informacion disponible. La model card cita como referencia el checkpoint hermano graphistry/GLM-5.3-Flash-W4AFP8, que reporta GPQA-Diamond 90.9 frente a 91.2 en BF16 para GLM-5.3-Flash.

| Modelo | Benchmark | Resultado |
|---|---|---|
| GLM-5.3-Flash-W4AFP8 (referencia citada) | GPQA-Diamond | 90.9 |
| GLM-5.3-Flash BF16 (referencia citada) | GPQA-Diamond | 91.2 |
| GLM-5.4-W4AFP8 | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 426,6 GB en disco; con TP=8 en 8x H200 (141 GB por GPU) el checkpoint cabe con margen para KV cache y activaciones.
- GPU recomendadas: Hopper SM90 (H200, H100) para los kernels CUTLASS W4A8 grouped GEMM; el despliegue documentado usa 8x H200 con TP=8.
- Compatibilidad con GPU consumer: no disponible; el formato `w4afp8` depende de kernels CUTLASS W4A8 en Hopper, por lo que no se documenta soporte en RTX 4090 ni similares.
- Opciones de despliegue: SGLang con `--model-path jlondon/GLM-5.4-W4AFP8 --tp-size 8 --disable-shared-experts-fusion --reasoning-parser glm45 --tool-call-parser glm47 --mem-fraction-static 0.85 --trust-remote-code`. La cuantizacion `w4afp8` se autodetecta desde `config.json`. `--disable-shared-experts-fusion` es obligatorio porque el kernel W4A8 no consume pesos de expertos compartidos fusionados. No fijar `--kv-cache-dtype`.
- Requisito de loader: SGLang PR sgl-project/sglang#39250 (`W4AFp8Config.from_config` debe respetar `modules_to_not_convert`); hasta su merge debe aplicarse como parche a la imagen de serving.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.4-W4AFP8 (este) | 391.597.995.010 | no disponible | W4AFP8 (INT4 expertos + FP8 densas) | other | Hugging Face, SGLang |
| zai-org/GLM-5.4-BF16 (base) | no disponible | no disponible | BF16 | no disponible | Hugging Face |
| graphistry/GLM-5.3-Flash-W4AFP8 | no disponible | no disponible | W4AFP8 | no disponible | Hugging Face |

## Limitaciones y advertencias

- Licencia `other`: no se especifican terminos concretos en la informacion disponible; revisar la licencia del modelo base antes de uso comercial.
- Requiere hardware Hopper (SM90) y SGLang con kernels CUTLASS W4A8; no hay soporte documentado para llama.cpp, Ollama, vLLM ni GPU consumer.
- Depende de un PR de SGLang aun no fusionado (sgl-project/sglang#39250) para respetar `modules_to_not_convert`; sin el parche el loader puede no cargar correctamente las capas en BF16.
- `--disable-shared-experts-fusion` es obligatorio; omitirlo provoca incompatibilidad con el kernel W4A8.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; aplican los del modelo base GLM-5.4.
- Longitud de contexto e idiomas soportados no disponibles.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente sin validacion comunitaria.
- La cuantizacion INT4 de expertos y FP8 de activaciones puede degradar la precision frente al BF16; la referencia citada muestra una caida de 0,3 puntos en GPQA-Diamond para GLM-5.3-Flash, pero no hay datos equivalentes para GLM-5.4.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jlondon/GLM-5.4-W4AFP8
- Modelo base: https://huggingface.co/zai-org/GLM-5.4-BF16
- Checkpoint de referencia del mismo formato: https://huggingface.co/graphistry/GLM-5.3-Flash-W4AFP8
- PR de SGLang requerido: https://github.com/sgl-project/sglang/pull/39250
