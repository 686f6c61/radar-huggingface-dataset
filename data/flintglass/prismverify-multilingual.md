# flintglass/PrismVerify-Multilingual

## Resumen

PrismVerify-Multilingual es un clasificador de texto especializado en la verificacion de fidelidad (groundedness) y la deteccion de alucinaciones en pipelines de generacion aumentada por recuperacion (RAG). Lo desarrolla Flintglass Labs y se apoya en el backbone `jhu-clsp/mmBERT-base`, un modelo ModernBERT multilingue de 307 millones de parametros. Su funcion es recibir un par formado por una afirmacion (claim) y un contexto recuperado, y clasificar la relacion en tres categorias: `FAITHFUL`, `CONTRADICTION` o `UNSUPPORTED`.

El problema que aborda es concreto: los detectores de alucinaciones heredados de la familia NLI o de HHEM truncan la entrada a 512 tokens o fallan por falta de memoria cuando se les presentan contextos multi-documento de varios miles de tokens. PrismVerify-Multilingual amplia la ventana nativa a 8192 tokens y coloca la afirmacion al principio de la secuencia para que nunca se trunque, lo que encaja con el regimen tipico de un RAG de produccion (entre 2000 y 8000 tokens de contexto recuperado).

El modelo es relevante ahora porque el ecosistema RAG necesita verificadores ligeros, desplegables en CPU y con licencia permisiva. Con 307 millones de parametros, pesos en safetensors y variantes ONNX FP32 e INT8, se puede ejecutar en infraestructura modesta manteniendo una ventana de contexto larga y cobertura multilingue declarada de mas de 1800 idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, backbone `jhu-clsp/mmBERT-base`) para clasificacion de secuencias |
| Parametros totales | 307.532.547 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | ONNX INT8 incluido; FP32 en safetensors y ONNX FP32 |
| Idiomas soportados | Multilingue (mas de 1800 idiomas via mmBERT); declarados en, es, fr, de, zh, ja, ko, ar, ru, pt, hi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), ONNX FP32 (`onnx/model.onnx`, 1230,71 MB), ONNX INT8 (`onnx/model_int8.onnx`, 898,36 MB) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT multilingue adaptado a clasificacion de tres clases mediante una cabeza lineal. La entrada se estructura con marcadores `[CLAIM]` y `[CONTEXT]`, colocando la afirmacion en primer lugar para garantizar que no se trunque con contextos largos. La cabeza de clasificacion incorpora calibracion post-hoc por escalado de temperatura (T = 1.0134) integrada directamente en la capa lineal, de modo que las probabilidades de salida ya salen calibradas sin post-procesado adicional. Las etiquetas son `0: FAITHFUL`, `1: CONTRADICTION` y `2: UNSUPPORTED`.

El entrenamiento se realizo sobre el corpus propio `flintglass/PrismVerify-Corpus` (licencia Apache 2.0). La model card no detalla el numero exacto de tokens de entrenamiento ni la composicion completa del dataset, pero si describe un protocolo estricto de prevencion de fuga de datos: filtrado por hash exacto de pares y por coincidencia de shingles de 10 palabras contra todas las particiones de evaluacion, bloqueando 3646 elementos solapados. Este detalle es relevante porque indica que las cifras de benchmark publicadas se obtuvieron sin contaminacion entre entrenamiento y test.

## Capacidades

- Clasificacion de groundedness en tres clases: `FAITHFUL`, `CONTRADICTION` y `UNSUPPORTED`.
- Deteccion de alucinaciones en respuestas generadas a partir de contexto recuperado, con puntuacion derivada `hallucination_score = 1 - P(FAITHFUL)`.
- Verificacion de fidelidad (faithfulness) para evaluacion de pipelines RAG.
- Fact-checking contra documentos de referencia y tareas de inferencia de lenguaje natural (NLI).
- Procesamiento de contextos multi-documento de hasta 8192 tokens en una sola pasada.
- Cobertura multilingue declarada de mas de 1800 idiomas, con soporte explicito de once idiomas principales.
- Salidas calibradas por temperatura, aptas para umbrales de decision directos.
- Inferencia en CPU mediante ONNX Runtime con el modelo INT8 incluido.
- No dispone de generacion de texto, tool calling ni capacidades de agente: es exclusivamente un clasificador.

