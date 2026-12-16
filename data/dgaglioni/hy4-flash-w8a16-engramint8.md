# dgaglioni/Hy4-Flash-W8A16-EngramINT8

## Resumen

Hy4-Flash-W8A16-EngramINT8 es un checkpoint cuantizado del modelo Tencent Hy4-flash, un transformer multimodal de tipo Mixture-of-Experts (MoE) con 220.000 millones de parametros totales, 11.300 millones activos en texto y 0,43.000 millones en vision, ventana de contexto nativa de 1 millon de tokens y un drafter especulativo DFly2 integrado. Lo publica el usuario dgaglioni en Hugging Face como cuantizacion derivada del modelo base oficial `tencent/Hy4-flash`.

La cuantizacion combina expertos MoE enrutados en W8A16 (`compressed-tensors` `pack-quantized`, grupo simetrico de 128 columnas en INT8 empaquetado en I32 con escalas BF16) con tablas Engram en INT8 simetrico por fila, manteniendo en BF16 sin cuantizar la atencion, los expertos compartidos, el MLP denso de la capa L0, el drafter DFly2, los embeddings y el codificador de vision SigLIP2-So400m. El resultado reduce el peso en disco de 294,32 GB a 232,28 GB (216,32 GiB), un ahorro de 62,04 GB, conservando el soporte multimodal completo y el contexto de 1 millon de tokens.

Su relevancia practica es inmediata para despliegues de gran escala en GPU de consumo: permite ejecutar un MoE de 220.000 millones de parametros con capacidades de vision y decodificacion especulativa en configuraciones de 4 a 8 GPU de 24 GB. La contrapartida es que requiere un motor especifico (QEngine con el port `hy4-flash`) porque vLLM, SGLang y Transformers estandar no cargan de forma nativa las tablas Engram en I8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (atencion 12 DSA + 30 SWA MLA con Indexer, iHC, capas Engram) |
| Parametros totales | 220B (220.000 millones) |
| Parametros activos | 11,3B en texto + 0,43B en vision |
| Longitud de contexto | 1M tokens nativos |
| Tipos de cuantizacion | W8A16 (expertos MoE enrutados, `pack-quantized`, grupo 128 simetrico INT8 + escala BF16); INT8 simetrico por fila en tablas Engram; resto en BF16/F32 |
| Idiomas soportados | no disponible |
| Licencia | `tencent-hy-license` (licencia "other", enlazada en el repo base) |
| Formato de pesos | safetensors (148 shards, `model-00001` a `model-00148`) |
| Tamano en disco | 232,28 GB (216,32 GiB) |
| Pipeline | `image-text-to-text` |
| Modelo base | `tencent/Hy4-flash` |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 41 capas MoE, cada una con 512 expertos enrutados y expertos compartidos, ademas de un MLP denso en la capa L0. La atencion combina 12 capas DSA (DeepSeek Sparse Attention) con 30 capas SWA MLA (Multi-head Latent Attention con ventana deslizante) y un modulo FlashCompressedIndexer. Incorpora parametros iHC y cuatro capas Engram (1, 11, 21 y 31) con tablas de embedding multi-cabeza que suman 63.500 millones de parametros. El codificador de vision es SigLIP2-So400m (27 capas, 0,43B parametros). Ademas incluye un drafter especulativo DFly2 de 5 capas y 0,85B parametros para decodificacion especulativa sin perdida.

