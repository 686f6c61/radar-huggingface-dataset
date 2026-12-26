# LeonidasTGBU/Temple-Medium-Muse-Glimmer-1.5-30B-Complete

## Resumen

Temple-Medium-Muse-Glimmer-1.5-30B-Complete es un paquete de publicación autocontenido de un modelo multimodal de tipo imagen-texto-a-texto desarrollado por el usuario LeonidasTGBU bajo las etiquetas temple-models y runa-os. El checkpoint declara 29.776.626.688 parámetros (~29,8 B) en precisión completa, arquitectura MuseGlimmerForConditionalGeneration y pesos distribuidos en dos shards safetensors que suman unos 57,97 GiB. El repositorio ocupa 62,5 GB e incluye, además de los pesos, parches de motor de inferencia, manifiesto de integridad SHA-256 y un cartucho de "engramas" v2 con métricas de reducción de perplejidad (base_nll=2,719; plugged_nll=0,306).

La arquitectura declarada es un transformer denso (is_moe=false) de 52 capas, hidden_size 6656, 32 cabezas de atención y solo 2 cabezas KV (GQA extremo), con head_dim 128, rope_theta 1.000.000 y max_position_embeddings de 1.048.576 tokens (1 M). El vocabulario es de 202.048 tokens. El bundle incorpora además un mecanismo de atención MLA (multi-head latent attention) con compresión de caché KV declarada de 17,07x y un resultado de needle-in-a-haystack a 200.000 tokens con recall 1,0.

Es relevante porque propone una ventana de contexto de 1 M tokens en un modelo de ~30 B y acompaña los pesos con parches de vLLM, kernels de serving y scripts de evaluación; sin embargo, la ausencia de model card descriptiva, licencia, idiomas y benchmarks públicos obliga a tratar todas las cifras como declaraciones del autor no verificadas externamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (model_type `muse_glimmer_text`, `MuseGlimmerForConditionalGeneration`), 52 capas, hidden_size 6656, 32 cabezas de atencion, 2 cabezas KV (GQA), head_dim 128, rope_theta 1.000.000; con atencion MLA declarada en el recibo de serving |
| Parametros totales | 29.776.626.688 (~29,8 B) segun metadatos del Hub; el recibo declara `active_params_b: 31.121` |
| Parametros activos | No aplica: `is_moe: false` (modelo denso) |
| Longitud de contexto | 1.048.576 tokens (`max_position_embeddings`); validado por el autor con NIAH a 200.000 tokens |
| Tipos de cuantizacion | No disponible (el bundle solo documenta pesos en bfloat16; no se publican GGUF ni AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (2 shards, 57,97 GiB); requiere `trust_remote_code=True` |
| Vocabulario | 202.048 tokens |
| Modalidad | Image-text-to-text (pipeline del Hub) |
| Tamano del repositorio | 62,5 GB |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 52 capas con ampliación de contexto mediante RoPE (theta 1.000.000) hasta 1.048.576 posiciones. El recibo de serving describe un esquema de atención con latente MLA (mla_latent_d_c=64, mla_rope_d_r=64, perfil `k4v2_g128`) que reduce el coste de caché KV de 53.248 bytes por token en bf16 a 3.120 bytes por token, es decir, una ratio de compresión de 17,07x: para 200.000 tokens esto supone pasar de 9,918 GiB a 0,5811 GiB de caché. El recibo también documenta una diferencia máxima absoluta de 4e-08 entre la atención absorbida y la de referencia, y un error máximo de RoPE en fp64 de 1,192e-07, además de una prueba NIAH con 4 aciertos sobre 4 profundidades (0,1; 0,4; 0,7; 0,95) y posiciones hasta 190.000 tokens.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El recibo menciona una ruta interna `p2_rlvr_r1` y un flag `eval.fleet_200k_mla_3x_gate_v1`, lo que sugiere una fase de RLVR (refuerzo con recompensa verificable), pero no se aportan hiperparámetros ni curvas. El bundle incluye componentes propietarios del autor: un cartucho de "engramas" v2 en formato Cuckoo (`base_nll=2,719127`, `plugged_nll=0,306084`, ganancia de 2,413 nats) y scripts como `dual_engram_coadapt.py` y `packed_5trit_kernel.py`, que implican kernels empaquetados de 5 trits; su funcionamiento exacto no está documentado.

## Capacidades

- Generación de texto conversacional en modalidad imagen-texto-a-texto (pipeline declarado `image-text-to-text`).
- Procesamiento de contexto muy largo: hasta 1.048.576 tokens según `max_position_embeddings`, con recuperación exacta declarada en NIAH a 200.000 tokens.
- Razonamiento de múltiples pasos y matemáticas básicas: el quickstart del autor usa como ejemplo "Explain why 17 is prime.".
- Integración con `transformers` mediante código remoto (`trust_remote_code=True`) y con vLLM a través del plugin incluido en `engine_patches/temple_vllm_plugin`.
- "Engramas" v2 opcionales: un cartucho externo que el autor declara reducir la NLL de 2,719 a 0,306; la naturaleza y el alcance de esta mejora no están explicados.
- Escritura de código, tool calling / function calling, capacidades de agentes, audio y modo thinking: no disponibles en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos: con 1 M de tokens de contexto nominal y una caché KV comprimida (0,58 GiB para 200.000 tokens), puede resumir o responder preguntas sobre libros, expedientes o bases de código completas en una sola pasada.
- Revisión de código en repositorios grandes: ingerir varios ficheros y el historial de commits y hacer preguntas cruzadas sobre dependencias o cambios, aunque no hay evidencia de rendimiento en HumanEval ni de tool calling.
- Procesamiento de informes con imágenes: el pipeline es image-text-to-text, por lo que se puede usar para extraer texto o descripción de capturas, diagramas o páginas escaneadas combinadas con texto largo; no se documenta la resolución ni el número de imágenes admitidas.
- Recuperación aumentada de contexto largo (long-context RAG): cargar decenas de miles de tokens de pasajes recuperados sin trocear agresivamente, aprovechando la baja huella de caché KV.
- Servicio de inferencia con vLLM: el bundle incluye plugin y kernels de serving con un recibo de configuración (bfloat16, `--max-model-len 16384`, `--gpu-memory-utilization 0.85`), orientado a despliegues con API compatible con endpoints.
- Verificación de integridad en entornos regulados: el repositorio incluye `SHA256SUMS.txt` con hashes de todos los ficheros, lo que permite auditar el bundle antes de desplegarlo en producción o en infraestructura aislada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Solo constan las métricas internas del recibo del autor:

| Prueba | Metrica | Valor |
|---|---|---|
| NIAH 200k (4 profundidades, posiciones 20k/80k/140k/190k) | Needle recall | 1,0 (4/4) |
| Caché KV, 200k tokens (bf16 de referencia) | GiB | 9,918 |
| Caché KV, 200k tokens (MLA sub4, k4v2_g128) | GiB | 0,5811 |
| Compresion de caché KV | Ratio | 17,07x |
| Diferencia atención absorbida vs. referencia | Max abs diff | 4e-08 |
| Error máximo RoPE en fp64 | Max err | 1,192e-07 |
| Engramas v2 | NLL base / plugged | 2,719127 / 0,306084 |

## Requisitos de hardware

- Inferencia en bfloat16: 29,8 B de parámetros equivalen a unos 59,6 GB de pesos, por lo que hacen falta al menos dos GPU de 40 GB (A100 40GB) o dos H100/H200 de 80 GB; el recibo del autor reporta `weight_bytes` de 62.242.916.352 (57,97 GiB) y funciona con `device_map="auto"`.
- Caché KV: gracias a la compresión MLA declarada, 200.000 tokens consumen unos 0,58 GiB frente a 9,9 GiB en bf16 estándar, lo que reduce mucho el presupuesto de VRAM en contextos largos.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) en bfloat16 ni en fp16. Solo sería viable con cuantizaciones de 4 bits inferiores a 20 GB, que no se publican en el repositorio.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (ejemplo oficial), vLLM con el plugin incluido en `engine_patches/temple_vllm_plugin` (`--dtype bfloat16 --max-model-len 16384 --gpu-memory-utilization 0.85`), o el script `run_with_engrams.py`. No se documentan GGUF, Ollama ni TGI.
- Latencia y throughput: no disponibles. El recibo solo menciona kernels (`serving_kernels/`, `packed_5trit_kernel.py`) y un flag de evaluación (`eval.fleet_200k_mla_3x_gate_v1`) sin cifras de tokens por segundo.

