# jnjn/Swift-Qwen4-35B-A3B-AWQ-RTX2080Ti

## Resumen

Swift-Qwen4-35B-A3B-AWQ-RTX2080Ti es una cuantización derivada del modelo Swift-Qwen4-35B-A3B (fine-tune de Qwen4-35B-A3B, arquitectura MoE) realizada por el usuario jnjn. Su objetivo principal no es mejorar la calidad del modelo, sino hacerlo ejecutable de forma nativa en GPUs NVIDIA RTX 2080 Ti con arquitectura Turing (SM75, CUDA Compute Capability 7.5) usando vLLM, sin servicios externos de pesos ni plugins de modelo borrador.

El checkpoint parte de la cuantización AWQ W4A16 gs128 de Michael6789, cuyo backbone lingüístico se mantiene intacto, y añade ajustes específicos para SM75: lm_head en MXFP8 con kernel de emulación, expertos MTP en int4 RTN gs32, torre de visión cuantizada (atención MXFP8, MLP fc1 en int4 gs16 y fc2 en int4 per-channel) y tabla PLE/Engram en FP8-E4M3 servida mediante descarga en disco.

Es relevante porque demuestra que un modelo MoE de 35B parámetros con soporte de visión y contexto de hasta 1M de tokens puede funcionar en hardware de consumo Turing con vLLM nativo, alcanzando más de 70 tok/s por stream y unos 600 tok/s agregados con 16 peticiones concurrentes sobre 2× RTX 2080 Ti 22G.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con torre de visión y MTP; etiquetas del repo: qwen4_moe, vision-language |
| Parametros totales | 35B (según nombre del modelo y base Qwen4-35B-A3B; recuento sin verificar) |
| Parametros activos | A3B: ~3B (según denominación del modelo; no disponible como dato verificado) |
| Longitud de contexto | 1M de tokens (etiqueta 1m-context y `--max_model_len auto` con KV cache fp8_per_token_head) |
| Tipos de cuantizacion | AWQ W4A16 int4 gs128 (backbone), MXFP8 E4M3 gs32 (lm_head y atención de visión), int4 RTN gs32 (expertos MTP), int4 RTN gs16 (vision MLP fc1, merger), int4 RTN per-channel (vision MLP fc2), FP8-E4M3 (tabla PLE/Engram); esquema compressed-tensors |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (pesos ≈ 38,2 GiB / 41.024.399.228 bytes; 96.656 claves en el índice) |

Otras especificaciones relevantes:

| Parametro | Valor |
|---|---|
| Libreria | vllm |
| Pipeline | image-text-to-text |
| Tarea | conversational, image-text-to-text |
| Modelo base | ukisai/Swift-Qwen4-35B-A3B |
| Cuantizador de referencia | Michael6789/Swift-Qwen4-35B-A3B-AWQ-W4A16-GS128 |
| Hardware objetivo | NVIDIA RTX 2080 Ti (SM75, Turing) |
| Tamano del repo | 41,1 GB |
| Descargas | 58 |
| Likes | 1 |
| Creacion | 2026-12-24 |
| Ultima actualizacion | 2026-12-24 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con aproximadamente 35B de parámetros totales y unos 3B activos por token (según la convención de nombre A3B). Incluye además una torre de visión para tareas de imagen-texto, módulos MTP (multi-token prediction) para decodificación especulativa y una tabla PLE/Engram. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO en el modelo base ni en el fine-tune Swift.

La contribución de este derivado es exclusivamente de cuantización y compatibilidad con SM75. El backbone lingüístico (expertos MoE, atención y shared_expert) mantiene los pesos AWQ W4A16 int4 gs128 del upstream sin modificar, ejecutados con kernels Marlin. La tabla PLE/Engram se sustituye por la versión FP8-E4M3 tomada de dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4 y se sirve con descarga en disco (`--engram-config '{"disk_offload": true, "cpu_offload": false}'`) para liberar VRAM destinada a la caché KV. El lm_head pasa a MXFP8 E4M3 gs32 ejecutado con kernel de emulación, y la torre de visión se cuantiza desde BF16: atención en MXFP8 gs32, fc1 y merger en int4 gs16 (kernel Humming), y fc2 en int4 per-channel (Marlin) porque en TP2 el rango K por réplica es 2152 = 8×269 (269 primo), lo que impide usar tamaños de grupo 16 o 32. Los expertos MTP se cuantizan a int4 RTN gs32, el grupo más fino que acepta Marlin MoE en SM75.

