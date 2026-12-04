# flintglass/PrismVerify-Small

## Resumen

PrismVerify-Small es un clasificador de texto especializado en la deteccion de alucinaciones y la verificacion de fidelidad (groundedness) en pipelines RAG, desarrollado por Flintglass Labs. Se construye sobre el backbone `jhu-clsp/mmBERT-small` (140 millones de parametros) y clasifica una afirmacion frente a un contexto recuperado en tres categorias: `FAITHFUL`, `CONTRADICTION` y `UNSUPPORTED`. Su propuesta de valor principal es una ventana de contexto nativa de 8.192 tokens, que permite verificar afirmaciones contra bloques de documentos recuperados de varios chunks sin truncar, un escenario habitual en produccion donde los detectores clasicos limitados a 512 tokens fallan.

El modelo resuelve un problema concreto: la mayoria de los detectores heredados (HHEM, DeBERTa-v3-NLI) truncan a 512 tokens o agotan memoria en contextos multi-documento de 4K-6.5K tokens, mientras que los detectores entrenados solo con RAGTruth sobreajustan a un unico dataset. PrismVerify-Small se evalua de forma identica sobre RAGTruth, HaluEval, DocNLI y LongRAG-8K, con un filtrado estricto anti-fuga entre entrenamiento y evaluacion.

Se distribuye en safetensors y ONNX (FP32 e INT8), con licencia Apache 2.0 sin gating, y esta disenado explicitamente para inferencia de baja latencia en CPU y entornos edge. El claim se coloca primero en la secuencia de entrada para garantizar que nunca se trunca, y la cabeza lineal incorpora calibracion post-hoc por temperature scaling (T = 1.0461).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, backbone `jhu-clsp/mmBERT-small`) para clasificacion de secuencias |
| Parametros totales | 140.642.691 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens nativos |
| Tipos de cuantizacion | ONNX INT8 incluido; ONNX FP32; safetensors en precision completa |
| Idiomas soportados | Multilingue (1.800+ idiomas via mmBERT); tags: en, es, fr, de, zh, ja, ko, ar, ru, pt, hi |
| Licencia | Apache 2.0 (sin gating, apta para uso comercial) |
| Formato de pesos | safetensors (`model.safetensors`), ONNX FP32 (563,08 MB), ONNX INT8 (436,44 MB) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 140M parametros derivado de `jhu-clsp/mmBERT-small`, con una cabeza de clasificacion lineal de tres clases (`0: FAITHFUL`, `1: CONTRADICTION`, `2: UNSUPPORTED`). La entrada sigue una plantilla fija con el claim en primer lugar y el contexto despues (`[CLAIM] ... [CONTEXT] ...`), de modo que el claim nunca se trunca cuando el contexto supera la ventana. La cabeza lineal incorpora calibracion post-hoc por temperature scaling con T = 1.0461 aplicada directamente en los pesos, de forma que las probabilidades de salida ya estan calibradas sin post-procesado adicional.

El entrenamiento utiliza el dataset `flintglass/PrismVerify-Corpus` (Apache 2.0). La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, ni si se empleo RLHF o DPO (no aplicable en un clasificador de este tipo). Si se documenta un protocolo estricto de evaluacion sin fuga: filtrado por hash exacto de pares y por shingles de 10 palabras en las respuestas contra todos los splits de evaluacion, bloqueando 3.646 elementos solapados. El modelo se evalua con umbral 0.50 sobre `hallucination_score = 1 - P(FAITHFUL)`.

## Capacidades

- Clasificacion de groundedness en tres clases: fiel, contradictorio y no soportado.
- Deteccion de alucinaciones en respuestas generadas frente a contexto recuperado (RAG).
- Verificacion de fidelidad (faithfulness) de resumenes y respuestas extractivas.
- Deteccion de contradicciones explicitas entre claim y contexto (NLI).
- Deteccion de afirmaciones no soportadas por el contexto (UNSUPPORTED), distinta de la contradiccion.
- Manejo de contextos multi-chunk de hasta 8.192 tokens sin truncar el claim.
- Capacidad multilingue (1.800+ idiomas via mmBERT), con tags explicitos para 11 idiomas.
- Salida de probabilidades calibradas directamente utilizables como score de alucinacion.
- Inferencia en CPU de baja latencia mediante ONNX Runtime INT8.
- No soporta tool calling, function calling, agentes ni generacion de texto: es exclusivamente un clasificador.

## Casos de uso

- Verificacion en pipelines RAG de produccion: insertar el modelo como paso de post-procesado tras la generacion para puntuar cada respuesta contra los chunks recuperados; su contexto de 8.192 tokens permite pasar varios chunks en una sola llamada sin truncar.
- Filtrado de respuestas en atencion al cliente automatizada: descartar o marcar respuestas con `hallucination_score` alto antes de mostrarlas al usuario, usando la salida calibrada como umbral configurable.
- Evaluacion offline de sistemas RAG: calcular metricas de fidelidad sobre un conjunto de preguntas y respuestas generadas, aprovechando que el modelo se evalua de forma consistente en RAGTruth, HaluEval y DocNLI.
- Moderacion de contenido factual en foros o wikis: detectar afirmaciones no soportadas por las fuentes citadas y derivarlas a revision humana.
- Verificacion de resumenes automaticos: comprobar que cada frase del resumen esta soportada por el documento original, clasificando las no soportadas como `UNSUPPORTED` o `CONTRADICTION`.
- Despliegue en edge o entornos sin GPU: el ONNX INT8 (436 MB) permite ejecutar la verificacion en CPU con latencia baja, adecuado para servicios con restricciones de hardware.
- Auditoria de agentes multi-paso: verificar las afirmaciones intermedias de un agente contra el contexto acumulado antes de continuar la cadena de razonamiento.
- Filtrado previo en pipelines de fact-checking: priorizar candidatos a revision humana ordenando por score de alucinacion.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados a umbral 0.50 con filtrado anti-fuga:

