# eidonix/GLM-5.4-BVT-PAIR8K-3.30bpw

## Resumen

`eidonix/GLM-5.4-BVT-PAIR8K-3.30bpw` es una cuantización standalone en safetensors de `zai-org/GLM-5.4`, publicada por el usuario eidonix. El modelo base emplea la arquitectura `GlmLoop` (78 capas físicas / 106 pasadas lógicas) con capas MoE de 256 expertos enrutados. La cuantización aplica el esquema BVT v3.3 `PAIR8K` (`e4m3_pair8k`) a razón de 3,30 bits por peso (bpw), mediante PTQ con Hessianos de rango completo, asignación de bits ponderada por sensibilidad y priorización de la proyección `down_proj` (SwiGLU `W2`).

El artefacto ocupa 303,4 GiB repartidos en 310 shards de safetensors, y mantiene verbatim todos los pesos no-expertos (embeddings, capas densas L0-L2, atención MLA/DSA, routers, norms, `lm_head` y espina MTP). Se presenta como la "Stage 1 (PTQ)" de un flujo de trabajo en tres etapas (PTQ → QAD → Runtime Cores) pensado para servir el modelo en GPUs Blackwell (SM120), donde se integra con runtimes FLARE/FlashInfer todavía en desarrollo.

Su relevancia práctica es la de reducir un modelo MoE de gran tamaño a ~3,3 bpw para caber en configuraciones multi-GPU consumer/prosumer (por ejemplo 4x RTX PRO 6000), a costa de no ser todavía directamente servible: el propio autor indica que el soporte runtime nativo de `PAIR8K` para GLM-5.4 depende de parches upstream pendientes (SwiGLU sin clamp). El repositorio no reporta descargas ni likes, y la model card no aporta datos de parámetros totales ni de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `GlmLoop` (transformer MoE con atención MLA/DSA y MTP); 78 capas físicas / 106 pasadas lógicas; 256 expertos enrutados por capa MoE |
| Parametros totales | No disponible en la informacion proporcionada (fuente base `zai-org/GLM-5.4`) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BVT v3.3 PAIR8K (`e4m3_pair8k`): P8K_R200 (2,00 bpw), R250 (2,50 bpw), R300 (3,00 bpw), R350 (3,50 bpw), R400 (4,00 bpw); objetivo 3,30 bpw efectivo (code_bpw 3,287829) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (310 shards, 303,4 GiB) + `bvt_manifest.json` + `SHA256SUMS.txt`; repo total 325,8 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE `GlmLoop` de 78 capas físicas con 106 pasadas lógicas y 256 expertos enrutados por capa MoE, con atención de tipo MLA/DSA y una espina MTP. Esta publicación no entrena un modelo nuevo: es una cuantización PTQ sobre `zai-org/GLM-5.4`. Se cuantizan 76 capas MoE (L03-L77 y MTP L78) en tensor-parallel de grado 4 (304 shards BVT), mientras que los pesos no-expertos se preservan sin cambios en 6 shards base.

La técnica de cuantización usa el codebook `e4m3_pair8k` (BVT v3.3 PAIR8K, con niveles P8K_R200 a P8K_R400) y un codificador Viterbi WAVA de coste O(S). El reparto de tasas entre matrices se decide por sensibilidad (full-rank Hessian PTQ v2), con prioridad a `W2` (`down_proj`) sobre `W1` (`gate_up_proj`). El informe de calidad da un reparto efectivo de 2,4243 bpw (L10) a 4,0044 bpw (L09), con Spearman r = 0,9973 y Pearson r = 0,8402 frente a la asignación objetivo. La distribución de nivel por proyección muestra en `W1` un pico en R350 (7.990 matrices) y en `W2` un pico en R350/R400 (8.704 y 5.999 respectivamente). El estado de enrutamiento reportado es sano: 0 expertos muertos, p99/p10 = 5,10x y Gini = 0,269. El error NSE ponderado medio es 0,02108 (`W1`) y 0,01303 (`W2`).

## Capacidades

- Hereda las capacidades del modelo base `zai-org/GLM-5.4` en tanto no las degrade la cuantización; esta model card no detalla capacidades específicas.
- No se documentan en la información disponible: tool calling, agentes, razonamiento multi-paso, capacidades multilingües, visión, audio ni modo de pensamiento.
- Presenta una espina MTP (multi-token prediction) en el checkpoint, lo que sugiere soporte de decodificación especulativa en el runtime; no confirmado en esta ficha.
- Estado de servicio: en la información disponible no es directamente servible con el runtime FLARE/FlashInfer estándar (pendiente soporte SM120 PAIR8K y SwiGLU sin clamp upstream).

## Casos de uso

