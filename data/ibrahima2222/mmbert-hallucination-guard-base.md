# ibrahima2222/mmbert-hallucination-guard-base

## Resumen

`mmbert-hallucination-guard-base` es un clasificador de texto de 307,5 millones de parámetros desarrollado por `ibrahima2222` sobre el modelo base `jhu-clsp/mmBERT-base`. Su tarea es determinar si una afirmación o respuesta generada por un LLM está respaldada por un contexto recuperado (`FAITHFUL`) o, por el contrario, lo contradice o inventa información más allá de él (`HALLUCINATED`).

Resuelve un problema muy concreto de los sistemas RAG (generación aumentada por recuperación): verificar la fidelidad de las respuestas antes de mostrarlas al usuario. Frente a alternativas como Vectara HHEM-2.1 u Horizon Hallucination, destaca por combinar tres cosas: ventana de contexto larga (8.192 tokens), soporte multilingüe nativo en 15 idiomas y licencia Apache-2.0 sin necesidad de `trust_remote_code`.

Es relevante ahora porque la mayoría de detectores de alucinación disponibles eran monolingües (inglés) y con contextos cortos, lo que limitaba su uso en pipelines RAG reales con documentos largos y usuarios no anglófonos. Este modelo cubre ambos frentes y además incluye exportaciones ONNX (FP32 e INT8) verificadas para despliegue en CPU y en el navegador vía `transformers.js`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, modelo base `jhu-clsp/mmBERT-base`) |
| Parametros totales | 307.531.778 (307,5 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | FP32 (PyTorch y ONNX) e INT8 (ONNX cuantizado) |
| Idiomas soportados | Multilingüe: en, ar, bg, de, el, es, fr, hi, ru, sw, th, tr, ur, vi, zh (15 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch) y ONNX (FP32 e INT8) |

## Arquitectura y entrenamiento

El modelo es un encoder tipo ModernBERT (`mmBERT-base`, 307,5 M de parámetros) adaptado a clasificación de secuencias con dos etiquetas (`HALLUCINATED` y `FAITHFUL`). Recibe pares `(contexto, afirmación)` y produce la probabilidad de que la afirmación sea fiel al contexto. Atiende hasta 8.192 tokens, lo que permite introducir contextos RAG extensos sin trocearlos.

El entrenamiento se realizó sobre 126.557 pares provenientes de los conjuntos de datos `wandb/RAGTruth-processed`, `pminervini/HaluEval` (QA, diálogo y sumarización) y `facebook/xnli` (15 idiomas), con separación estricta de conjuntos de test para evitar fugas. No se indican en la información disponible detalles sobre número de tokens de preentrenamiento, regimen de ajuste fino (RLHF, DPO u otros) ni técnicas de decodificación especulativa. El código de entrenamiento reproducible está publicado en el repositorio `github.com/ibusnowden/cookbook`.

## Capacidades

- Clasificación binaria de fidelidad: distingue `FAITHFUL` de `HALLUCINATED` dado un `(context, claim)`.
- Detección de alucinaciones en pipelines RAG (groundedness / faithfulness).
- Verificación de hechos (fact-checking) mediante inferencia de tipo NLI (inferencia de lenguaje natural).
- Soporte multilingüe nativo en 15 idiomas, incluidos español, inglés, alemán, francés, ruso, chino, árabe, hindi, tailandés, vietnamita, turco, urdu, griego, búlgaro y suajili.
- Manejo de contextos largos de hasta 8.192 tokens, adecuado para documentos extensos en sistemas RAG.
- Exportación ONNX (FP32 e INT8) para ejecución en CPU y en el navegador mediantetransformers.js.
- No incluye generación de texto, tool calling, agentes, visión ni audio: es un modelo exclusivamente discriminativo.

## Casos de uso

- Guardrail en pipelines RAG: insertar el modelo entre el recuperador y el generador para validar cada respuesta antes de mostrarla al usuario. La ventana de 8.192 tokens permite pasar el contexto recuperado completo sin recortes que degraden la verificación.
- Verificación multilingüe de respuestas: en entornos con usuarios en 15 idiomas distintos, el mismo modelo puede validar respuestas sin necesidad de desplegar detectores separados por idioma ni traducir a inglés.
- Atención al cliente automatizada: filtrar respuestas generadas por un chatbot frente a la base de conocimiento interna antes de que lleguen al cliente, reduciendo el riesgo de alucinaciones en soporte.
- Auditoría de documentos y resúmenes: comprobar automáticamente que un sumario o una extracción generada por un LLM no introduce datos que no constan en el documento fuente.
- Validación de informes financieros o legales: verificar que cifras, hechos y afirmaciones en un borrador generado están respaldados por los documentos originales, marcando como sospechosas las no contrastables.
- Integración en CI/CD para evaluación de prompts: ejecutar bancos de pruebas donde se comprueba que las salidas de un modelo generativo son fieles a los datos de referencia antes de desplegar cambios.
- Detección de fact-checking en moderación de contenidos: aplicar el clasificador (vía NLI) para contrastar afirmaciones de usuarios frente a fuentes documentales.
- Despliegue en el navegador con `transformers.js`: usar la exportación INT8 (641 MB) para ofrecer verificación de respuestas del lado del cliente sin enviar datos a servidores.

## Benchmarks y rendimiento

Evaluación estrictamente en conjuntos de test separados, según la model card:

| Benchmark (ROC-AUC / Acc) | Este modelo base (307M) | Ours small (141M) | Vectara HHEM-2.1 | Horizon Hallucination (308M) |
|---|---:|---:|---:|---:|
| RAGTruth test (2.700 ejemplos, RAG real) | 0.8527 / 0.8022 | 0.8640 / 0.8081 | 0.8362 / 0.7881 | **0.8929 / 0.8015** |
| HaluEval held-out test (3.000, QA/Dial/Sum) | **0.9891 / 0.9443** | 0.9866 / 0.9427 | 0.6969 / 0.6513 | 0.7046 / 0.6253 |
| XNLI 15-language faithfulness (3.000) | **0.8844 / 0.8133** | 0.8588 / 0.8000 | 0.6980 / 0.6983 | 0.8553 / 0.7333 |
| **Macro Average ROC-AUC** | **0.9087** | 0.9031 | 0.7437 | 0.8176 |

Desglose por idioma en XNLI test (este modelo, ROC-AUC): ar 0.8528, bg 0.8976, de 0.8911, el 0.9176, en 0.9309, es 0.9057, fr 0.9001, hi 0.8590, ru 0.9153, sw 0.8320, th 0.8919, tr 0.8832, ur 0.8518, vi 0.8996, zh 0.9046.

Latencia y tamaño de exportaciones ONNX:

| Artefacto | Tamaño | Concordancia vs PyTorch | Latencia CPU (128 tok, 4 hilos) |
|---|---:|---:|---:|
| `onnx/model.onnx` (FP32) | 1230,7 MB | 100,00 % | 123,15 ms |
| `onnx/model_quantized.onnx` (INT8) | 641,1 MB | 100,00 % | 126,77 ms |

## Requisitos de hardware

- Inferencia en PyTorch/transformers: pesos FP32 de 307,5 M de parámetros, aproximadamente 1,2 GB de VRAM/RAM. Cabe con holgura en GPUs de consumo como RTX 3060 (12 GB) o superiores.
- Inferencia en CPU: viable gracias a las exportaciones ONNX; la latencia medida es de ~123 ms (FP32) y ~127 ms (INT8) para 128 tokens con 4 hilos.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM es suficiente; A100/H100 no son necesarios salvo para altos volúmenes de peticiones.
- Despliegue: soporta `transformers`, ONNX Runtime, TEI (text-embeddings-inference) y endpoints compatibles; también `transformers.js` para navegador. No se mencionan despliegues en vLLM, Ollama, TGI ni llama.cpp (arquitectura encoder, no generativa).
- Throughput y latencia en GPU: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Macro ROC-AUC en los benchmarks citados | Licencia |
|---|---|---|---|---|---|
| `mmbert-hallucination-guard-base` | 307,5 M | 8.192 | 15 | 0.9087 | Apache-2.0 |
| `mmbert-hallucination-guard-small` (mismo autor) | 141 M | no disponible | 15 | 0.9031 | Apache-2.0 |
| Vectara HHEM-2.1 | no disponible | no disponible | principalmente inglés | 0.7437 | no disponible |
| Horizon Hallucination | 308 M | no disponible | principalmente inglés | 0.8176 | no disponible |

El modelo base de este autor supera a las dos alternativas citadas en HaluEval y XNLI multilingüe, y pierde frente a Horizon en RAGTruth (0.8527 vs 0.8929). Vectara HHEM-2.1 queda claramente por debajo en todos los benchmarks reseñados.

## Limitaciones y advertencias

- Sesgos: no se aporta información sobre sesgos demográficos o culturales; al estar entrenado parcialmente en XNLI multilingüe, puede heredar los sesgos presentes en esos corpus.
- Riesgo de alucinación: como clasificador no genera texto, pero puede producir falsos positivos y falsos negativos en la verificación de fidelidad, especialmente en RAGTruth (ROC-AUC 0.8527, el más bajo de los tres benchmarks).
- Evaluación de RAGTruth inferior a Horizon Hallucination, por lo que en escenarios de RAG reales conviene calibrar el umbral de decisión.
- El modelo está optimizado para pares `(contexto, afirmación)`; su uso para evaluar la fidelidad de una respuesta generada requiere separar previamente el contexto y la afirmación.
- Licencia Apache-2.0 sin restricciones conocidas para uso comercial, pero conviene revisar las condiciones de los modelos base y de los datasets de entrenamiento (RAGTruth, HaluEval, XNLI).
- Uso de `truncation="only_first"` en el ejemplo de código: los contextos largos pueden ser truncados si superan los 8.192 tokens, lo que reduce la calidad de verificación.
- No es un modelo generativo ni soporta tool calling, agentes o visión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ibrahima2222/mmbert-hallucination-guard-base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Modelo hermano (small): https://huggingface.co/ibrahima2222/mmbert-hallucination-guard-small
- Código de entrenamiento: https://github.com/ibusnowden/cookbook
- Datasets de entrenamiento: `wandb/RAGTruth-processed`, `pminervini/HaluEval`, `facebook/xnli`