| Modelo | Ctx max | Salida | RAGTruth F1 (AUROC) | HaluEval F1 | DocNLI F1 | LongRAG-8K F1 (FPR) | Media 4-bench F1 |
|---|---|---:|---:|---:|---:|---:|---:|
| PrismVerify-Large (395M) | 8.192 | 3 clases | 0,741 (0,878) | 0,906 | 0,676 | 0,896 (9,2%) | 0,805 |
| PrismVerify-Multilingual (307M) | 8.192 | 3 clases | 0,729 (0,866) | 0,906 | 0,549 | 0,857 (12,8%) | 0,760 |
| **PrismVerify-Small (140M)** | 8.192 | 3 clases | 0,722 (0,866) | 0,911 | 0,541 | 0,860 (10,0%) | **0,759** |
| lettucedect-large-modernbert | 8.192 | Token | 0,776 (0,901) | 0,633 | 0,579 | 0,798 (7,8%) | 0,697 |
| lettucedect-base-modernbert | 8.192 | Token | 0,718 (0,857) | 0,647 | 0,603 | 0,756 (15,6%) | 0,681 |
| vectara/HHEM-2.1-Open | 512* | Binaria | 0,613 (0,826) | 0,628 | 0,492 | OOM (>178 GB) | — |
| DeBERTa-v3-large-NLI | 512 | NLI | 0,213 (0,679) | 0,673 | 0,681 | 0,641 (55,0%) | 0,552 |

Nota de la model card: HHEM-2.1-Open usa atencion T5 personalizada sin recorte y agoto memoria (>178 GB de VRAM en NVIDIA B200) en contextos multi-chunk de 4K-6.5K tokens en LongRAG-8K.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (563 MB de pesos ONNX); en torno a 0,5 GB en INT8 (436 MB).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM (GTX 1650, RTX 3060, T4). No requiere A100 ni H100.
- Cabe en cualquier GPU consumer moderna e incluso en CPU sin GPU dedicada.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime (CPU o GPU), text-embeddings-inference (tag `text-embeddings-inference`), endpoints compatibles (tag `endpoints_compatible`). No se documenta soporte explicito de vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no se publican cifras concretas de latencia o throughput en la informacion disponible; la model card enfatiza inferencia rapida en CPU mediante ONNX INT8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salida | Media 4-bench F1 | Licencia |
|---|---:|---:|---|---:|---|
| PrismVerify-Small | 140M | 8.192 | 3 clases | 0,759 | Apache 2.0 |
| PrismVerify-Multilingual | 307M | 8.192 | 3 clases | 0,760 | Apache 2.0 |
| lettucedect-large-modernbert | no disponible | 8.192 | Token | 0,697 | no disponible |
| vectara/HHEM-2.1-Open | no disponible | 512 | Binaria | no disponible (OOM en long-context) | no disponible |
| DeBERTa-v3-large-NLI | no disponible | 512 | NLI | 0,552 | no disponible |

PrismVerify-Small obtiene la segunda mejor media agregada de la comparativa (0,759), superando a lettucedect-large en HaluEval (0,911 frente a 0,633) y en LongRAG-8K (0,860 frente a 0,798), aunque queda por debajo en RAGTruth (0,722 frente a 0,776). Frente a HHEM-2.1-Open, la ventaja principal es el contexto de 8.192 tokens y la viabilidad en hardware modesto.

## Limitaciones y advertencias

- Es un clasificador, no un generador: no produce texto ni soporta tool calling, agentes o razonamiento multi-paso.
- Riesgo de falsos negativos: un score bajo de alucinacion no garantiza correccion factual absoluta; el modelo verifica soporte en el contexto, no verdad objetiva.
- Dependencia de la calidad del contexto: si los chunks recuperados son irrelevantes o incompletos, la clasificacion puede ser erronea.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; al ser multilingue, el rendimiento puede variar entre idiomas.
- Rendimiento inferior a alternativas especializadas en RAGTruth (lettucedect-large obtiene F1 0,776 frente a 0,722), por lo que en escenarios centrados solo en ese dataset podria no ser la mejor opcion.
- La ventana de 8.192 tokens sigue siendo limitada para contextos RAG muy extensos; contextos mayores requieren truncado o troceado.
- No se publican cifras de latencia ni throughput, lo que dificulta estimar el rendimiento real en produccion sin pruebas propias.
- Licencia Apache 2.0 permite uso comercial sin restricciones de gating, pero conviene revisar las condiciones del backbone mmBERT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismVerify-Small
- Demo interactiva: https://huggingface.co/spaces/flintglass/PrismVerify-Demo
- Dataset de entrenamiento y benchmark: https://huggingface.co/datasets/flintglass/PrismVerify-Corpus
- Modelo hermano Large (395M): https://huggingface.co/flintglass/PrismVerify-Large
- Modelo hermano Multilingual (307M): https://huggingface.co/flintglass/PrismVerify-Multilingual
- Organizacion Flintglass Labs: https://huggingface.co/flintglass
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