Las restricciones de kernels SM75 documentadas por el autor explican estas elecciones: Humming rechaza uint4 con group_size < 16 en SM75; Marlin MoE solo admite group_size en {-1, 32, 64, 128}; Turing no tiene MXFP8/FP8 nativo, de modo que esos pesos usan emulación. Con MTP se midió una tasa de aceptación de aproximadamente el 60 %, pero sin aceleración neta en SM75, por lo que la decodificación especulativa se deja desactivada por defecto.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Comprensión de imagen y texto (pipeline image-text-to-text); visión verificada de extremo a extremo con fin de generación limpiamente cerrado según el autor.
- Razonamiento y modos de razonamiento: el despliegue usa `--reasoning-parser qwen4`.
- Llamada a herramientas (tool calling) con `--tool-call-parser qwen4` y `--enable-auto-tool-choice`.
- Uso en modo agente y conversaciones multiturno con contexto de hasta 1M de tokens.
- Predicción multi-token (MTP) con soporte de decodificación especulativa en el checkpoint (tasa de aceptación ~60 % medida), aunque sin ganancia neta en SM75.
- Caché KV en `fp8_per_token_head` y soporte de prefix caching y chunked prefill en vLLM.
- Capacidad de visión con torre cuantizada (atención MXFP8, MLP int4).

## Casos de uso

- Despliegue local en estaciones de trabajo con RTX 2080 Ti: el checkpoint está diseñado y validado para cargarse en vLLM nativo sobre 2× RTX 2080 Ti 22G con TP2, lo que permite disponer de un MoE de 35B con visión en hardware de consumo de generación Turing sin modelos borrador ni servicios externos.
- Atención al cliente automatizada bilingüe (inglés/chino): con hasta 1M de tokens de contexto y prefix caching habilitado, el modelo sostiene conversaciones multiturno con historial extenso o documentos de referencia largos sin truncar.
- Asistentes con tool calling: los parsers `qwen4` de herramienta y razonamiento permiten integrar el modelo en orquestadores de agentes que invocan APIs o funciones externas en pipelines de automatización.
- Análisis de documentos con imágenes: la torre de visión cuantizada y el pipeline image-text-to-text permiten extraer información de capturas, formularios o gráficos combinados con texto largo.
- Procesamiento por lotes en servidor: con unos 600 tok/s agregados a 16 peticiones concurrentes (`--max-num-seqs 32`), es adecuado para colas de generación/categorización con varias solicitudes simultáneas en una máquina de dos GPUs.
- Generación de código y soporte técnico en entornos con hardware restringido o air-gapped: el despliegue usa `HF_HUB_OFFLINE=1` y `TRANSFORMERS_OFFLINE=1`, lo que encaja en entornos sin acceso a Internet.
- Prototipado de agentes con visión y razonamiento: el modo de razonamiento y las herramientas combinados con contexto de 1M permiten probar flujos multi-paso de agente antes de migrar a hardware mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí hay datos de rendimiento medidos por el autor sobre 2× RTX 2080 Ti 22G con vLLM 0.36.0rc1.dev802:

| Metrica | Valor medido |
|---|---|
| Decodificación por stream | 70+ tok/s (sin MTP, sin DFlash) |
| Rendimiento agregado | ~600 tok/s a 16 hilos concurrentes |
| Contexto máximo verificado | 1M de tokens (`--max_model_len auto`, KV cache `fp8_per_token_head`) |
| Aceptación MTP | ~60 % (sin aceleración neta en SM75; desactivado por defecto) |
| Visión | Verificada de extremo a extremo, finish=stop |

## Requisitos de hardware

