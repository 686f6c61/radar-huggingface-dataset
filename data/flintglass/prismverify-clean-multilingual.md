# flintglass/PrismVerify-Clean-Multilingual

## Resumen

PrismVerify-Clean-Multilingual es un clasificador de texto encoder-only de 307 millones de parámetros desarrollado por Flintglass Labs, afinado a partir de `jhu-clsp/mmBERT-base`. Su tarea es la verificación de groundedness en pipelines RAG: dada una afirmación (claim) y un contexto recuperado, clasifica la relación en tres clases (`FAITHFUL`, `CONTRADICTION`, `UNSUPPORTED`), lo que permite detectar alucinaciones y afirmaciones no respaldadas por las fuentes.

El modelo destaca por su enfoque multilingüe (la model card declara más de 1.800 idiomas) con una ventana de contexto de 8K tokens, y por distribuirse también en formato ONNX cuantizado en INT8 (~1,1 GB) para inferencia en CPU con latencias de milisegundos. Es relevante ahora porque ofrece una alternativa ligera y de licencia permisiva (Apache-2.0) para el filtrado rápido de salidas de LLM en sistemas RAG, complementando a verificadores generativos más costosos.

Su entrenamiento se realizó íntegramente sobre corpus sintéticos contrafactuales propios (Clean y Hard), sin datos de benchmarks conocidos como RAGTruth o HaluEval, lo que conviene tener en cuenta al evaluar su generalización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (ModernBERT, base `jhu-clsp/mmBERT-base`) |
| Parametros totales | 307.532.547 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8K tokens (la model card indica 8K; el ejemplo de uso trunca a 2048) |
| Tipos de cuantizacion | FP32 (ONNX), INT8 per-channel QUInt8 (ONNX) |
| Idiomas soportados | Inglés y multilingüe (la model card declara más de 1.800 idiomas) |
| Licencia | Apache-2.0 (modelo base MIT) |
| Formato de pesos | safetensors, ONNX (`model.onnx`, `model_quantized.onnx`) |

## Arquitectura y entrenamiento

El modelo es un encoder Transformer de tipo ModernBERT, derivado de `jhu-clsp/mmBERT-base` (MIT), con 307,5 millones de parámetros y una ventana de contexto de 8K tokens. La cabeza de clasificación produce tres logits correspondientes a las clases `FAITHFUL`, `CONTRADICTION` y `UNSUPPORTED`.

El entrenamiento se realizó exclusivamente sobre corpus sintéticos contrafactuales de licencia Apache-2.0: `PrismVerify-Clean-Corpus/train` (4.000 pares contrafactuales, 8.000 filas) y `PrismVerify-Hard-Corpus/train` (2.536 pares, 5.072 filas). La función de pérdida combina entropía cruzada de tres clases con una pérdida de margen de ranking por pares contrafactuales. La selección de checkpoint se hizo únicamente sobre el split de validación de `PrismVerify-Clean-Corpus` (n = 800, pairwise 71,25%), eligiéndose la época 5, y se evaluó una sola vez sobre los splits de test intactos. La model card subraya que no se usaron RAGTruth, Yelp, MS MARCO, HaluEval/OpenDialKG ni DocNLI.

## Capacidades

- Clasificación de groundedness en tres clases (`FAITHFUL`, `CONTRADICTION`, `UNSUPPORTED`) para pares claim-contexto.
- Detección de alucinaciones y afirmaciones no respaldadas en salidas de sistemas RAG.
- Verificación multilingüe (la model card declara más de 1.800 idiomas).
- Procesamiento de contextos largos de hasta 8K tokens.
- Inferencia en CPU mediante exportación ONNX cuantizada en INT8.
- No soporta generación de texto, tool calling, agentes ni visión: es un clasificador encoder-only.

## Casos de uso

- Filtrado rápido de respuestas RAG en producción: antes de devolver una respuesta generada al usuario, el clasificador evalúa cada afirmación contra los documentos recuperados y marca como `CONTRADICTION` o `UNSUPPORTED` las que no estén respaldadas, con latencia de milisegundos en CPU.
- Triage previo a verificación generativa: en arquitecturas híbridas, este encoder descarta los casos claramente `FAITHFUL` y solo enruta los dudosos o numéricos a un verificador generativo más costoso (la model card recomienda enrutar la verificación financiera/numérica a sus modelos Reason-First).
- Moderación de contenido factual en atención al cliente: comprobar que las respuestas automáticas sobre políticas, SLA o condiciones contractuales coinciden con la documentación interna antes de enviarlas.
- Auditoría de resúmenes automáticos: verificar que cada frase de un resumen generado está respaldada por el documento original, marcando afirmaciones añadidas o contradictorias.
- Control de calidad en pipelines de generación aumentada multilingüe: al soportar más de 1.800 idiomas, permite aplicar el mismo filtro de groundedness a contenidos en varios idiomas sin desplegar un verificador por idioma.
- Detección de contradicciones en bases de conocimiento: comparar afirmaciones extraídas de distintas fuentes contra un contexto de referencia para señalar inconsistencias antes de indexarlas.
- Evaluación offline de sistemas LLM: puntuar automáticamente la fidelidad de conjuntos de respuestas generadas respecto a sus contextos, como métrica de regresión en CI/CD.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre splits de test intactos:

