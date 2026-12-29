# kataguru/Ling-3.3-Flash-QuantWise-v4.1-GGUF

## Resumen

Ling-3.3-Flash-QuantWise-v4.1-GGUF es una cuantización asimétrica en formato GGUF del modelo inclusionAI/Ling-3.3-flash, publicada por el usuario kataguru bajo el método QuantWise 4.1. El modelo base es un Mixture of Experts (MoE) de arquitectura bailingmoe3 con 564.013.730.368 parámetros totales (aproximadamente 560B) y unos 25B parámetros activos, distribuidos en 72 capas (4 densas y 68 MoE con 512 expertos y top-8) con una ventana de contexto de 1M tokens. Incorpora atención híbrida KDA/MLA con Compressed Sparse Attention y una torre de visión integrada qwen3_moe_vit, lo que lo convierte en un modelo multimodal image-text-to-text.

La relevancia de esta publicación reside en que ofrece una cuantización GGUF lista para llama.cpp con tres niveles de precisión (Good, Medium y Small) que preservan íntegramente los 512 expertos de las 68 capas MoE sin poda, manteniendo el backbone en alta precisión (Q8_0/F32) mientras se reduce la precisión únicamente en los tensores enrutados. El método QuantWise 4.1 aplica asimetría estricta (DOWN > GATE/UP) y calibración multilingüe mediante importance matrix sobre 80 fragmentos multilingües. El modelo se distribuye con licencia MIT y se etiqueta como "uncensored" por el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | bailingmoe3 (MoE híbrido KDA/MLA + Compressed Sparse Attention) con torre de visión qwen3_moe_vit |
| Parámetros totales | 564.013.730.368 (~560B) |
| Parámetros activos | ~25B (top-8 de 512 expertos) |
| Longitud de contexto | 1M tokens (según el autor; en las pruebas en vivo se usó n_ctx de 2048 y 32768) |
| Tipos de cuantización | GGUF asimétrico QuantWise 4.1: Good (3.86 bpw), Medium (3.03 bpw), Small (2.22 bpw); backbone en Q8_0/F32; MoE en IQ4_XS/IQ3_S (Good), IQ3_S/IQ2_S (Medium), IQ2_S/IQ1_M (Small); mmproj en BF16 y Q8_0 |
| Idiomas soportados | no disponible (la model card menciona calibración multilingüe y verificación en finés, pero no lista idiomas oficiales) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), con shards divididos por debajo de 38 GiB y SHA256SUMS.txt; mmproj GGUF para visión |

## Arquitectura y entrenamiento

El modelo base Ling-3.3-flash emplea la arquitectura bailingmoe3: 72 capas en total, de las cuales 4 son densas y 68 son capas MoE con 512 expertos cada una y enrutamiento top-8. La atención combina mecanismos KDA y MLA con Compressed Sparse Attention (tensores indexer.*), y el modelo integra una torre de visión qwen3_moe_vit para entrada image-text-to-text. La ventana de contexto declarada alcanza 1M tokens.

La cuantización QuantWise 4.1 (DOI 10.5281/zenodo.25700661) no aplica poda (0% pruning): los 512 expertos × 68 capas MoE (1.666 tensores) se conservan intactos. El backbone completo (token_embd, output, capas densas blk.0..3, todos los tensores attn_*, ssm_*, shexp, indexer.*, routers y norms) permanece en alta precisión (Q8_0/F32), mientras que los tensores MoE enrutados reciben precisión asimétrica estricta: ffn_down_exps con mayor precisión que ffn_gate_exps y ffn_up_exps. La calibración imatrix se calculó directamente sobre Ling-3.3-Flash con 80 fragmentos multilingües, 1.028 entradas de importance matrix y 99,8% de cobertura de expertos. No se dispone de información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno.
- Generación de código: verificado en vivo con una implementación iterativa de fib(n) en Python correcta en 4 líneas.
- Capacidades multilingües: calibración imatrix multilingüe y verificación de fluidez en finés.
- Visión multimodal: entrada image-text-to-text mediante mmproj (qwen3_moe_vit), con OCR verificado en vivo (lectura literal de texto en imagen, codificación en 38 ms en GPU).
- Modo "uncensored": el autor reporta 0% de rechazos en consultas históricas sensibles en finés.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; la ventana de 1M tokens es compatible con flujos multi-paso.
- Capacidades de audio: no disponibles.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana declarada de 1M tokens, manteniendo coherencia en hilos extensos de soporte.
- Generación de código en producción: verificado con implementaciones correctas en Python; puede integrarse en pipelines de revisión o generación de código, aunque el soporte de tool calling no está documentado.
- Análisis documental con OCR: la torre de visión qwen3_moe_vit con mmproj Q8_0 permite extraer texto literal de imágenes (verificado en vivo con 38 ms de codificación), útil para digitalización de documentos y extracción de datos.
- Asistentes multilingües: la calibración imatrix multilingüe y la fluidez verificada en finés lo hacen adecuado para despliegues en idiomas europeos menos representados.
- Investigación histórica y análisis sin censura: el autor verifica respuestas factuales directas sobre temas históricos sensibles, útil para aplicaciones que requieren respuestas sin rechazos.
- Despliegue en hardware de gama alta con offload híbrido GPU/CPU: los tiers Small y Medium permiten ejecución en configuraciones como 2× RTX 5090 + 2× RTX 5060 Ti (96 GiB VRAM) o Mac Studio de 256 GB, con offload selectivo de tensores MoE a CPU mediante -ot.
- Evaluación comparativa de cuantizaciones MoE: los tres tiers (Good/Medium/Small) permiten estudiar el impacto de la precisión asimétrica en calidad frente a tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente verificaciones en vivo cualitativas (fluidez en finés, código Python, auditoría de censura, OCR de visión) y una medición de throughput: 2,01–2,13 tok/s en el tier Small (145,7 GiB) sobre 96 GiB VRAM + 33 GiB RAM libres, limitado por paginación mmap desde SSD (~29 GiB).

