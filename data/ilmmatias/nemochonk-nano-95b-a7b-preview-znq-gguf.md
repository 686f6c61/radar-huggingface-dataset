# ilmmatias/NemoChonk-Nano-95B-A7B-Preview-ZNQ-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-ZNQ-GGUF es un repositorio de cuantizaciones dinámicas GGUF del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario ilmmatias. Se trata de un modelo Mixture-of-Experts (MoE) de 95.192.439.439 parámetros totales y 6,7B activos, con 1M de tokens de contexto y capacidad de visión, según la model card del repositorio.

El repositorio incluye conversiones sin pérdida (BF16 GGUF con expertos enrutados nativos en MXFP4), una escala de cuantizaciones propietarias ZNQ (de ZNQ7_L a ZNQ2_S), cabezales MTP, proyector de visión (mmproj), una importance matrix de 5,73M de tokens y los corpus de calibración y evaluación. La relevancia actual radica en que permite ejecutar un MoE de 95B en hardware de consumo (hasta 32 GB de RAM + 12 GB de VRAM en la variante ZNQ2_S) mediante llama.cpp con soporte ZNQ.

El repositorio tiene 22.846 descargas y 1 like, un tamaño total de 1003,9 GB y está bajo la licencia mistral-5-ecosystem-open-weight-license. La model card advierte de que las cuantizaciones ZNQ y la imatrix están en proceso de actualización a una nueva imatrix de covarianza de rango 32, por lo que las tablas y cifras del README pueden estar temporalmente desactualizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer; el repositorio incluye cabezal MTP y proyector de visión Pixtral ViT de 30 capas (1,7B) |
| Parametros totales | 95.192.439.439 |
| Parametros activos | 6,7B (según la model card) |
| Longitud de contexto | 1M tokens (según la model card) |
| Tipos de cuantizacion | BF16, MXFP4 (expertos), ZNQ7_L, ZNQ3_L, ZNQ3_M, ZNQ3_S, ZNQ2_L, ZNQ2_M, ZNQ2_S, ZNQ6_M (MTP y mmproj), imatrix.gguf; se anuncia una nueva capa ZNQ2_XS en actualización |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (tag "other") |
| Formato de pesos | GGUF (llama.cpp); repositorio de 1003,9 GB |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de 95,2B parámetros totales con 6,7B activos, 1M de contexto y capacidad de visión. La model card menciona tensores fusionados `attn_qkv`, `attn_qkv_gate` y `ssm_beta_alpha`, lo que indica componentes de atención y de tipo SSM (state-space) en la arquitectura, además de un cabezal MTP (multi-token prediction) y un proyector de visión Pixtral ViT de 30 capas y 1,7B. No se detallan en la información disponible los datos de entrenamiento del modelo base, ni si hubo RLHF, DPO u otras fases de alineamiento.

Las cuantizaciones ZNQ se construyen a partir de una importance matrix de 5,73M de tokens (569 tensores de peso × 4 tensores de estadísticas, 99,958% de cobertura en expertos enrutados), generada con el corpus `imatrix-5M-tekken.txt` (2.800 × 2.048 tokens). El repositorio publica además el corpus de evaluación retenido `eval-500K-tekken.txt` (284 × 2.048 = 581.632 tokens) para reproducibilidad. Las cuantizaciones ZNQ requieren una build de llama.cpp con soporte ZNQ (repositorio github.com/ilmmatias/llama.cpp); las GGUF BF16, MTP, mmproj e imatrix funcionan con llama.cpp estándar siempre que los tensores fusionados se desfusionen o la build los soporte.

## Capacidades

- Generación de texto conversacional (tag "conversational" en el Hub).
- Razonamiento y matemáticas: no hay detalles específicos en la información disponible más allá de lo que implica un MoE de 95B.
- Capacidad de visión mediante el proyector `mmproj` (Pixtral ViT de 30 capas, 1,7B).
- Predicción multi-token (MTP) mediante cabezal dedicado (`blk.40` full-attention MoE + `token_embd` + `output`).
- Contexto largo de hasta 1M tokens según la model card.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (idiomas no especificados).

