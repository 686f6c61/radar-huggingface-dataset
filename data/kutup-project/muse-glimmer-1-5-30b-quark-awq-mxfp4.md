# kutup-project/Muse-Glimmer-1.5-30B-Quark-AWQ-MXFP4

## Resumen

Muse-Glimmer-1.5-30B-Quark-AWQ-MXFP4 es una cuantizacion del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, desarrollada por el proyecto kutup-project. Combina las herramientas AMD Quark (AWQ con calibracion sobre 128 muestras de `pileval`) y el formato microscalado OCP MXFP4 para comprimir los pesos BF16 originales de 59,6 GB hasta 21,7 GiB, manteniendo en BF16 exacto los modulos mas sensibles: `lm_head`, `embed_tokens`, todo el stack de vision (`vision_tower`, `vision_adapter`, `vision_projection`).

El resultado esta optimizado para inferencia sobre aceleradores AMD Radeon AI PRO R9700 (`gfx1201`) con ROCm y vLLM v0.36.0 a traves del stack `kutup-inference`, e incluye kernels nativos MXFP4, fusion de operaciones, decodificacion especulativa con un modelo drafter DFlash-2 y soporte para tool calling y razonamiento. El modelo admite entradas de imagen y texto, con una ventana de contexto declarada de 1.048.576 tokens en configuracion TP=2 y 131.072 tokens en TP=1.

