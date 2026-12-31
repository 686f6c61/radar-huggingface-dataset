# CreeJee/Swift-Qwen4-35B-A3B-Unified-Radiance

## Resumen

Swift-Qwen4-35B-A3B-Unified-Radiance es una cuantización comunitaria del modelo Qwen4-35B-A3B, un Mixture of Experts de 35 mil millones de parámetros totales y 3 mil millones activos, empaquetada en el formato propietario `.rad` de la librería Radiance para GPUs AMD con ROCm (RDNA3, RDNA4 y Strix Halo). La publica el usuario CreeJee y deriva de una cadena de siete modelos base, entre ellos ukisai/Swift-Qwen4-35B-A3B, OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic e InfronAI/Qwen4-35B-A3B-Cyber.

El modelo resuelve tres problemas concretos: la fuga de caracteres Hanzi/CJK en salidas multilingües (mediante los LoRA de Baguvics y LPFchan aplicados sobre las 190 proyecciones del tronco), la necesidad de ejecutar un MoE de 35B en GPUs AMD de 16 GB de VRAM con paginación tiered, y el despliegue en entornos donde el GGUF estándar no aprovecha el hardware RDNA. Incluye además una variante sin censura (Heretic) y otro orientado a ciberseguridad (Cyber).

Es relevante ahora porque llega el 31 de diciembre de 2026, es el primer build que aplica simultáneamente los dos LoRA de corrección lingüística sobre los 190 bloques del tronco y ofrece tres tracks de pesos con deduplicación Xet del 96-99% frente a la base de dbstraffin. El repo ocupa 471,7 GB y se distribuye en tres niveles de cuantización (`IQ2R-V4`, `IQ3R-V4` e `IQ4R-V4`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) derivada de Qwen4-35B-A3B, con atención/GDN y proyecciones `ssm_*` (arquitectura híbrida de la familia Qwen4; detalles exactos no disponibles) |
| Parametros totales | 35 B |
| Parametros activos | 3 B (MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `IQ2R-V4`, `IQ3R-V4`, `IQ4R-V4` (formato Radiance `.rad`); `token_embd.weight` y `ssm_ab` en BF16; proyecciones del tronco en `fwht128`-rotado `i8a8h` (error relativo Frobenius 0,60-0,69%); `attn_qg`/`ssm_inz` en trellis `u5 tcq=16` calibrado con Hessiano `RADGRAM2` de 1 M tokens; `ple_ngram.weight` en `fp8_e4m3` (~19 GiB); 24 expertos outlier en BF16 sin pérdida |
| Idiomas soportados | No disponible; los tags incluyen `korean` y `multilingual-fix`, lo que indica corrección explícita de salida multilingüe, pero la lista completa de idiomas no se publica |
| Licencia | Apache 2.0 |
| Formato de pesos | `.rad` (canonical `RAD1 v2`); el repo usa `safetensors` como formato de almacenamiento y `library_name: radiance` |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un MoE de 35 B de parámetros con 24 expertos y 3 B activos, adaptable a modalidad `image-text-to-text` según el pipeline declarado. Sobre esa base el autor encadena fusiones LoRA y proyecciones ortogonales en tres tracks:

- **Multilingual-Fix**: 132 pesos `.rad` modificados (191 tensores HF). Aplica el LoRA `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` con escala 1,0 sobre los 190 bloques del tronco más `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` v3.2 con escala 0,80 sobre `lm_head.weight` y el `draft_head` derivado.
- **Heretic**: 154 pesos modificados (44 writers más que el track estándar). Añade `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic` sobre los bloques L18-39: 16 `ssm_out`, 6 `attn_output` y 22 `ffn_down_shexp`.
- **Heretic-Cyber**: 160 pesos modificados (68 writers más que el estándar). Añade el ganador de torneo `InfronAI/Qwen4-35B-A3B-Cyber` a escala 0,75 (30 `ssm_out`, 10 `attn_output` y 24 `ffn_down_shexp` en bloques L12-35), con ortogonalización QR en dos pasadas FP64 contra `[u_lang, r_X_mean_clean, top-6 SVD(Heretic)]` y error pre-cuantización de 5,300e-17.

La cuantización se realiza en una sola pasada de FP32/FP64 con `rad-convert 2.14.0` directamente desde checkpoints BF16 puros, sin doble cuantización GGUF intermedia, sobre la escalera `IQR-V4` de 24 expertos con protección de outliers de `dbstraffin/Swift-Qwen4-35B-A3B-Radiance` (fechada el 2026-12-26), con 0 de 256 expertos enrutados modificados y ~96-99% de deduplicación de chunks Xet entre tracks y niveles. La tabla PLE n-gram (~19 GiB en `fp8_e4m3`) se coloca en RAM de host fijada, no en VRAM.

## Capacidades

- Generación de texto multilingüe con corrección explícita de fuga Hanzi/CJK sobre los 190 bloques del tronco.
- Razonamiento multi-paso y decodificación especulativa mediante cabezas MTP nativas (`1207`, `spec=3`) o DFlash2 (`incoai-1215`, `spec=7`).
- Modalidades `image-text-to-text` según el `pipeline_tag` declarado (aunque el detalle de la entrada visual no se documenta en la model card).
- Variante sin censura (`Heretic`) con 44 writers adicionales para reducir rechazos.
- Variante orientada a ciberseguridad (`Heretic-Cyber`) con 68 writers adicionales.
- Compatible con PEFT LoRA en tiempo de ejecución, según el título de la model card.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- **Atención al cliente multilingüe en castellano y coreano**: los LoRA de Baguvics y LPFchan eliminan la fuga de caracteres Hanzi en respuestas en idiomas latinos y coreanos, lo que permite desplegar el modelo en flujos de soporte donde antes aparecían glifos chinos espurios.
- **Generación de código y análisis con decodificación especulativa**: el drafter MTP nativo (`spec=3`) o DFlash2 (`spec=7`) permite servir el MoE con mayor throughput en una RX 7900 XTX o R9700 para tareas de autocompletado y pipelines CI/CD.
- **Investigación en seguridad ofensiva controlada**: la variante `Heretic-Cyber` incluye proyecciones ortogonalizadas contra el vector de idioma y la media limpia de activaciones, útil en entornos de pentesting con contrato y sandbox.
- **Despliegue en GPUs AMD domésticas de 16 GB**: el nivel `IQ2R-V4-MTP` cabe en ~13 GiB de VRAM en RX 7800 XT, 7900 GRE o RX 9070 sin paginación PCIe, lo que hace viable ejecutar un MoE de 35 B en hardware de consumo AMD.
- **Evaluación de fallos de seguridad y alineación**: la existencia de tres tracks (Multilingual-Fix, Heretic, Heretic-Cyber) permite comparar el comportamiento del modelo antes y después de eliminar rechazos o añadir contenido ciber.
- **Procesamiento de imagen y texto**: el `pipeline_tag` es `image-text-to-text`, por lo que puede emplearse en tareas de captioning o VQA siempre que el backend Radiance lo soporte; no se detalla la resolución ni el encoder visual.
- **Servidor de inferencia en Strix Halo**: el formato `.rad` incluye `libhalo` para relayout automático, lo que permite ejecutar el modelo en APUs Strix Halo con memoria unificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de fidelidad de cuantización: error relativo de Frobenius de 0,60-0,69% en las proyecciones del tronco y 5,300e-17 de error pre-cuantización en la ortogonalización QR de `Heretic-Cyber`.

## Requisitos de hardware

- **VRAM estimada (excluye PLE, ~19 GiB en RAM de host fijada)**:
  - `IQ2R-V4-MTP`: ~13 GiB, sin paginación PCIe.
  - `IQ3R-V4-MTP`: ~17 GiB, con 1-2 GiB en tiered.
  - `IQ4R-V4-MTP`: ~20 GiB, con 5-6 GiB en tiered.
  - `IQ4R-V4-DFlash2`: ~20 GiB, con `expert_tiered` o VRAM completa.
- **GPU recomendadas**: RX 7800 XT / 7900 GRE / RX 9070 (16 GB, RDNA3/RDNA4), RX 7900 XT / XTX (20-24 GB, RDNA3), RX 9070 XT (16 GB, RDNA4), Radeon AI PRO R9700 (32 GB, RDNA4), APUs Strix Halo.
- **Cabe en GPU de consumo**: sí, en RX 7800 XT, 7900 GRE, 7900 XTX y RX 9070/9070 XT; no se documenta soporte en NVIDIA (existen builds separados Basalt `sm_120` y Strata).
- **Opciones de despliegue**: runtime Radiance con `rad-convert 2.14.0`, configuraciones YAML incluidas en el repo (`configs/rx7800xt-16gb-iq2r-resident.radiance.yaml`, etc.), librerías de relayout `libr3d` (RDNA3), `libr4d` (RDNA4) y `libhalo` (Strix Halo). Requiere `--ulimit memlock=-1:-1` y ~23 GiB de RAM libre de host; en sistemas de 32 GiB con `expert_tiered` hay que activar `ngram-placement: disk`.
- **Latencia y throughput**: no disponibles; el autor no publica cifras de tokens por segundo ni latencia por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **CreeJee/Swift-Qwen4-35B-A3B-Unified-Radiance** (este) | 35 B totales / 3 B activos | No disponible | Sin benchmarks publicados | Apache 2.0 | HF, formato `.rad`, solo AMD ROCm |
| **CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX** | 35 B / 3 B | No disponible | Sin benchmarks publicados | Apache 2.0 | HF, formato `oMLX oQh v2`, Apple Silicon |
| **CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF** | 35 B / 3 B | No disponible | Sin benchmarks publicados | Apache 2.0 | HF, GGUF Dynamical v3.5 |
| **CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Basalt** | 35 B / 3 B | No disponible | Sin benchmarks publicados | Apache 2.0 | HF, NVIDIA Blackwell `sm_120` |

Los tres comparables comparten los mismos tracks de pesos, escalas y recetas de ortogonalización del repo Radiance; solo cambia el backend de ejecución. No se dispone de comparativas con modelos de otras familias (Llama, Mistral, DeepSeek) dentro de la información proporcionada.

## Limitaciones y advertencias

- **Sin benchmarks ni evals publicadas**: el autor no proporciona MMLU, HumanEval ni ningún resultado de evaluación, por lo que la calidad real del modelo no está verificada.
- **Sesgos y contenido**: los tracks `Heretic` y `Heretic-Cyber` eliminan deliberadamente rechazos mediante 44 y 68 writers adicionales, lo que puede producir salidas inapropiadas en producción y no es apto para entornos donde se requiera moderación estándar.
- **Falta de soporte NVIDIA**: el formato `.rad` está pensado para ROCm (RDNA3, RDNA4, Strix Halo); no hay buildizado documentado para CUDA en este repo.
- **Requisitos de RAM de host**: la tabla PLE ocupa ~19 GiB en RAM de host fijada; sin `--ulimit memlock=-1:-1` o ~23 GiB libres el modelo no arranca. En sistemas de 32 GiB con `expert_tiered` hay que activar `ngram-placement: disk`.
- **Curacion de LoRA y ortogonalizaciones**: la receta de fusión (escalas 1,0, 0,80 y 0,75; ortogonalización QR contra SVD de Heretic) es artesanal; el impacto combinado sobre comportamiento no está medido públicamente.
- **Ids de versión y fechas futuras**: el repo está fechado el 2026-12-31 y referencias a `rad-convert 2.14.0`, `dfusion 2026-12-26` y `incoai-1215`; conviene verificar que las versiones instaladas coinciden con las usadas en el build.
- **Contexto no documentado**: no se publica la ventana máxima de contexto del base Qwen4-35B-A3B, lo que impide planificar aplicaciones con prompts largos.
- **Licencia Apache 2.0**: permite uso comercial, pero la variante `Heretic-Cyber` podría contener contenido de ciberseguridad que obligue a revisión legal propia antes de distribuir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-Radiance
- Base Radiance de referencia: https://huggingface.co/dbstraffin/Swift-Qwen4-35B-A3B-Radiance
- LoRA de corrección lingüística: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA multilingüe v3.2: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Heretic sin censura: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Base Qwen4-35B-A3B: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Basalt NVIDIA Blackwell: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-Basalt
- Strata: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-Strata
- Versión Apple Silicon: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX
- Versión GGUF Multilingual-Fix: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
- Versión GGUF Heretic: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF
