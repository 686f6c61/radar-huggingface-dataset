# darioooooo0o/Mistral-5-Nano-Frank

## Resumen

Mistral-5-Nano-Frank es una reedición cuantizada del modelo `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un Mixture of Experts (MoE) híbrido de tipo Megatron con 95 000 millones de parámetros totales y 7 000 millones activos por token (95B-A7B). Lo publica el usuario `darioooooo0o` en Hugging Face bajo licencia Apache 2.0, y su propósito es ofrecer el checkpoint original en formato propietario `FRK1` con una escalera de cuantización orientada a VRAM, de modo que el modelo pueda residir por completo en tarjetas gráficas de 24, 32, 48 o 64 GB sin descargar capas a CPU.

La relevancia práctica está en el empaquetado: cuatro niveles (`nl/`, `compact/`, `q2/`, `q2-xs/`) que van de 5,03 bits por peso (63,01 GB) a 1,79 bits por peso (22,36 GB), transcodificados desde el checkpoint Megatron de 60 861 tensores en `MXFP4`/`MXFP8` usando menos de 62 GiB de RAM de host durante la conversión. El modelo conserva arquitectura MoE con atención dispersa, torre de visión de 30 capas y módulo MTP (multi-token prediction) de una capa.

La información pública no detalla idiomas soportados ni resultados de benchmarks, por lo que esas secciones se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE Megatron: 32 capas Gated DeltaProduct y 8 capas Sparse MQA/DSA con `fp8_indexer`, 28 expertos enrutados de 512, Top-10 con `shortcut_moe_pos1`, 4 FFN densas, residual ancho de 3 flujos |
| Parámetros totales | 95B (95 000 millones) |
| Parámetros activos | 7B (7 000 millones), según denominación 95B-A7B |
| Longitud de contexto | 64K por defecto (atención `bf16`); hasta 256K con `manifold_4b4b` (Max ManifoldKV) |
| Tipos de cuantización | `FRK1` en cuatro niveles: `nl` (5,03 bpw), `compact` (3,03 bpw), `q2` (2,06 bpw), `q2-xs` (1,79 bpw); base NVFP4 + FP8, `Mode-C 0x3600` en niveles inferiores |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `FRK1` (`model.frk1`, tensores apilados 3D); se sirve con `vLLM` (load-format `frank`), `xe-serve` y un loader `FrankModel` para `transformers` |

## Arquitectura y entrenamiento

El modelo base es un MoE híbrido de 95B-A7B combinando 32 capas Gated DeltaProduct con 8 capas de atención dispersa MQA/DSA provistas de `fp8_indexer`, y un residual de tres flujos. La parte MoE tiene 28 expertos enrutados de 512 unidades con selección Top-10 y el módulo `shortcut_moe_pos1`, más 4 capas FFN densas. Incluye una torre de visión de 30 capas y una capa MoE de predicción multi-token (MTP), lo que permite decodificación especulativa nativa.

El proceso de cuantización reconstruye el checkpoint Megatron de 60 861 tensores en `MXFP4`/`MXFP8` hacia tensores 3D `FRK1`, con un límite de 62 GiB de RAM de host. Los niveles `compact`, `q2` y `q2-xs` incorporan plegado de normas (`SVH`), protección de capas selectivas y cuantización de `embed_tokens` y de la torre de visión. No hay información pública sobre datos de entrenamiento, volumen de tokens, composición del dataset ni sobre etapas de RLHF o DPO: esos detalles pertenecen al modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, cuyo origin no está documentado en los datos disponibles.

## Capacidades

- Generación de texto con ventana de contexto de 64K por defecto y hasta 256K mediante `manifold_4b4b`.
- Razonamiento multi-paso gracias a la decodificación especulativa con MTP (una capa MoE dedicada a predecir más de un token por paso).
- Visión por imágenes mediante torre de 30 capas, sujeta a la cuantización del nivel elegido (los niveles `nl` y `q2-xs` en modo texto usan `--language-model-only` / `--no-vision`).
- Enrutamiento MoE de Top-10 entre 28 expertos, con caché de expertos en GPU y opciones de offload opcionales a CPU (`--moe-cpu-cold auto`).
- Soporte de cuantización `NVFP4` y `FP8` en el nivel de mayor calidad, manteniendo el `lm_head` con `Zipf-MCKP` nativo.
- Compatibilidad con endpoints: los tags incluyen `endpoints_compatible`, pensado para servir con `vLLM` (load-format `frank`) y `xe-serve` en GPUs Intel Arc.
- Tool calling / function calling: no está documentado en la model card, por lo que no puede confirmarse.
- Idiomas concretos: no disponible.

## Casos de uso

- Servicio de chat multiusuario en una única GPU de 24 GB: el nivel `q2-xs/` ocupa 22,36 GB de pesos y se sirve con `--language-model-only`, lo que permite atender texto sin offload a CPU con 64K de contexto y hasta 256K si se acepta `manifold_4b4b`.
- Despliegue en nodos con GPU de 48 GB (por ejemplo, A100 48 GB o L40S): el nivel `compact/` (37,88 GB) es la opción equilibrada entre calidad y cabida en VRAM; deja espacio para caché KV y atención de 64K.
- Investigación de calidad de cuantización: la propia escalera `nl`/`compact`/`q2`/`q2-xs` sirve como banco de pruebas para medir la degradación de exactitud a distintas densidades de bits por peso.
- Evaluación de aceleración por MTP: la capa MoE de predicción multi-token permite medir el impacto real de la decodificación especulativa en pipelines de generación.
- Prototipado de servidores en GPUs Intel Arc con `xe-serve`: el soporte `xe-serve` y los niveles `q2`/`q2-xs` permiten montar un servidor local con 32 GB o 24 GB de VRAM usando sólo pesos en VRAM.
- Despliegue en GPUs de 16 GB o 12 GB mediante offload híbrido: la card propone `q2-xs/` con `--expert-vram-slots 307` (16 GB) o `179` (12 GB) y `--moe-cpu-cold auto`, lo que permite servir el modelo a costa de latencia y memoria de host.
- Investigación sobre modularidad de MoE: los 28 expertos enrutados con Top-10 y el residual de tres flujos permiten analizar patrones de enrutamiento y modos de cuantización por experto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La única información de rendimiento disponible en la model card es de tipo memoria: los cuatro niveles ocupan 63,01 GB (`nl`), 37,88 GB (`compact`), 25,84 GB (`q2`) y 22,36 GB (`q2-xs`), y los regímenes esperados son `marlin_100pct`, `compact_mode_c` y `q2_mode_c`. No hay cifras de throughput ni latencia.

## Requisitos de hardware

- NVIDIA CUDA, 64 GB o más: `nl/` con `--quantization frank --load-format frank --max-model-len 65536 --language-model-only`; 63,01 GB de pesos residen por completo en VRAM.
- NVIDIA CUDA, 48 GB: `compact/` (37,88 GB) con `--max-model-len 65536`.
- NVIDIA CUDA, 32 GB: `q2/` (25,84 GB) con `--max-model-len 65536`.
- NVIDIA CUDA, 24 GB: `q2-xs/` (22,36 GB) con `--max-model-len 65536 --language-model-only`; deja margen mínimo para caché KV, aunque la card admite `--kv-cache-dtype fp8` como opción.
- NVIDIA CUDA, 16 GB: `q2-xs/` con `FRANK_OFFLOAD_EMBED_TOKENS=1 FRANK_MOE_CACHE_FRAC=0.60 --kv-cache-dtype fp8`; requiere offload parcial de expertos a CPU.
- NVIDIA CUDA, 12 GB: `q2-xs/` con `FRANK_OFFLOAD_EMBED_TOKENS=1 FRANK_MOE_CACHE_FRAC=0.35 --max-model-len 32768`; el offload a CPU domina la mayor parte de los expertos.
- Intel Arc: `xe-serve` con los mismos umbrales (64/48/32/24/16/12 GB), usando `--no-vision` en `nl/` y `q2-xs/` (modo texto) y `--kv-quant int8` en el caso de 16 GB.
- Consumer GPUs: los niveles `q2` y `q2-xs` entran en tarjetas de 24 y 32 GB completamente en VRAM; las opciones de 16 y 12 GB implican offload de expertos a host RAM (9–13 GB de host en los ejemplos de la card) y no son comparables en latencia.
- Librería de servidor: `vLLM` (`load-format frank`), `xe-serve` y el cargador `FrankModel` de `transformers` (paquete `frank` instalado desde `git+https://github.com/riceharvest/frank.git#egg=frank[hf,triton,vllm]`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Mistral-5-Nano-Frank (este) | 95B totales, 7B activos (MoE) | 64K por defecto, 256K con `manifold_4b4b` | Apache 2.0 | `FRK1` con 4 niveles; servidores `vLLM` y `xe-serve` |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales, 7B activos (MoE) | no disponible | Apache 2.0 (según filiación del repo base, a confirmar) | Checkpoint Megatron original; pesos sin escalera de cuantización publicada |
| Cuantizaciones tipo GGUF/AWQ de modelos de clase 95B MoE | 95B (MoE) | variable | variable | GGUF/AWQ; no aplicable como nivel comparativo directo |

