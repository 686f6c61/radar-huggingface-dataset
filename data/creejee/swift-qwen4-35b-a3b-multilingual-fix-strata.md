# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata

## Resumen

Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata es un merge de modelo multimodal de tipo MoE (image-text-to-text) publicado por CreeJee, derivado de la familia Qwen4-35B-A3B y empaquetado en el formato nativo `.strata` v3 del motor Strata. El modelo combina cinco linajes: la base `ukisai/Swift-Qwen4-35B-A3B`, el pack Strata original, un LoRA de corrección de fuga en la capa `lm_head` (langleak-fix), un LoRA multilingüe (Multilingual-Fix v3.2) y el drafter especulativo DFlash2.

Con 20.480.395.008 parámetros totales según los metadatos del Hub (y una arquitectura MoE con expertos activados de forma dispersa), el modelo está orientado a inferencia multimodal con decodificación especulativa (MTP y DFlash2) y cuantización agresiva `Q4S v6` con redondeo `S8_K` (131 proyecciones) y `BF16` (60 proyecciones `ssm_a`/`ssm_b`). La etiqueta `ssm`/`fwht` sugiere componentes híbridos de atención y transmisión de estado, junto con transformadas FWHT-128 en la Sección 1 del pack.

Su relevancia actual radica en que permite desplegar un modelo de tamaño medio-alto (8–12 GB de VRAM en el pack Compact, 16–24 GB en el Balanced y 24–32 GB en el Ultra) sobre GPU de consumo y placas Apple Silicon o AMD ROCm, con licencia Apache 2.0 y pipelines de cuantización reproducibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text) con componentes híbridos SSM/atención, transformadas FWHT-128 y decodificación especulativa MTP/DFlash2 |
| Parámetros totales | 20.480.395.008 (según metadatos del Hub; el nombre del repo indica 35B-A3B) |
| Parámetros activos | No disponible de forma explícita; el nombre del repo sugiere ~3B activos |
| Longitud de contexto | No disponible |
| Tipos de cuantización | `Q4S v6` (`Q4_0`-like), `S8_K` (8-bit), `BF16`, packs `Compact-v3`, `Balanced-v3` y `Ultra` (6.21-bit); PLE en `Q4` y `Q8_0`; DFlash2 en `Q4_0` y `selector-Q4` |
| Idiomas soportados | No disponibles (etiqueta `korean` y LoRA `Multilingual-Fix` sugieren soporte multilingüe ampliado, sin detalle oficial) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata` v3 nativo (Sección 1 patcheada, FWHT-128), GGUF companion (`PLE-Q4`, `PLE-Q8_0`), `.pack` DFlash2, MTP `.strata` |

## Arquitectura y entrenamiento

El modelo es un merge de cinco artefactos: el base `ukisai/Swift-Qwen4-35B-A3B`, el pack `strata-engine/Qwen4-35B-A3B-Strata`, los LoRA `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` (aplicado con `scale=1.0` sobre 190 pesos del tronco) y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` (rank 37, `scale=0.80`, aplicado a `lm_head`), y el drafter `RadixArk/Qwen4-35B-A3B-Dflash2`. El empaquetado final se hace en una sola pasada con redondeo `S8_K` sobre 131 proyecciones y `BF16` sobre 60 proyecciones `ssm_a`/`ssm_b`, dentro de la Sección 1 del `.strata` con layout de 16 KiB (`0x20`) y transformada FWHT-128.

Se incluye además: `PLE-Q4.gguf` y `PLE-Q8_0.gguf` como tablas de Per-Layer Embedding en RAM del host (0 VRAM), un cabezal MTP canónico (1207) para decodificación especulativa y un pack DFlash2 con taps de bloque en las capas 19, 23, 27, 31 y 35 (selector-Q4 para CUDA/HIP/Metal, Q4_0 base para Intel SYCL). No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO; los tags incluyen `qat` (entrenamiento consciente de cuantización) para los packs `.strata`.

## Capacidades

- Generación de texto y razonamiento multimodal (pipeline `image-text-to-text`: entrada de imagen + texto, salida de texto).
- Capacidades de visión, según la etiqueta `vision` y el script `qwen4_vision_strata_to_gguf.py`.
- Soporte multilingüe mejorado mediante el LoRA `Multilingual-Fix` (v3.2), con etiqueta explícita `korean`.
- Decodificación especulativa con MTP (canónico 1207) y DFlash2 para acelerar la generación.
- Corrección de fuga en la capa de salida (`lm_head`) mediante el LoRA `langleak-fix`.
- Razonamiento multi-paso y agentes: no disponible de forma explícita; los tags no mencionan tool calling ni function calling.
- Modo "thinking": no disponible (los tags no lo mencionan).

