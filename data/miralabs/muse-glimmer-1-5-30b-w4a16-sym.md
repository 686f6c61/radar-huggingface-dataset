# MIRALABS/Muse-Glimmer-1.5-30B-W4A16-SYM

## Resumen

Muse-Glimmer-1.5-30B-W4A16-SYM es una cuantizacion simetrica W4A16 (INT4 con activaciones en BF16) del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por MIRALABS. Se distribuye en formato compressed-tensors / pack-quantized (safetensors, 5 fragmentos) y esta pensada para servirse en vLLM con el kernel MarlinLinearKernel sobre GPUs NVIDIA consumer (Ampere RTX 3090, Ada RTX 4090) y de centro de datos (Hopper, Blackwell), sin requerir GGUF ni hardware FP4 exclusivo de Blackwell.

La cuantizacion afecta a las 416 matrices lineales del decodificador de texto (52 capas × 8 proyecciones: self_attn.{q,k,v,o,gate}_proj y mlp.{gate,up,down}_proj, 25,16B parametros) con group_size 32 y escalas BF16; se preservan en BF16 la torre de vision (50 capas), el adaptador y proyeccion de vision, embed_tokens, lm_head sin atar, normas y sesgos (4,61B parametros, identicos byte a byte al original). El checkpoint completo ocupa 23,41 GB.

El modelo base conserva un contexto nativo de 1.048.576 tokens (39 capas con sliding window de 2048 y 13 capas de atencion completa, 2 cabezas KV, head_dim=128) y capacidad multimodal de imagen y video (hasta 600 fotogramas). La relevancia de esta variante es que reduce el peso a 12,49 GiB por GPU con TP=2, liberando 8,67 GiB por GPU para cache KV y permitiendo un pool de 2.131.798 tokens concurrentes en FP8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto de 52 capas + torre de vision de 50 capas); atencion hibrida con 39 capas sliding-window de 2048 y 13 capas full-attention; 2 KV heads, head_dim=128 |
| Parametros totales | Aproximadamente 29,77B (25,16B lineales cuantizados + 4,61B preservados en BF16) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | W4A16 simetrico INT4, group_size 32, escalas BF16, packed 8 nibbles por int32 (compressed-tensors / pack-quantized); cache KV opcional fp8_e4m3 en vLLM |
| Idiomas soportados | No disponibles en la informacion proporcionada |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (5 fragmentos, compressed-tensors / pack-quantized), 23,41 GB (23.409.168.683 bytes) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal con un decodificador de texto de 52 capas y una torre de vision de 50 capas. La atencion es hibrida: 39 capas emplean sliding window de 2048 tokens y 13 capas usan atencion completa, con 2 cabezas KV y head_dim=128, lo que permite sostener un contexto nativo de 1.048.576 tokens. El lm_head esta desatado y aplica final_logit_softcapping=20.0.

Esta variante no es un reentrenamiento: parte de la revision 4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa de meta-models/Muse-Glimmer-1.5-30B en BF16 y cuantiza las 416 matrices lineales del decodificador mediante una busqueda MSE de 13 puntos por grupo (group_size=32, factor de recorte r en [0.74, 1.00]) con codigos INT4 simetricos en [-8, 7]. La torre de vision, el adaptador y proyeccion de vision, embed_tokens, lm_head y todas las normas y sesgos se mantienen en BF16 byte a byte. Se verificaron los 2.268 tensores de salida en los 5 fragmentos con hashes SHA-256 en SHA256_MANIFEST.json. No se dispone de informacion sobre datos de entrenamiento, tokens vistos ni tecnicas de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1.048.576 tokens.
- Razonamiento con parser nativo en vLLM (--reasoning-parser muse_glimmer), con etiquetas think configurables.
- Tool calling / function calling nativo (--enable-auto-tool-choice --tool-call-parser muse_glimmer).
- Capacidad multimodal de imagen (hasta 4 imagenes por prompt) y video completo (hasta 600 fotogramas a 144 tokens por grupo, 43.200 tokens de video por peticion; verificado con un video 720p de 13m37s en una sola pasada).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso mediante tool calling y modo de razonamiento.
- Inferencia con cache KV en FP8 (fp8_e4m3) y prefix caching / chunked prefill en vLLM.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historicos extensos gracias a su contexto de 1.048.576 tokens, manteniendo el estado de la conversacion sin truncar.
- Analisis de video de larga duracion en una sola pasada: con hasta 600 fotogramas (43.200 tokens de video) y micro-batching del codificador de vision, permite resumir o responder preguntas sobre videos de mas de 13 minutos en 720p.
- Generacion de codigo en produccion: el soporte nativo de tool calling y el parser de razonamiento permiten integrarlo en pipelines de CI/CD para revision de codigo, generacion de parches y llamadas a herramientas externas.
- Agentes autonomos multi-paso: la combinacion de razonamiento estructurado y function calling habilita bucles de planificacion-ejecucion con herramientas, con el pool KV de 2,13M tokens permitiendo alta concurrencia.
- Procesamiento de documentos e imagenes: el pipeline image-text-to-text admite hasta 4 imagenes por prompt, util para extraccion de informacion de capturas, facturas o diagramas en flujos de back office.
- Despliegue de bajo coste en GPUs consumer: con 12,49 GiB por GPU en TP=2 sobre dos RTX 3090 de 24 GB, es viable servir un modelo multimodal de 30B en hardware de gama alta consumer.
- Analisis de codigo en repositorios extensos: el contexto de 1M tokens permite ingerir repositorios completos o grandes volumentes de documentacion tecnica en una sola peticion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos medidos publicados son de despliegue en vLLM 0.35.0rc1 con 2× NVIDIA RTX 3090 24 GB y TP=2 (interconexion PCIe Gen3 x4):

