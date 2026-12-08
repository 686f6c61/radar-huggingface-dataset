# jaynet-orch/Occamy-1.0-MXFP4-W4A8-SABER

## Resumen

Occamy 1.0 MXFP4 W4A8 + W4A8-MTP (Saber JayNet TP2 Pack) es un empaquetado de inferencia autocontenido del modelo base Accio-Lab/occamy-1.0, un transformer híbrido de tipo `qwen3_5_moe` con 40 capas que combina Gated DeltaNet (atención lineal) con atención completa y capas MoE. Lo publica el usuario jaynet-orch como cuantización MXFP4 W4A8 orientada específicamente al motor Saber JayNet, un fork del motor Rust nativo para RDNA4/ROCm de GGZ14.

El paquete no es un checkpoint estándar de Hugging Face `transformers` ni un GGUF: contiene pesos binarios nativos de Saber junto con un drafter especulativo MTP (multi-token prediction) ya cuantizado, todo en 19,77 GB. Está diseñado para ejecutarse en dos GPU AMD Radeon AI PRO R9700 (32 GiB cada una, arquitectura RDNA4, `gfx1201`) con paralelismo TP=2 / EP=2, y valida una ventana de contexto de 262.144 tokens.

Su relevancia es doble: por un lado demuestra la viabilidad de servir un MoE híbrido grande en hardware AMD consumer/prosumer con cuantización de 4 bits en pesos y activaciones (W4A8); por otro, integra decodificación especulativa con un drafter MTP empaquetado, alcanzando 236,6 tok/s en decodificación a 2K de contexto según los datos del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido `qwen3_5_moe`: 40 capas con Gated DeltaNet (atención lineal) + atención completa + MoE |
| Parametros totales | no disponible |
| Parametros activos | no disponible (es MoE, pero el autor no publica el recuento) |
| Longitud de contexto | 262.144 tokens (texto; validado con `MAX_REQUESTS=1` y MTP) |
| Tipos de cuantizacion | MXFP4 W4A8 en pesos del target y del drafter MTP; embeddings, norms, routers, `in_proj_ba`, `conv1d`, `A_log` y `dt_bias` en BF16/FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Pack binario nativo de Saber JayNet (no es `transformers` ni GGUF); incluye `rank0/`, `rank1/`, `shared/`, `mtp/` y `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo base occamy-1.0 emplea una arquitectura híbrida de 40 capas que alterna capas de Gated DeltaNet (un mecanismo de atención lineal con estado recurrente) con capas de atención completa, más capas de mezcla de expertos (MoE). Esta combinación busca reducir el coste de atención en contextos largos manteniendo la capacidad de recuperación exacta de la atención completa. El pack cuantiza a MXFP4 los expertos enrutados y compartidos, las proyecciones `in_proj_qkvz` y `out_proj` del GDN, las proyecciones fusionadas `qkv` y `o_proj` de la atención, el `lm_head` y la capa MTP 40, usando el criterio `Rule::Mse` del empaquetador Saber; el resto de componentes sensibles a precisión se mantienen en BF16/FP32.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base. La innovación técnica destacable de este pack es la integración del drafter MTP con `SPEC_DEPTH=2`, la verificación multi-fila sin rollback del GDN (`state_len_max = 3 + spec_depth`), la verificación causal multi-query de atención, la captura con HIP-Graph de los pases de verify y draft, y una caché de prefijo residente en dispositivo con protección del prefijo de sistema raíz.

## Capacidades

- Generación de texto conversacional y razonamiento, con soporte del modo de razonamiento de Qwen3 en el plano OpenAI.
- Tool calling y function calling en formato XML, con historial de llamadas y penalizaciones configurables.
- Decodificación especulativa mediante drafter MTP empaquetado (`SPEC_DEPTH=2`), con paridad verificada frente a decodificación greedy.
- Streaming SSE, `logprobs` de completado y semillas deterministas.
- Caché de prefijo con telemetría de `usage.prompt_tokens_details.cached_tokens`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión y audio: no disponibles; el pack está etiquetado como `text-generation` y validado solo para texto.

## Casos de uso

- Servicio de chat en producción sobre hardware AMD: el pack se sirve con una API compatible con OpenAI en dos R9700, con 262.144 tokens de contexto y decodificación a 236,6 tok/s a 2K, adecuado para asistentes conversacionales de baja latencia.
- Agentes con tool calling: el soporte XML de llamadas a herramientas y el historial permiten construir agentes multi-paso; el autor reporta tool calls resueltas en 0,36 s con muestreo `T=1.0`.
- Generación de código en pipelines: la paridad verificada en generación greedy de código (252–260 tok/s) permite integrar el modelo en flujos de autocompletado o revisión de código con latencia controlada.
- Procesamiento de documentos largos: con 262K de contexto y caché de prefijo (6,90× más rápido en prompts de 5.303 tokens), es viable resumir o consultar contratos, informes o bases de código extensas.
- Razonamiento con modo thinking: el soporte del plano Qwen3 permite activar cadenas de razonamiento para tareas de análisis, clasificación compleja o resolución de problemas matemáticos.
- Evaluación y benchmarking interno: el pack incluye una suite de evaluación JayNet con 610 ejecuciones y 85,4% de aprobación, útil como referencia reproducible para comparar configuraciones de cuantización o profundidad especulativa.
- Despliegue en entornos con restricciones de VRAM: con ~9,84 GiB por rank en pesos y ~16,3 GiB por rank a 262K de contexto, dos R9700 de 32 GiB dejan margen para caché de prefijo de 4 GiB.

## Benchmarks y rendimiento

Datos publicados por el autor en 2× AMD Radeon AI PRO R9700, versión `v0.11.1`+, W4A8 + W4A8-MTP con `SPEC_DEPTH=2`:

| Carga de trabajo | Prefill | Decode | Notas |
|---|---:|---:|---|
| Prefill en frío | 3.396 tok/s | — | `MAX_ROWS=64` |
| Decode a 2K de contexto | — | 236,6 tok/s | HIP Graphs activados |
| Decode a 16K de contexto | — | 223,9 tok/s | Atención KV multi-split (`splits=64`) |
| Generación greedy de código | — | 252–260 tok/s | Paridad verificada |
| Chat con muestreo (`T=1.0`, `top_p=0.95`, `top_k=20`) | — | ~199 tok/s | Tool calls en 0,36 s |
| Reutilización de caché de prefijo (prompts de 5.303 tok) | 6,90× más rápido (3,47 s → 0,50 s) | — | 5.302/5.303 tokens cacheados |
| Suite de evaluación JayNet | — | — | 85,4% de aprobación en 610 ejecuciones |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~9,84 GiB por rank en pesos y estado; ~16,3 GiB por rank a 262K de contexto con 4 GiB de caché de prefijo.
- GPU requeridas: 2× AMD Radeon AI PRO R9700 (32 GiB, RDNA4, `gfx1201`), con paralelismo TP=2 / EP=2 obligatorio.
- No cabe en GPU consumer convencionales (RTX 4090, etc.) porque el pack es binario nativo para RDNA4/ROCm y requiere el motor Saber JayNet; no hay ruta de despliegue con llama.cpp, Ollama, vLLM ni TGI.
- Software: Linux con runtime ROCm (`/opt/rocm`, `/dev/kfd`, `/dev/dri`), toolchain Rust (`cargo`) y Saber JayNet `v0.11.2+` (recomendado `v0.13.0`, rama `jaynet-integration`).
- Despliegue: script `tools/serve_occamy_native.sh` con API HTTP compatible con OpenAI en el puerto configurado; opciones `--no-capture` (desactiva HIP-Graph) y `--prefix-cache-mib 0` (desactiva caché de prefijo).
- Throughput y latencia: ver tabla de benchmarks; el prefill en frío alcanza 3.396 tok/s y la decodificación se mantiene por encima de 220 tok/s hasta 16K de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| Occamy 1.0 MXFP4 W4A8 (este pack) | no disponible (MoE, 40 capas) | 262.144 | Pack binario Saber JayNet | Apache-2.0 | 2× R9700 (RDNA4) |
| Accio-Lab/occamy-1.0 (base) | no disponible (MoE, 40 capas) | no disponible | Pesos originales (no especificado) | Apache-2.0 | no disponible |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El pack no es un checkpoint `transformers` ni GGUF: solo funciona con Saber JayNet (`v0.11.2+`); el motor upstream `GGZ14/saber-engine` no incluye el ejecutor de Occamy 1.0 ni el drafter MTP.
- Requiere exactamente dos GPU R9700 con ROCm; no hay soporte para CUDA, Apple Silicon ni GPU consumer NVIDIA.
- Con MTP activado se exige `MAX_REQUESTS=1`; para servir peticiones concurrentes hay que omitir `OCCAMY_MTP` y renunciar a la decodificación especulativa.
- La cuantización MXFP4 W4A8 puede degradar la calidad frente al modelo base en tareas sensibles; el autor solo reporta paridad en generación greedy de código, no una evaluación exhaustiva de calidad.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones de sesgo ni de robustez.
- Idiomas soportados no documentados; el rendimiento fuera del inglés y el chino (idiomas típicos de la familia Qwen) es incierto.
- La licencia Apache-2.0 permite uso comercial, pero el aviso `NOTICE` debe conservarse y el despliegue depende de un fork de motor con mantenimiento comunitario.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; se trata de un artefacto muy reciente y poco validado por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/jaynet-orch/Occamy-1.0-MXFP4-W4A8-SABER
- Modelo base: https://huggingface.co/Accio-Lab/occamy-1.0
- Motor Saber JayNet: https://github.com/jspawn/saber-jaynet
- Motor Saber Engine original: https://github.com/GGZ14/saber-engine
