# 0xroyce/Cyber-Tiel-Coder-35B-A3B-MTPLX-Head4-FastGDN

## Resumen

Cyber-Tiel-Coder-35B-A3B-MTPLX-Head4-FastGDN es un repack optimizado para Apple Silicon del modelo peculiar-ragdoll/Cyber-Tiel-Coder-35B-A3B-MLX-oQ4e-MTP, un modelo de arquitectura Qwen3_5Moe orientado a generación de código y ciberseguridad. El autor del repack es 0xroyce, que aplica una serie de optimizaciones de cuantización, kernels Metal personalizados y decodificación especulativa (MTP) para maximizar el rendimiento en Macs con memoria unificada de 36 GB.

El modelo base tiene 34.660.610.688 parámetros totales (35,95B según la model card) con 3B activos, al ser un MoE con 256 expertos y top_k=8. La arquitectura combina 30 capas O(1) Gated DeltaNet con 10 capas de atención completa, lo que reduce drásticamente el crecimiento de la caché KV en sesiones largas. Está pensado para sesiones de agente tipo Claude Code de 15K a 24K tokens, con una ventana de contexto configurada de 24.576 tokens.

La relevancia de este pack radica en sus cifras de rendimiento medidas: 103-118 tok/s de decodificación en un M3 Max de 30 núcleos GPU, con 18,7 GiB de RAM cargada. El autor corrige un bug de doble desplazamiento de normas en el trunk del modelo upstream que colapsaba la aceptación de MTP al 6,25%, y lo eleva al 97,5%. Todo el trabajo se publica bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5Moe (MoE híbrida: 30 capas Gated DeltaNet + 10 capas full-attention) |
| Parametros totales | 34.660.610.688 (35,95B) |
| Parametros activos | 3B (256 expertos, top_k=8) |
| Longitud de contexto | 24.576 tokens (configurada en el serve de referencia) |
| Tipos de cuantizacion | 4-bit MSE gs=64 en lm_head/embed_tokens y proyecciones GDN/atención; 8-bit en 246 módulos sensibles; expertos switch_mlp en 4-bit gs=64 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, 4-bit) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de tipo Qwen3_5Moe con 40 capas en total: 30 capas de Gated DeltaNet (atención lineal con coste O(1) por token) y 10 capas de atención completa. Los 256 expertos enrutados usan top_k=8, con 42 tensores MTP nativos para decodificación especulativa. Esta combinación híbrida hace que el crecimiento de la caché KV sea de solo 22,5 KB/token, ya que 30 de las 40 capas no almacenan KV cache tradicional.

No se dispone de información sobre el dataset de entrenamiento, número de tokens, composición ni si hubo RLHF/DPO en la información proporcionada. El pack de 0xroyce no reentrena el modelo: aplica optimizaciones de inferencia sobre el checkpoint de peculiar-ragdoll. Entre las innovaciones técnicas destacan la corrección del bug de doble desplazamiento de normas del trunk (que movía 42 tensores mtp.* a un sidecar mtp.safetensors), la cuantización selectiva 4-bit MSE con gs=64, la poda del draft head FR-Spec 64K, el prefill GDN bloqueado-secuencial y un kernel Metal propio de fusión Whole-MoE v7 aplicado a 41/41 bloques sin coste adicional de RAM.

## Capacidades

- Generación de texto y código en flujos conversacionales y de agente.
- Especialización declarada en ciberseguridad y coding (tags cybersecurity y coding).
- Decodificación especulativa MTP nativa con profundidad 2 y aceptación medida del 86,4% / 56,1% por paso.
- Integración con Claude Code como backend local vía servidor compatible.
- Soporte de sesiones multi-turno largas (15K-24K tokens) con prefix caching.
- Capacidad de tool calling y agentes: no confirmada explícitamente en la información disponible.
- Capacidades multilingües: no disponible.
- Capacidades de visión: los pesos vision_tower.* fueron eliminados del pack, por lo que la entrada es solo texto.

## Casos de uso

- Sesiones de Claude Code en local: el pack está ajustado para cargas de 15K-24K tokens con TTFT en caliente de 1,08-1,96 s y decodificación de 71-86 tok/s en código nuevo, lo que permite usar un agente de código sin conexión a APIs externas.
- Asistencia a auditorías de ciberseguridad: dado su entrenamiento orientado a cybersecurity, puede revisar fragmentos de código, explicar vulnerabilidades y proponer mitigaciones en un flujo conversacional local.
- Generación de código en Mac de 36 GB: con 18,7 GiB cargados y 118 tok/s en codegen directo, es viable para autocompletado y generación de funciones en el IDE sin GPU dedicada.
- Prototipado de agentes multi-paso: la ventana de 24K tokens y el bajo crecimiento de KV permiten mantener historiales largos de herramientas y resultados sin reventar la memoria.
- Evaluación de modelos MoE en Apple Silicon: sirve como banco de pruebas reproducible con benchmarks públicos del autor (warmup, short, 1.8K, 6.8K, TTFT frío/caliente).
- Despliegue de servidor OpenAI-compatible local: el script serve-cyber-tiel.sh expone un endpoint en el puerto 8000 que clientes tipo Claude Code pueden consumir.
- Investigación sobre decodificación especulativa: los tensores MTP y la configuración FR-Spec permiten estudiar la aceptación de draft tokens y el trade-off latencia/throughput.

