# keptn/qwen4-35b-a3b-ktq

## Resumen

`keptn/qwen4-35b-a3b-ktq` es un conjunto de contenedores cuantizados de precisión mixta KTQ-v1 (Knapsack Trellis Quant, formato EXL3-V3 `mad`) construidos sobre el modelo base `Qwen/Qwen4-35B-A3B`, un transformer MoE multimodal de Qwen. El autor, keptn, publica 15 variantes en formato `.rad` pensadas específicamente para el runtime Radiance (2.9.0+) con el plugin out-of-tree `radiance-ktq` (ktq-2.9.0-r0.6.11+), orientadas a GPUs AMD ROCm/RDNA4 (Radeon R9700).

El interés principal del repositorio no es un modelo nuevo, sino una familia de recetas de cuantización con asignación Knapsack DP por capa (`down_proj > gate_up` asimétrico) que preservan las torres multimodales (visión y vídeo) en BF16 completo e incluyen decodificación especulativa empaquetada, ya sea la cabeza MTP nativa `1207` de Alibaba (`k=6`) o el drafter `DBlaze-FT-Qwen4-35B-A3B` (`n=7`). Las variantes cubren desde un perfil de 29,92 GiB para una GPU de 24 GB hasta un perfil casi lossless de 69,32 GiB con tronco y PLE en BF16.

Es relevante ahora porque demuestra cuantización de un MoE multimodal de 35B con pérdidas de precisión muy bajas (hasta -0,10 pp de Top-1 frente a BF16) y throughputs de decodificación de 198-404,5 t/s en hardware RDNA4 de consumo, con soporte de contexto de hasta 1M tokens en configuraciones TP2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (tronco Qwen4-35B-A3B; incluye GDN recurrente y torres de visión y vídeo) |
| Parametros totales | 35B (según nombre del modelo base; desglose exacto no disponible) |
| Parametros activos | A3B (aproximadamente 3B activos, según nomenclatura del modelo base) |
| Longitud de contexto | Hasta 256k en 1x 32 GB con `vision-tower-placement: ram`; hasta 1M en TP2 (según config de ejemplo) |
| Tipos de cuantizacion | KTQ-v1 (Knapsack Trellis Quant, EXL3-V3 `mad`), precisión mixta; PLE en `i8`, 4-bit o BF16 según variante; estado GDN en `f16` opcional; KV en `i8` |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedores `.rad` (Radiance), no safetensors/GGUF |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de Qwen con 35B de parámetros totales y aproximadamente 3B activos, que integra torres de visión y vídeo (la torre de visión ocupa 852 MiB en BF16) y un estado recurrente GDN (Gated Delta Network) en el tronco. Los contenedores KTQ-v1 aplican una asignación Knapsack DP de precisión mixta por capa sobre el tronco, con presupuestos de bits por cohorte (`m365`, `m464`, `m575`, `m650`) y asimetría por capa (`down_proj > gate_up`). El PLE (embeddings posicionales o de capa, según nomenclatura del autor) se cuantiza a `i8` por fila en la mayoría de variantes, con opciones de 4-bit o BF16.

No se proporcionan datos de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) en la información disponible. La innovación técnica del repositorio está en la cuantización y el despliegue: decodificación especulativa empaquetada (cabeza MTP nativa `1207` con `k=6` o drafter `DBlaze-FT` con `n=7`), flags de serving con coste KLD cero (`prefill-span: 2`, `embedding-placement: vram`, `vision-tower-placement: ram`) y flags opcionales de máximo rendimiento (`RADIANCE_HC_QUANT_E4M3=1`, `state-cache-dtype: f16`, `tp-wire: wht6`). Todos los contenedores pasaron auditoría binaria de planos (`output`, `embd`, `ple`, `vision`, `spec`) y gates de release con rol de sistema, thinking on/off, tool calling, recuperación de aguja a 34,5k en 10/50/90% y paridad con drafter ON/OFF.

## Capacidades

- Generación de texto y razonamiento con modo thinking activable y desactivable.
- Soporte de tool calling / function calling (verificado en los gates de release).
- Capacidades multimodales: visión de imagen y vídeo multi-frame con torres BF16 completas.
- Decodificación especulativa integrada (MTP nativo o DFlash2) para acelerar la inferencia.
- Contexto largo verificado: recuperación de aguja a 34,5k tokens en 10/50/90%; configuraciones de hasta 256k en una GPU de 32 GB y 1M en TP2.
- Capacidades multilingües: no disponible (idiomas no declarados en la model card).
- Compatibilidad con rol de sistema y agentes multi-paso (verificado en gates de release).

