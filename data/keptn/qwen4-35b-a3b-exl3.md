# keptn/qwen4-35b-a3b-exl3

## Resumen

`keptn/qwen4-35b-a3b-exl3` es un repositorio de cuantizacion mixta en formato KTQ-v1 (Knapsack Trellis Quant, EXL3-V3 `mad`) del modelo `Qwen/Qwen4-35B-A3B`, publicado por el usuario keptn. No se trata de un modelo entrenado desde cero, sino de un conjunto de 15 contenedores cuantizados en precision mixta disenados para el runtime Radiance (2.9.0+) con el plugin out-of-tree `radiance-ktq`. El objetivo es hacer viable un modelo MoE multimodal de 35.000 millones de parametros totales en GPUs de consumo y de gama profesional con 24-32 GB de VRAM, manteniendo las torres multimodales (vision y video) en BF16 completo y anadiendo decodificacion especulativa mediante cabezas MTP nativas o un drafter DFlash2.

La relevancia practica del repositorio radica en que ofrece una escalera de calidad/tamano documentada con metricas concretas (`eval160_v2` Top-1 y KLD medio frente a BF16) y velocidades de decodificacion medidas en hardware AMD RDNA4 (R9700). El contenedor recomendado para una GPU de 24 GB ocupa 29,92 GiB y conserva un 93,32% de Top-1 respecto a BF16 con un KLD medio de 0,03306, mientras que las variantes de 32 GB o multi-GPU alcanzan el 95,38-95,55% de Top-1 con KLD de 0,014-0,015. El modelo base es un MoE multimodal con etiquetas think, tool calling y soporte de contexto largo (hasta 256k en configuraciones TP1 y 1M en TP2), bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (transformer con mezcla de expertos, torres de vision y video, cabeza MTP nativa y drafter DFlash2 opcional) |
| Parametros totales | 35B (segun el nombre del modelo base `Qwen4-35B-A3B`) |
| Parametros activos | A3B (aproximadamente 3B activos, segun nomenclatura del modelo base) |
| Longitud de contexto | Hasta 256k en TP1 con `vision-tower-placement: ram`; hasta 1M en TP2 (configuracion lossless por defecto) |
| Tipos de cuantizacion | KTQ-v1 (Knapsack Trellis Quant, EXL3-V3 `mad`), precision mixta por capa con asignacion Knapsack DP `c1-blend50`; trunk en BF16, `bf16lite` o cuantizado; PLE en BF16, `i8` o 4 bits; KV en i8 |
| Idiomas soportados | No disponible (la model card no detalla la lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedores `.rad` (formato nativo de Radiance), 15 ficheros entre 29,92 GiB y 69,32 GiB |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen4-35B-A3B` es un transformer con arquitectura de mezcla de expertos (MoE) de 35B parametros totales y aproximadamente 3B activos, con capacidad multimodal que incluye torres de vision y video. El repositorio de keptn no entrena el modelo: aplica cuantizacion de precision mixta KTQ-v1 sobre los pesos del modelo base. La asignacion de bits por capa se realiza mediante programacion dinamica tipo Knapsack (`c1-blend50`), con reparto asimetrico por capa (`down_proj > gate_up`) y tratamiento diferenciado del trunk y de las capas PLE (per-layer embeddings), que pueden quedar en BF16, `i8` por fila o 4 bits segun la variante.

Las torres multimodales de vision y video se mantienen siempre en BF16 completo (la torre de vision ocupa 852 MiB), lo que preserva la calidad de las entradas visuales. El repositorio incluye dos familias de decodificacion especulativa: la cabeza MTP nativa `1207` de Alibaba con `k=6` (ficheros `-mtp.rad`) y el drafter `nxtlvltech/DBlaze-FT-Qwen4-35B-A3B` con `n=7` (ficheros `-dflash2.rad`), este ultimo verificado con `--reuse` sobre pesos objetivo identicos bit a bit. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si el modelo base empleo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento activable y desactivable (etiquetas think), validado en las pruebas de release del plugin.
- Soporte de tool calling y function calling, verificado en los release gates de `ktq-2.9.0-r0.6.11`.
- Capacidad multimodal: comprension de imagen y video multi-fotograma con torres de vision y video en BF16.
- Procesamiento de contexto largo: recuperacion tipo needle de 34,5k tokens al 10%, 50% y 90% de profundidad; contexto configurable hasta 256k en una sola GPU de 32 GB y hasta 1M en TP2.
- Decodificacion especulativa integrada: cabeza MTP nativa (`k=6`) o drafter DFlash2 (`n=7`), con paridad verificada entre drafter activado y desactivado.
- Capacidades multilingues: no disponible (no se detalla la lista de idiomas).
- Aplicaciones de agente y razonamiento multi-paso: la model card menciona buen comportamiento en razonamiento, resumen y edicion de ficheros con el drafter DFlash2.

## Casos de uso

- Despliegue local de un MoE multimodal en una GPU de 24 GB: el contenedor `m365-w4nlple-mtp.rad` de 29,92 GiB permite ejecutar el modelo en una unica GPU de 24 GB con 16 GB de RAM de sistema a 224,8 t/s en decodificacion (TP1, 230 W), manteniendo el 93,32% de Top-1 frente a BF16. Es adecuado para prototipado y uso personal con presupuesto de VRAM ajustado.
- Servicio de inferencia en una R9700 de 32 GB: el contenedor `m575-bf16lite-mtp.rad` de 46,54 GiB con `vision-tower-placement: ram` libera 852 MiB de VRAM y permite contexto de 256k en una sola tarjeta, a 198,0 t/s en decodificacion con el 95,38% de Top-1. Util para asistentes con documentos largos e imagenes.
- Atencion al cliente automatizada multi-turno: el contexto de 256k-1M y el soporte de tool calling permiten gestionar conversaciones largas con historial extenso y llamadas a sistemas externos (consultas de pedidos, tickets, bases de conocimiento) sin truncar el contexto.
- Analisis de video y documentos visuales: las torres de vision y video en BF16 preservan la calidad de la entrada visual, lo que permite resumir videos multi-fotograma, extraer informacion de capturas o procesar documentos escaneados en pipelines de extraccion.
- Agente de edicion de codigo y ficheros: la model card destaca el rendimiento del drafter DFlash2 en edicion de ficheros y razonamiento; con tool calling y contexto largo se puede integrar en un bucle de agente que lee, modifica y valida ficheros en un repositorio.
- Generacion asistida en produccion con throughput alto: en TP2 (2x R9700) con los flags turbo (`RADIANCE_HC_QUANT_E4M3=1`, `state-cache-dtype: f16`, `tp-wire: wht6`) se alcanzan 404,5 t/s combinados a 300 W y 378,5 t/s a 210 W, adecuado para servir a varios usuarios concurrentes (`c=2..8`, hasta 991,8 t/s a `c=8` en `m464` TP2).
- Recuperacion de informacion en contexto largo (RAG): la validacion de needle retrieval a 34,5k tokens en el 10/50/90% de profundidad respalda su uso en pipelines RAG con pasajes largos y multiples documentos concatenados.

## Benchmarks y rendimiento

Los datos publicados en la model card son metricas de fidelidad frente a BF16 (`eval160_v2`) y velocidades de decodificacion en hardware AMD RDNA4 (R9700), no benchmarks academicos estandar.

| Contenedor | Tamano exacto | Top-1 vs BF16 (`eval160_v2`) | KLD medio (`eval160_v2`) | Decodificacion (`b=1`) |
|---|---:|---:|---:|---:|
| `m365-w4nlple-mtp.rad` | 29,92 GiB | 93,32% (-2,33 pp) | 0,03306 | 224,8 t/s (TP1, 230 W) |
| `m575-bf16lite-mtp.rad` | 46,54 GiB | 95,38% (-0,27 pp) | 0,01540 | 198,0 t/s (TP1, `vis=ram`, 230 W) |
| `m650-bf16lite-i8ple-mtp.rad` | 49,36 GiB | 95,48% (-0,17 pp) | 0,01461 | 266,1 t/s (TP2, 230 W) |
| `m650-bf16trunk-bf16ple-mtp.rad` | 69,32 GiB | 95,55% (-0,10 pp) | 0,01412 | TP2 (64 GB+ RAM host) |

Rendimiento agregado en TP2 (`m464-mtp`, 2x R9700): hasta 404,5 t/s combinados a 300 W y 378,5 t/s a 210 W con flags turbo; hasta 991,8 t/s a `c=8` con flags ajustados de `r0.6.12`. La variante `-dflash2.rad` alcanza 376,3 t/s combinados en `m464` TP2 a 300 W con flags por defecto. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: desde 29,92 GiB (variante `m365-w4nlple`) hasta 69,32 GiB (variante `m650-bf16trunk-bf16ple`), segun contenedor y configuracion de TP.
- GPU recomendadas: AMD Radeon R9700 (32 GB, RDNA4) en TP1 o TP2; el repositorio esta orientado a ROCm/RDNA4 y no menciona GPUs NVIDIA.
- Cabe en GPU de consumo: la variante `m365-w4nlple-mtp.rad` de 29,92 GiB cabe en una GPU de 24 GB con 16 GB de RAM de sistema. Las variantes de 46-49 GiB requieren 32 GB (TP1) o 2x 32 GB (TP2).
- RAM de sistema: entre ~20,3 GiB (PLE `i8`) y ~39,1 GiB (PLE BF16) para PLE y datos estaticos, segun variante.
- Opciones de despliegue: runtime Radiance 2.9.0+ con plugin `radiance-ktq` (`ktq-2.9.0-r0.6.11+`), configuraciones de ejemplo TP1 y TP2 publicadas en el repositorio del plugin; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 224,8 t/s (TP1, 230 W, `m365`), 198,0 t/s (TP1, `vis=ram`, `m575`), 266,1 t/s (TP2, 230 W, `m650`), hasta 404,5 t/s combinados en TP2 con flags turbo a 300 W y 991,8 t/s a `c=8`.
- Flags recomendados: `prefill-span: 2` (+3-4% prefill, sin coste KLD), `embedding-placement: vram` en TP2 (-14,5% latencia de lookup), `vision-tower-placement: ram` en TP1 de 32 GB, `weight-prefetch: auto`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `keptn/qwen4-35b-a3b-exl3` (este repo) | 35B totales / ~3B activos (MoE) | 256k (TP1) - 1M (TP2) | 93,3-95,6% Top-1 vs BF16; 198-404 t/s | Apache 2.0 | Hugging Face, runtime Radiance |
| `Qwen/Qwen4-35B-A3B` (modelo base) | 35B totales / ~3B activos (MoE) | No disponible en la informacion | Referencia BF16 (100% Top-1) | Apache 2.0 | Hugging Face |
| `nxtlvltech/DBlaze-FT-Qwen4-35B-A3B` (drafter) | No disponible | No disponible | Drafter especulativo `n=7`; 376,3 t/s combinados en `m464` TP2 | No disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La variante de 24 GB (`m365-w4nlple`) pierde 2,33 puntos porcentuales de Top-1 y tiene un KLD medio de 0,03306, casi el doble que las variantes de 32 GB o mas; no es adecuada para tareas que exijan maxima fidelidad.
- El repositorio esta orientado exclusivamente a ROCm/RDNA4 y al runtime Radiance con plugin out-of-tree; no hay soporte documentado para vLLM, llama.cpp, Ollama, TGI ni GPUs NVIDIA.
- El tamano del repositorio es de 1585,5 GB, lo que implica un coste de almacenamiento y descarga muy elevado; conviene descargar solo el contenedor necesario.
- Las metricas de calidad son relativas al BF16 del modelo base en `eval160_v2`, no benchmarks academicos estandar; no hay datos de MMLU, HumanEval o GSM8K.
- Los flags turbo (`RADIANCE_HC_QUANT_E4M3=1`, `state-cache-dtype: f16`) introducen perdida de precision: +0,00078 nats de KLD y -0,12 pp de Top-1 en `eval160_v2`, y el estado en `f16` es lossy frente a `f32`.
- No se detalla la lista de idiomas soportados ni el comportamiento multilingue del modelo base.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; deben evaluarse antes de uso en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el drafter tienen sus propias condiciones que deben verificarse por separado.
- El contexto de 1M solo es alcanzable en TP2; en TP1 de 32 GB el maximo documentado es 256k y requiere mover la torre de vision a RAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/keptn/qwen4-35b-a3b-exl3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/nxtlvltech/DBlaze-FT-Qwen4-35B-A3B
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Plugin radiance-ktq: https://codeberg.org/keptn42/radiance-ktq
- Releases del plugin: https://codeberg.org/keptn42/radiance-ktq/releases
- Config TP2 lossless: https://codeberg.org/keptn42/radiance-ktq/src/branch/main/examples/qwen4-35b-a3b-tp2.yaml
- Config TP2 max-speed: https://codeberg.org/keptn42/radiance-ktq/src/branch/main/examples/qwen4-35b-a3b-tp2-fast.yaml
- Config TP1 32 GiB: https://codeberg.org/keptn42/radiance-ktq/src/branch/main/examples/qwen4-35b-a3b-tp1.yaml