- **QAD warm-start (etapa 2 del pipeline):** descomprimir capas MoE a tensores PyTorch y exportar los códigos discretos actualizados con `trellis_residual.qad_io` para reentrenamiento consciente de la cuantización. Es el uso principal documentado por el autor.
- **Construcción de runtime cores FLARE/SM120:** una vez aterrice el soporte upstream (flashinfer#767 y hyperflare-blackwell-recipes#730), este repo sirve como fuente directa para generar runtime cores sin re-cuantizar.
- **Inferencia local multi-GPU en configuración Blackwell:** sobre 4x RTX PRO 6000 y con el core publisher `eidonix/GLM-5.4-BVT32-E4M3-3.30bpw-FLARE-GB202`, el tamaño de 303 GiB encaja en 4x 96 GB con margen.
- **Investigación de cuantización de MoE:** el manifiesto `bvt_manifest.json` (reparto de niveles por capa, NSE ponderado, distribución de tasas) es útil para estudiar asignación de bits en MoE de 256 expertos y comparar nuevas estrategias frente a la línea base de 3,30 bpw.
- **Despliegue en entornos con presupuesto de memoria restringido:** el modelo a 3,30 bpw permite cargar un GLM-5.4 completo en hardware donde la versión BF16 (mucho mayor) no cabría; sin embargo, requiere deploy específico (no vLLM/llama.cpp estándar).
- **Integración en pipelines de inferencia en GPU Blackwell:** con los weights ya empaquetados en safetensors compatibles con el esquema BVT, un equipo puede preparar su servicio FLARE sin volver a convertir pesos desde BF16, ahorrando tiempo y costes de cómputo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor únicamente reporta métricas de calidad de cuantización:

| Metrica | Valor |
|---|---|
| Tasa efectiva | 3,299997 bpw (code_bpw 3,287829) |
| Spearman (asignación vs. objetivo) | 0,9973 |
| Pearson (asignación vs. objetivo) | 0,8402 |
| Expertos muertos | 0 |
| Expertos con <100 hits | 0 |
| p99/p10 | 5,10x |
| Gini | 0,269 |
| NSE ponderado medio `W1` | 0,02108 (mediana 0,01782) |
| NSE ponderado medio `W2` | 0,01303 (mediana 0,01098) |

No se proporcionan MMLU, HumanEval, GSM8K ni comparativas con modelos similares.

## Requisitos de hardware

- **VRAM estimada:** ~303,4 GiB de pesos en safetensors; el autor indica que el core FLARE correspondiente se ejecuta en `4x RTX PRO 6000` (Blackwell, GB202, SM120). No hay estimaciones de overhead de activaciones/KV en la información disponible.
- **GPU recomendadas:** Blackwell SM120 (`RTX PRO 6000`, `GB202`) con soporte de los kernels `LDS.128` / `4-CTA/SM`. No se documenta soporte para A100, H100 ni RTX 4090.
- **Consumer GPU:** en la información disponible no cabría en una única GPU consumer (ni en 2x RTX 4090). Requiere configuración multi-GPU (mínimo 4 GPUs de 96 GB según la referencia del autor).
- **Opciones de despliegue:** runtime FLARE/FlashInfer sobre SM120 (pendiente integración upstream del codebook `PAIR8K` para GLM-5.4). Alternativa inmediatamente servible: `eidonix/GLM-5.4-BVT32-E4M3-3.30bpw-TP4` y `eidonix/GLM-5.4-BVT32-E4M3-3.30bpw-FLARE-GB202`. No se mencionan vLLM, llama.cpp, Ollama ni TGI estándar.
- **Latencia y throughput:** no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Estado de servicio | Licencia |
|---|---|---|---|---|---|
| `eidonix/GLM-5.4-BVT-PAIR8K-3.30bpw` (esta ficha) | No disponible (base GLM-5.4, 78 capas / 256 expertos) | No disponible | BVT v3.3 PAIR8K 3,30 bpw (Stage 1 PTQ) | No directamente servible; pendiente runtime SM120 | MIT |
| `eidonix/GLM-5.4-BVT32-E4M3-3.30bpw-TP4` | No disponible | No disponible | BVT32 e4m3 3,30 bpw | Listo para servir (TP4) | MIT (segun descripcion, no verificado) |
| `eidonix/GLM-5.4-BVT32-E4M3-3.30bpw-FLARE-GB202` | No disponible | No disponible | BVT32 e4m3 3,30 bpw | Runtime cores FLARE GB202 | MIT (segun descripcion, no verificado) |
| `zai-org/GLM-5.4` (base) | No disponible | No disponible | BF16 (referencia) | Servible en hardware de gama alta convencional | No disponible en esta informacion |

## Limitaciones y advertencias

- **No es directamente servible:** requiere pasar por Stage 2 (QAD) o por los repositorios FLARE alternativos; el soporte runtime upstream para `PAIR8K` y SwiGLU sin clamp en GLM-5.4 está pendiente.
- **Hardware muy específico:** el flujo asume GPUs Blackwell SM120; no está testeado en A100/H100/RTX 40xx según la información disponible.
- **Calidad de cuantización:** aunque la QC de asignación es buena (0 expertos muertos, NSE ~0,01-0,02), el autor no publica evaluaciones downstream (MMLU, HumanEval, etc.); en producción hay que revalidar la calidad frente al BF16 original.
- **Licencia:** el repo declara MIT, pero el modelo base `zai-org/GLM-5.4` puede tener condiciones propias; conviene verificar antes de uso comercial.
- **Sesgos y alucinación:** no evaluados en esta ficha (dependen del modelo base; no documentados aquí).
- **Idiomas:** no documentados en el repo; no asumir cobertura multilingüe sin verificar contra la model card del base.
- **Peso del repo:** 325,8 GB totales; aprovisionar almacenamiento y ancho de banda correspondientes.
- **Recuento de parámetros:** la Hugging Face API marca el recuento como no verificado; no debe inferirse tamaño a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/eidonix/GLM-5.4-BVT-PAIR8K-3.30bpw
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Repositorio del codificador BVT: https://github.com/eidonix-ai/bvt
- Core FLARE servible (TP4): https://huggingface.co/eidonix/GLM-5.4-BVT32-E4M3-3.30bpw-TP4
- Core FLARE servible (GB202): https://huggingface.co/eidonix/GLM-5.4-BVT32-E4M3-3.30bpw-FLARE-GB202
- Issue upstream FlashInfer: https://github.com/local-inference-lab/flashinfer/issues/767
- Receta HyperFLARE Blackwell: https://github.com/local-inference-lab/hyperflare-blackwell-recipes/issues/730
