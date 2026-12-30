# eidonix/Muse-Glimmer-1.5-30B-BVT-HYB-E4M3-4.00bpw

## Resumen

Muse-Glimmer-1.5-30B-BVT-HYB-E4M3-4.00bpw es un checkpoint cuantizado después del entrenamiento (PTQ) del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B` (revisión base `4bc2b4050e6e`), publicado por el usuario eidonix como derivado de la investigación BVT v4. Emplea el códec Single-Plane `HYB-E4M3` a 4,002048 bits por peso efectivos, sin quantización-aware distillation (QAD = 0), y reduce el peso del checkpoint a 6 shards safetensors de 21.814.114.304 bytes (20,32 GiB), frente a los 16 bits por peso de BF16.

El modelo está orientado a tareas image-text-to-text (pipeline declarado en el Hub) y mantiene en BF16 los módulos sensibles: `embed_tokens`, `lm_head`, capas de normalización, `vision_tower` y `multi_modal_projector`. Solo se cuantizan 416 proyecciones repartidas en 52 capas, que suman 25.163.726.848 parámetros codificados en 12.581.863.424 bytes. El atractivo inmediato es el coste reducido de despliegue (25 % del tamaño de BF16) con una degradación de precisión medida explícitamente frente a referencias BF16, MXFP8 de 8,25 bpw y NVFP4 QAD de 4,50 bpw.

La ficha del Hub registra 17.197.988.864 parámetros según los metadatos del Hub, cantidad que no coincide con los 25.163.726.848 parámetros de proyecciones cuantizadas que declara la model card; se reflejan ambos datos sin resolver la discrepancia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda la arquitectura de `Muse-Glimmer-1.5-30B`; vision tower, multi_modal_projector y capas de texto) |
| Parametros totales | 17.197.988.864 (metadatos del Hub); la model card declara 25.163.726.848 parámetros en las 416 proyecciones cuantizadas de 52 capas (dato no conciliado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BVT v4 `HYB-E4M3` Single-Plane a 4,002048 bpw efectivos (`n_planes = 1`, `vernier_delta = null`), cuantización de activaciones `h128_k32_per32_ue8m0_e4m3`, transformada de entrada `fwht128_k32_mxfp8_e4m3` |
| Idiomas soportados | no disponible |
| Licencia | other (preserva la LICENSE y USAGE_POLICY.md de `meta-models/Muse-Glimmer-1.5-30B`) |
| Formato de pesos | safetensors (6 shards, 21.814.114.304 bytes), compatible con la librería `transformers` |

## Arquitectura y entrenamiento

El checkpoint es una cuantización PTQ congelada con el ABI `bvt_v4_n32k64` (`abi_commit = 79a056b`, `encoder_commit = 4989ee3`, esquema `bvt_v4_n32k64_hf_standalone.v1`). El códec `HYB-E4M3` usa un único plano de 4 bits con disposición de tiles `hyb_n32k64` (D = 64, blk_K = 32, `sb_bytes_n32k64` = 1024), signo generado por `hash_msb_d2` con `PRMT = 0`, y una LUT `P1_8K_D2` de 4096 entradas (8 KiB de SMEM, SHA-256 `40a285275c54999379474637b900bf8081a1001f2f65405637095329caec1a49`). La escala se aplica con `rate_s_bits = 8` y `rate_ids = [7]` (R400 S=256: k_step = 8, s_bits = 8, s_states = 256, l_bits = 16, 16 words por anillo), con escala por bloque `sfb_plane0 = 127`.

La calibración se realizó con EidoCal-PTQ v1.1.1+ (BOS-clean mix_E, commit `44214fd`) y la model card declara error de ida y vuelta de empaquetado bit a bit igual a 0,0. No hay pasos de QAD (`ptq_step0`), es decir, el modelo base no se reentrenó ni se distiló tras la cuantización. Se preservan 1020 tensores en BF16 correspondientes a `embed_tokens`, `lm_head`, layernorms, `vision_tower` y `multi_modal_projector`. Las activaciones se cuantizan con transformada de Walsh-Hadamard de tamaño 128 y bloques de 32 (`gain_folding_beta = true`). La model card no detalla el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento matemático de nivel alto: la evaluación tier-2 reporta 99,60 % simbólico y 478/500 estricto en MATH-500, y 90,00 % en AIME (60 problemas).
- Razonamiento científico: 79,80 % en GPQA Diamond (158/198).
- Modo de razonamiento configurable con esfuerzo `xhigh` y etiquetas think (el bucle de evaluación usa un límite de 16K tokens).
- Entrada multimodal imagen-texto: pipeline `image-text-to-text`, con `vision_tower` y `multi_modal_projector` preservados en BF16.
- Decodificación greedy (`T = 0.0`) validada en la batería de evaluación.
- Tool calling, function calling y uso de agentes: no disponible (no se mencionan en la información proporcionada).
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades de audio o vídeo: no disponible.

## Casos de uso

- Despliegue multimodal en GPU de gama media: el checkpoint ocupa 20,32 GiB en disco y ≈4 bits por peso, lo que permite servir un modelo de 30B con visión en una sola GPU de 24-32 GB, algo inviable en BF16 (≈60 GB).
- Evaluación de soluciones matemáticas con verificación: usar MATH-500 y AIME como referencia, el modelo mantiene el 99,60 % simbólico con `HYB-E4M3` a 4 bpw, por lo que sirve para pipelines de corrección automática de ejercicios en producción sin perder precisión frente a BF16.
- Asistente de razonamiento científico para preguntas tipo examen: el 79,80 % en GPQA Diamond lo sitúa por encima de 8 de cada 10 preguntas de posgrado, adecuado para apoyo documental con revisión humana.
- Análisis de documentación técnica con imágenes: al conservar `vision_tower` y `multi_modal_projector` en BF16, se pueden hacer preguntas sobre diagramas, capturas y tablas escaneadas sin degradación del codificador visual.
- Comparación de códecs de cuantización en investigación: el repo incluye manifiesto `bvt_manifest.json` y registro de evaluación (`3.790` evaluaciones emparejadas en 5 brazos), por lo que es un banco reproducible para estudiar PTQ a 4 bits sin QAD.
- Integración en `transformers` con revisión de reproducibilidad: al ser un repo safetensors estándar con `SHA256SUMS.txt`, encaja en pipelines de CI que verifican integridad de pesos antes de servir el modelo.
- Prototipado en entornos con memoria limitada: el checkpoint alternativo de 5,50 bpw del mismo autor permite subir precisión si el hardware lo admite, manteniendo el mismo ABI y manifiesto.

## Benchmarks y rendimiento

Evaluación de razonamiento tier-2 (conjunto emparejado de 5 brazos, `3.790` evaluaciones, `T = 0.0` greedy, esfuerzo `xhigh`, límite de 16K tokens, activaciones `HW H128+E4M3`):

| Modelo / precision | Bits por peso | QAD | AIME (60) | GPQA Diamond (198) | MATH-500 (simbolico / estricto) | Pooled (758) |
|---|---|---|---|---|---|---|
| BF16 de referencia | 16,00 | — | 56/60 (93,33 %) | 164/198 (82,83 %) | 497/500 (99,40 %) [478] | 717/758 (94,59 %) |
| HW b12x MXFP8 | 8,25 | 0 | 54/60 (90,00 %) | 168/198 (84,85 %) | 498/500 (99,60 %) [480] | 720/758 (94,99 %) |
| HYB-E4M3 5,50 bpw (Vernier) | 5,502 | 0 | 56/60 (93,33 %) | 164/198 (82,83 %) | 494/500 (98,80 %) [474] | 714/758 (94,20 %) |
| Meta QAD NVFP4 | 4,50 | QAD | 53/60 (88,33 %) | 163/198 (82,32 %) | 498/500 (99,60 %) [479] | 714/758 (94,20 %) |
| HYB-E4M3 4,00 bpw (este modelo) | 4,002 | 0 | 54/60 (90,00 %) | 158/198 (79,80 %) | 498/500 (99,60 %) [478] | 710/758 (93,67 %) |

Divergencia KL en FP64 y perplejidad (activaciones H128+E4M3):

| Metrica | HYB-E4M3 4,00 bpw (0 QAD) | Comparacion frente a Meta QAD NVFP4 4,50 bpw |
|---|---|---|
| WikiText-2 HW KL (perplejidad 6,6820) | 0,026895 | -46,8 % de KL (0,050552 en NVFP4) |
| OOD-15 HW KL | 0,037915 | -41,9 % |
| Sealed `eval_confirm_1152` KL | 0,028010 | -32,6 % |

Lecturas destacadas: el modelo supera al NVFP4 QAD de 4,50 bpw en AIME (54 frente a 53) y empata con MXFP8 de 8,25 bpw, con 0,50 bits por peso menos y sin QAD. En MATH-500 empata en 498/500 simbólico y en 478 estricto con BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint de pesos ocupa 20,32 GiB en disco; con pesos en GPU en 4 bits y el resto en BF16 se sitúa en torno a 22-24 GB de VRAM, más overhead de activaciones y KV cache. El dato exacto de VRAM no está publicado.
- GPU recomendadas: el repo es compatible con `transformers`, por lo que se puede servir en A100 40/80 GB, H100 y GPUs de 24-32 GB si la decodificación del códec BVT está soportada en el runtime. No se aporta lista oficial de GPUs soportadas.
- Cabe en GPU de consumo: previsiblemente en RTX 4090 (24 GB) en modo 4 bits, aunque no hay confirmación en la model card. En RTX 3090 (24 GB) el margen sería mínimo.
- Opciones de despliegue: `transformers` (única librería declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI. El tag `endpoints_compatible` figura en los metadatos del Hub.
- Latencia y throughput: no disponible.
- El checkpoint alternativo de 5,502 bpw añade ≈6,5 GB de peso, lo que exige GPUs de 32 GB o más para una sola tarjeta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AIME | GPQA Diamond | MATH-500 (simbolico / estricto) | Licencia / disponibilidad |
|---|---|---|---|---|---|---|
| HYB-E4M3 4,00 bpw (este modelo, 4,002 bpw, 0 QAD) | 30B (17.197.988.864 en el Hub) | no disponible | 54/60 (90,00 %) | 158/198 (79,80 %) | 498/500 (99,60 %) [478] | other, Hugging Face |
| HYB-E4M3 5,50 bpw (Vernier, 5,502 bpw, 0 QAD) | 30B | no disponible | 56/60 (93,33 %) | 164/198 (82,83 %) | 494/500 (98,80 %) [474] | other, Hugging Face |
| Meta QAD NVFP4 (4,50 bpw, QAD) | 30B | no disponible | 53/60 (88,33 %) | 163/198 (82,32 %) | 498/500 (99,60 %) [479] | no disponible en la busqueda |
| HW b12x MXFP8 (8,25 bpw, 0 QAD) | 30B | no disponible | 54/60 (90,00 %) | 168/198 (84,85 %) | 498/500 (99,60 %) [480] | no disponible en la busqueda |
| BF16 de referencia | 30B | no disponible | 56/60 (93,33 %) | 164/198 (82,83 %) | 497/500 (99,40 %) [478] | licencia del modelo base `other` |

Otros modelos de la misma categoría (MoE o multimodales de 30B de otros autores) no están cubiertos por la información proporcionada, por lo que el cruce se limita a variantes del mismo modelo base.

## Limitaciones y advertencias

- Licencia `other` heredada de `meta-models/Muse-Glimmer-1.5-30B`: hay que revisar `LICENSE` y `USAGE_POLICY.md` del repositorio base antes de cualquier uso comercial; las restricciones concretas no están detalladas en la información disponible.
- El disparador de descargas y likes es 0 y la fecha de creación es 2026-12-29: es un artefacto recién publicado, sin validación independiente de terceros.
- La verificación de integridad se limita a la suma SHA-256 de los ficheros (`SHA256SUMS.txt`) y a la declaración de error de empaquetado 0,0; el rendimiento real en producción no está medido fuera del harness del autor.
- La cuantización afecta a 416 proyecciones de 52 capas; la evaluación de pérdida de precisión solo cubre WikiText-2, OOD-15 y `eval_confirm_1152`, además de tres benchmarks de matemáticas y ciencia.
- Discrepancia de conteo de parámetros entre los metadatos del Hub (17.197.988.864) y la model card (25.163.726.848): planificar el presupuesto de memoria a partir del tamaño real del checkpoint (20,32 GiB) y no del número de parámetros.
- La cuantización de activaciones `h128_k32_per32_ue8m0_e4m3` y la transformada `fwht128_k32_mxfp8_e4m3` implican kernels propios del códec BVT; sin soporte en `transformers` estándar, el modelo puede no cargar o caer a decodificación lenta. No hay confirmación de compatibilidad con vLLM, llama.cpp u otros motores.
- Riesgo de alucinación y sesgos: no hay información específica de la model card más allá de la evaluación de benchmarks; en tareas abiertas fuera de matemáticas y ciencia hay que aplicar las salvaguardas habituales.
- Idiomas soportados no declarados: no se puede asumir calidad multilingüe sin evaluación.
- No se han publicado datos de latencia, throughput ni de consumo de memoria en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eidonix/Muse-Glimmer-1.5-30B-BVT-HYB-E4M3-4.00bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Checkpoint complementario de 5,50 bpw: https://huggingface.co/eidonix/Muse-Glimmer-1.5-30B-BVT-HYB-E4M3-5.50bpw
- Repositorio BVT (receipts y logs de verificación): https://github.com/eidonix-ai/bvt/tree/dev/v4/experiments/models/