## Benchmarks y rendimiento

Datos medidos por el autor en Apple M3 Max, GPU de 30 núcleos, 36 GB de memoria unificada, powermode 2, suite quick con 2 repeticiones, depth=2 y caché SSD desactivada.

| Configuración | RAM cargada | Warmup (32t) | Short (220t) | Contexto 1.8K | Prefijo compartido | Decode 6.8K | TTFT 6.8K frío/caliente |
|---|---:|---:|---:|---:|---:|---:|---:|
| Upstream oQ4e stock | 20,6 GiB | — | 86,28 tok/s | 96,19 tok/s | 84,16 tok/s | 78,69 tok/s | 6,44 s / 29 ms |
| + Head4 | 20,1 GiB | 98,2 tok/s | 87,37 tok/s | 90,56 tok/s | 93,10 tok/s | 82,53 tok/s | 6,36 s / 28 ms |
| + FR-Spec 64K + Blocked GDN | 20,1 GiB | 101,7 tok/s | 91,63 tok/s | 96,78 tok/s | 98,06 tok/s | 91,39 tok/s | 6,17 s / 28 ms |
| + Metal Whole-MoE v7 | 20,1 GiB | 108,0 tok/s | 89,36 tok/s | 104,18 tok/s | 102,06 tok/s | 95,02 tok/s | 6,18 s / 28 ms |
| Este pack | 18,7 GiB | 114,8 tok/s | 104,53 tok/s | 110,69 tok/s | 108,60 tok/s | 102,97 tok/s | 5,96 s / 11 ms |

Datos adicionales del autor: 118,04 tok/s en codegen Python directo con mtplx chat (verify 16,33 ms, draft/step 2,14 ms); en carga Claude Code de 16K-22K tokens, TTFT frío de 18,9 s a 16,5K tokens (873 tok/s de prefill) y TTFT caliente de 1,08-1,96 s con prefix cache. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM unificada: 18,7 GiB cargados en el pack completo; el upstream stock requiere 20,6 GiB. El repo ocupa 26,9 GB en disco.
- Hardware objetivo: Macs Apple Silicon con 36 GB de memoria unificada (probado en M3 Max, GPU de 30 núcleos).
- En Macs de 36 GB con aplicaciones pesadas abiertas, el autor recomienda pasar --allow-swap para evitar errores HTTP 507 cuando la RAM libre baja de 3 GiB.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas; el formato es MLX y los kernels son Metal, por lo que no hay ruta de despliegue CUDA documentada.
- Despliegue: mtplx (>=2.13.3) en modo serve con --generation-mode mtp, o el repositorio Inkling-2-Mini-Cyber-Optimisation con serve-cyber-tiel.sh. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput y latencia: 103-118 tok/s de decode; prefill de 873 tok/s en frío a 16,5K tokens y 1.139 tok/s en el benchmark de 6,8K; TTFT caliente de 11 ms con prefijo cacheado.
- Verificar que macOS no esté en Low Power Mode (pmset -g debe mostrar powermode 0 o 2).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cyber-Tiel-Coder-35B-A3B-MTPLX-Head4-FastGDN (este) | 35,95B totales / 3B activos | 24.576 | 103-118 tok/s en M3 Max 36 GB | MIT | Hugging Face, MLX |
| peculiar-ragdoll/Cyber-Tiel-Coder-35B-A3B-MLX-oQ4e-MTP (upstream) | 35,95B totales / 3B activos | no disponible | 78-96 tok/s en M3 Max 36 GB | MIT | Hugging Face, MLX |
| Qwen3_5Moe de referencia | 35,95B totales / 3B activos | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo upstream y a la arquitectura base, ya que no se han proporcionado datos de benchmarks de modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- El pack elimina los pesos vision_tower.*, por lo que no admite entrada de imágenes.
- Solo funciona en Apple Silicon con MLX y kernels Metal; no hay soporte CUDA ni ruta documentada para GPU NVIDIA.
- El contexto máximo probado es de 24.576 tokens; superarlo no está validado en la información disponible.
- El modelo upstream presentaba un bug de doble desplazamiento de normas que corrompía salidas y hundía la aceptación MTP al 6,25%; usar el upstream sin la corrección del sidecar mtp.safetensors produce resultados degradados.
- En Macs de 36 GB con poca RAM libre puede devolver HTTP 507 si no se activa --allow-swap.
- No se han publicado evaluaciones de sesgos, alucinación ni calidad en benchmarks estándar; el rendimiento reportado es exclusivamente de velocidad.
- Los idiomas soportados no están documentados.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo en producción.
- El repositorio tiene 100 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es mínima.

## Enlaces

- Hugging Face: https://huggingface.co/0xroyce/Cyber-Tiel-Coder-35B-A3B-MTPLX-Head4-FastGDN
- Modelo base: https://huggingface.co/peculiar-ragdoll/Cyber-Tiel-Coder-35B-A3B-MLX-oQ4e-MTP
- Repositorio de optimización y benchmarks: https://github.com/0xroyce/Inkling-2-Mini-Cyber-Optimisation
- Script de benchmark: https://github.com/0xroyce/Inkling-2-Mini-Cyber-Optimisation/blob/main/benchmarks/bench_api.py
- Perfil del autor: https://github.com/0xroyce
