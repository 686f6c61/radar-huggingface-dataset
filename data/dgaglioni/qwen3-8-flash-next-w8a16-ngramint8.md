# dgaglioni/Qwen3.8-Flash-Next-W8A16-NGramINT8

## Resumen

Qwen3.8-Flash-Next-W8A16-NGramINT8 es una versión cuantizada del modelo multimodal Qwen3.8-Flash-Next de Qwen, publicada por el usuario dgaglioni. Se trata de una cuantización nativa W8A16 (pesos INT8 simétricos por grupos de 128 con escalas BF16 y activaciones en 16 bits) combinada con una tabla de embeddings n-gram PLE cuantizada a INT8 por fila, diseñada específicamente para ejecutar el modelo en configuraciones de consumo de 2 a 4 GPU de 24 GB (48–96 GB de VRAM) mediante el motor QEngine.

El modelo base es un transformer híbrido multimodal con 48 capas (36 Gated DeltaNet y 12 Qwen Sparse Attention), arquitectura MoE de 512 expertos con top-10 selección activa, que incluye un drafter MTP de una capa y un vision encoder Qwen ViT de 27 capas. La cuantización reduce el tamaño en disco de 360 GB en BF16 a aproximadamente 173 GB, manteniendo un rendimiento cercano al modelo sin cuantizar (KL divergence de 0.03556 frente a BF16, un 92,69 % de acuerdo top-1).

Su relevancia actual radica en que demuestra una alternativa viable a FP8 y FP4 para modelos MoE de gran tamaño en hardware consumer (RTX 3090), con una degradación de calidad inferior a cuantizaciones de 4 y 3 bits (W4A16-AutoRound y EXL3) y soporte de contexto largo (1M por defecto, hasta 4M con flags).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 36 capas Gated DeltaNet + 12 capas Qwen Sparse Attention, MoE de 512 expertos con top-10 |
| Parámetros totales | No disponible (el repo pesa 185,1 GB; el modelo BF16 original 360 GB) |
| Parámetros activos | No disponible (MoE top-10 sobre 512 expertos) |
| Longitud de contexto | 1M por defecto; 2M–4M verificados mediante `--max-ctx` |
| Tipos de cuantización | W8A16 (INT8 simétrico group-128, escalas BF16, activaciones 16 bits); tabla n-gram PLE INT8 por fila; KV cache QSA INT8 por (fila, cabeza) |
| Idiomas soportados | No disponible |
| Licencia | qwen-community-1.0 (licencia `other`, con fichero LICENSE) |
| Formato de pesos | Safetensors con formato propietario `qfn-int8-v2` (`weight_packed` + `weight_scale`), manifiesto `qfn-int8-manifest.json` |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer híbrido con 48 capas compuestas por 36 capas Gated DeltaNet (basadas en state-space/atención lineal) y 12 capas de Qwen Sparse Attention. Es un modelo MoE con 512 expertos y top-10 activo por token. Incorpora además una tabla de embeddings PLE n-gram de 320 millones de filas, un drafter MTP (multi-token prediction) de una capa con 11 matrices cuantizadas y un vision encoder Qwen ViT de 27 capas con 333 tensores BF16.

El proceso de cuantización (WORKFLOW del autor: `tools/quant_int8.py --search 100 --norm 2.4`) utiliza búsqueda de factor de recorte L2.4 y cuantización INT8 simétrica por grupos de 128 con escalas BF16, además de cuantización por fila de la tabla n-gram (error relativo medio del 0,655 %, máximo del 1,131 %). Los datos de entrenamiento, composición del dataset y procesos de RLHF/DPO del modelo base no están disponibles en la información proporcionada.

Las innovaciones destacadas son la eliminación total de FP8 y FP4 en pesos, tabla n-gram y KV cache (usando INT8 nativo en todo el pipeline), la decodificación especulativa con el drafter MTP W8A16 y una gestión de memoria multinivel (streaming host-RAM para el KV cache QSA, expansión prefilling en tres niveles y balanceo de expertos por PCIe).

## Capacidades

- Generación de texto y razonamiento multi-turno (pipeline `image-text-to-text`, modelo conversacional).
- Comprensión de imágenes: el vision encoder Qwen ViT de 27 capas procesa entrada visual junto al texto.
- Soporte de contexto muy largo: 1M tokens por defecto, con 2M–4M verificados.
- Decodificación especulativa mediante drafter MTP de una capa (aumenta el throughput de código y narración).
- Capacidad MoE con 512 expertos y routing mediante sidecars (`cold_experts.json`, `expert_prior.bin`, `token_rank.bin`).
- Capacidades de generación de código: el autor reporta hasta 278,68 tok/s en decodificación, aunque no specification explícita de tool calling o function calling en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Atención al cliente automatizada: aprovechar la ventana de 1M tokens para mantener historiales de conversación extensos en un único contexto sin fragmentación, con soporte de imagen para tickets que incluyan capturas o documentos escaneados.
- Asistente de análisis documental multimodal: combinar la entrada de imágenes (ViT integrado) con contexto largo para responder preguntas sobre documentación extensa (informes, manuales, contratos) en una sola pasada.
- Generación de código en producción: con el drafter MTP y el rendimiento de decodificación reportado (248–278 tok/s en código), es adecuado para pipelines de CI/CD que requieran generación iterativa con latencia baja.
- Despliegue en infraestructura de consumo: ejecutar un modelo MoE de tamaño frontera en 4× RTX 3090 (96 GB), lo que reduce el coste frente a servidores con A100/H100 para prototipos y entornos de desarrollo con contexto de hasta 1M.
- Investigación en cuantización de MoE: disponible como caso de referencia para estudiar W8A16 frente a W4A16 y EXL3, con métricas KL publicadas y dataset de logits BF16 para reproducibilidad.
- Procesamiento de grandes volúmenes con contexto extendido: escenarios de summarización de libros, correos o logs con hasta 2M–4M tokens usando las flags de contexto extendido y el KV cache en RAM host.
- Sistemas de análisis de imágenes con seguimiento conversacional: soporte de imagen a demanda (`QE_VISION_ONDEMAND=1`) para aprovechar el ViT sin penalización permanente de VRAM.