## Requisitos de hardware

- VRAM/RAM estimada según tier (sin spill a SSD): Good (253,2 GiB) requiere ≥280 GiB (p. ej. Mac Studio de 512 GB o EPYC + GPU); Medium (198,8 GiB) requiere ≥224 GiB (p. ej. Mac Studio de 256 GB o 192 GB RAM + 48 GB GPU); Small (145,7 GiB) requiere ≥164 GiB (p. ej. 128–192 GB RAM + 48–96 GB VRAM o 192–256 GB unificada).
- mmproj de visión: BF16 (871 MiB) o Q8_0 (591 MiB), emparejable con cualquier tier.
- GPU recomendadas: el autor verificó en 2× RTX 5090 + 2× RTX 5060 Ti (96 GiB VRAM, SM120a CUDA). No cabe en GPU consumer de una sola unidad (RTX 4090, 24 GB) sin offload masivo a RAM/SSD.
- Despliegue: llama.cpp desde la rama ling-3.3 (XylolabsInc/llama.cpp) hasta que se fusione el PR en ggml-org/llama.cpp; binarios llama-server, llama-completion y llama-mtmd-cli. Compilación con GGML_CUDA=ON o GGML_METAL=ON en Apple Silicon.
- Offload híbrido: ejemplo oficial con -ot en una sola cadena separada por comas para enviar tensores ffn_(down|gate|up)_exps de capas concretas a CPU.
- Latencia y throughput: 2,01–2,13 tok/s en Small con 96 GiB VRAM + 33 GiB RAM libres (limitado por paging SSD); codificación de visión 38 ms en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ling-3.3-Flash-QuantWise-v4.1-GGUF (este) | ~560B totales / ~25B activos | 1M | MIT | GGUF en HF, requiere rama ling-3.3 de llama.cpp |
| inclusionAI/Ling-3.3-flash (base) | ~560B totales / ~25B activos | 1M | no disponible en esta ficha | Pesos originales en HF |
| Alternativas MoE de escala similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otros modelos MoE de escala comparable en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni benchmarks; las verificaciones en vivo son cualitativas y limitadas.
- Requisito de runtime no estándar: la arquitectura bailingmoe3 con Compressed Sparse Attention (indexer.*) exige compilar llama.cpp desde la rama ling-3.3 de XylolabsInc hasta que se fusione el PR upstream; no funciona con builds estándar de llama.cpp.
- Hardware muy exigente: incluso el tier Small (145,7 GiB) supera la VRAM de GPUs consumer individuales; el throughput medido (2,01–2,13 tok/s) está limitado por paging SSD cuando el modelo no cabe en RAM+VRAM.
- Idiomas oficiales no documentados: la model card no lista idiomas soportados; la verificación se limita a finés e inglés implícito.
- Etiqueta "uncensored": el autor reporta 0% de rechazos en temas históricos sensibles; esto implica ausencia de salvaguardas de contenido, con los riesgos de uso y cumplimiento normativo que conlleva en producción.
- Precisión agresiva en tiers bajos: Small usa IQ2_S/IQ1_M en tensores MoE enrutados (2,22 bpw efectivos), con degradación de calidad potencialmente significativa no cuantificada en benchmarks.
- Licencia MIT: permite uso comercial, pero el modelo base inclusionAI/Ling-3.3-flash no tiene licencia detallada en esta información; conviene verificar la licencia del modelo base antes de uso comercial.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Contexto: aunque se declara 1M tokens, las pruebas en vivo usaron n_ctx de 2048 y 32768; el rendimiento real a contextos muy largos no está verificado.

## Enlaces

- Hugging Face: https://huggingface.co/kataguru/Ling-3.3-Flash-QuantWise-v4.1-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Método QuantWise 4.1 (Zenodo): https://doi.org/10.5281/zenodo.25700661
- Rama llama.cpp ling-3.3: https://github.com/XylolabsInc/llama.cpp