La cuantizacion de este checkpoint aplica W8A16 con grupo simetrico de 128 columnas a los expertos enrutados (`gate_proj`, `up_proj`, `down_proj`), con busqueda de rejilla L2.4-norm MSE sobre la malla representable en BF16 para que la escala almacenada coincida exactamente con la cargada en inferencia. Las tablas Engram se cuantizan a INT8 simetrico por fila con escala BF16, reduciendo de 126,72 GB a 64,68 GB. Los 434 grandes lineales no enrutados del tronco y del drafter DFly2 permanecen en BF16 en esta variante. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (con etiquetas think) y modo no-thinking.
- Generacion de codigo y matematicas: el autor reporta 27/30 y 30/30 pass@3 en LiveCodeBench v6 y 18/18 en Network Config.
- Vision: entrada image-text-to-text mediante SigLIP2-So400m, con pesos sin cuantizar.
- Soporte multimodal completo (texto e imagen) preservado tras la cuantizacion.
- Contexto largo de hasta 1 millon de tokens nativos.
- Decodificacion especulativa sin perdida con el drafter DFly2 integrado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: el autor menciona cargas de trabajo "thinking / agentic" para la variante FullW8A16; para esta variante BF16 trunk se recomienda para maxima fidelidad en ambos modos.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con historial extenso aprovechando la ventana de 1 millon de tokens, manteniendo el tronco en BF16 para maxima fidelidad en respuestas.
- Analisis de documentos largos con imagenes: ingesta de informes, facturas o articulos con figuras y extraccion de informacion gracias al pipeline image-text-to-text y al codificador SigLIP2 sin cuantizar.
- Generacion de codigo en produccion: el modelo obtiene 27/30 y 30/30 pass@3 en LiveCodeBench v6, adecuado para tareas de autocompletado y resolucion de problemas en pipelines de desarrollo.
- Razonamiento agentico multi-paso: el modo thinking y el contexto de 1M tokens permiten mantener estado de tareas largas, siempre que se use QEngine con el port `hy4-flash`.
- Investigacion y evaluacion de cuantizacion: este checkpoint sirve como referencia de fidelidad BF16 del tronco frente a la variante FullW8A16, util para medir el impacto de cuantizar el tronco en benchmarks como `club-3090`.
- Despliegue en cluster de GPU de 24 GB: con 4 o mas GPU de 24 GB (96 GB VRAM) se puede servir el modelo completo con vision y decodificacion especulativa, algo inviable con el checkpoint BF16 de 294 GB.
- Procesamiento de configuraciones de red y tareas tecnicas estructuradas: el autor reporta 18/18 en Network Config en el suite de evaluacion.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| `club-3090` 8-Pack (thinking ON) | 128-129 / 150 | 4+ x 24 GB GPU, pass@1 |
| `club-3090` 8-Pack (thinking OFF) | 124 / 150 | pass@1 |
| Suite combinada Thinking-ON (319 tareas) | 263 / 319 (82,4%) | pass@1 |
| LiveCodeBench v6 | 27/30 y 30/30 | pass@3 |
| Network Config | 18/18 | pass@3 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint pesa 232,28 GB en disco; el autor recomienda 4 o mas GPU de 24 GB (96 GB VRAM o mas) para esta variante BF16 trunk.
- GPU recomendadas: configuraciones multi-GPU de 4 a 8 x RTX 3090 (24 GB) segun el suite `club-3090`; tambien A100, H100 o GPU de 80 GB para tensor parallelism.
- Cabe en GPU de consumo: si, en configuraciones de 4 a 8 GPU de 24 GB (RTX 3090, RTX 4090); no cabe en una unica GPU de consumo.
- Opciones de despliegue: exclusivamente QEngine con el port `hy4-flash` (rama `hy4-flash` de github.com/dgaglioni/QEngine, rebasada sobre QEngine v2.4.0). vLLM, SGLang y Transformers estandar no cargan las tablas Engram en I8 sin parche de loader.
- Latencia y throughput: no disponibles en la informacion proporcionada. El drafter DFly2 integrado ofrece decodificacion especulativa sin perdida, pero no se reportan cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Hy4-Flash-W8A16-EngramINT8 (este) | 220B totales / 11,3B activos | 1M | W8A16 expertos + INT8 Engram + BF16 tronco | tencent-hy-license | 232,28 GB; recomendado para 4+ x 24 GB |
| Hy4-Flash-FullW8A16-EngramINT8 | 220B totales / 11,3B activos | 1M | W8A16 tronco + expertos + INT8 Engram | tencent-hy-license | 226,60 GB; libera ~5,9 GB VRAM y 27,6 GiB de RAM de expertos en 4 x RTX 3090; empata en 129/150 pass@1 y 134/150 pass@3 |
| tencent/Hy4-flash (BF16) | 220B totales / 11,3B activos | 1M | BF16 | tencent-hy-license | 294,32 GB; referencia sin cuantizar |

No se dispone de datos de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: solo QEngine con el port `hy4-flash` carga las tablas Engram en I8 + escala BF16; vLLM, SGLang y Transformers requieren parche de loader.
- Licencia `tencent-hy-license`: es una licencia "other" con restricciones propias del modelo base; revisar el enlace LICENSE antes de uso comercial.
- Idiomas soportados no documentados: no se puede garantizar cobertura multilingue fuera del ingles sin verificacion.
- Riesgo de alucinacion inherente a modelos de 220B con modo thinking; el autor recomienda esta variante para maxima fidelidad, pero no hay evaluaciones de factualidad publicadas.
- La cuantizacion W8A16 de expertos y INT8 de tablas Engram introduce perdida de precision frente al BF16 original; no se reportan metricas de degradacion especificas para esta variante.
- Tamano de 232 GB en disco: requiere almacenamiento NVMe y tiempo de carga considerable.
- El recuento de parametros del repo no esta verificado; no inferir tamano de pesos ni VRAM a partir de el.
- Uso en produccion: el modelo base es experimental (fecha de creacion 2026-12-05) y el ecosistema de motores compatible es limitado.

## Enlaces

- Hugging Face: https://huggingface.co/dgaglioni/Hy4-Flash-W8A16-EngramINT8
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- Variante FullW8A16: https://huggingface.co/dgaglioni/Hy4-Flash-FullW8A16-EngramINT8
- Port QEngine `hy4-flash`: https://github.com/dgaglioni/QEngine/tree/hy4-flash
- QEngine upstream: https://github.com/bpx03/QEngine
- PRs QEngine: https://github.com/bpx03/QEngine/pull/65, https://github.com/bpx03/QEngine/pull/66, https://github.com/bpx03/QEngine/pull/67
- Suite `club-3090`: https://github.com/noonghunna/club-3090
