# karwin7664/Qwen4-35B-A3B-KO-DMTP-v3

## Resumen

Qwen4-35B-A3B-KO-DMTP-v3 es un borrador (drafter) especulativo bilingüe coreano-inglés destilado a medida por karwin7664 para acelerar la inferencia de Qwen4-35B-A3B sobre la pila de ejecución VoltaXceed. En lugar de ser un modelo conversacional autónomo, es una red auxiliar de 5 capas y 770 MiB construida mediante una variante propia de MTP (multi-token prediction) denominada DMTP: Diffusion-MTP. El objetivo es predecir en paralelo los tokens futuros T2..T7 a partir de una condición T1 generada por la cabeza MTP nativa del modelo objetivo.

La relevancia técnica está en cómo reduce los cuellos de botella de VRAM y compute en GPUs Volta (V100), donde ejecutar un prefill y decodificación de 35B MoE con decodificación especulativa tradicional no es viable. El modelo reutiliza el estado oculto post-norm de la cabeza MTP del modelo objetivo (la denominada condición T1) y lo fusiona con la embedding de T1 mediante un `mtp_prefix_conditioner`, usando 5 capas bidireccionales con taps en las capas 20, 24, 28, 32 y 36 del objetivo y un `CandidateSelector` de dos etapas para elegir entre 248K candidatos los 16 mejores.

El repositorio es pequeño (0,8 GB), de licencia Apache 2.0, con 552 descargas y actualizado el 30 de diciembre de 2026. La versión DMTP-v4, redistilada, ya está disponible en el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional de 5 capas (diffusion-MTP drafter), condicionado por T1, con taps en capas [20, 24, 28, 32, 36] del modelo objetivo (`tap_mode = attn_mix`) |
| Parametros totales | 403.551.488 (metadatos del Hub; ~403,6 M) |
| Parametros activos | No aplica (no es MoE; el objetivo Qwen4-35B-A3B sí lo es) |
| Longitud de contexto | `sliding_window = 2048` (ventana de atención configurada) |
| Tipos de cuantizacion | No disponible en la información proporcionada (`FITQ-5.1bpw` y `KO-Q8_0` asociados a la versión base sobre la que se redistiló) |
| Idiomas soportados | Coreano (ko) e inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, repo de 0,8 GB) |

Configuración declarada del borrador: `H = 2048`, `intermediate = 6144`, 16 cabezas de atención, `block_size = 8`, longitud máxima de borrador T7. Flag para prefill en chunks con Tensor Cores: `VX_DFLASH2_S4_PREFILL=1`.

## Arquitectura y entrenamiento

El modelo es un drafter de decodificación especulativa construido sobre la idea de multi-token prediction (MTP). Durante la decodificación, el objetivo Qwen4-35B-A3B ejecuta su cabeza MTP embebida de 1 capa (`--drafter @embedded`) y produce una predicción T1; el estado oculto post-norm de esa cabeza (`h_MTP`) se transmite asíncronamente a la V100 auxiliar vía `VX_DMTP_P2P` y se fusiona con la embedding de T1 en el `mtp_prefix_conditioner`. A partir de esa condición, el borrador predice T2..T7 en paralelo en una única pasada bidireccional de 5 capas, con un `CandidateSelector` de dos etapas que filtra 248K candidatos hasta los 16 mejores.

Los taps de atención se extraen de las capas 20, 24, 28, 32 y 36 del modelo objetivo (`tap_mode = attn_mix`), detectados automáticamente por VoltaXceed cuando `H == 2048`. La integración usa el modelo de coste por bucket de CUDA graphs calibrado para Qwen4 (`6.65 / 7.55 / 10.20 / 13.90 ms`), `dmtp_min_t1_p = 0.45` y `dmtp_batch_min_cap = 3`, lo que permite el acceso por lotes a DMTP-v3 con hasta N = 4 peticiones concurrentes a R = 16.