| Modelo | Clean pairwise ↑ | Clean F1 ↑ | Clean FPR ↓ | Clean 3-clase ↑ | Clean FinQA pairwise ↑ | Hard pairwise ↑ | Hard F1 ↑ | Tamano ONNX INT8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| PrismVerify-Clean-Small (`mmBERT-small`) | 60,00% | 76,28% | 13,20% | 77,70% | 41,63% | 77,30% | 88,21% | 534,3 MB |
| **PrismVerify-Clean-Multilingual (`mmBERT-base`)** | **70,60%** | **82,43%** | **8,40%** | **83,10%** | **51,67%** | **83,49%** | **91,21%** | **1114,4 MB** |
| PrismVerify-Clean-Large (`ModernBERT-large`) | 80,20% | 89,07% | 6,60% | 89,00% | 61,24% | 89,31% | 94,67% | 1320,6 MB |

Datos de exportación ONNX:

| Exportacion | Tamano | Notas |
|---|---|---|
| `onnx/model.onnx` (FP32) | 1230,7 MB | Diferencia máxima absoluta frente a PyTorch: 1,53e-05 |
| `onnx/model_quantized.onnx` (INT8 QUInt8 per-channel) | 1114,4 MB | Coincidencia de argmax con PyTorch: True; diferencia máxima: 0,9454; latencia CPU batch-2: 112,9 ms |

La model card advierte de que en `financial_numerical_qa` (verificación aritmética multi-paso) los clasificadores encoder-only tienen límites intrínsecos (51,67% pairwise) frente a los verificadores generativos Reason-First de la misma familia (96,17% y 95,69% en FinQA pairwise).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo en FP32 ocupa ~1,2 GB de pesos; en INT8 ONNX ~1,1 GB. Con activaciones y overhead, cabe holgadamente en GPUs consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU moderna; para lotes grandes, A100/H100 o RTX 4090; para uso individual, RTX 3060 o superior es suficiente.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer actual (incluso integradas si se usa ONNX INT8 en CPU).
- Opciones de despliegue: Transformers (PyTorch), ONNX Runtime (CPU o GPU), y cualquier servidor compatible con modelos de clasificación de Transformers (por ejemplo, TGI o vLLM en modo clasificación, aunque no están verificados en la documentación).
- Latencia y throughput estimados: 112,9 ms por lote de 2 en CPU con ONNX INT8 (dato publicado). En GPU la latencia será inferior; no se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Clean pairwise | Hard pairwise | Licencia | Formato |
|---|---|---|---|---|---|---|
| **PrismVerify-Clean-Multilingual** | 307M | 8K | 70,60% | 83,49% | Apache-2.0 | safetensors, ONNX |
| PrismVerify-Clean-Small | menor (`mmBERT-small`) | no disponible | 60,00% | 77,30% | Apache-2.0 | safetensors, ONNX |
| PrismVerify-Clean-Large | mayor (`ModernBERT-large`) | no disponible | 80,20% | 89,31% | Apache-2.0 | safetensors, ONNX |
| PrismVerify-Clean-27B / 35B-A3B | 27B / 35B MoE | no disponible | no disponible (FinQA pairwise 95,69% / 96,17%) | no disponible | no disponible en la informacion | no disponible |

No se dispone en la información proporcionada de comparativas con verificadores de groundedness de terceros (por ejemplo, basados en RAGTruth); no disponible.

## Limitaciones y advertencias

- Evaluado exclusivamente sobre corpus sintéticos propios con el mismo pipeline generador que el entrenamiento; la generalización a datos reales de producción no está verificada.
- En verificación aritmética o financiera multi-paso su rendimiento cae al 51,67% pairwise; la propia model card recomienda enrutar esos casos a un verificador generativo.
- Riesgo de sesgo derivado de los datos sintéticos contrafactuales, cuya composición y cobertura idiomática real no se detalla más allá de la declaración de multilingüismo.
- La ventana de contexto es de 8K tokens, pero el ejemplo oficial trunca a 2048; conviene validar el comportamiento con contextos largos reales.
- La cuantización INT8 introduce una diferencia máxima de 0,9454 en logits frente a PyTorch (aunque el argmax coincide), lo que puede afectar a casos límite.
- Licencia Apache-2.0 permisiva para uso comercial; el modelo base `jhu-clsp/mmBERT-base` es MIT y su aviso se conserva en el repositorio.
- El modelo solo clasifica; no genera explicaciones ni justificaciones de la decisión.

## Enlaces

- Hugging Face: https://huggingface.co/flintglass/PrismVerify-Clean-Multilingual
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Corpus de entrenamiento Clean: https://huggingface.co/datasets/flintglass/PrismVerify-Clean-Corpus
- Corpus de entrenamiento Hard: https://huggingface.co/datasets/flintglass/PrismVerify-Hard-Corpus
- Verificador generativo 35B-A3B: https://huggingface.co/flintglass/PrismVerify-Clean-35B-A3B
- Verificador generativo 27B: https://huggingface.co/flintglass/PrismVerify-Clean-27B