## Casos de uso

- Despliegue en hardware de consumo: la variante ZNQ2_S (32,7 GB, ~27,2 GiB de RAM de CPU + ~3,1 GiB de VRAM) permite ejecutar un MoE de 95B en equipos con 32 GB de RAM y 12 GB de VRAM mediante llama.cpp, algo inviable con el checkpoint BF16 (58 GB).
- Procesamiento de documentos largos: el contexto de 1M tokens permite analizar contratos, informes o bases de código completas en una sola pasada, con la ventaja de coste de un MoE de 6,7B activos.
- Asistentes conversacionales con memoria extensa: el modelo puede mantener conversaciones multi-turno con historial muy largo gracias al contexto de 1M tokens y al formato conversacional del checkpoint.
- Análisis de imágenes con texto: el proyector mmproj (Pixtral ViT) habilita tareas de visión-lenguaje como descripción de imágenes, extracción de información de capturas o documentos escaneados.
- Evaluación de cuantizaciones en pipelines de investigación: el repositorio publica corpus de calibración y evaluación, imatrix y métricas KLD/PPL, lo que permite reproducir y comparar recetas de cuantización en proyectos propios.
- Inferencia acelerada con decodificación especulativa: el cabezal MTP (5,11 GB en BF16 o 2,61 GB en ZNQ6_M) puede usarse para predicción multi-token y acelerar la generación en llama.cpp.
- Servicio de API compatible con endpoints: el tag `endpoints_compatible` facilita integrar el modelo en infraestructuras de inferencia gestionadas.

## Benchmarks y rendimiento

Evaluación de perplejidad y KLD sobre `eval-500K-tekken.txt` (284 chunks × 2.048 tokens, 581.632 tokens) frente a la referencia BF16 (`Mean PPL(base) = 3,262545 ± 0,013101`):

| Quant | Tamano (GiB / GB) | Mean PPL | ΔPPL (%) | Mean KLD | Max KLD | RMS Δp | Same Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 (referencia) | 54,02 / 58,00 | 3,2625 | 0,000% | 0,00000 | 0,00 | 0,000% | 100,00% |
| ZNQ7_L | 49,29 / 52,92 | 3,2652 | +0,080% | 0,00130 | 0,80 | 1,123% | 98,71% |
| Unsloth UD-Q3_K_XL | 46,48 / 49,91 | 3,2759 | +0,409% | 0,00600 | 11,15 | 2,432% | 97,26% |
| ZNQ3_L | 45,91 / 49,29 | 3,2753 | +0,392% | 0,00551 | 3,57 | 2,331% | 97,27% |
| ZNQ3_M | 42,87 / 46,03 | 3,2929 | +0,932% | 0,01190 | 5,45 | 3,423% | 96,27% |
| ZNQ3_S | 38,83 / 41,69 | 3,3238 | +1,877% | 0,02350 | 12,06 | 4,827% | 94,73% |
| Unsloth UD-IQ3_XXS | 38,56 / 41,40 | 3,3424 | +2,449% | 0,02941 | 10,66 | 5,315% | 94,31% |
| Unsloth UD-Q2_K_XL | 35,69 / 38,33 | 3,3632 | +3,084% | 0,03691 | 10,55 | 6,035% | 93,62% |
| ZNQ2_L | 35,50 / 38,12 | 3,3503 | +2,691% | 0,03325 | 7,48 | 5,721% | 93,73% |
| ZNQ2_M | 33,36 / 35,82 | 3,3687 | +3,255% | 0,03912 | 9,65 | 6,214% | 93,15% |
| ZNQ2_S | 30,41 / 32,65 | 3,4461 | +5,627% | 0,06274 | 11,65 | 7,828% | 91,52% |