## Casos de uso

- Asistente multimodal en estación de trabajo con una Radeon R9700 de 32 GB: el perfil `m575-bf16lite` con `vision-tower-placement: ram` libera 852 MiB de VRAM y permite 256k de contexto, adecuado para analizar documentos extensos con imágenes en local.
- Atención al cliente automatizada con tool calling: el modelo soporta function calling y rol de sistema, y con la cabeza MTP nativa mantiene buen throughput en concurrencia (`c=2..8`, hasta 404,5 t/s combinados en TP2), lo que permite servir varias conversaciones simultáneas.
- Análisis de vídeo en pipelines de inspección: las torres de visión y vídeo se mantienen en BF16, de modo que la cuantización del tronco no degrada la entrada visual; útil para resumir clips o extraer eventos en flujos multi-frame.
- Generación de código y edición de ficheros en IDE local: la variante `-dflash2.rad` con el drafter `DBlaze-FT` alcanza el pico de velocidad en un solo stream (376,3 t/s combinados en `m464` TP2 a 300 W) y rinde bien en razonamiento, resumen y edición de archivos.
- Recuperación aumentada con contexto largo: con 1M de contexto en TP2 y KV en `i8`, se pueden pasar corpus completos de documentación o repositorios sin troceado agresivo.
- Despliegue en clúster pequeño de 2x 32 GB: el perfil `m650-bf16lite-i8ple` ofrece 95,48% de Top-1 frente a BF16 (KLD medio 0,01461) con 266,1 t/s en TP2, adecuado para servicios internos que exigen casi la precisión del modelo original.
- Evaluación de cuantizaciones en investigación: la escalera completa de 15 contenedores con métricas Top-1 y KLD sobre `eval160_v2` sirve para estudiar el compromiso precisión/memoria/velocidad en MoE multimodales.

## Benchmarks y rendimiento

| Variante | Tamano exacto | Top-1 vs BF16 (`eval160_v2`) | KLD medio | Decode (`b=1`) |
|---|---:|---:|---:|---:|
| `m365-w4nlple-mtp` | 29,92 GiB | 93,32% (-2,33 pp) | 0,03306 | 224,8 t/s (TP1, 230 W) |
| `m575-bf16lite-mtp` | 46,54 GiB | 95,38% (-0,27 pp) | 0,01540 | 198,0 t/s (TP1, `vis=ram`, 230 W) |
| `m650-bf16lite-i8ple-mtp` | 49,36 GiB | 95,48% (-0,17 pp) | 0,01461 | 266,1 t/s (TP2, 230 W) |
| `m650-bf16trunk-bf16ple-mtp` | 69,32 GiB | 95,55% (-0,10 pp) | 0,01412 | TP2 (64 GB+ RAM host) |

Datos adicionales de rendimiento reportados por el autor:

- `m464` TP2 a 300 W con flags `r0.6.12`: 404,5 t/s combinados en `-mtp` y 991,8 t/s a `c=8`; 378,5 t/s a 210 W.
- `-dflash2.rad` sobre `m464` TP2 a 300 W: 376,3 t/s combinados en `b=1` con flags por defecto.
- Flag `RADIANCE_HC_QUANT_E4M3=1`: +4-10% de velocidad de decodificación (389,2 -> 404,5 t/s) por +0,00078 nats de KLD (-0,12 pp Top-1).
- `state-cache-dtype: f16`: -17,4% en tiempo de actualización del estado recurrente GDN y la mitad de VRAM de estado (con pérdida frente a `f32`).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas anteriores son internas del autor sobre su propio conjunto `eval160_v2`.

## Requisitos de hardware

