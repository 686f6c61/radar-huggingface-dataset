# flintglass/PrismVerify-Large

## Resumen

PrismVerify-Large es un clasificador de texto en ingles disenado especificamente para detectar alucinaciones y verificar la fidelidad de las respuestas generadas en pipelines de generacion aumentada por recuperacion (RAG). Lo desarrolla Flintglass Labs y se construye sobre el backbone `answerdotai/ModernBERT-large`, un transformer encoder de 395 millones de parametros con ventana de contexto nativa de 8.192 tokens. El modelo resuelve un problema concreto: los detectores de alucinaciones heredados truncan el contexto a 512 tokens o agotan la memoria en contextos multi-fragmento, mientras que este modelo procesa claims y contextos largos en una sola pasada.

La innovacion principal es la formulacion como clasificacion de tres clases (`FAITHFUL`, `CONTRADICTION`, `UNSUPPORTED`) con el claim colocado en primer lugar para que nunca se trunque, junto con un escalado de temperatura post-hoc (T = 1.0666) integrado directamente en la cabeza lineal de clasificacion. Se distribuye en safetensors y en dos variantes ONNX (FP32 e INT8), lo que permite inferencia en CPU sin GPU.

Es relevante ahora porque los agentes y pipelines RAG de produccion inyectan habitualmente entre 2.000 y 8.000 tokens de documentos recuperados, y la mayoria de verificadores existentes no estan disenados para esa escala. La licencia Apache 2.0 sin restricciones y el formato ONNX INT8 de 552 MB lo hacen desplegable en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-large) para clasificacion de secuencias |
| Parametros totales | 395.834.371 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | ONNX INT8 incluido; FP32 en safetensors y ONNX |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX FP32 (1.584,14 MB), ONNX INT8 (551,95 MB) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer basado en ModernBERT-large, adaptado como clasificador de secuencias con una cabeza lineal de tres salidas (`FAITHFUL`, `CONTRADICTION`, `UNSUPPORTED`). La entrada se estructura con el claim primero y el contexto despues, de modo que la ventana de 8.192 tokens nunca trunca la afirmacion a verificar. La cabeza lineal incorpora un escalado de temperatura post-hoc (T = 1.0666) ya integrado en los pesos, lo que calibra las probabilidades de salida sin necesidad de post-procesado adicional.

El entrenamiento se realizo sobre el corpus propio `flintglass/PrismVerify-Corpus` (Apache 2.0). La model card documenta un filtrado estricto de fuga de datos: se aplico hash exacto de pares y coincidencia de shingles de 10 palabras sobre las respuestas contra todas las particiones de evaluacion, bloqueando 3.646 elementos solapados. No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion de groundedness en tres clases: `FAITHFUL` (el claim esta respaldado por el contexto), `CONTRADICTION` (el claim contradice el contexto) y `UNSUPPORTED` (el contexto no respalda ni contradice el claim).
- Deteccion de alucinaciones mediante la puntuacion `hallucination_score = 1 - P(FAITHFUL)`.
- Verificacion de fidelidad en contextos largos de hasta 8.192 tokens, con el claim siempre preservado.
- Evaluacion de pipelines RAG y fact-checking automatizado.
- Inferencia en CPU mediante ONNX Runtime con el modelo INT8.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio: es exclusivamente un clasificador.
- Soporte unicamente de ingles.

## Casos de uso

- Verificacion de respuestas RAG en produccion: tras generar una respuesta con documentos recuperados, se pasa el claim y el contexto al modelo para obtener `hallucination_score`; si supera 0.5 se marca como alucinada y se puede bloquear o regenerar. Adecuado por su contexto de 8.192 tokens que cubre los 2.000-8.000 tokens tipicos de multi-fragmento.
- Evaluacion offline de pipelines RAG: integrado en suites de evaluacion para medir la tasa de fidelidad de un sistema de recuperacion-generacion antes de desplegarlo, usando la salida de tres clases para distinguir contradicciones de afirmaciones no respaldadas.
- Moderacion de contenido factual en asistentes: filtro de salida que detecta afirmaciones no sustentadas en las fuentes antes de mostrarlas al usuario final.
- Fact-checking automatizado de resumenes: comprobar que un resumen generado no introduce datos que contradigan el documento original, aprovechando la clase `CONTRADICTION` para distinguir invenciones de omisiones.
- Guardarraíl para agentes que citan fuentes: validar que cada afirmacion atribuida a un documento recuperado esta efectivamente respaldada por el, reduciendo citas erroneas en flujos multi-paso.
- Despliegue en entornos sin GPU: el ONNX INT8 de 552 MB permite ejecutar la verificacion en servidores CPU o edge con latencia aceptable, util para pipelines de alto volumen donde el coste de GPU es prohibitivo.
- Auditoria de bases de conocimiento: comparar pares claim-contexto masivamente para detectar documentos internos que contradicen afirmaciones oficiales.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados a umbral 0.50 (`hallucination_score = 1 - P(FAITHFUL)`) con filtrado de fuga de datos:

