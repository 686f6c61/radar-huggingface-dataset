# ciruai/Mistral-5-Nano-95B-A7B-Ciru-MASTERCLASS

## Resumen

Mistral 5 Nano 95B A7B · Ciru MASTERCLASS es una release cuantizada y optimizada del modelo multimodal `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por el usuario ciruai en Hugging Face el 21 de diciembre de 2026. El modelo es un transformer MoE de tipo vision-language (image-text-to-text) con 95.000 millones de parámetros totales y 7.000 millones activos, capaz de procesar texto e imágenes con una ventana de contexto de hasta 1 millón de tokens. La release emplea el formato `hrx-loom` y está específicamente optimizada para AMD Strix Halo (`gfx1151`) con 128 GB de memoria unificada.

La ficha técnica destaca por su enfoque en inferencia de baja latencia mediante decodificación especulativa MTP-2 bit-exacta (hasta 81 tokens/s en un solo flujo), kernels AMD personalizados sin spill de registros y cuantización nativa MXFP4 en los expertos enrutados. El repositorio ocupa 57,7 GB e incluye un codificador de visión Pixtral en BF16 sin pérdida. Es relevante ahora porque demuestra que modelos MoE de gran escala pueden ejecutarse en hardware consumer-grade (Strix Halo) con calidad cercana a BF16 y velocidades competitivas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + visión Pixtral) |
| Parámetros totales | 95B |
| Parámetros activos | 7B |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantización | MXFP4 nativo (expertos enrutados), G4/G6U (tronco denso y cabeza), BF16 (visión) |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | hrx-loom (mxfp4 para expertos; BF16 para visión) |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview (revisión 9cd610c3f4de49ebdaed5ca745acee74757713d6) |
| Tamaño total | 53,72 GiB (50,61 LLM + 3,11 visión) |
| Biblioteca de inferencia | hrx-loom 0.3.0+ciru.6 |

## Arquitectura y entrenamiento

El modelo principal es un transformer MoE con 24 capas de expertos enrutados y 512 expertos en total, más una capa de predicción multi-token (MTP) para decodificación especulativa. Incluye atención dispersa DSA con Top-2048 y una pila de visión Pixtral de 30 capas (`H=2048`, 16 cabezas, `patch=14`, RoPE 2D), con un adaptador GELU-tanh de 2048→3072→3072 y capacidades de entrada de imagen única o múltiple hasta 1540×1540 (3.079 tokens de imagen máximo).

Los expertos enrutados están repackeados en MXFP4 nativo sin pérdida de recuantización, y las matrices densas del tronco y la cabeza se calibran con hessianos dual-dominio (80K) en cuantizaciones G4 y G6U. Esta release no incluye información sobre datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF/DPO, ya que es una cuantización de un modelo base. La innovación técnica principal reside en los kernels personalizados para AMD `gfx1151`: decodificación sin spill (83–88 VGPRs, 100% de ocupación), decodificación especulativa MTP-2 con 0-ULP bit-exact, prefill de hasta 8.192 tokens con kernels WMMA densos y fusión de epílogos GEMM (conv1d+SiLU+norm, MoE-down+combine_norm).

## Capacidades

- Generación de texto en 10 idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh).
- Procesamiento y comprensión de imágenes (visión multimodal) hasta 3.079 tokens por imagen y hasta 768 imágenes por conversación (actualización de runtime del 26/12/2026).
- Razonamiento de múltiples pasos con modo thinking (`enable_thinking` y `reasoning_effort` gestionados por la runtime).
- Llamada a herramientas y funciones nativa con formato `[TOOL_CALLS]` y validación estricta de argumentos JSON, verificada en conversaciones multi-turno.
- Capacidad de agente multimodal con soporte para interacción texto+imagen.
- Decodificación especulativa MTP-2 integrada (2 tokens por paso, bit-exacta).
- Atención dispersa DSA Top-2048 para contexto largo.
- Recuperación en aguja en pajares (NIAH) con 5/5 al 100% desde 4K hasta 256K.

## Casos de uso

- **Atención al cliente multimodal con contexto largo:** el modelo gestiona conversaciones multi-turno con historial de hasta 1M tokens, permitiendo adjuntar capturas de pantalla o documentos escaneados y mantener coherencia en sesiones extensas.
- **Generación de código en entornos de desarrollo:** soporta tool calling verificado en formato Mistral v15, integrándose en pipelines de CI/CD para revisiones automáticas de código (hasta 81 t/s en decodificación especulativa).
- **Análisis de documentos técnicos con imágenes:** la visión Pixtral en BF16 sin pérdida permite procesar diagramas, esquemas y tablas, combinando OCR visual con razonamiento textual en un solo modelo.
- **Automatización de flujos agentivos con múltiples imágenes:** hasta 768 imágenes por conversación admitidas en la runtime actualizada, útil para inspección de páginas web, auditoría visual o monitorización de dashboards.
- **Asistente de investigación en idiomas no ingleses:** compatibilidad con 10 idiomas (incluidos japonés, coreano, ruso y chino) para resumen y razonamiento bilingüe.
- **Despliegue en hardware AMD de consumo unificado:** gracias a la cuantización MXFP4 y los kernels `gfx1151`, permite servir un MoE de 95B en una Strix Halo de 128 GB con prefill de hasta 2.163 t/s y decodificación de 53 t/s en C1.
- **Evaluación y benchmarking de modelos cuantizados:** la release incluye métricas KLD contra oracle BF16 (WT2 4K KLD 0.00955, OOD 8K KLD 0.01487) útiles como referencia comparativa.

## Benchmarks y rendimiento

| Métrica | MASTERCLASS (este repo) | CROWN (release hermana) | MXFP8 stock HF vs BF16 |
|---|---:|---:|---:|
| WT2 4K KLD vs BF16 | 0,00955 | 0,00129 | 0,00351 |
| OOD 8K KLD vs BF16 | 0,01487 | 0,00874 | 0,01313 |
| Top-5 OOD 8K | 99,95% | no disponible | no disponible |
| C1 AR decode (d=0) | 53,12 t/s | 41,13 t/s | no disponible |
| C1 MTP-2 (d=2) | 69,8–81,0 t/s | 54,7–67,3 t/s | no disponible |
| C4 concurrente | 124,2 t/s | 107,0 t/s | no disponible |
| C8 concurrente | 153,3 t/s | 146,0 t/s | no disponible |
| Prefill 4K | 2.051 t/s | no disponible | no disponible |
| Prefill 8K | 2.163 t/s | no disponible | no disponible |
| Prefill 16K | 2.162 t/s | no disponible | no disponible |
| Prefill 65K | 2.040 t/s | no disponible | no disponible |
| Prefill 128K | 1.823 t/s | no disponible | no disponible |
| NIAH (4K–256K) | 5/5 100% | no disponible | no disponible |
| Visión Pixtral vs oracle BF16 | 0,999951 coseno medio, 7,2e-5 MAE | no disponible | no disponible |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- **VRAM / memoria unificada:** 53,72 GiB totales (50,61 GiB LLM + 3,11 GiB visión Pixtral). Diseñado para AMD Strix Halo con 128 GB de memoria unificada.
- **GPU recomendadas:** AMD Strix Halo (`gfx1151`). No se han documentado requisitos para NVIDIA A100, H100 o RTX 4090 en la información disponible, dado que los kernels están orientados a `gfx1151`.
- **Consumer GPU:** el tamaño (53,72 GiB) excede la VRAM de GPUs consumer convencionales (RTX 4090 con 24 GB) en su forma actual; solo cabe en sistemas con memoria unificada de 128 GB como Strix Halo.
- **Opciones de despliegue:** runtime `hrx-loom 0.3.0+ciru.6` con archivos `program/control.loom` y `program/prepare.loom`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la documentación.
- **Latencia y throughput estimados:** 53,12 t/s en decodificación C1 sin especulación (pico 53,45), 69,8–81,0 t/s con MTP-2, 124,2 t/s en C4 y 153,3 t/s en C8. Prefill de 1.823 a 2.163 t/s según longitud de entrada (128K a 8K). Ancho de banda de DRAM cold saturando 227–236 GB/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento / notas |
|---|---|---|---|---|---|
| **Mistral 5 Nano 95B A7B · Ciru MASTERCLASS** | 95B (7B activos) | 1M | mistral-5-ecosystem-open-weight-license | HF (ciruai) | 53,12 t/s C1, 81 t/s MTP-2, KLD OOD 0.01487 |
| Mistral 5 Nano 95B A7B · Ciru CROWN | 95B (7B activos) | 1M | mistral-5-ecosystem-open-weight-license | HF (ciruai) | 41,13 t/s C1, 67,3 t/s MTP-2, KLD OOD 0.00874; 55,13 GiB |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B (7B activos) | no disponible | mistral-5-ecosystem-open-weight-license | HF (mistralai) | Modelo base sin cuantización Ciru |
| Stock HF MXFP8 (referencia) | 95B (7B activos) | no disponible | no disponible | HF | WT2 4K KLD 0.00351, OOD 8K KLD 0.01313 |

No se han identificado en la información disponible otros modelos directamente comparables de la misma categoría (MoE multimodal 95B con 7B activos y contexto 1M).

## Limitaciones y advertencias

- **Sesgos conocidos:** no disponible en la información proporcionada.
- **Riesgo de alucinación:** no se documenta evaluación específica; como todo LLM de gran escala, presenta riesgo de generación factualmente incorrecta, especialmente en contextos largos y en idiomas minoritarios dentro de los 10 soportados.
- **Limitaciones de contexto e idioma:** la ventana de 1M está documentada, pero el rendimiento fino en los extremos (más allá de 256K) no está verificado; los idiomas fuera de los 10 listados no están soportados de forma explícita.
- **Restricciones de licencia:** la licencia `mistral-5-ecosystem-open-weight-license` es una licencia "other" con términos específicos; es obligatorio revisar el archivo `LICENSE.md` antes de uso comercial.
- **Hardware específico:** los kernels y el formato `hrx-loom` están optimizados para AMD `gfx1151` (Strix Halo); no hay rutas de ejecución documentadas para CUDA/NVIDIA.
- **Dependencia del runtime:** requiere `hrx-loom 0.3.0+ciru.6`, que no es un runtime estándar del ecosistema (vLLM, llama.cpp, TGI, Ollama).
- **Caveats para producción:** las cifras KLD se midieron mediante evaluación offline top-128 contra el oracle BF16; los bench de concurrencia C3, C5–C7 se añadieron el 26/12/2026 y la validación de hasta 768 imágenes por conversación es reciente (posible falta de rodaje en producción).
- **Visión:** soporta hasta 3.079 tokens por imagen (1540×1540); las entradas de mayor resolución o vectores con más imágenes simultáneas pueden degradar la latencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ciruai/Mistral-5-Nano-95B-A7B-Ciru-MASTERCLASS
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Release hermana (CROWN): https://huggingface.co/ciruai/Mistral-5-Nano-95B-A7B-Ciru-CROWN
- Licencia: LICENSE.md dentro del repositorio
- Otros enlaces (papers, blogs, demos): no disponible en la información proporcionada