- VRAM estimada: no disponible como cifra oficial del autor. Los pesos ocupan aproximadamente 38,2 GiB (41.024.399.228 bytes); el despliegue validado usa 2× RTX 2080 Ti de 22G (44 GB totales) con `--gpu_memory_utilization 0.97`, TP2 y tabla PLE/Engram descargada en disco.
- GPU recomendadas: configuración validada de 2× NVIDIA RTX 2080 Ti 22G (SM75, Turing). Hardware con soporte nativo de MXFP8/FP8 y kernels Marlin/Humming más modernos no aparece probado en la información proporcionada.
- En tarjeta de consumo: sí, en 2× RTX 2080 Ti 22G; no se documenta el comportamiento en una sola GPU ni en GPUs de menor VRAM.
- Opciones de despliegue: vLLM (build nativo con soporte SM75 en el repositorio sunshinejnjn/qwen4-sm75-sm121a-native, vLLM 0.36.0rc1.dev802); no se mencionan llama.cpp, Ollama ni TGI.
- Lanzamiento de referencia: servicio systemd `vllm-qwen4.service`, puerto 8002, con `--tensor-parallel-size 2`, `--moe-backend marlin`, `--kernel-config '{"linear_backend_per_quant": {"mxfp8": "emulation"}}'`, `--kv-cache-dtype fp8_per_token_head`, `--dtype float16`, `--max-num-seqs 32`, `--max-num-batched-tokens 8192`, `--enable-prefix-caching` y `--enable-chunked-prefill`.
- Latencia y throughput: 70+ tok/s por stream y ~600 tok/s agregados a 16 concurrentes, según medición del autor; no se reportan cifras de latencia de primer token.

## Comparativa con modelos similares

| Modelo | Relacion | Cuantizacion / formato | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| jnjn/Swift-Qwen4-35B-A3B-AWQ-RTX2080Ti | Derivado SW75 del upstream | AWQ int4 gs128 + MXFP8 + int4 RTN; safetensors | 1M (etiqueta, verificado) | 2× RTX 2080 Ti 22G (SM75) | Apache-2.0 | Hugging Face, 58 descargas, 1 like |
| Michael6789/Swift-Qwen4-35B-A3B-AWQ-W4A16-GS128 | Cuantización AWQ W4A16 gs128 del mismo fine-tune; backbone idéntico | AWQ W4A16 int4 gs128 | No disponible en la información | No disponible | No disponible en la información | Hugging Face (enlazado en la model card) |
| ukisai/Swift-Qwen4-35B-A3B | Fine-tune Swift en BF16 | BF16 | No disponible en la información | No disponible | No disponible en la información | Hugging Face (enlazado) |
| dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4 | Origen de la tabla PLE/Engram FP8 usada en este derivado | NVFP4 (no confirmado por el autor) | No disponible en la información | No disponible | No disponible | Hugging Face (referenciado) |

No hay datos de benchmarks comparativos disponibles, por lo que la comparación se limita a formato, objetivo de hardware y disponibilidad.

## Limitaciones y advertencias

- Solo dos idiomas documentados (en, zh); el rendimiento fuera de ellos no está evaluado.
- Riesgo de alucinación típico de modelos de lenguaje: no se documentan tasas de error ni mecanismos de mitigación específicos.
- Ajustes de cuantización específicos de SM75: los grupos de cuantización (gs32 en MTP y atención de visión, per-channel en fc2) se eligieron por las limitaciones de Marlin Mora y Humming en Turing. Deben revisarse si se despliega en otras arquitecturas.
- La decodificación especulativa con MTP (tasa de aceptación ~60 %) no ofrece aceleración en SM75 y está desactivada por defecto.
- Los kernels MXFP8 (lm_head, atención de visión) se ejecutan por emulación en Turing, lo que puede implicar mayor coste que en GPUs con soporte nativo FP8.
- Usa `--trust-remote-code` en la receta de despliegue; conviene auditar el código del repositorio antes de ejecutarlo.
- Requiere builds de vLLM no estándar con parches SM75 (repositorio sunshinejnjn/qwen4-sm75-sm121a-native), lo que limita la portabilidad y el soporte comunitario.
- La tabla PLE/Engram requiere descarga en disco; sin ella, la presión de VRAM para la caché KV aumenta considerablemente.
- Los 58 descargas y 1 like indican una adopción muy baja y poco contraste externo; el recuento de parámetros no está verificado.
- Licencia Apache-2.0 (permisiva, con uso comercial permitido), pero el proveedor no garantiza que la tabla PLE/Engram tomada de terceros haya sido revalidada con la misma licencia.

## Enlaces

- Hugging Face: https://huggingface.co/jnjn/Swift-Qwen4-35B-A3B-AWQ-RTX2080Ti
- Modelo base Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Cuantización AWQ W4A16 de referencia: https://huggingface.co/Michael6789/Swift-Qwen4-35B-A3B-AWQ-W4A16-GS128
- Origen de la tabla PLE/Engram FP8 (referenciado por el autor): dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4
- Build nativo de vLLM para SM75: https://github.com/sunshinejnjn/qwen4-sm75-sm121a-native