## Comparativa con modelos similares

No hay benchmarks publicados de este modelo que permitan una comparación rigurosa. A modo orientativo por tamaño y contexto:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Temple-Medium-Muse-Glimmer-1.5-30B-Complete | ~29,8 B (denso) | 1.048.576 | No disponible | Hugging Face, repo de 62,5 GB, 0 descargas |
| Qwen2.5-32B-Instruct | ~32 B (denso, 64 capas) | 131.072 | Apache 2.0 (variantes) | Ampliamente disponible |
| Llama 3.3 70B Instruct | ~70 B (denso) | 128.000 | Licencia comunitaria Llama | Ampliamente disponible |
| Mistral Large 2 | ~123 B (denso) | 128.000 | Licencia comercial propietaria | Disponible con registro |

La diferencia principal es la ventana de contexto nominal (1 M frente a 128 K en los modelos anteriores) y la compresión de caché KV declarada; a cambio, el modelo carece de licencia, idiomas, benchmarks y cuantizaciones publicadas, y exige `trust_remote_code`.

## Limitaciones y advertencias

- Licencia no especificada: no se puede determinar si el uso comercial está permitido; tratar como modelo con derechos reservados hasta que el autor publique términos.
- Idiomas no declarados: no hay evidencia de calidad multilingüe ni de soporte de castellano.
- Ausencia de benchmarks públicos: las únicas métricas son internas del autor (NIAH, NLL con engramas) y no comparables con resultados estándar.
- `trust_remote_code=True` obligatorio: la arquitectura `MuseGlimmerForConditionalGeneration` y el script de engramas implican ejecutar código del autor; auditar antes de usar en producción.
- Los "engramas" v2 son un mecanismo no documentado; la ganancia de NLL de 2,719 a 0,306 no tiene explicación metodológica publicada y no debe extrapolarse a tareas de usuario.
- Riesgo de alucinación no evaluado: no hay estudios de fidelidad ni de tasa de error fuera del NIAH.
- Repositorio creado y publicado el mismo día (2026-12-26), con 0 descargas y 0 likes: sin validación por parte de la comunidad.
- Bundle de 62,5 GB con parches de vLLM y kernels propietarios: el plugin puede quedar desalineado con las versiones actuales de vLLM y no hay matriz de compatibilidad. El ejemplo de quickstart (`AutoModelForCausalLM`) no coincide exactamente con la arquitectura declarada (`ConditionalGeneration` multimodal).
- Contexto nominal de 1 M no equivale a calidad útil a 1 M: solo se han publicado pruebas NIAH hasta 200.000 tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Medium-Muse-Glimmer-1.5-30B-Complete
- No se han encontrado en la información disponible otros enlaces (papers, blogs, repositorios de código ni demos).
