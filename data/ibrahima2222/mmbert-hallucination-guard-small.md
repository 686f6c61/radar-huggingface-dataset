# ibrahima2222/mmbert-hallucination-guard-small

## Resumen

mmbert-hallucination-guard-small es un clasificador de secuencias (140,6 millones de parámetros) diseñado para detectar alucinaciones y medir la fidelidad de respuestas generadas por modelos de lenguaje en pipelines de generación aumentada por recuperación (RAG). Desarrollado por el usuario ibrahima2222 sobre el modelo base jhu-clsp/mmBERT-small, el modelo recibe un par (contexto, afirmación) y predice si la afirmación está respaldada por el contexto recuperado (FAITHFUL) o si lo contradice o inventa información más allá del mismo (HALLUCINATED).

Su relevancia radica en tres características diferenciales frente a los guardarraíles de alucinación heredados, mayoritariamente monolingües en inglés: soporta contextos largos de hasta 8.192 tokens (frente a ventanas de 512 tokens típicas en clasificadores BERT), cubre 15 idiomas y se distribuye con licencia Apache-2.0 sin requerir `trust_remote_code`. Incluye exportaciones ONNX verificadas en FP32 e INT8, y soporta transformers.js, lo que facilita su despliegue tanto en servidores como en entornos de inferencia en el navegador o en el edge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer bidireccional, base jhu-clsp/mmBERT-small) para clasificación de secuencias |
| Parametros totales | 140.642.306 (~140,6 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | FP32 y INT8 (exportaciones ONNX verificadas) |
| Idiomas soportados | 15+ idiomas: en, ar, bg, de, el, es, fr, hi, ru, sw, th, tr, ur, vi, zh (y etiqueta multilingual) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32 e INT8) |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small, un encoder de la familia ModernBERT adaptado a múltiples idiomas, y se ajusta como clasificador binario de pares (contexto, afirmación) con salida de dos clases: FEITHFUL (índice 1) y HALLUCINATED (índice 0). La ventana de 8.192 tokens permite procesar contextos RAG largos sin truncar en la mayoría de los casos, usando truncación únicamente en la parte del contexto (`truncation="only_first"`).

El entrenamiento utilizó 126.557 pares extraídos de tres fuentes: el conjunto de entrenamiento de RAGTruth (respuestas reales de LLM en tareas RAG), HaluEval (subconjuntos de QA, diálogo y resumen) y XNLI en 15 idiomas, con separación estricta de conjuntos de test reservados. El código de reproducción está publicado en github.com/ibusnowden/cookbook. Existe un modelo hermano de mayor tamaño, ibrahima2222/mmbert-hallucination-guard-base (307 M), con metodología equivalente.

## Capacidades

- Detección binaria de fidelidad: clasifica una afirmación respecto a un contexto como respaldada o alucinada, devolviendo probabilidades por clase.
- Verificación de respuestas en pipelines RAG: funciona como guardarraíl post-generación frente a contextos recuperados largos (hasta 8.192 tokens).
- Soporte multilingüe nativo en 15 idiomas, con evaluación individual por idioma sobre XNLI.
- Clasificación de pares contexto-afirmación con salida softmax de dos clases.
- Integración mediante transformers (`AutoModelForSequenceClassification`), ONNX Runtime y transformers.js.
- No requiere `trust_remote_code`, lo que simplifica el despliegue y la auditoría.
- Capacidades especiales adicionales (tool calling, agentes, visión, audio, modo razonamiento): no disponibles; es un clasificador de texto puro.

## Casos de uso

- Guardarraíl de salida en RAG empresarial: tras generar una respuesta con un LLM sobre documentos recuperados, se pasa cada afirmación junto al fragmento fuente al clasificador; las puntuaciones P(HALLUCINATED) por encima de un umbral se bloquean o se regeneran. La ventana de 8.192 tokens evita truncar documentos largos.
- Verificación de resúmenes y extracción de datos: validar que los resúmenes automáticos de contratos, informes o actas se mantienen fieles al documento original antes de archivarlos.
- Atención al cliente multilingüe: desplegar el mismo guardarraíl para respuestas en español, francés, árabe, hindi, etc., aprovechando la cobertura de 15 idiomas del modelo sin entrenar clasificadores separados.
- Control de calidad en pipelines de anotación y fact-checking: filtrar automáticamente afirmaciones generadas por LLM frente a bases de conocimiento, reduciendo la revisión humana a los casos fronterizos.
- Inferencia en edge o navegador con transformers.js: la exportación INT8 de 268,4 MB y la latencia de 59,49 ms en CPU (128 tokens, 4 hilos) permiten ejecutar el guardarraíl en cliente o en dispositivos sin GPU.
- Evaluación comparativa de sistemas RAG: medir de forma agnóstica al generador la tasa de alucinación de distintas configuraciones de recuperación o prompt, usando el mismo clasificador como juez fiel por idioma.
- Monitorización en producción de endpoints de IA: integrar el modelo como paso previo al envío de respuestas en un servicio con endpoints compatibles con text-embeddings-inference / transformers.

## Benchmarks y rendimiento