## Casos de uso

- Asistente multimodal en local: el modelo acepta imagen y texto y puede correr en 8–12 GB de VRAM con el pack `Compact-v3`, adecuado para escritorio con GPU de consumo.
- Procesamiento de documentos con imagen: extracción y descripción de contenido visual en entornos con presupuesto de VRAM moderado, gracias al empaquetado cuantizado y a PLE en RAM del host.
- Aplicaciones multilingües con foco en coreano: el LoRA `Multilingual-Fix` mejora la cobertura de idiomas no ingleses, útil en asistentes regionales.
- Generación acelerada con decodificación especulativa: el MTP y DFlash2 permiten bajar la latencia en cargas de chat interactivo.
- Despliegue en Apple Silicon y AMD ROCm: los packs `v3` con `pack_fix` permiten ejecutar la familia en macOS, Strix Halo, RDNA2-4 e Intel Arc SYCL.
- Investigación de cuantización QAT: el repo documenta pipelines reproducibles (`Q4S v6`, `S8_K`, FWHT-128) útiles para estudiar el impacto de la cuantización sobre calidad de modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada del pack Compact-v3: 8–12 GB; Balanced-v3: 16–24 GB; Ultra (6.21-bit): 24–32 GB. RAM adicional: 16+ GB (Compact), 32+ GB (Balanced), 48–64+ GB (Ultra).
- PLE (Per-Layer Embedding): `PLE-Q4.gguf` (10.73 GiB) o `PLE-Q8_0.gguf` (20.27 GiB) cargan en RAM del host, sin consumo de VRAM.
- GPU recomendadas: RTX 4090 (24 GB, encaja Balanced-v3 y Ultra con cuidado), A100/H100 (80 GB, sin restricciones), Apple Silicon (Metal), AMD RDNA2/3/3.5/4, Strix Halo, Radeon 890M e Intel Arc SYCL (vía compilación del motor Strata).
- En GPU de consumo: sí, en tarjetas con ≥8–12 GB para Compact-v3 y ≥24 GB para Ultra.
- Opciones de despliegue: motor Strata nativo (`0.2.35+`), ruta de import directo de GGUF de 2 shards, y repos hermanos GGUF (`GSQ-RCO-GGUF`, `Unsloth-UD-GGUF`). La compatibilidad con vLLM, llama.cpp u Ollama no está confirmada por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata`) | 20.480.395.008 (metadatos) | No disponible | No disponible | Apache 2.0 | Hugging Face + motor Strata |
| `ukisai/Swift-Qwen4-35B-A3B` (base) | No disponible | No disponible | No disponible | No disponible | HF (referenciado) |
| `Qwen4-35B-A3B` (familia original) | No disponible | No disponible | No disponible | No disponible | No disponible |
| Variantes GGUF propias (`GSQ-RCO-GGUF`, `Unsloth-UD-GGUF`) | Integran la misma familia | No disponible | No disponible | Apache 2.0 (según este repo) | HF |

## Limitaciones y advertencias

- El modelo es un merge de cinco artefactos; la calidad final depende de la interacción entre LoRA y bases, y no hay evaluación publicada que valide el resultado.
- Los pesos son `Q4S v6`/`S8_K`/`BF16` tras redondeo en una sola pasada, lo que puede degradar tareas de razonamiento fino y matemáticas.
- El procedimiento de carga no es trivial: requiere scripts propios (`qwen4_strata_to_gguf.py`, `iq_pack.py`, `qwen4_strata_pack_fix.py`, `write_main_profile`, `qwen4_mtp_strata_rt.py`) y no está garantizada la compatibilidad con herramientas estándar.
- El nombre declara "35B" pero los metadatos del Hub reportan 20.480.395.008 parámetros totales; hay incertidumbre sobre el tamaño real y los activos.
- No hay datos de contexto, idiomas ni benchmarks oficiales; la cobertura multilingüe está respaldada solo por tags y el LoRA correspondiente.
- Los packs `Ultra` y `PLE-Q8_0` exigen >48 GB de RAM o >24 GB de VRAM, lo que limita el despliegue en estaciones de trabajo.
- Licencia Apache 2.0 en el repo; conviene verificar la licencia de cada artefacto base antes de uso comercial.
- Riesgo habitual de alucinación en modelos cuantizados y fusionados sin evaluación de seguridad publicada.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
- Motor Strata (repositorio): https://github.com/Niko1221/Strata
- Repo GGUF alternativo: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
- Repo GGUF alternativo: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
- Unified Radiance (AMD ROCm): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-Radiance
- Unified oMLX (Apple Silicon): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX
- Base `ukisai/Swift-Qwen4-35B-A3B`: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Pack Strata base: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
