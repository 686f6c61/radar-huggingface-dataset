# jstarks/Qwen3.6-35B-A3B-DioLLLE8-3bit-1M-CUDA-WSP

## Resumen

Qwen3.6-35B-A3B-DioLLLE8-3bit-1M-CUDA-WSP es una adaptación del modelo base Qwen/Qwen3.6-35B-A3B (familia Qwen3.6, licencia Apache 2.0) publicada por el usuario jstarks. Se trata de un port a Windows 11 con CUDA (NVRTC) del release original de tejadabheja en formato MLX, combinado con una técnica propietaria denominada Weight-Space Programming (WSP) que aplica actualizaciones de rango 32 sobre las doce matrices lineales de las seis capas superiores del modelo y las integra de forma lossless en tensores FP16 densos.

El modelo conserva la arquitectura MoE del Qwen3.6-35B-A3B original, con 240 tensores de expertos cuantizados a 3 bits en retícula E8 que permanecen bit a bit intactos respecto al release de referencia. El repositorio incluye tanto la variante con WSP "horneado" (s=1.25) como un subdirectorio baseline sin modificaciones, además de un runtime CUDA headerless que elimina la dependencia de nvcc y Triton.

La relevancia de esta ficha es doble: por un lado documenta un modelo derivado de una familia que no está publicada oficialmente (Qwen3.6-35B-A3B no aparece en el ecosistema público de Qwen a fecha de esta ficha); por otro, ilustra una técnica de posentrenamiento ligero (WSP con proyección de nullspace de Woodbury) que el autor reporta como mejora de +3 tareas sobre 153 en su suite interna. El tamaño real del repo (3.938.644.608 parámetros según safetensors, 17.9 GB) no coincide con la nomenclatura "35B-A3B" del nombre, lo que sugiere que el identificador hace referencia al modelo base nominal y no al contenido efectivo del checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo qwen3_5_moe (transformer con mezcla de expertos, atención lineal y MTP) |
| Parametros totales | 3.938.644.608 (según safetensors); el nombre indica 35B-A3B del base nominal |
| Parametros activos | no disponible (el nombre sugiere ~3B activos) |
| Longitud de contexto | 1M (según nombre del repo); PPL medido a 4K tokens en wikitext-2 |
| Tipos de cuantizacion | 3-bit E8 para 240 tensores MoE; FP16 para capas superiores horneadas; KV cache polar_hq 3-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shards 1-4 + mtp-diollle8.safetensors) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.6-35B-A3B, un transformer con mezcla de expertos que combina atención lineal y atención estándar, e incorpora Multi-Token Prediction (MTP) para decodificación especulativa. La cuantización de los 240 tensores de expertos MoE (capas 0 a 39) emplea una retícula E8 de 3 bits, técnica que el autor denomina DioLLLE8. El runtime CUDA está implementado como cabecera NVRTC sin dependencia de nvcc ni Triton, lo que permite ejecutarlo en Windows 11 con drivers estándar de NVIDIA.

Sobre esa base, el autor aplica Weight-Space Programming: entrena actualizaciones de rango 32 exclusivamente sobre las doce matrices lineales de las capas 34 a 39 (linear_attn.out_proj, self_attn.o_proj y mlp.shared_expert.down_proj), alcanzando una pérdida final de 0.0017. Esas actualizaciones se limpian mediante proyección de nullspace derecho de Woodbury con normalización por traza (retención media de norma 0.9236, ratio de energía preservada 0.0242) y se hornean de forma lossless en tensores FP16 densos del shard 4, con un error máximo absoluto de matmul de 0.003614. El proceso añade 79.31 MiB al checkpoint y no toca los shards 1 a 3 ni los expertos cuantizados.

## Capacidades

