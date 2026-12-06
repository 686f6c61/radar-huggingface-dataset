# christianengel/faithfulness-guard-32m

## Resumen

faithfulness-guard-32m es un clasificador de texto de 32 millones de parámetros disenado especificamente para detectar alucinaciones y medir la fidelidad (groundedness) de respuestas generadas por LLM respecto a un contexto recuperado. Lo desarrolla christianengel y se apoya en el backbone jhu-clsp/ettin-encoder-32m, un encoder de arquitectura ModernBERT con contexto nativo de 8.192 tokens. El modelo resuelve un problema concreto del pipeline RAG: decidir si una afirmacion esta respaldada por el contexto (etiqueta FAITHFUL, 1) o si es infundada o contradictoria (UNFAITHFUL, 0).

Su relevancia practica radica en la relacion tamano-rendimiento: con 32 millones de parametros y licencia Apache-2.0, alcanza un AUROC de 0,8748 en RAGTruth y 0,8411 en un benchmark zero-shot out-of-distribution, superando a vectara/hallucination_evaluation_model (109,6 M de parametros) segun los datos declarados por el autor. Ademas, ofrece latencias de 1,81 ms en RTX 3090 con ONNX FP16 y 57,96 ms en CPU con cuantizacion W8A32, y puede ejecutarse integramente en el navegador via WebGPU/WASM.

La combinacion de contexto largo (8.192 tokens), formato ONNX con paridad verificada frente a PyTorch FP32 y un paquete Python sin dependencia de PyTorch lo posiciona como componente de guardrails de bajo coste en sistemas RAG en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), backbone jhu-clsp/ettin-encoder-32m |
| Parametros totales | 32.031.746 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (RoPE nativo) |
| Tipos de cuantizacion | ONNX FP32, ONNX FP16, ONNX W8A32 (MatMulNBits); QInt8 dinamico excluido por degradacion de calibracion |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (model.onnx, model_fp16.onnx, model_w8a32.onnx) |
| Tarea | text-classification (clasificacion binaria de fidelidad) |
| Etiquetas | FAITHFUL (1), UNFAITHFUL (0) |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 32 millones de parametros con atencion RoPE y contexto nativo de 8.192 tokens, sin necesidad de trust_remote_code. Sobre el backbone se anade una cabeza de clasificacion binaria que emite una probabilidad de fidelidad respecto al contexto. La tarea se plantea como una suerte de NLI (inferencia entre contexto y afirmacion) aplicada a la deteccion de alucinaciones en pipelines RAG.

El entrenamiento combina varios datasets segun la model card: KRLabsOrg/lettucedetect-prose-hallucination, lytang/C2D-and-D2C-MiniCheck, tasksource/doc-nli, alisawuffles/WANLI y KRLabsOrg/rag-bioasq-lettucedetect. Los splits de test oficiales de RAGTruth, BioASQ, DocNLI y WANLI se mantuvieron como held-out, mientras que sus splits de entrenamiento separados si formaron parte de la mezcla. No se detalla en la informacion disponible el numero total de tokens de entrenamiento ni si se aplico RLHF o DPO; al ser un clasificador, lo habitual seria un ajuste supervisado con perdida de entropia cruzada.

Como innovacion destacable, el autor publica artefactos ONNX con paridad verificada frente a PyTorch FP32: FP32 con diferencia maxima de logits de 2,0e-6 y correlacion de Pearson 1,000000, FP16 con 1,9e-3 y correlacion 1,000000, y W8A32 con 3,3e-2 y correlacion 0,999936. La cuantizacion QInt8 dinamica se descarto intencionadamente por degradar la calibracion de probabilidades (r = 0,9405, diferencia maxima de probabilidad 0,214).

## Capacidades

- Clasificacion binaria de fidelidad: puntua si una respuesta o afirmacion esta respaldada por el contexto recuperado (FAITHFUL) o no (UNFAITHFUL).
- Deteccion de alucinaciones en RAG: identifica afirmaciones infundadas o contradictorias respecto a las fuentes.
- Groundedness y NLI: evalua la relacion de inferencia entre contexto y afirmacion.
- Contexto largo: ventana nativa de 8.192 tokens, adecuada para contextos RAG extensos.
- Atribucion a nivel de frase: el paquete Python/CLI faithfulness-guard incluye sentence-level attribution.
- Ejecucion en navegador: soporte transformers.js con WebGPU y WASM para inferencia 100% local.
- Despliegue sin PyTorch: paquete Python y CLI basados en ONNX.
- Multilingue: no disponible; solo ingles.