No se detalla en la información proporcionada el volumen de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon fases de RLHF o DPO. La información menciona que DMTP-v3 se destiló a partir de una versión base (referencia a `KO-LoRA m=0.15` y a la MTP oficial del 7 de diciembre, `e45bb95`, para los GGUFs `VX-Qwen4-35B-A3B-KO-FITQ-*` / `KO-Q8_0`, que son la base redistilada en v4).

## Capacidades

- Generación especulativa de tokens T2..T7 en paralelo (borrador de 7 tokens por paso) condicionado por la predicción T1 de la cabeza MTP del objetivo.
- Integración nativa con VoltaXceed (`--drafter`) y el ecosistema CUDAXceed para GPUs NVIDIA `sm_61..sm_121a`.
- Prefill en chunks con Tensor Cores mediante `VX_DFLASH2_S4_PREFILL=1`.
- Selección de candidatos con `CandidateSelector` de dos etapas (248K → top-16), reduciendo el coste de verificación.
- Soporte bilingüe coreano-inglés heredado del modelo base.
- Carga en lotes concurrentes: `dmtp_batch_min_cap = 3` permite N = 4 peticiones simultáneas a R = 16.
- No es un modelo de propósito general: no es un chat ni tiene tool calling propio; su función es acelerar la decodificación de Qwen4-35B-A3B.

## Casos de uso

- Aceleración de decodificación en servidores con V100: el caso principal del modelo. Se despliega como borrador auxiliar en una V100 adicional y reduce la latencia de generación del objetivo Qwen4-35B-A3B al predecir 7 tokens por paso de verificación, lo que es relevante en entornos con GPU legacy donde la decodificación autoregresiva es el cuello de botella.
- Atender chat en coreano e inglés con una latencia interactiva: al soportar T2..T7 por paso y hasta 4 peticiones concurrentes, es adecuado para servicios de conversación bilingües que necesiten amortizar una sola GPU V100 añadida al servidor.
- Integración en pipelines de inferencia de VoltaXceed/CUDAXceed: al usar `--drafter @embedded` con la cabeza MTP oficial del objetivo, se puede combinar con `VX_DMTP_P2P` en arquitecturas de dos GPUs (una principal y una auxiliar).
- Benchmark y validación de decodificación especulativa: permite medir el impacto de DMTP frente a la decodificación sin drafter (referencia: `+13,27 tok/s` en la variante v4 sobre `FITQ-5.1bpw`, con el prompt de evaluación `chain7c0.5`).
- Servidores de investigación con GPUs Ampere/Hopper/Blackwell: el ecosistema CUDAXceed tiene forkos para `sm_70` (V100), `sm_75` (T4/2080 Ti), `sm_80/86` (A100/RTX 30), `sm_89` (RTX 40/L40S), `sm_90a` (H100/H200) y `sm_100a/103a/120a/121a` (Blackwell), por lo que el mismo drafter puede correr en esas plataformas.
- Evaluación comparativa de latencia en prefill: con `VX_DFLASH2_S4_PREFILL=1` es posible experimentar con el impacto de los taps `attn_mix` en el prefill en chunks, caso de uso real para ingenieros de rendimiento.

## Benchmarks y rendimiento

La model card menciona un único punto de medida asociado a la versión v4 (no a v3): `+13,27 tok/s` en la comprobación `chain7c0.5` respecto a la distribución anterior, con redistilación sobre `FITQ-5.1bpw` y la MTP oficial de diciembre (`e45bb95`). También se listan costes por bucket de CUDA graphs calibrados para Qwen4: `6,65 / 7,55 / 10,20 / 13,90 ms`. No hay MMlu, HumanEval, GSM8K ni otros estándares en la información disponible.