| Metrica | Resultado medido |
|---|---|
| Pesos cargados por GPU | 12,49 GiB |
| VRAM disponible para cache KV por GPU | 8,67 GiB (17,34 GiB totales con --gpu-memory-utilization 0.96) |
| Pool de cache KV FP8 (fp8_e4m3) | 2.131.798 tokens concurrentes (2,03× concurrencia a contexto completo de 1.048.576) |
| VRAM pico de activacion (incl. video de 600 fotogramas) | 1,33 GiB por GPU con micro-batching del codificador de vision |
| Velocidad de decodificacion en un solo stream | 45,3 tok/s (Marlin W4A16, TP=2 sobre PCIe x4) |
| Velocidad en batch | 206+ tok/s |

## Requisitos de hardware

- VRAM estimada para inferencia: 12,49 GiB de pesos por GPU con TP=2; en TP=1 el checkpoint de 23,41 GB no cabe en una GPU de 24 GB junto con cache KV.
- GPUs recomendadas: 2× RTX 3090 (24 GB) o 2× RTX 4090 (24 GB) para el despliegue verificado; Hopper (H100/H200) y Blackwell tambien soportados por el kernel Marlin.
- Cabe en GPU consumer: si, en configuracion TP=2 sobre dos RTX 3090 o RTX 4090 de 24 GB; no cabe en una unica GPU consumer de 24 GB con margen para cache KV.
- Opciones de despliegue: vLLM (verificado con 0.35.0rc1, kernel MarlinLinearKernel y formato compressed-tensors); no se menciona soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 45,3 tok/s en decodificacion de un solo stream y 206+ tok/s en batch sobre 2× RTX 3090 con TP=2 y PCIe Gen3 x4.
- Nota de memoria: en vLLM upstream sin parchear, la codificacion de video de 600 fotogramas en un unico lote eleva la activacion de vision por encima de 13 GiB; el micro-batching de _encode_pixel_values a <= 8.192 parches (2.048 tokens tras merge) reduce el pico a 1,33 GiB con salida identica bit a bit.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MIRALABS/Muse-Glimmer-1.5-30B-W4A16-SYM | ~29,77B (INT4 W4A16) | 1.048.576 | Texto + imagen + video | Apache-2.0 | Hugging Face, vLLM |
| meta-models/Muse-Glimmer-1.5-30B (BF16) | ~29,77B | 1.048.576 | Texto + imagen + video | Apache-2.0 | Hugging Face |
| Alternativas de ~30B multimodales | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo entre la version cuantizada y el modelo base BF16, ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al heredar el modelo base, arrastra los sesgos de este.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; la cuantizacion INT4 introduce error adicional respecto al BF16 original.
- Limitaciones de contexto o idioma: el contexto nativo es de 1.048.576 tokens, pero no se detalla el comportamiento efectivo a longitudes extremas; los idiomas soportados no estan documentados.
- Restricciones de licencia: Apache-2.0 heredada del modelo base; se deben respetar las politicas de uso de meta-models/Muse-Glimmer-1.5-30B.
- Caveat de produccion: el despliegue verificado requiere vLLM 0.35.0rc1 o compatible con compressed-tensors y kernel Marlin; en GPUs de 24 GB sin el parche de micro-batching del codificador de vision, el video de 600 fotogramas excede la VRAM disponible y hay que limitar num_frames o deshabilitar video.
- El recuento de parametros de la ficha de Hugging Face no esta verificado; los datos de tamano se derivan de la model card (25,16B cuantizados + 4,61B en BF16).
- El checkpoint requiere --trust-remote-code en vLLM.

## Enlaces

- Hugging Face: https://huggingface.co/MIRALABS/Muse-Glimmer-1.5-30B-W4A16-SYM
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Revision fijada del modelo base: 4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