## Casos de uso

- Guardrail en pipelines RAG: insertar el modelo como verificador entre la generacion y la entrega al usuario, descartando o marcando respuestas con baja probabilidad de fidelidad antes de mostrarlas.
- Atencion al cliente automatizada: validar que las respuestas del bot se apoyan en la base de conocimiento recuperada, aprovechando el contexto de 8.192 tokens para conversaciones con documentos largos.
- Verificacion de resumenes y data-to-text: el modelo cubre subtareas de RAGTruth como Data2txt (AUROC 0,8388) y Summary, util para auditar resumenes generados frente al documento fuente.
- Dominio biomedico: con AUROC 0,9741 y exactitud 92,81% en BioASQ, resulta adecuado para verificar respuestas de asistentes clinicos o de literatura cientifica contra el contexto recuperado.
- Evaluacion offline de calidad de LLM: usar el clasificador para puntuar lotes de respuestas generadas y medir tasas de alucinacion en regresiones de modelos o prompts.
- Deteccion de alucinaciones en el navegador: integrar la variante ONNX con transformers.js y WebGPU para ofrecer verificacion local en aplicaciones web sin enviar datos a un servidor.
- Filtrado de datos de entrenamiento: descartar pares contexto-respuesta no fieles en la construccion de datasets supervisados.

## Benchmarks y rendimiento

Resultados declarados por el autor (threshold = 0,50; no verificados de forma independiente):

| Benchmark | Tipo de split | Muestras | AUROC | Accuracy | Macro-F1 |
|---|---|---|---|---|---|
| RAGTruth (All) | Test oficial bloqueado | 2.700 | 0,8748 | 80,07% | 0,7860 |
| RAGTruth QA | Test oficial bloqueado | 900 | 0,8857 | 85,11% | 0,7683 |
| RAGTruth Data2txt | Test oficial bloqueado | 900 | 0,8388 | 78,22% | 0,7512 |
| RAGTruth Summary | Test oficial bloqueado | 900 | 0,7562 | 76,89% | 0,6726 |
| BioASQ | Test oficial bloqueado | 598 | 0,9741 | 92,81% | 0,9280 |
| DocNLI | Test oficial bloqueado (balanceado) | 4.000 | 0,8157 | 72,30% | 0,7229 |
| WANLI | Test oficial bloqueado | 5.000 | 0,7695 | 66,16% | 0,6600 |
| Kicaulah RAG Faithfulness | Zero-shot OOD | 93 | 0,8411 | 69,89% | 0,6492 |
| HaluEval QA | Zero-shot OOD | 2.000 | 0,7819 | 72,45% | 0,7046 |

Comparativa directa declarada por el autor (mismos splits y hardware, RTX 3090, batch 1 a 512 tokens):

| Modelo | Parametros | Contexto nativo | Latencia RTX 3090 | Kicaulah AUROC / Acc | RAGTruth AUROC / Acc / Macro-F1 | BioASQ AUROC / Acc |
|---|---|---|---|---|---|---|
| vectara/hallucination_evaluation_model (HHEM-2.1-Open) | 109,6 M | 512 | 12,73 ms | 0,7426 / 61,29% | 0,8361 / 78,26% / 0,7626 | 0,7941 / 78,60% |
| faithfulness-guard-32m | 32,0 M | 8.192 | 1,81 ms (FP16) | 0,8411 / 69,89% | 0,8748 / 80,07% / 0,7860 | 0,9741 / 92,81% |

Nota del autor: bajar el umbral a 0,35-0,40 en RAGTruth eleva la exactitud a 81,96% y el Macro-F1 a 0,7962.

## Requisitos de hardware

