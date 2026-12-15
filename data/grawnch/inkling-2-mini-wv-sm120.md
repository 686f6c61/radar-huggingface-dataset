# Grawnch/Inkling-2-Mini-WV-SM120

## Resumen

Inkling-2-Mini-WV-SM120 es una distribucion optimizada de `thinkingmachines/Inkling-2-Mini`, un modelo multimodal de tipo mixture-of-experts (MoE) que acepta imagen y texto como entrada y genera texto. El autor, Grawnch, publica aqui los pesos cuantizados junto a un runtime CUDA nativo para arquitectura Blackwell (`sm_120` / `sm_120a`) denominado Weave Universal Runtime (`wv_runtime`), con motor de inferencia propio, servidor compatible con las APIs de OpenAI y Anthropic, y decodificacion especulativa integrada.

El interes de esta ficha no esta tanto en el modelo base como en el empaquetado: el repositorio incluye shards de pesos en safetensors (unos 10,12 GB en disco, 9,43 GiB en memoria), una torre de vision en BF16 (`vision_bf16.safetensors`, 636,5 MB), cabezas MTP para decodificacion especulativa (`mtp_wv63.safetensors`) y ruedas precompiladas de Python 3.13 con kernels SASS para Windows y Linux. El autor reporta ejecucion completa en VRAM de 16 GB con contextos de 32K a 128K, y un modo con streaming CPU-GPU bajo un presupuesto de 6,80 GiB para GPUs de 8 GB.