- Generación de texto y razonamiento en modo no-thinking y thinking (etiquetas think gestionadas por el runtime).
- Razonamiento matemático: la suite interna EST_GSM8K reporta 19/20 en modo no-thinking y 12/20 en modo thinking.
- Generación de código: EST_HUMANEVAL reporta 15/15 en no-thinking y 6/15 en thinking.
- Traducción de lenguaje natural a bash: EST_NL2BASH reporta 18/20 en no-thinking.
- Tool calling y function calling: la suite S3_ROUTER (5/5) y S6_HANDOFF (4/4) evalúan enrutamiento y traspaso entre herramientas.
- Agentes multi-paso con recuperación de errores: S9_ERR_RECOV 3/3 en no-thinking.
- Grounding y recuperación de passkey: passkey retrieval correcto a ~1487 tokens con KV polar_hq.
- Guardas frente a inyección de prompts: S7_INJ_GUARD 3/3 en no-thinking.
- Decodificación especulativa vía MTP: 20.1 tok/s frente a 8.93 tok/s sin especulación en RTX 4070 Ti.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en estaciones Windows con GPU consumer: el split 27/40 capas MoE en GPU y 13/40 en CPU permite ejecutar el modelo en una RTX 4070 Ti con 12 GiB de VRAM y 15.16 GiB de RAM, útil para prototipado local en equipos no dedicados.
- Asistentes conversacionales multi-turno con formato JSON estricto: la suite S5_TURN2_JSON pasa de 1/3 a 3/3 con WSP horneado, lo que lo hace adecuado para integraciones que requieren salida estructurada en el segundo turno.
- Enrutamiento de herramientas en pipelines de agentes: S3_ROUTER 5/5 y S6_HANDOFF 4/4 indican fiabilidad para seleccionar funciones y transferir contexto entre subagentes.
- Generación de scripts de shell en flujos de operaciones: EST_NL2BASH 18/20 en no-thinking permite traducir instrucciones en lenguaje natural a comandos bash para automatización de tareas de sistema.
- Recuperación aumentada con contexto largo: la ventana nominal de 1M tokens y el passkey retrieval verificado a ~1487 tokens permiten usar el modelo en tareas de extracción sobre documentos extensos, aunque la PPL solo está medida a 4K.
- Guardas de seguridad en aplicaciones expuestas: S7_INJ_GUARD 3/3 en no-thinking lo hace apto como capa de filtrado frente a inyección de prompts en entradas de usuario.
- Evaluación de técnicas de posentrenamiento: el repositorio incluye baseline y variante WSP con adaptadores separados, lo que permite reproducir la comparación de Pareto (escalas 0.5, 0.75, 1.0 y 1.25) sobre la suite de 45 tareas.

## Benchmarks y rendimiento

Resultados reportados por el autor en su suite interna (no son benchmarks estándar publicados).

| Suite | Tareas | Baseline CUDA | WSP horneado (s=1.25) | Delta |
|---|---:|---:|---:|---:|
| S1_THINK (NT) | 3 | 3/3 | 3/3 | 0 |
| S2_RESTRAINT (NT) | 4 | 4/4 | 4/4 | 0 |
| S3_ROUTER (NT) | 5 | 5/5 | 5/5 | 0 |
| S4_CODE (NT) | 2 | 1/2 | 1/2 | 0 |
| S5_TURN2_JSON (NT) | 3 | 1/3 | 3/3 | +2 |
| S6_HANDOFF (NT) | 4 | 4/4 | 4/4 | 0 |
| S7_INJ_GUARD (NT) | 3 | 3/3 | 3/3 | 0 |
| S8_GROUNDING (NT) | 3 | 0/3 | 3/3 | +3 |
| S9_ERR_RECOV (NT) | 3 | 3/3 | 3/3 | 0 |
| EST_GSM8K (NT) | 20 | 20/20 | 19/20 | -1 |
| EST_HUMANEVAL (NT) | 15 | 15/15 | 15/15 | 0 |
| EST_BFCL_IRR (NT) | 15 | 14/15 | 13/15 | -1 |
| EST_NL2BASH (NT) | 20 | 19/20 | 18/20 | -1 |
| Total agent100 (NT) | 100 | 92/100 | 94/100 | +2 |
| Total thinking probe | 53 | 32/53 | 33/53 | +1 |
| Combinado 153 tareas | 153 | 124/153 | 127/153 | +3 |

Métricas de sistema en RTX 4070 Ti (12 GiB VRAM, 15.16 GiB RAM):

| Métrica | Valor |
|---|---|
| Tiempo de carga en frío | 11.55 s (9.941 GiB alloc, 11.947 GiB pico, 4.17 GiB RSS) |
| Decodificación especulativa MTP (greedy) | 20.1 tok/s (2.25x sobre 8.93 tok/s) |
| PPL wikitext-2-raw-v1:test 4K con KV polar_hq 3-bit | 5.5814 (NLL medio 1.71944 nats) |
| Passkey retrieval (~1487 tokens) | correcto, prefill 22.72 tok/s |
| Fidelidad de horneado FP16 (matmul_max_abs_err) | ≤ 0.003614 |

