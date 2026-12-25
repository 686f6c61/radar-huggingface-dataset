# kyonjova/DeepSeek-V4.1-Flash-1214-Apsis-FLARE

## Resumen

Apsis es un paquete de ejecución comunitario para el modelo DeepSeek-V4.1-Flash-1214 (modelo base de DeepSeek, licencia MIT) en formato Flare, un runtime de inferencia nativo escrito en Rust que ejecuta kernels CUDA precompilados directamente sobre GPU sin Python ni conversión de pesos. El paquete está firmado con Ed25519 y está optimizado para clústeres de tres o cuatro NVIDIA DGX Spark (GB10 / SM121) conectados mediante RoCEv2 a 200 Gb/s.

Lo relevante de esta publicación es que Apsis no modifica los pesos del checkpoint base (idénticos con `scale=0.0`) y añade dos sidecars de runtime configurables por petición: Smart Steering (Cobalt v2.1, steering de capas medias condicionado por contexto) y Atlas Guardrails v1 (guardrail pre-LM-head basado en LDA con shrinkage de Woodbury). El paquete tiene un tamaño de 516,7 GB en el repositorio, con 481,17 GiB de runtime core reconstruible y 73,98 GiB por rank en TP4 o 96,55-96,61 GiB por rank en TP3.

El modelo base es multimodal (pipeline image-text-to-text) y el formato Flare es incompatible con Transformers, vLLM, SGLang y llama.cpp: solo puede cargarse con el runtime Flare.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base DeepSeek-V4.1-Flash-1214; el runtime emplea MTP D=7 adaptativo, kernels DSA y H24 para prefill/verify, packed prefill) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | MXFP4 (tag `mxfp4`), escalas de experto CSF (`csf-expert-scales`) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato Flare, runtime propio; incompatible con Transformers, vLLM, SGLang y llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base DeepSeek-V4.1-Flash-1214 (número de capas, tipo de transformer o MoE, tokens de entrenamiento, composición del dataset o métodos de alineamiento como RLHF/DPO) en la información proporcionada. Lo que sí documenta la model card es la capa de runtime que Apsis añade sobre el checkpoint:

- **Smart Steering (Cobalt v2.1, JMNI-Labs, MIT):** steering de capas medias condicionado por contexto, controlado mediante `steering_scale ∈ [0, 1]`. Según el autor, reduce los rechazos excesivos en held-out de 87,5% a 6,2%, preserva 11/11 de sintaxis de tool-call DSML y mantiene un KL de anclaje de Token-0 de 0,075 nats.
- **Atlas Guardrails v1:** guardrail pre-LM-head basado en LDA con shrinkage de Woodbury calibrado on-policy, con `atlas_stir_tool ∈ [0, 3]`, `atlas_stir_scale ∈ [0, 2]` y `cache_invariant: true`. Incluye Tool 1 (`symbol_verify`), Tool 2 (`loop_escape`, activado automáticamente por `LoopGuard` de `flare-code`) y Tool 3 (`anti_sycophancy`), y permite alternar a mitad de conversación con reutilización del 100% de la caché de prefijo KV.
- **Infraestructura de ejecución:** kernels CUDA precompilados para SM121, grafos de ejecución capturados, `--prompt-logprobs`, `--shard-embed-tokens`, multi-rank async `grammar_delivery`, prefill empaquetado y colectivos compatibles con malla RoCEv2 (clúster conmutado, anillo sin conmutador de 4 Sparks y cadena abierta de 3 Sparks).

## Capacidades

- Generación de texto y capacidad multimodal image-text-to-text (texto + visión).
- Tool calling con sintaxis DSML verificada (11/11 preservados con steering activo).
- Agentes y razonamiento multi-paso, con decodificación especulativa MTP D=7 adaptativa con verificación adaptativa.
- Control de guardrails por petición: verificación de símbolos, escape de bucles y anti-sycophancy.
- Entrega asíncrona de gramáticas entre ranks (`grammar_delivery`).
- Ajuste fino del comportamiento de rechazo mediante Smart Steering sin modificar pesos.
- Compatibilidad con caché de prefijo KV al activar o desactivar guardrails a mitad de conversación.

## Casos de uso