## Casos de uso

- Verificacion en produccion de respuestas RAG: tras generar una respuesta, se pasa cada afirmacion junto con los fragmentos recuperados al modelo; si la clase dominante es `CONTRADICTION` o `UNSUPPORTED`, el sistema puede bloquear, marcar o regenerar la respuesta antes de mostrarla al usuario. La ventana de 8192 tokens permite incluir varios chunks sin truncar.
- Evaluacion offline de pipelines RAG: integrado en un arnes de evaluacion, permite calcular tasas de fidelidad sobre conjuntos de pares pregunta-respuesta y detectar regresiones al cambiar el retriever o el generador.
- Filtrado de datos sinteticos: al generar pares instruccion-respuesta aumentados con documentos, el modelo descarta las respuestas que contradicen o no estan respaldadas por la fuente, reduciendo ruido antes de reentrenar.
- Moderacion de contenido factual en atencion al cliente: en un bot que responde sobre productos o cuentas, el verificador comprueba que cada afirmacion este respaldada por la documentacion oficial recuperada, con despliegue en CPU por la variante ONNX INT8.
- Verificacion multilingue en soporte global: al cubrir once idiomas declarados (en, es, fr, de, zh, ja, ko, ar, ru, pt, hi), un mismo verificador sirve para mercados distintos sin desplegar un modelo por idioma.
- Auditoria de resumenes y respuestas largas: para resumidores o generadores de informes que condensan documentos extensos, el modelo comprueba frase a frase que el resumen no introduce datos no presentes en la fuente ni los contradice.
- Investigacion en NLI y fact-checking: como clasificador de tres clases con contexto largo, sirve de baseline en experimentos de verificacion factual y de fidelidad, con pesos abiertos y licencia permisiva.

## Benchmarks y rendimiento

Evaluacion a umbral 0.50 (`hallucination_score = 1 - P(FAITHFUL)`), con filtrado anti-fuga contra todas las particiones de evaluacion.

| Modelo | Ctx max | Salida | RAGTruth F1 (AUROC) | HaluEval F1 | DocNLI F1 | LongRAG-8K F1 (FPR) | Media 4-bench F1 |
|---|---|---:|---:|---:|---:|---:|---:|
| PrismVerify-Large (395M) | 8192 | 3 clases | 0.741 (0.878) | 0.906 | 0.676 | 0.896 (9,2 %) | 0.805 |
| **PrismVerify-Multilingual (307M)** | 8192 | 3 clases | 0.729 (0.866) | 0.906 | 0.549 | 0.857 (12,8 %) | 0.760 |
| PrismVerify-Small (140M) | 8192 | 3 clases | 0.722 (0.866) | 0.911 | 0.541 | 0.860 (10,0 %) | 0.759 |
| lettucedect-large-modernbert | 8192 | token | 0.776 (0.901) | 0.633 | 0.579 | 0.798 (7,8 %) | 0.697 |
| lettucedect-base-modernbert | 8192 | token | 0.718 (0.857) | 0.647 | 0.603 | 0.756 (15,6 %) | 0.681 |
| vectara/HHEM-2.1-Open | 512 | binaria | 0.613 (0.826) | 0.628 | 0.492 | OOM (>178 GB) | — |
| DeBERTa-v3-large-NLI | 512 | NLI | 0.213 (0.679) | 0.673 | 0.681 | 0.641 (55,0 %) | 0.552 |