La relevancia actual es doble: por un lado, demuestra un flujo de cuantizacion con paridad casi exacta frente al profesor (KLD de 0,068819 y 92,422 % de acuerdo Top-1 en validacion ciega); por otro, la configuracion declara `model_max_length` de 1.048.576 tokens, aunque las pruebas de aguja en un pajar a esa longitud se realizaron sobre una A100 de 80 GB y no en GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) multimodal con torre de vision BF16 y cabezas MTP para decodificacion especulativa; runtime CUDA nativo Blackwell (`sm_120` / `sm_120a`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens declarados en `config.json` (`model_max_length`); ejecucion verificada en 32K–128K sobre 16 GB y 1M sobre A100 80 GB |
| Tipos de cuantizacion | Pesos cuantizados (formato del runtime Weave, detalle del esquema no disponible); KV cache en `bf16` y `q8_global`; torre de vision en BF16 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (shards `embed_head_global`, `layers_00_05` a `layers_18_23`, `mtp_wv63`, `vision_bf16`) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de `thinkingmachines/Inkling-2-Mini` con pipeline `image-text-to-text`. La distribucion de Grawnch conserva la estructura en 24 capas repartidas en cuatro shards de seis capas cada uno, mas un shard de embeddings y cabeza de salida, un shard de cabezas MTP y la torre de vision en BF16 con su proyector. El runtime aplica atencion con escalado logaritmico (`n_floor=8192`, `alpha=0.1`) para sostener contextos largos, y soporta dos modos de KV cache global: `bf16` y `q8_global`.

El proceso de cuantizacion se realizo con NVIDIA ModelOpt (etiqueta `modelopt` en el repositorio). El autor reporta metricas de validacion ciega sobre 16.376 tokens no vistos: KLD frente al profesor de 0,068819, perplejidad de 5,39794 frente a 5,30031 del profesor, y perplejidades por dominio de 11,52 en C4, 4,89 en matematicas, 2,123 en codigo y 7,10 en chat. La decodificacion especulativa se apoya en las cabezas MTP incluidas en el checkpoint y en un modo de streaming por capas para el modo de 8 GB. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional con plantilla de chat (`chat_template.jinja`) y modo de razonamiento mediante etiquetas think.
- Entrada multimodal imagen + texto: la torre de vision BF16 procesa imagenes y las proyecta al espacio del modelo; el servidor acepta `image_url`, `image` en formato Anthropic e `input_image` en la API Responses.
- Decodificacion especulativa con cabezas MTP, con tasas medidas de entre 232 y 646,90 tok/s segun dominio en RTX PRO 6000.
- Soporte de tool calling y function calling a traves del servidor compatible con OpenAI y Anthropic.
- Procesamiento de contextos muy largos: hasta 128K en 16 GB y 1M en A100 80 GB con recuperacion 3/3 de agujas.
- Ejecucion en dos modos: `all_vram` (16 GB) y `8gb_tiered` (streaming CPU-GPU con tope de 6,80 GiB), con paridad bit a bit reportada entre ambos.
- Servidor HTTP local (`qfn-inkling2-serve`) con SSE concurrente y batching continuo.

## Casos de uso

- Asistente multimodal local en estacion de trabajo: con una RTX 5060 Ti de 16 GB el modelo cabe completo en VRAM y sostiene 128K de contexto a 101,85 tok/s, suficiente para analizar capturas de pantalla, diagramas o documentos escaneados junto a texto sin salir de la maquina.
- Procesamiento de documentos largos con recuperacion de informacion: el modo de 1M de contexto, aunque probado en A100, permite indexar contratos o informes extensos y responder preguntas sobre pasajes concretos con recuperacion verificada 3/3 en posiciones al 10 %, 50 % y 90 %.
- Generacion de codigo asistida con decodificacion especulativa: las tasas de 646,90 tok/s en continuacion de codigo de 512 tokens y 550,11 tok/s en 2048 tokens lo hacen adecuado para autocompletado en IDE o generacion de parches en pipelines de CI/CD con tool calling.
- Servidor de inferencia compatible con OpenAI y Anthropic para equipos pequenos: `wv-serve` expone endpoints compatibles, de modo que aplicaciones ya escritas contra esas APIs pueden apuntar a un servidor local sin cambios de cliente.
- Despliegue en GPU de 8 GB: el modo `8gb_tiered` con tope de 6,80 GiB y 6,55 GiB de pico medido permite ejecutar el modelo con vision en tarjetas modestas, a cambio de streaming por capas desde CPU.
- Agentes multi-paso y automatizacion de tareas: el soporte de function calling y el batching continuo (1.603,3 tok/s con B=32 en RTX PRO 6000) encajan con flujos agenticos donde varias conversaciones concurrentes comparten GPU.
- Evaluacion de cuantizacion y reproducibilidad: la paridad bit a bit entre modos y el KLD reportado permiten usar el checkpoint como referencia para comparar esquemas de cuantizacion sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos publicados son de calidad de cuantizacion y rendimiento del runtime:

| Metrica | Valor |
|---|---|
| KLD frente al profesor | 0,068819 |
| Acuerdo Top-1 | 92,422 % |
| Perplejidad (All_Val) | 5,39794 (profesor 5,30031) |
| Perplejidad C4 / Math / Code / Chat | 11,52 / 4,89 / 2,123 / 7,10 |
| Paridad `all_vram` vs `8gb_tiered` | 0,0 `max_abs_diff` en 408 tokens |
| Paridad torre de vision BF16 | 0,0 ULP entre GPU residente y streaming por capas |
| Needle-in-a-Haystack 1M (bf16 / q8_global) | 3/3 en ambos modos; 48,41 GiB y 30,97 GiB |

Rendimiento medido (RTX PRO 6000 Blackwell, `v1.5.1`):

| Escenario | Valor |
|---|---|
| Decode simple B=1 | 205,17 tok/s |
| Decode especulativo B=1 | 275,18 (codigo), 340,03 (matematicas), 287,52 (json), 294,81 (prosa), 646,90 (code_cont_512), 550,11 (code_cont_2048) |
| Batching B=4 / B=8 / B=16 (2K ctx) | 682,9 / 1150,4 / 1143,3 tok/s |
| Prefill S=512 / 2048 / 8192 / 32768 | 8268,2 / 11868,3 / 12411,1 / 11304,3 tok/s |
| B=32 batching continuo | 1.603,3 tok/s |
| RTX 5060 Ti 16 GB, 128K asignado | 101,85 tok/s, 13,65 GiB de pico |
| Modo 8 GB (tope 6,80 GiB) | 6,55 GiB de pico, 123,05 tok/s especulativo |
| Servidor HTTP | 273,8+ tok/s en JSON especulativo; 4 streams SSE en 2,89 s |

## Requisitos de hardware

- 16 GB de VRAM para el modo `all_vram` con contextos de 32K a 128K; pico medido de 13,65 GiB en RTX 5060 Ti 16 GB con 128K asignado.
- 8 GB de VRAM en modo `8gb_tiered`, con tope aplicado de 6,80 GiB y pico real de 6,55 GiB; requiere streaming de capas desde CPU.
- GPUs verificadas: RTX 5060 Ti 16 GB, NVIDIA RTX PRO 6000 Blackwell (`sm_120a`), NVIDIA A100-SXM4-80GB (`sm_80`) para el modo de 1M de contexto. El runtime declara soporte de `sm_70` a `sm_120a`.
- Contexto de 1M en `bf16` exige 48,41 GiB de VRAM; en `q8_global`, 30,97 GiB, lo que lo hace viable en GPUs de 32 GB.
- Despliegue mediante `wv-serve` (runtime universal, Linux y Windows, Python 3.13 `cp313`) o `qfn-inkling2-serve` para el servidor HTTP compatible con OpenAI y Anthropic. No se menciona soporte de llama.cpp, Ollama, vLLM ni TGI.
- Latencia de prefill a 1M en A100: 994,20 s en `bf16` y 1.008,15 s en `q8_global`; decode a 1M con MTP-8 de 14,89 y 13,20 tok/s respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-WV-SM120 | no disponible (MoE) | 1.048.576 declarados | Apache-2.0 | Hugging Face, runtime Weave propio | Cuantizado con ModelOpt, vision BF16, decodificacion especulativa, solo CUDA Blackwell en modo nativo |
| thinkingmachines/Inkling-2-Mini | no disponible (MoE) | no disponible | Apache-2.0 | Hugging Face | Modelo base sin cuantizar del que deriva esta distribucion |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se han proporcionado datos de modelos comparables |

## Limitaciones y advertencias

- La ficha se basa exclusivamente en la model card del autor; no hay resultados de benchmarks academicos que permitan comparar calidad de razonamiento o codigo frente a otros modelos.
- El runtime esta atado a CUDA y a arquitecturas NVIDIA; el modo nativo `sm_120` / `sm_120a` es especifico de Blackwell, y no se documenta soporte para ROCm, Metal ni CPU pura.
- El requisito de Python 3.13 (`cp313`) y de ruedas SASS precompiladas limita la portabilidad a entornos con esa version y plataformas `win_amd64` o `linux_x86_64`.
- La licencia Apache-2.0 cubre el artefacto publicado, pero el uso comercial debe verificar tambien las condiciones del modelo base y de las dependencias del runtime.
- El contexto de 1M solo se ha verificado en A100 de 80 GB; en GPUs de consumo el limite practico es 128K, y el prefill a 1M ronda los 16 minutos.
- El modo de 8 GB depende de streaming por capas desde CPU, con latencia adicional no cuantificada en la informacion disponible.
- Riesgo de alucinacion no evaluado en la model card; la perplejidad en chat (7,10) es la mas alta de los dominios medidos, lo que sugiere mayor incertidumbre en conversacion que en codigo o matematicas.
- No se especifican sesgos conocidos ni cobertura idiomatica; el campo de idiomas figura como no disponible.
- El repositorio tiene 280 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es escasa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Grawnch/Inkling-2-Mini-WV-SM120
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Runtime universal y binarios: https://huggingface.co/Grawnch/wv-runtime-binaries