- **Despliegue en clúster de DGX Spark:** ejecutar DeepSeek-V4.1-Flash-1214 en 3 o 4 equipos NVIDIA DGX Spark con RoCEv2 a 200 Gb/s, usando TP3 o TP4 con `--max-concurrency 32` y caché KV limitada por memoria (`--kv-cache-limit memory`). Es el escenario principal para el que existe este paquete.
- **Atención al cliente con control de rechazos:** activar `steering_scale=1.0` para reducir rechazos excesivos en prompts legítimos (de 87,5% a 6,2% según el autor) manteniendo la sintaxis de tool-call, adecuado para agentes de soporte que han de invocar herramientas.
- **Agentes con detección de bucles:** usar Tool 2 (`loop_escape`) activada por `LoopGuard` de `flare-code` para interrumpir bucles de razonamiento en flujos agénticos de múltiples pasos.
- **Verificación estructurada de salidas:** Tool 1 (`symbol_verify`) como guardrail pre-LM-head para validar símbolos antes de generar la respuesta final en pipelines de código.
- **Generación de código asistida con anti-sycophancy:** Tool 3 (`anti_sycophancy`) para evitar que el modelo valide afirmaciones incorrectas del usuario en revisión de código o explicaciones técnicas.
- **Servicio multimodal con contexto largo:** pipeline image-text-to-text servido en el clúster con `--embedding-table-cache-size 24GiB` y almacenamiento en disco de la tabla de embeddings, adecuado para análisis de documentos con imágenes.
- **Ajuste dinámico por petición:** alternar guardrails a mitad de conversación con reutilización total de la caché KV para entornos donde distintas solicitudes requieren distintos niveles de control sin reiniciar el servicio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona resultados de evaluación de los sidecars (rechazos excesivos: 87,5% → 6,2%; 11/11 de sintaxis de tool-call DSML; KL de anclaje de Token-0: 0,075 nats) y remite a la rama `gb10` para benchmarks medidos completos, pero esos datos no están incluidos en la información proporcionada.

## Requisitos de hardware

- **VRAM / huella por rank:** 73,98 GiB por rank en TP4 (4 DGX Spark); 96,55-96,61 GiB por rank en TP3 (3 DGX Spark). Runtime core total de 481,17 GiB reconstruible; repositorio de 516,7 GB.
- **GPU objetivo:** NVIDIA DGX Spark (GB10 / SM121), 48/48 SMs activos con `--no-gpu-kv-codec`.
- **Interconexión:** RoCEv2 dual-rail a 200 Gb/s con ConnectX-7; soporta clúster conmutado, anillo sin conmutador de 4 Sparks (`--roce-ring --roce-proxy`) y cadena abierta de 3 Sparks (`--roce-chain --roce-proxy`).
- **GPU de consumo:** no cabe en GPUs de consumo (requiere clúster de 3 o 4 DGX Spark).
- **Opciones de despliegue:** exclusivamente el runtime Flare (`flare download`, `flare orbit run`). No compatible con vLLM, llama.cpp, Ollama, TGI, Transformers ni SGLang.
- **Latencia y throughput:** no disponibles; la configuración de referencia usa `--max-concurrency 32`, MTP con 7 tokens de borrador y scheduler `balanced`.

## Comparativa con modelos similares

| Modelo | Formato / runtime | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base, deepseek-ai) | Checkpoint estándar | No disponible | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1214-Cobalt-FLARE (JMNI-Labs) | Flare | Clúster GB10 | MIT | Hugging Face |
| Este paquete (Apsis) | Flare (TP3 + TP4, sidecars Cobalt v2.1 y Atlas Guardrails v1) | 3-4 DGX Spark | MIT | Hugging Face |

No se dispone de datos comparativos de parámetros, contexto o rendimiento de los modelos de la tabla en la información proporcionada.

## Limitaciones y advertencias

- El formato Flare solo lo carga el runtime Flare; Transformers, vLLM, SGLang y llama.cpp no pueden cargar este paquete.
- El paquete está diseñado específicamente para SM121 / GB10; no se indica soporte para otras GPU.
- El tamaño (516,7 GB en repositorio, 481,17 GiB core) exige un clúster de 3 o 4 DGX Spark; no es viable en una sola máquina de consumo.
- La licencia es MIT, lo que permite uso comercial, pero el autor pide revisar y aceptar el namespace `kyonjova` y la licencia en el primer uso, con verificación de firma Ed25519 mediante `publisher.json`.
- Los benchmarks de efectos de los sidecars proceden del autor y no están verificados de forma independiente; se desconoce el impacto de los guardrails en tareas fuera de los conjuntos de evaluación citados.
- No hay información sobre idiomas soportados, sesgos, contexto máximo ni riesgo de alucinación del modelo base.
- Al desactivar o activar guardrails a mitad de conversación, la card afirma 100% de reutilización de caché KV, pero no se documenta el comportamiento bajo cargas concurrentes altas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kyonjova/DeepSeek-V4.1-Flash-1214-Apsis-FLARE
- Rama `gb10`: https://huggingface.co/kyonjova/DeepSeek-V4.1-Flash-1214-Apsis-FLARE/tree/gb10
- Model card de la rama `gb10`: https://huggingface.co/kyonjova/DeepSeek-V4.1-Flash-1214-Apsis-FLARE/blob/gb10/README.md
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Sidecar Cobalt v2.1 (JMNI-Labs): https://huggingface.co/JMNI-Labs/DeepSeek-V4.1-Flash-1214-Cobalt-FLARE
- Runtime Flare: https://github.com/NVIDIA/hyperflare-inference
- Recetas de inferencia: https://github.com/local-inference-lab/hyperflare-recipes