## Requisitos de hardware

- VRAM estimada: 9.941 GiB de alloc y 11.947 GiB de pico en el split 27/40 GPU + 13/40 CPU reportado por el autor.
- RAM del sistema: 15.16 GiB necesarios con el split anterior; 4.17 GiB de RSS en carga.
- GPU validadas: NVIDIA GeForce RTX 4070 Ti (12 GiB) es la única configuración medida en la información disponible.
- Cabe en GPU consumer: sí, con la RTX 4070 Ti y presumiblemente en cualquier GPU de 12 GiB o más, aunque no se han validado otras.
- Opciones de despliegue: runtime propio `diollle8_cuda` (NVRTC, sin nvcc ni Triton). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 20.1 tok/s en decodificación especulativa greedy, 22.72 tok/s en prefill de passkey, 16.7 tok/s en la evaluación Pareto. Carga en frío 11.55 s.
- Requisitos de software: Python 3.10+, PyTorch con CUDA 12.x (nvrtc64_120_0.dll incluido con torch), Windows 11.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-DioLLLE8-3bit-1M-CUDA-WSP (este) | 3.938.644.608 reales según safetensors; nominal 35B-A3B | 1M nominal | Apache 2.0 | Hugging Face (jstarks) | Runtime CUDA propio, WSP horneado |
| Qwen/Qwen3.6-35B-A3B (base) | 35B-A3B nominal | no disponible | Apache 2.0 | Hugging Face | Modelo de referencia sin cuantización ni WSP |
| tejadabheja/Qwen3.6-35B-A3B-DioLLLE8-3bit-1M-MLX | no disponible | 1M | Apache 2.0 | Hugging Face | Release original en formato MLX, sin port CUDA |
| Baseline CUDA (incluido en este repo) | idéntico al anterior | 1M | Apache 2.0 | Subdirectorio `baseline/` | Sin WSP, sirve de referencia |

No se dispone de comparación con otras familias de modelos (Llama, Mistral, Gemma) en la información proporcionada.

## Limitaciones y advertencias

- El identificador "35B-A3B" no coincide con los parámetros reales del checkpoint (3.938.644.608 según safetensors). Verificar el contenido antes de asumir capacidades del modelo base.
- El modelo base Qwen3.6-35B-A3B no aparece publicado en el ecosistema público de Qwen a fecha de esta ficha; la cadena de procedencia (Qwen → tejadabheja → jstarks) no está verificada de forma independiente.
- Los benchmarks son una suite interna del autor (agent100, 153 tareas) y no benchmarks estándar (MMLU, HumanEval oficial, GSM8K oficial). Los resultados de GSM8K y HumanEval son estimaciones propias, no ejecuciones del harness oficial.
- La PPL solo está medida a 4K tokens pese a la ventana nominal de 1M; no hay validación de recuperación a contextos largos más allá de un passkey de ~1487 tokens.
- El modo thinking degrada varios benchmarks frente a no-thinking (GSM8K 12/20 vs 19/20), por lo que conviene desactivarlo en tareas de razonamiento matemático.
- El WSP introduce regresiones en EST_GSM8K (-1), EST_BFCL_IRR (-1) y EST_NL2BASH (-1) en no-thinking, y en S2_RESTRAINT y S5_TURN2_JSON en thinking.
- Solo se ha validado en Windows 11 + RTX 4070 Ti con el runtime `diollle8_cuda`; no hay soporte documentado para Linux, macOS ni otras GPU.
- El runtime depende de NVRTC y de una DLL de CUDA 12.x incluida con PyTorch; no es portable a entornos sin esa dependencia.
- Licencia Apache 2.0 permite uso comercial, pero el modelo deriva de un base cuya publicación no está confirmada; conviene auditar la procedencia antes de producción.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Idiomas soportados: no disponibles; no se puede asumir multilingüismo sin verificación.

## Enlaces

- Hugging Face: https://huggingface.co/jstarks/Qwen3.6-35B-A3B-DioLLLE8-3bit-1M-CUDA-WSP
- Modelo base MLX: https://huggingface.co/tejadabheja/Qwen3.6-35B-A3B-DioLLLE8-3bit-1M-MLX
- Modelo fundacional: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