- VRAM estimada: muy baja; el modelo FP32 ocupa 122,43 MB y el FP16 61,41 MB en ONNX, por lo que cabe en cualquier GPU consumer, incluida una GTX 1650 o iGPU con suficiente memoria compartida.
- GPU recomendadas: RTX 3090 (1,81 ms a 512 tokens en FP16), A100, H100 o cualquier GPU moderna; el cuello de botella no es la VRAM sino el throughput de batch.
- Consumer GPU: si, cualquier GPU con al menos ~1 GB libre; tambien ejecutable en CPU (57,96 ms a 512 tokens con W8A32).
- Despliegue: ONNX Runtime, transformers, transformers.js (WebGPU/WASM), text-embeddings-inference; el paquete faithfulness-guard ofrece Python y CLI sin PyTorch. Compatible con endpoints de Hugging Face.
- Latencia declarada: FP32 2,43 ms en RTX 3090 y 64,38 ms en CPU; FP16 1,81 ms en RTX 3090; W8A32 57,96 ms en CPU (todas a 512 tokens).
- Throughput: no disponible de forma explicita; por la latencia por muestra a batch 1, se espera un throughput alto en GPU con batching.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | RAGTruth AUROC | Kicaulah AUROC (zero-shot) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| faithfulness-guard-32m | 32,0 M | 8.192 | 0,8748 | 0,8411 | Apache-2.0 | Hugging Face, ONNX, navegador |
| vectara/hallucination_evaluation_model (HHEM-2.1-Open) | 109,6 M | 512 | 0,8361 | 0,7426 | no disponible en la informacion | Hugging Face |
| Modelos NLI genericos de gran tamano | no disponible | no disponible | no disponible | no disponible | variable | variable |

La comparacion se limita a HHEM-2.1-Open, el unico modelo con datos apples-to-apples aportados por el autor; no se dispone de resultados de otros detectores de alucinacion en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: el modelo declara exclusivamente el idioma en; su rendimiento en castellano u otros idiomas no esta validado.
- Sesgos: no se documentan analisis de sesgo en la informacion disponible; al entrenarse con datasets NLI y de alucinacion en dominios concretos, puede heredar sesgos de esas fuentes.
- Riesgo de alucinacion del propio clasificador: las metricas no son perfectas (Macro-F1 de 0,7860 en RAGTruth, 0,6492 en Kicaulah), por lo que habra falsos positivos y negativos; conviene calibrar el umbral segun el caso.
- Rendimiento desigual por subtarea: en RAGTruth Summary el AUROC baja a 0,7562 y el F1 de alucinacion a 0,4951, claramente por debajo de QA y Data2txt.
- Caveat de leakage: RAGTruth, BioASQ, DocNLI y WANLI son splits de test oficiales, pero sus splits de entrenamiento separados si se usaron en la mezcla; solo Kicaulah y HaluEval son 100% zero-shot OOD.
- Metricas no verificadas: todos los resultados estan marcados como verified: false en el model-index; no hay validacion independiente.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantias; conviene revisar los terminos de los datasets de entrenamiento si se redistribuye el modelo.
- Cuantizacion: evitar QInt8 dinamico por la degradacion de calibracion; usar FP16, FP32 o W8A32.
- Modelo de clasificacion, no generativo: no produce texto ni soporta tool calling ni razonamiento multi-paso; su funcion es puntuar fidelidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/christianengel/faithfulness-guard-32m
- Demo interactiva en navegador (WebGPU/WASM): https://huggingface.co/spaces/christianengel/faithfulness-guard-32m-demo
- Paquete Python y CLI (sin PyTorch): https://github.com/protortyp/faithfulness-guard
- Backbone Ettin encoder 32M: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Dataset RAGTruth (lettucedetect-prose-hallucination): https://huggingface.co/datasets/KRLabsOrg/lettucedetect-prose-hallucination
- Dataset C2D-and-D2C-MiniCheck: https://huggingface.co/datasets/lytang/C2D-and-D2C-MiniCheck
- Dataset DocNLI: https://huggingface.co/datasets/tasksource/doc-nli
- Dataset WANLI: https://huggingface.co/datasets/alisawuffles/WANLI
- Dataset RAG-BioASQ lettucedetect: https://huggingface.co/datasets/KRLabsOrg/rag-bioasq-lettucedetect
- Benchmark zero-shot Kicaulah: https://huggingface.co/datasets/Kicaulah/rag-faithfulness-benchmark