El modelo destaca en HaluEval (0.906) y en LongRAG-8K (0.857), donde los detectores de 512 tokens degradan o directamente fallan por memoria. En RAGTruth queda ligeramente por debajo de lettucedect-large (0.729 frente a 0.776) y en DocNLI por debajo de DeBERTa-v3-large-NLI (0.549 frente a 0.681), aunque con una media global claramente superior.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,3 GB para los pesos (307M parametros), mas activaciones; en la practica cabe en cualquier GPU consumer con 4 GB o mas.
- Variante ONNX INT8: 898,36 MB de pesos, ejecutable en CPU sin GPU dedicada.
- GPU recomendadas: RTX 3060/4060 en adelante para lotes pequenos; A100 o H100 solo si se procesan lotes grandes o se necesita throughput alto.
- Cabe en GPU consumer: si, en cualquier tarjeta con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4090, etc.).
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime (CPU o GPU), text-embeddings-inference (tag `text-embeddings-inference`), endpoints compatibles. No se documenta soporte nativo para vLLM, llama.cpp ni Ollama al tratarse de un encoder de clasificacion.
- Latencia y throughput: no se publican cifras concretas en la informacion disponible; la model card solo indica que la variante ONNX INT8 esta pensada para inferencia rapida en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salida | Media 4-bench F1 | Licencia |
|---|---:|---:|---|---:|---|
| PrismVerify-Multilingual | 307M | 8192 | 3 clases | 0.760 | Apache 2.0 |
| PrismVerify-Large | 395M | 8192 | 3 clases | 0.805 | Apache 2.0 (misma familia) |
| lettucedect-large-modernbert | no disponible | 8192 | token | 0.697 | no disponible en la informacion |
| vectara/HHEM-2.1-Open | no disponible | 512 | binaria | no disponible (OOM en LongRAG-8K) | no disponible en la informacion |
| DeBERTa-v3-large-NLI | no disponible | 512 | NLI | 0.552 | no disponible en la informacion |

Frente a la familia lettucedect, PrismVerify-Multilingual ofrece una salida de tres clases mas informativa (distingue contradiccion de falta de soporte), mejor rendimiento en HaluEval y LongRAG-8K, y una media global superior, a costa de un F1 algo menor en RAGTruth y DocNLI. Frente a HHEM-2.1-Open, la diferencia clave es la ventana de contexto: HHEM no procesa los contextos multi-chunk de 4K-6.5K tokens que el modelo si maneja.

## Limitaciones y advertencias

- Es un clasificador, no un generador: no produce texto ni admite instrucciones; solo emite probabilidades sobre tres clases.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de falsos positivos y negativos en la clasificacion; el umbral 0.50 es una recomendacion, no un valor optimo universal.
- Rendimiento inferior a alternativas especializadas en DocNLI (0.549 frente a 0.681 de DeBERTa-v3-large-NLI), por lo que en tareas puramente NLI puede no ser la mejor opcion.
- La cobertura de mas de 1800 idiomas es una afirmacion del backbone mmBERT; la evaluacion publicada se centra en benchmarks en ingles, sin cifras por idioma para es, fr, de, zh, ja, ko, ar, ru, pt o hi.
- La tasa de falsos positivos en LongRAG-8K es del 12,8 %, superior a la de lettucedect-large (7,8 %); en produccion conviene calibrar el umbral segun el coste relativo de cada tipo de error.
- El modelo base y el corpus de entrenamiento son de Flintglass Labs; aunque la licencia es Apache 2.0 y no requiere gating, conviene revisar los terminos del corpus si se redistribuye.
- No se documentan sesgos especificos ni evaluaciones de robustez ante dominios distintos de los benchmarks publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismVerify-Multilingual
- Organizacion Flintglass Labs: https://huggingface.co/flintglass
- Demo interactiva: https://huggingface.co/spaces/flintglass/PrismVerify-Demo
- Modelo hermano grande: https://huggingface.co/flintglass/PrismVerify-Large
- Modelo hermano pequeno: https://huggingface.co/flintglass/PrismVerify-Small
- Dataset y benchmark: https://huggingface.co/datasets/flintglass/PrismVerify-Corpus
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