- VRAM mínima: 29,92 GiB en disco para el perfil `m365-w4nlple`, pensado para 1x 24 GB de VRAM más 16 GB de RAM de sistema.
- Perfil estándar para 1x 32 GB (Radeon R9700, TP1): `m575-bf16lite-mtp` de 46,54 GiB en disco, con torre de visión en RAM del host para desbloquear 256k de contexto.
- Perfil para 2x 32 GB (R9700 TP2): `m650-bf16lite-i8ple-mtp` de 49,36 GiB, con 266,1 t/s a 230 W.
- Perfil más preciso: `m650-bf16trunk-bf16ple-mtp` de 69,32 GiB, requiere 64 GB+ de RAM de host (unos 39,1 GiB para PLE y estáticos).
- Requisitos de RAM de host según variante: ~20,3 GiB para las variantes `i8ple` y ~39,1 GiB para la `bf16ple`.
- GPUs recomendadas: Radeon R9700 (RDNA4, ROCm) en TP1 o TP2 según el perfil. No se mencionan A100, H100 ni RTX 4090 en la información disponible; el stack está orientado a ROCm/RDNA4.
- Cabe en GPU de consumo: sí, en Radeon R9700 de 32 GB con los perfiles `m575` y `m650-bf16lite`; el perfil `m365` está pensado para 24 GB.
- Opciones de despliegue: runtime Radiance 2.9.0+ con plugin `radiance-ktq` (ktq-2.9.0-r0.6.11+); no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato `.rad` no es compatible con ellos según la información disponible.
- Throughput: 198-266 t/s en `b=1` según perfil; hasta 404,5 t/s combinados y 991,8 t/s a `c=8` en `m464` TP2 a 300 W con flags de máximo rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `keptn/qwen4-35b-a3b-ktq` (KTQ-v1) | 35B MoE (A3B) | Hasta 256k (TP1) / 1M (TP2) | 93,32-95,55% Top-1 vs BF16; 198-404,5 t/s | Apache-2.0 | Hugging Face (507 descargas) |
| `Qwen/Qwen4-35B-A3B` (BF16 original) | 35B MoE (A3B) | No disponible | Referencia (100% Top-1) | No disponible en esta ficha | Hugging Face |
| `nxtlvltech/DBlaze-FT-Qwen4-35B-A3B` (drafter) | No disponible | No disponible | Drafter especulativo `n=7` | No disponible | Hugging Face |

La comparativa se limita al modelo base y al drafter referenciados en la model card; no se dispone de datos de otros modelos cuantizados comparables en la información proporcionada.

## Limitaciones y advertencias

- El formato `.rad` solo es utilizable con el runtime Radiance y el plugin `radiance-ktq`; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- El stack está orientado a ROCm/RDNA4 (Radeon R9700); no se documenta compatibilidad con CUDA ni con GPUs NVIDIA.
- Las variantes más comprimidas pierden precisión de forma medible: `m365-w4nlple` cae 2,33 pp de Top-1 y multiplica por más de dos el KLD (0,03306 frente a 0,01412 del perfil BF16).
- Los flags de máximo rendimiento (`RADIANCE_HC_QUANT_E4M3=1`, `state-cache-dtype: f16`) introducen pérdida adicional de precisión y de estado recurrente.
- Los requisitos de RAM de host son elevados en los perfiles precisos (~39,1 GiB para `bf16ple`), lo que puede ser un cuello de botella en estaciones de trabajo.
- No se declaran idiomas soportados ni datos de sesgos o alucinación en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y el drafter tienen sus propias condiciones que deben verificarse por separado.
- El repositorio ocupa 1585,5 GB en total por albergar 15 contenedores; la descarga completa es inviable en la mayoría de entornos y conviene seleccionar un único fichero.
- Los benchmarks reportados son internos (`eval160_v2`) y no comparables directamente con MMLU, HumanEval o GSM8K.

## Enlaces

- Hugging Face: https://huggingface.co/keptn/qwen4-35b-a3b-ktq
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/nxtlvltech/DBlaze-FT-Qwen4-35B-A3B
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Plugin radiance-ktq: https://codeberg.org/keptn42/radiance-ktq
- Releases del plugin: https://codeberg.org/keptn42/radiance-ktq/releases
- Config TP2 lossless: https://codeberg.org/keptn42/radiance-ktq/src/branch/main/examples/qwen4-35b-a3b-tp2.yaml
- Config TP2 max-speed: https://codeberg.org/keptn42/radiance-ktq/src/branch/main/examples/qwen4-35b-a3b-tp2-fast.yaml
- Config TP1 32 GiB: https://codeberg.org/keptn42/radiance-ktq/src/branch/main/examples/qwen4-35b-a3b-tp1.yaml