Datos publicados en la model card (evaluación estrictamente mantenida fuera del entrenamiento):

| Benchmark (ROC-AUC / Acc) | Este modelo small (141M) | Hermano base (307M) | Vectara HHEM-2.1 | Horizon Hallucination (308M) |
|---|---:|---:|---:|---:|
| RAGTruth test (2.700 casos) | 0,8640 / 0,8081 | 0,8527 / 0,8022 | 0,8362 / 0,7881 | 0,8929 / 0,8015 |
| HaluEval held-out (3.000) | 0,9866 / 0,9427 | 0,9891 / 0,9443 | 0,6969 / 0,6513 | 0,7046 / 0,6253 |
| XNLI 15 idiomas (3.000) | 0,8588 / 0,8000 | 0,8844 / 0,8133 | 0,6980 / 0,6983 | 0,8553 / 0,7333 |
| Macro Average ROC-AUC | 0,9031 | 0,9087 | 0,7437 | 0,8176 |

Desglose por idioma en XNLI (ROC-AUC de este modelo small): ar 0,8307; bg 0,8635; de 0,8754; el 0,8644; en 0,9104; es 0,8898; fr 0,8899; hi 0,8060; ru 0,9011; sw 0,7630; th 0,8651; tr 0,8601; ur 0,8014; vi 0,8836; zh 0,8811.

Artefactos ONNX y latencia (CPU, 128 tokens, 4 hilos):

| Artefacto | Tamano | Concordancia vs PyTorch | Latencia CPU |
|---|---:|---:|---:|
| `onnx/model.onnx` (FP32) | 563,1 MB | 100,00 % | 75,48 ms |
| `onnx/model_quantized.onnx` (INT8) | 268,4 MB | 100,00 % | 59,49 ms |

## Requisitos de hardware

- VRAM estimada: ~0,6 GB en FP32; ~0,3 GB en INT8 (pesos del modelo) más el overhead de activaciones, muy reducido al tratarse de un clasificador con secuencias de hasta 8.192 tokens.
- GPU recomendadas: cualquier GPU moderna con al menos 2-4 GB de VRAM (RTX 3060, RTX 4090, A100, H100); el modelo no necesita GPU de datacenter para inferencia.
- Encaja en GPU de consumo (RTX 3060 y superiores) y en CPU: latencia medida de 59,49 ms con INT8 y 4 hilos para 128 tokens.
- Opciones de despliegue: PyTorch/transformers, ONNX Runtime, transformers.js, text-embeddings-inference (el repositorio está marcado como compatible con endpoints), vLLM/llama.cpp no aplican al ser un clasificador (no disponible información de soporte específico con TGI).
- Throughput estimado: no disponible; solo se publica la latencia por petición de 128 tokens en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro ROC-AUC (3 benchmarks) | Licencia | Notas |
|---|---:|---|---:|---|---|
| mmbert-hallucination-guard-small | 140,6 M | 8.192 | 0,9031 | Apache-2.0 | 15 idiomas, ONNX FP32/INT8 |
| mmbert-hallucination-guard-base | 307 M | 8.192 | 0,9087 | Apache-2.0 | Modelo hermano, más precisa en XNLI y HaluEval |
| Vectara HHEM-2.1 | no disponible | no disponible | 0,7437 | no disponible | Mejor en inglés (XNLI en 0,9255) pero débil en otros idiomas |
| Horizon Hallucination | 308 M | no disponible | 0,8176 | no disponible | Mejor en RAGTruth (0,8929) que esta variante small |

## Limitaciones y advertencias

- Clasificador binario: no explica qué parte de la afirmación es la alucinada ni localiza el span erróneo.
- Riesgo de falsos positivos/negativos en afirmaciones ambiguas o que requieren conocimiento externo no presente en el contexto; el umbral de decisión debe calibrarse por dominio.
- La evaluación se ha realizado sobre tres benchmarks (RAGTruth, HaluEval, XNLI); no se aportan datos sobre dominios especializados (médico, legal, financiero) ni sobre idiomas fuera de los 15 listados.
- El rendimiento en suajili (0,7630 ROC-AUC) e hindi/urdu (0,8060/0,8014) es notablemente inferior al de inglés (0,9104); revisar umbrales en esos idiomas.
- Truncación del contexto con `only_first`: en contextos superiores a 8.192 tokens puede perderse información relevante y provocar clasificaciones erróneas.
- Licencia Apache-2.0: uso comercial permitido con atribución; sin restricciones de redistribución, pero verificar las licencias de los modelos comparados si se integran conjuntamente.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha: ecosistema de validación limitado y poca comunidad de usuarios.
- Este guardarraíl complementa, pero no sustituye, una verificación factual contra fuentes externas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ibrahima2222/mmbert-hallucination-guard-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Modelo hermano (base, 307 M): https://huggingface.co/ibrahima2222/mmbert-hallucination-guard-base
- Código de reproducción: https://github.com/ibusnowden/cookbook
- Datasets: https://huggingface.co/datasets/wandb/RAGTruth-processed, https://huggingface.co/datasets/pminervini/HaluEval, https://huggingface.co/datasets/facebook/xnli