La model card incluye también una tabla de throughput con `llama-bench` en RX 6750 XT 12 GB + Ryzen 9 9950X + 64 GiB DDR5 (parámetros `-t 16 -fa on -lm mlock -ngl 99 -ctk f16 -ctv f16 -eca 1 -ecw 2 -skr 16384 -b 2048 -ub 1024 -p 1024 -n 128 -r 10`), con columnas `pp1024` y `tg128` a profundidades d0, d32K y d64K; los valores numéricos de esa tabla no están completos en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada según variante: BF16 58,0 GB; ZNQ7_L 52,9 GB; ZNQ3_L 49,3 GB; ZNQ3_M 46,0 GB; ZNQ3_S 41,7 GB; ZNQ2_L 38,1 GB; ZNQ2_M 35,8 GB; ZNQ2_S 32,7 GB (~27,2 GiB de RAM de CPU + ~3,1 GiB de VRAM).
- La variante ZNQ2_S cabe en un equipo con 32 GB de RAM y 12 GB de VRAM (según la model card).
- GPU de referencia en las pruebas: RX 6750 XT de 12 GB junto a Ryzen 9 9950X y 64 GiB DDR5.
- GPU recomendadas para el resto de variantes: no disponibles en la información proporcionada.
- Opciones de despliegue: llama.cpp (build estándar para BF16/MTP/mmproj/imatrix; build con soporte ZNQ para las cuantizaciones ZNQ, github.com/ilmmatias/llama.cpp). No se mencionan vLLM, Ollama ni TGI.
- Throughput: se publican mediciones con `llama-bench` en RX 6750 XT 12 GB, pero los valores completos de la tabla no están disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (ZNQ GGUF) | 95,2B totales / 6,7B activos | 1M | mistral-5-ecosystem-open-weight-license | Hugging Face (ilmmatias) |
| NemoChonk-Nano-95B-A7B-Preview (checkpoint oficial) | 95,2B totales / 6,7B activos | 1M | mistral-5-ecosystem-open-weight-license | Hugging Face (mistralai) |
| Cuantizaciones Unsloth UD-* del mismo modelo | 95,2B totales / 6,7B activos | 1M | misma licencia del modelo base | Hugging Face |

La comparativa se limita al mismo modelo base en distintas recetas de cuantización; no se dispone de información sobre otros modelos de la misma categoría en la documentación proporcionada. En las métricas publicadas, ZNQ3_L supera ligeramente a Unsloth UD-Q3_K_XL en KLD medio (0,00551 frente a 0,00600) con un tamaño similar, y ZNQ2_L supera a Unsloth UD-Q2_K_XL (KLD 0,03325 frente a 0,03691).

## Limitaciones y advertencias

- La model card advierte de que las cuantizaciones ZNQ y la imatrix están en proceso de actualización a una nueva imatrix de covarianza de rango 32 y recetas refrescadas (incluida una capa ZNQ2_XS); hasta completar la subida, las tablas, tamaños y cifras de benchmarks del README pueden estar desactualizados.
- Las cuantizaciones ZNQ requieren una build de llama.cpp con soporte ZNQ; no funcionan en builds estándar.
- Las GGUF BF16, MTP y mmproj requieren que los tensores fusionados `attn_qkv`, `attn_qkv_gate` y `ssm_beta_alpha` se desfusionen o que la build los soporte.
- El visor de GGUF de Hugging Face muestra celdas de precisión en blanco para los tipos de tensor ZNQ personalizados.
- La licencia mistral-5-ecosystem-open-weight-license es de tipo "other"; deben revisarse sus términos antes de uso comercial.
- No se especifican los idiomas soportados ni datos de sesgos o alucinación en la información disponible.
- El repositorio ocupa 1003,9 GB, lo que exige espacio de almacenamiento considerable si se descargan todas las variantes.
- La variante ZNQ2_S presenta la mayor degradación de calidad (ΔPPL +5,627%, Same Top-1 91,52%), por lo que su uso en producción debe valorarse frente a variantes mayores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ilmmatias/NemoChonk-Nano-95B-A7B-Preview-ZNQ-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Build de llama.cpp con soporte ZNQ: https://github.com/ilmmatias/llama.cpp
