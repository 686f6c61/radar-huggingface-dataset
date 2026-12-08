# dgaglioni/Hy4-Flash-W8A16-EngramINT8

## Resumen

Hy4-Flash-W8A16-EngramINT8 es un checkpoint cuantizado del modelo multimodal Tencent Hy4-flash, publicado por el usuario dgaglioni. Se trata de un transformer de tipo mixture-of-experts (MoE) con 220.252.651.774 parámetros totales (11,3B activos en texto y 0,43B en visión), contexto nativo de 1M tokens y un drafter de decodificación especulativa DFly2 integrado. El modelo base es capaz de procesar imagen y texto (pipeline image-text-to-text) mediante un codificador visual SigLIP2-So400m de 27 capas.

La contribución de este checkpoint es una receta de cuantización híbrida: los expertos MoE enrutados se almacenan en W8A16 con `compressed-tensors` (INT8 simétrico por grupos de 128 columnas, empaquetado en int32 con escalas BF16), mientras que las tablas de embedding Engram (63,5B parámetros en cuatro capas) se comprimen a INT8 simétrico por fila con escala BF16. El resto del modelo —atención, expertos compartidos, MLP densa de la capa 0, drafter DFly2, embeddings de tokens, `lm_head` y codificador de visión— permanece en BF16 sin cuantizar.

El resultado es una reducción del espacio en disco de 294,32 GB (BF16 con Engram sin comprimir) a 232,28 GB, un ahorro de 62,04 GB, preservando la ventana de 1M tokens, la capacidad multimodal y la decodificación especulativa. Es relevante para quienes necesitan desplegar un MoE multimodal de gran tamaño en clústeres de 4 o más GPU de 24 GB (≥96 GB de VRAM) manteniendo la máxima fidelidad en modo instruct/directo. La licencia es la Tencent HY, no estándar y con posibles restricciones de uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (atención híbrida DSA + SWA MLA + Indexer, capas Engram, drafter DFly2) |
| Parámetros totales | 220.252.651.774 (220,25B) |
| Parámetros activos | 11,3B en texto + 0,43B en visión (por token) |
| Longitud de contexto | 1M tokens nativo |
| Tipos de cuantización | W8A16 en expertos MoE enrutados (INT8 simétrico grupo-128); INT8 simétrico por fila en tablas Engram; resto en BF16/F32 |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (licencia propia de Tencent, enlazada en el repo base) |
| Formato de pesos | safetensors (148 shards), `compressed-tensors` pack-quantized para expertos; I8 + BF16 scale para Engram |
| Tamaño del repo | 232,3 GB (216,32 GiB) |
| Modelo base | tencent/Hy4-flash |
| Pipeline | image-text-to-text |
| Descargas / likes | 53 / 0 |

## Arquitectura y entrenamiento

La arquitectura combina atención híbrida con 12 capas DSA (DeepSeek Sparse Attention), 30 capas SWA MLA (Multi-head Latent Attention con ventana deslizante) y un módulo Indexer, sobre 41 capas MoE con 512 expertos enrutados por capa y expertos compartidos. Incluye cuatro capas Engram (1, 11, 21 y 31) con tablas de embedding multi-cabeza que suman 63,5B parámetros, y un MLP denso en la capa 0. El codificador visual es SigLIP2-So400m (27 capas, 0,43B parámetros). El drafter especulativo DFly2 tiene 5 capas y 0,85B parámetros.

El proceso de cuantización aplicado en este checkpoint no modifica los pesos del modelo base más allá de la compresión numérica: los expertos enrutados (`gate_proj`, `up_proj`, `down_proj` de las 41 capas × 512 expertos) se cuantizaron con INT8 simétrico de grupo 128, con búsqueda de escalas mediante norma L2.4 y MSE sobre la rejilla BF16 representable (`GRID=100`, `MAXSHRINK=0.20`, `PATIENCE=5`), empaquetando enteros con signo desplazados a uint8 y cuatro valores por int32 little-endian. Las tablas Engram se comprimieron a INT8 por fila con escala BF16. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno con contexto de hasta 1M tokens.
- Procesamiento de imagen y texto (image-text-to-text) mediante el codificador SigLIP2-So400m.
- Modo thinking y modo directo/instruct: la model card reporta evaluaciones separadas con razonamiento activado y desactivado.
- Decodificación especulativa integrada mediante el drafter DFly2, que acelera la generación sin modelo auxiliar externo.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades de agente y razonamiento multi-paso: la model card menciona cargas de trabajo "thinking / agentic" como caso de uso recomendado para la variante Full-W8A16, lo que sugiere soporte, aunque sin detalle técnico.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistencia conversacional de largo alcance: el contexto nativo de 1M tokens permite mantener conversaciones o documentos completos en memoria sin truncamiento, adecuado para atención al cliente con historial extenso o análisis de expedientes.
- Análisis de documentos con imágenes: al combinar el codificador SigLIP2 con el tronco de texto, puede procesar capturas, diagramas o páginas escaneadas junto con su texto asociado en una sola pasada.
- Generación de código en pipelines: el modo thinking y la ventana de 1M tokens permiten incluir repositorios completos como contexto; requiere verificar el soporte de tool calling antes de integrarlo en CI/CD.
- Razonamiento multi-paso sobre corpus largos: útil para investigación y análisis documental donde se necesita correlacionar información dispersa a lo largo de cientos de miles de tokens.
- Despliegue en clústeres de 4 o más GPU de 24 GB: la receta W8A16 con tronco BF16 está pensada para entornos de ≥96 GB de VRAM, lo que permite servir el modelo en infraestructura de gama alta sin recurrir a cuantizaciones más agresivas.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la pérdida de fidelidad de W8A16 frente a BF16 en tareas de razonamiento (la model card reporta 124/150 en modo think-off y 129/150 en think-on sobre el conjunto club-3090 8-Pack Quality).
- Investigación sobre decodificación especulativa: el drafter DFly2 integrado permite estudiar el impacto del speculative decoding en latencia y throughput sin infraestructura adicional.