Se centra la comparativa en el modelo base del que deriva, porque no hay datos públicos de otros modelos de la misma familia y tamaño que se hayan publicado en la información disponible.

## Limitaciones y advertencias

- Licencia Apache 2.0 declarada, pero el base_model pertenece a `mistralai`; conviene verificar la licencia y condiciones del modelo original antes de uso comercial.
- No hay datos de benchmarks ni de idiomas: no es posible afirmar su calidad en tareas concretas ni en castellano.
- El tamaño de repositorio es de 225 GB por albergar la escalera completa; descargar todos los niveles no es necesario si se conoce el VPU (la card muestra `hf download --include`).
- La cuantización `q2` a 2,06 bpw y `q2-xs` a 1,79 bpw degrada la precisión de forma notable frente a `nl` (5,03 bpw), especialmente en atención y expertos; los resultados no son intercambiables entre niveles.
- Los modos texto (`--language-model-only`) desactivan la torre de visión; para capacidad multimodal hay que servir con visión y asumir más memoria.
- El offload de expertos a CPU en GPUs de 12–16 GB implica latencia considerable y dependencia de la memoria de host (9–13 GB según el ejemplo), no apto para producción con baja latencia.
- Dependencia de un paquete no estándar (`frank`) instalado desde GitHub, lo que introduce riesgo de mantenimiento y de integración con `vLLM`/`transformers`.
- La cuantización NVFP4 requiere hardware con soporte para ese formato; no está detallado en la card qué GPUs lo aprovechan.
- Riesgo de alucinación: no se cuantifica; el modelo base es un preview, con la incertidumbre propia de modelos en estado de vista previa.
- La model card no documenta sesgos conocidos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/darioooooo0o/Mistral-5-Nano-Frank
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Paquete `frank`: https://github.com/riceharvest/frank
- Documentación de `vLLM`: https://docs.vllm.ai
- `xe-serve`: no disponible como enlace directo en la documentación consultada