| Benchmark | Resultado | Referencia / modelo | Fuente |
|---|---|---|---|
| Aceleración de decodificación (chain7c0.5, v4) | +13,27 tok/s | Distribución v3 | Model card |
| Coste de bucket CUDA graph | 6,65 / 7,55 / 10,20 / 13,90 ms | Calibración por nivel de lote | Model card |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~0,8 GB para el drafter en safetensors; la GPU auxiliar deberá contener el drafter y su contexto (sliding window 2048, `block_size = 8`, 16 cabezas, H=2048).
- La referencia de ejecución es una V100 adicional en canal P2P (`VX_DMTP_P2P`), lo que sugiere despliegue en sistemas con 2× V100: una GPU principal para Qwen4-35B-A3B y otra para el drafter.
- GPUs recomendadas: V100/Titan V (`sm_70`) como objetivo nativo; también soportadas mediante los forkos CUDAXceed: T4/2080 Ti (`sm_75`), A100/RTX 30 (`sm_80/86`), RTX 40/L40S (`sm_89`), H100/H200 (`sm_90a`) y Blackwell (`sm_100a/103a/120a/121a`). RTX 4090 es compatible en `sm_89`.
- ¿Cabe en una GPU de consumo? El drafter en sí (~0,8 GB) cabe en cualquier GPU consumer, pero el modelo objetivo Qwen4-35B-A3B necesita un despliegue mayor; la arquitectura MoE del objetivo reduce el compute activo respecto a un dense de 35B.
- Despliegue: VoltaXceed (nativo), CUDAXceed (hub unificado), y los forkos TuringXceed, AmpereXceed, AdaXceed, HopperXceed y BlackwellXceed; también se ofrecen plantillas de 1 clic en Vast.ai y RunPod.
- Latencia / throughput: costes de bucket CUDA graph calibrados en 6,65 / 7,55 / 10,20 y 13,90 ms; ganancia de +13,27 tok/s en la variante v4 según la model card. No hay más datos de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-KO-DMTP-v3 | ~403,6 M (drafter) | 2048 (sliding window) | +13,27 tok/s (solo v4; v3 no reportada) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-KO-DMTP-v4 | No disponible | No disponible | +13,27 tok/s en `chain7c0.5` | Apache 2.0 (según etiqueta `apache-2.0`) | Hugging Face |
| Cabeza MTP embebida en Qwen4-35B-A3B | 1 capa (no especificada) | — | Base de la condición T1 | Según modelo base | Incluida en el modelo base |

No se dispone de información sobre borradores especulativos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Es un borrador, no un modelo de chat: no debe usarse de forma autónoma para generar respuestas finales; requiere Qwen4-35B-A3B y la pila VoltaXceed/CUDAXceed.
- La ventana de atención del drafter es de `sliding_window = 2048`; este es el límite de contexto del borrador, no del modelo objetivo.
- Solo coreano e inglés: no hay garantía de calidad en otros idiomas.
- El punto de referencia de rendimiento publicado (+13,27 tok/s) corresponde a la versión v4, no a v3; la model card recomienda usar v4 para los GGUFs oficiales del 7 de diciembre (`e45bb95`).
- Riesgo de alucinación: no aplica del mismo modo que a un modelo generativo; la verificación la realiza el modelo objetivo. Sin embargo, un drafter mal calibrado puede degradar el tiempo total si la tasa de aceptación cae.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las obligaciones de atribución en el repositorio.
- El modelo depende del ecosistema CUDAXceed y de sus forkos; en entornos con vLLM, llama.cpp u Ollama no hay integración declarada.
- Los parámetros de pesos (`403.551.488`) provienen de los metadatos del Hub y podrían no corresponder exactamente al recuento del safetensors si el drafter se distribuye en formato cuantizado.
- No se han detallado los datos de entrenamiento ni la composición del dataset de destilación, lo que limita la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v3
- Versión v4: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v4
- Repositorio principal CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Forks por arquitectura: https://github.com/wjsghk7664/VoltaXceed , https://github.com/wjsghk7664/TuringXceed , https://github.com/wjsghk7664/AmpereXceed , https://github.com/wjsghk7664/AdaXceed , https://github.com/wjsghk7664/HopperXceed , https://github.com/wjsghk7664/BlackwellXceed
- Simulador de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Plantilla de despliegue en la nube: https://github.com/wjsghk7664/cudaxceed-cloud
- Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd
- RunPod: https://runpod.io?ref=f5b5tjov
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