Su relevancia practica radica en que demuestra inferencia multimodal de alta eficiencia sobre hardware AMD de gama profesional, con throughputs medidos de hasta 190 tok/s en decodificacion individual y 779 tok/s con ocho streams concurrentes, y con resultados PASS en las pruebas de vision, herramientas (tools) y NIAH (needle-in-a-haystack) hasta 800K tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con tower de vision independiente; detalles exactos de capas no disponibles (la model card menciona 52 capas y 260 proyecciones lineales en el LM) |
| Parametros totales | No disponible de forma verificada (el nombre indica 30B; el recuento del repo esta sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens en 2x R9700 (TP=2); 131.072 tokens en 1x R9700 (TP=1) |
| Tipos de cuantizacion | OCP MXFP4 (group_size=32, escalas E8M0) con AWQ en proyecciones MLP; BF16 exacto en lm_head, embed_tokens y modulos de vision; KV cache en FP8 |
| Idiomas soportados | No disponibles (no declarados en la model card ni en los metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (21,7 GiB cuantizados; repo de 22,6 GB) |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-1.5-30B es un modelo multimodal que procesa imagen y texto, con un tower de vision y un adaptador/proyeccion hacia el modelo de lenguaje. La cuantizacion Quark ha tratado las proyecciones lineales de atencion y MLP del modelo de lenguaje (260 capas lineales repartidas en 52 capas) en MXFP4 con `group_size=32` y escalas E8M0, aplicando suavizado AWQ en las proyecciones MLP (`gate_proj`/`up_proj` tras `pre_feedforward_layernorm`, y `down_proj`), calibrado con 128 muestras de `pileval`. Los modulos criticos de salida, embeddings y vision se preservan en BF16 exacto para evitar degradar la percepcion visual y la fidelidad logitica.

El stack de inferencia anade optimizaciones de sistema: kernels nativos `radiance_mxfp4_fp8.so` (281 de 281 capas lineales MXFP4 del modelo y del drafter, sin fallback a AITER), `sandwich_rms_quant` fusionado en 103 puntos, `silu_mul_quant` fusionado en 52 capas, una cabeza LM de 2 bits sin perdida para draft/verify, `embed_tokens` en memoria de host y decodificacion especulativa DFlash-2 con K=7 tokens. No hay informacion sobre datos de preentrenamiento, numero de tokens, composicion del dataset ni sobre etapas de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno con historial largo.
- Comprension de imagen (pipeline image-text-to-text; admite imagenes por prompt, con limite configurable en el ejemplo de `--limit-mm-per-prompt`).
- Razonamiento con parser dedicado (`--reasoning-parser muse_glimmer`).
- Tool calling y eleccion automatica de herramienta (`--enable-auto-tool-choice`, `--tool-call-parser muse_glimmer`).
- Decodificacion especulativa soportada via drafter DFlash-2 (K=7).
- Atencion con ventana larga: pruebas NIAH superadas a 100K, 300K, 500K y 800K tokens (4/4).
- Cache de prefijos habilitable (`--enable-prefix-caching`) y cache KV en FP8.
- Soporte multilingue no declarado; no disponible.

## Casos de uso

- Asistencia visual en documentacion tecnica: subir capturas de diagramas de arquitectura o esquemas de circuitos junto con una pregunta y obtener explicaciones detalladas, aprovechando los modulos de vision en BF16 exacto y el gran contexto para adjuntar varios documentos y ordenes de magnitud de texto en una sola conversacion.
- Revisión de imagenes en pipelines de aseguramiento de calidad: inspeccion de capturas de interfaz o fotos de producto con el endpoint vLLM OpenAI-compatible y `--limit-mm-per-prompt` para procesar hasta N imagenes por peticion.
- Atencion al cliente multimodal: sesiones multi-turno con imagenes del usuario (capturas de error, facturas) y contexto de hasta 1M tokens en TP=2, con cache de prefijos para reutilizar el system prompt entre peticiones.
- Agentes con uso de herramientas: flujos multi-paso donde el modelo decide que funcion invocar (`tool-call-parser muse_glimmer`) para consultar APIs, bases de datos o sistemas internos; la decodificacion especulativa reduce la latencia percibida en bucles agenticos.
- Analisis de contexto masivo (long-context): clasificacion, extraccion de entidades o preguntas y respuestas sobre repositorios completos, libros o expedientes, apoyandose en NIAH verificado hasta 800K tokens y el pool de 2,65M tokens KV en 8,1M con offloading a RAM.
- Despliegue de alto rendimiento en servidores AMD: hasta 8 streams concurrentes a ~97 tok/s cada uno (2x R9700) o ~22 tok/s (1x R9700), adecuado para entornos con GPUs AMD Radeon AI PRO R9700 y ROCm.
- Prototipado con cuantizacion de baja precision: evaluacion comparativa entre las variantes Quark MXFP4-FP8Attn, Unbound y AWQ-MXFP4 para elegir el equilibrio entre huella de memoria y calidad.

## Benchmarks y rendimiento

Resultados medidos por el autor en Radeon AI PRO R9700 (`gfx1201`), KV cache FP8, con drafter Muse-Glimmer-1.5-30B-assistant-MXFP4 (DFlash-2 K=7):

| Hardware | Pesos/GPU | Contexto | KV pool (VRAM) | Cold prefill | Cached TTFT | Decode (1 stream, T=0) | 8 streams | Vision y tools |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| 2x R9700 (TP=2) | 12,1 GiB | 1.048.576 | 2.653.671 tok (2,53x a 1M) | 2.905 tok/s | 0,13 s | 162,8-190,0 tok/s | 779,3 tok/s (97,4/stream) | PASS |
| 1x R9700 (TP=1) | 20,9 GiB | 131.072 | 159.403 tok (1,22x a 128K) | 1.678 tok/s | 0,23 s | 65,3-78,9 tok/s | 178,9 tok/s (22,4/stream) | PASS |

Pruebas NIAH: 4/4 superadas a 100K, 300K, 500K y 800K tokens. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (cargando los 21,7 GiB de pesos mas el pool KV indicado): 20,9 GiB/GPU en TP=1 y 12,1 GiB/GPU en TP=2, segun las mediciones del autor.
- GPU recomendadas por el autor: 1 o 2 AMD Radeon AI PRO R9700 (`gfx1201`). Otros modelos (A100, H100, RTX 4090) no estan verificados para este stack y la cuantizacion MXFP4 no es compatible de forma nativa con todas las GPU NVIDIA.
- No cabe en GPU de consumo sin verificar: la informacion solo cubre Radeon AI PRO R9700; no hay datos para RTX 4090 u otras tarjetas.
- Despliegue: vLLM v0.36.0 sobre ROCm mediante la imagen `ghcr.io/kutup-project/kutup-inference-rocm:v0.36.0-gfx1201`; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: cold prefill de 2.905 tok/s (TP=2) y 1.678 tok/s (TP=1); TTFT con cache de 0,13 s y 0,23 s; decode de 162,8-190,0 tok/s (TP=2) y 65,3-78,9 tok/s (TP=1) por stream; hasta 779,3 tok/s agregados con 8 streams en TP=2.
- Offloading: opcion `--kv-offloading-backend native --kv-offloading-size 20` amplia el pool KV FP8 a ~8,1M tokens empleando +40 GB de DDR5 en TP=2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Quark-AWQ-MXFP4 (este) | 30B (no verificado) | 1.048.576 (TP=2) / 131.072 (TP=1) | MXFP4 + AWQ, BF16 en vision | Apache 2.0 | HF, 372 descargas, 0 likes |
| Muse-Glimmer-1.5-30B-Quark-MXFP4-FP8Attn | 30B (no verificado) | No disponible | FP8 attention + MXFP4 MLP (23,0 GB) | Apache 2.0 | HF |
| Muse-Glimmer-1.5-30B-Unbound-Quark-AWQ-MXFP4 | 30B (no verificado) | No disponible | AWQ + MXFP4 | No disponible | HF |
| meta-models/Muse-Glimmer-1.5-30B (base) | 30B (no verificado) | No disponible | BF16 (59,6 GB) | Apache 2.0 (heredada) | HF |

No hay en la informacion disponible datos de rendimiento de las variantes alternativas que permitan comparar tok/s ny precisión; solo se conocen tamanos de pesos para FP8Attn y para el base BF16.

## Limitaciones y advertencias

- La cuantizacion MXFP4 a 4 bits puede degradar sutilmente la precision numerica frente al modelo BF16 en tareas de razonamiento matematico o codigo; no hay evaluacion de calidad publicada.
- El recuento de parametros del repositorio no esta verificado; el supuesto de 30B procede solo del nombre.
- Los rendimientos dependen exclusivamente de GPU AMD Radeon AI PRO R9700 con ROCm y kernels `gfx1201` compilados; en otras GPU o backends (NVIDIA, llama.cpp, TGI) el modelo MXFP4 no funcionara sin adaptacion.
- Los modulos de vision se mantienen en BF16 y los tokens de imagen consumen contexto; la ventana de 1M solo aplica en TP=2, en TP=1 baja a 128K.
- Riesgo de alucinacion propio de modelos generativos; los resultados NIAH no garantizan razonamiento correcto sobre contexto largo.
- No se declaran los idiomas soportados: el rendimiento en espanol u otros idiomas distintos del ingles no esta verificado.
- No hay informacion sobre sesgos ni sobre composicion de los datos de entrenamiento del modelo base.
- El despliegue de la imagen Docker requiere `--privileged` y acceso a `/dev/kfd` y `/dev/dri`, lo que implica conceder amplios permisos al contenedor.
- La licencia Apache 2.0 permite uso comercial, pero deben verificarse posibles restricciones del modelo base `meta-models/Muse-Glimmer-1.5-30B`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kutup-project/Muse-Glimmer-1.5-30B-Quark-AWQ-MXFP4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variable con atencion FP8: https://huggingface.co/kutup-project/Muse-Glimmer-1.5-30B-Quark-MXFP4-FP8Attn
- Variable Unbound: https://huggingface.co/kutup-project/Muse-Glimmer-1.5-30B-Unbound-Quark-AWQ-MXFP4
- Drafter especulativo: https://huggingface.co/kutup-project/Muse-Glimmer-1.5-30B-assistant-MXFP4
- Repositorio kutup-inference: https://github.com/kutup-project/kutup-inference
- Recetas y generador de configuracion: https://inference.kutup.dev/recipes/muse-glimmer-1.5-30b-mxfp4/
- Imagen Docker: ghcr.io/kutup-project/kutup-inference-rocm:v0.36.0-gfx1201