## Benchmarks y rendimiento

| Benchmark | Configuración | Resultado |
|---|---|---|
| club-3090 8-Pack Quality (pass@1) | think-off, benchlocal-cli v0.11.0, club-3090@d2b5cce1 | 124/150 |
| club-3090 8-Pack Quality (pass@1) | think-on, benchlocal-cli v0.11.0, club-3090@d2b5cce1 | 129/150 (86%) |
| club-3090 8-Pack Quality (pass@3) | think-on | 134/150 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores provienen de la model card y corresponden a un conjunto de evaluación propio del autor.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 232,28 GB en disco; para inferencia completa en BF16/INT8 se recomienda un mínimo de 96 GB de VRAM (4 × 24 GB), según la propia model card.
- GPU recomendadas: 4 o más RTX 3090/4090 (24 GB cada una) para el mínimo; configuraciones de 6 × 24 GB (144 GB) o GPU de datacenter (A100 80 GB, H100 80 GB) para mayor margen y expertos MoE residentes.
- No cabe en una única GPU de consumo: el tamaño total de 220B parámetros y 232 GB de pesos lo impide incluso con cuantización INT8.
- Opciones de despliegue: exclusivamente QEngine con el port Tensor-Parallel de Hy4-flash (rama `hy4-flash` del repositorio dgaglioni/QEngine). vLLM, SGLang y Transformers no cargan las tablas Engram I8 + BF16 scale sin un parche de loader.
- Latencia y throughput: la model card reporta para la variante Full-W8A16 mejoras de +30% en prefill de 90K y +52% en decode de 10K sobre 4 × RTX 3090, pero no se proporcionan cifras absolutas de latencia ni tokens por segundo para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-Flash-W8A16-EngramINT8 (este) | 220,25B (11,3B activos) | 1M | W8A16 expertos + INT8 Engram + BF16 tronco | tencent-hy-license | Hugging Face, requiere QEngine |
| dgaglioni/Hy4-Flash-FullW8A16-EngramINT8 | 220,25B (11,3B activos) | 1M | W8A16 también en tronco no enrutado y DFly2 | tencent-hy-license | Hugging Face, requiere QEngine; 226,60 GB |
| tencent/Hy4-flash (base) | 220,25B (11,3B activos) | 1M | BF16 | tencent-hy-license | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: solo QEngine (rama `hy4-flash`) carga las tablas Engram en formato I8 + BF16 scale; vLLM, SGLang y Transformers estándar fallan sin parche de loader.
- Licencia no estándar: la tencent-hy-license puede imponer restricciones al uso comercial; es necesario revisar el texto completo antes de desplegar en producción.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingüe sin evaluación previa.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo, requiere validación en dominios críticos.
- Sesgos: no documentados en la model card.
- Pérdida de fidelidad por cuantización: aunque la model card reporta resultados cercanos a la variante Full-W8A16 en el conjunto club-3090, no se ofrecen comparaciones sistemáticas frente al modelo BF16 original en tareas estándar.
- Requisito de hardware elevado: mínimo 96 GB de VRAM en 4 GPU, lo que excluye el despliegue en una sola GPU de consumo.
- Fecha de creación del repositorio (2026-12-05) y escasa tracción (53 descargas, 0 likes): comunidad reducida, menor probabilidad de soporte y validación independiente.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/dgaglioni/Hy4-Flash-W8A16-EngramINT8
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia del modelo base: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- Variante Full-W8A16: https://huggingface.co/dgaglioni/Hy4-Flash-FullW8A16-EngramINT8
- QEngine, rama hy4-flash: https://github.com/dgaglioni/QEngine/tree/hy4-flash
- QEngine upstream: https://github.com/bpx03/QEngine
- PR #65 de QEngine: https://github.com/bpx03/QEngine/pull/65
- PR #66 de QEngine: https://github.com/bpx03/QEngine/pull/66
- PR #67 de QEngine: https://github.com/bpx03/QEngine/pull/67