## Benchmarks y rendimiento

| Métrica | Qwen3.8-Flash-Next-W8A16 | W4A16-AutoRound | EXL3 3.05 bpw |
|---|---|---|---|
| KL media respecto a BF16 (macro, 7 dominios) | 0,03556 | 0,114 | 0,12633 |
| Acuerdo top-1 (%) | 92,69 | No disponible | No disponible |

Datos de rendimiento del autor (4× RTX 3090, 96 GB VRAM, contexto 1M):

| Escenario | Velocidad |
|---|---|
| Decodificación narrativa | 202,61 tok/s (pico 207,11) |
| Decodificación de código | 248,3–260,9 tok/s (pico 278,68) |
| Decodificación en caliente con 952K de contexto | 197,9 tok/s |
| Decodificación con 90K de contexto | 235,2 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 48–96 GB (escenarios de 2 a 4 GPU de 24 GB); el modelo completo ocupa ~173 GB en disco, con los pesos cuantizados (~123,3 GB) residiendo en memoria GPU+host.
- GPU recomendadas por el autor: 4× RTX 3090 (sm_86) como configuración de referencia; compilación CUDA multi-arquitectura para `sm_80;86;89;90;120` (A100, H100, Blackwell compatibles).
- Cabe en consumer GPU: sí, en configuraciones de 2–4 tarjetas de 24 GB (48–96 GB), con el KV cache en RAM host mediante `--kv-ram 1`.
- Opciones de despliegue: QEngine (rama `qfn-w8a16`, versión ≥ 2.7.0) es el único motor compatible; vLLM, SGLang y Transformers estándar NO cargan `qfn-int8-v2`. Soporta `TP=2..4`, `PP` y `PP×TP` hasta 16 GPU.
- Latencia y throughput estimados: ~200 tok/s en decodificación narrativa y ~250 tok/s en código con 4× RTX 3090; contexto de 1M con `0 B` de swap.

## Comparativa con modelos similares

| Modelo | Cuantización | Tamaño en disco | KL vs BF16 | Motor compatible | Licencia |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-W8A16-NGramINT8 (este) | W8A16 + INT8 n-gram | ~173 GB | 0,03556 | QEngine | qwen-community-1.0 |
| Qwen3.8-Flash-Next W4A16-AutoRound | W4A16 | No disponible | 0,114 | No disponible | qwen-community-1.0 |
| Qwen3.8-Flash-Next EXL3 3.05 bpw | 3.05 bpw EXL3 | No disponible | 0,12633 | No disponible | qwen-community-1.0 |
| Qwen3.8-Flash-Next BF16 (base) | BF16 | 360 GB | 0 (referencia) | Transformers/vLLM/SGLang | qwen-community-1.0 |

## Limitaciones y advertencias

- Incompatibilidad de formato: el esquema `qfn-int8-v2` no es compatible con vLLM, SGLang ni Transformers estándar; requiere QEngine con la rama `qfn-w8a16` y el binario `libqflash_w8.so`.
- Riesgo de alucinación: no cuantificado; la KL de 0,03556 frente a BF16 implica desviaciones distribucionales pequeñas pero no nulas, que pueden acumularse en contextos muy largos.
- Idiomas soportados: no disponibles; no se ha documentado qué idiomas cubre el modelo base.
- Licencia `qwen-community-1.0`: debe revisarse el fichero LICENSE antes de uso comercial; es una licencia comunitaria con restricciones no detalladas en la ficha.
- Dependencia de hardware concreto: los datos de rendimiento provienen de 4× RTX 3090 y no son extrapolables a otras configuraciones sin medir.
- Precisión de la tabla n-gram INT8: error relativo medio del 0,655 % y máximo del 1,131 %, que puede afectar a la recuperación de entidades o términos de baja frecuencia.
- Cuantización de la KV cache QSA a INT8: el autor no reporta impacto específico en la calidad para contextos muy largos.
- Repo propiedad de un usuario particular (dgaglioni): el mantenimiento y los parches dependen de la continuidad del autor.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/dgaglioni/Qwen3.8-Flash-Next-W8A16-NGramINT8)
- [Modelo base Qwen/Qwen3.8-Flash-Next](https://huggingface.co/Qwen/Qwen3.8-Flash-Next)
- [Port QEngine `qfn-w8a16` (dgaglioni)](https://github.com/dgaglioni/QEngine/tree/qfn-w8a16)
- [Upstream QEngine (bpx03, PR #202)](https://github.com/bpx03/QEngine/pull/202)
- [Dataset de logits BF16 de referencia](https://huggingface.co/datasets/jyohukuchan/qwen38-flash-next-bf16-logits)