| Modelo | Ctx max | Salida | RAGTruth F1 (AUROC) | HaluEval F1 | DocNLI F1 | LongRAG-8K F1 (FPR) | Media 4-bench F1 |
|---|---|---:|---:|---:|---:|---:|---:|
| PrismVerify-Large (395M) | 8.192 | 3 clases | 0.741 (0.878) | 0.906 | 0.676 | 0.896 (9,2%) | 0.805 |
| PrismVerify-Multilingual (307M) | 8.192 | 3 clases | 0.729 (0.866) | 0.906 | 0.549 | 0.857 (12,8%) | 0.760 |
| PrismVerify-Small (140M) | 8.192 | 3 clases | 0.722 (0.866) | 0.911 | 0.541 | 0.860 (10,0%) | 0.759 |
| lettucedect-large-modernbert | 8.192 | Token | 0.776 (0.901) | 0.633 | 0.579 | 0.798 (7,8%) | 0.697 |
| lettucedect-base-modernbert | 8.192 | Token | 0.718 (0.857) | 0.647 | 0.603 | 0.756 (15,6%) | 0.681 |
| HHEM-2.1-Open | 512 | Binaria | 0.613 (0.826) | 0.628 | 0.492 | OOM (>178 GB) | no disponible |
| DeBERTa-v3-large-NLI | 512 | NLI | 0.213 (0.679) | 0.673 | 0.681 | 0.641 (55,0%) | 0.552 |

La model card incluye ademas un desglose por longitud en `LongRAG-Verify-Bench` (512 a 6.500 tokens), pero la informacion proporcionada solo muestra las columnas de 512, 1K y 2K tokens parcialmente.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,6 GB para los pesos mas activaciones; en la practica cabe en cualquier GPU consumer con 4 GB o mas.
- VRAM estimada en ONNX INT8: aproximadamente 0,6 GB, ejecutable en CPU sin GPU.
- GPU recomendadas: cualquier GPU con 4 GB o mas (RTX 3060, RTX 4060, RTX 4090); para alto throughput, A100 o H100 permiten mayor batching.
- Cabe holgadamente en GPU consumer; tambien en CPU gracias al ONNX INT8.
- Opciones de despliegue: `transformers` (PyTorch), ONNX Runtime (CPU o GPU), text-embeddings-inference (tag `text-embeddings-inference` y `endpoints_compatible`), vLLM no aplica por ser clasificador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media 4-bench F1 | Licencia | Formato |
|---|---:|---:|---:|---|---|
| PrismVerify-Large | 395M | 8.192 | 0.805 | Apache 2.0 | safetensors, ONNX |
| PrismVerify-Small | 140M | 8.192 | 0.759 | Apache 2.0 | no disponible |
| lettucedect-large-modernbert | no disponible | 8.192 | 0.697 | no disponible | no disponible |
| HHEM-2.1-Open | no disponible | 512 | no disponible (OOM en long) | no disponible | no disponible |
| DeBERTa-v3-large-NLI | no disponible | 512 | 0.552 | no disponible | no disponible |

PrismVerify-Large lidera la media de cuatro benchmarks (0.805) frente a alternativas de contexto largo como lettucedect-large (0.697) y verificadores de 512 tokens como HHEM-2.1-Open y DeBERTa-v3-large-NLI, que ademas fallan o degradan severamente en contextos multi-fragmento.

## Limitaciones y advertencias

- Solo soporta ingles; no debe usarse con claims o contextos en otros idiomas.
- Es un clasificador, no un generador: no produce texto ni razonamiento explicito, solo probabilidades de clase.
- Riesgo de falsos negativos en afirmaciones sutilmente incorrectas que el modelo clasifique como `FAITHFUL`; el umbral de 0.50 es una recomendacion, no un valor universal.
- La calibracion de temperatura esta integrada, pero puede desviarse en dominios muy distintos al corpus de entrenamiento.
- El filtrado de fuga se documento contra las particiones de evaluacion publicadas; el rendimiento en dominios privados no esta verificado.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene validar el comportamiento en el dominio concreto antes de desplegar en produccion.
- No se dispone de informacion sobre sesgos demograficos o de dominio en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismVerify-Large
- Demo interactiva: https://huggingface.co/spaces/flintglass/PrismVerify-Demo
- Modelo hermano multilingue: https://huggingface.co/flintglass/PrismVerify-Multilingual
- Modelo hermano pequeno: https://huggingface.co/flintglass/PrismVerify-Small
- Dataset y benchmark: https://huggingface.co/datasets/flintglass/PrismVerify-Corpus
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-large
- Organizacion: https://huggingface.co/flintglass
