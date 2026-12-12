# flintglass/PrismVerify-Clean-Multilingual

## Resumen

PrismVerify-Clean-Multilingual es un encoder de clasificación de texto desarrollado por Flintglass Labs, afinado a partir de `jhu-clsp/mmBERT-base` (MIT) y publicado con licencia Apache-2.0. Su tarea es verificar la fidelidad de afirmaciones generadas por sistemas RAG frente a un contexto de referencia, clasificando cada par (claim, contexto) en tres categorías: `FAITHFUL`, `CONTRADICTION` o `UNSUPPORTED`. Resuelve, por tanto, el problema de detección de alucinaciones y comprobación de groundedness en pipelines de generación aumentada por recuperación.

El modelo tiene 307.532.547 parámetros y se distribuye en formato safetensors y ONNX, incluyendo una exportación cuantizada en INT8 pensada para inferencia en CPU con latencias de milisegundos. La model card declara soporte para más de 1.800 idiomas y una longitud de contexto de 8K tokens, aunque el ejemplo de uso trunca a 2048 tokens.

Su relevancia actual radica en la combinación de licencia permisiva, datos de entrenamiento íntegramente sintéticos y Apache-2.0, y un coste de despliegue muy bajo (modelo pequeño, ONNX INT8 de 1.114,4 MB) que permite usarlo como filtro de primera línea en arquitecturas de verificación en cascada, derivando los casos numéricos o financieros a verificadores generativos de mayor tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base `jhu-clsp/mmBERT-base`) |
| Parametros totales | 307.532.547 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8K tokens (declarado en la model card; el ejemplo de uso trunca a 2048) |
| Tipos de cuantizacion | ONNX FP32 y ONNX INT8 (per-channel QUInt8) |
| Idiomas soportados | en, multilingual (declara más de 1.800 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (`model.onnx`, `model_quantized.onnx`) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de tamaño base, inicializado desde `jhu-clsp/mmBERT-base` y adaptado a clasificación de secuencias con tres etiquetas de salida. La cabeza de clasificación produce logits sobre las clases `FAITHFUL`, `CONTRADICTION` y `UNSUPPORTED`. La entrada se construye como par (claim, contexto) con truncación únicamente sobre el segundo segmento.

El entrenamiento se realizó exclusivamente sobre corpus sintéticos con licencia Apache-2.0: `flintglass/PrismVerify-Clean-Corpus/train` (4.000 pares contrafactuales, 8.000 filas) y `flintglass/PrismVerify-Hard-Corpus/train` (2.536 pares contrafactuales, 5.072 filas). La función de pérdida combina entropía cruzada de tres clases con un margen de ranking pairwise sobre pares contrafactuales. La model card declara explícitamente la ausencia de RAGTruth, Yelp, MS MARCO, HaluEval/OpenDialKG y DocNLI en los datos de entrenamiento. La selección de la época 5 se hizo únicamente sobre `PrismVerify-Clean-Corpus/validation` (n = 800, pairwise 71,25 %), con una única evaluación posterior sobre los splits de test no tocados.

## Capacidades

- Clasificación de fidelidad en tres clases (`FAITHFUL` / `CONTRADICTION` / `UNSUPPORTED`) para pares claim-contexto.
- Detección de alucinaciones y verificación de groundedness en respuestas de sistemas RAG.
- Verificación multilingüe con cobertura declarada de más de 1.800 idiomas.
- Inferencia en CPU con exportación ONNX INT8 (latencia batch-2 de 112,9 ms).
- Procesamiento de contexto largo de hasta 8K tokens (truncación configurable, 2048 en el ejemplo).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un clasificador encoder-only, no un modelo generativo.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Filtro de primera línea en pipelines RAG: cada respuesta generada se empareja con los fragmentos recuperados y se clasifica como fiel, contradictoria o no soportada antes de mostrarla al usuario, aprovechando la latencia de milisegundos en CPU.
- Moderación de contenido factual en asistentes conversacionales: verificación en tiempo real de afirmaciones sobre documentación interna o bases de conocimiento, marcando respuestas no soportadas para revisión.
- Verificación multilingüe en atención al cliente: al cubrir más de 1.800 idiomas, permite aplicar el mismo filtro de groundedness a respuestas en distintos mercados sin desplegar un modelo por idioma.
- Triaje previo en arquitecturas de verificación en cascada: el encoder descarta rápidamente los casos claros y deriva los pares ambiguos o numéricos a verificadores generativos mayores como `PrismVerify-Clean-27B` o `PrismVerify-Clean-35B-A3B`.
- Auditoría de resúmenes automáticos: comparación de resúmenes generados contra el documento fuente para detectar contradicciones o afirmaciones sin respaldo antes de su publicación.
- Despliegue en entornos sin GPU: al disponer de ONNX INT8 de 1.114,4 MB y latencia de 112,9 ms en CPU para batch 2, encaja en servicios contenerizados de bajo coste o en el edge.
- Control de calidad en generación de documentación técnica: verificación de que las respuestas de un asistente sobre APIs o SLAs se sustentan en el contexto recuperado, como ilustra el ejemplo de la model card con el SLA de disponibilidad del 99,9 %.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre splits de test no tocados:

| Modelo | Clean pairwise | Clean F1 | Clean FPR | Clean 3-class | Clean FinQA pairwise | Hard pairwise | Hard F1 | Tamano ONNX INT8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| PrismVerify-Clean-Small (`mmBERT-small`) | 60,00 % | 76,28 % | 13,20 % | 77,70 % | 41,63 % | 77,30 % | 88,21 % | 534,3 MB |
| PrismVerify-Clean-Multilingual (`mmBERT-base`) | 70,60 % | 82,43 % | 8,40 % | 83,10 % | 51,67 % | 83,49 % | 91,21 % | 1114,4 MB |
| PrismVerify-Clean-Large (`ModernBERT-large`) | 80,20 % | 89,07 % | 6,60 % | 89,00 % | 61,24 % | 89,31 % | 94,67 % | 1320,6 MB |

El autor advierte que en `financial_numerical_qa` (verificación aritmética multi-paso) los clasificadores encoder-only tienen un límite inherente (51,67 % pairwise) frente a los verificadores generativos `PrismVerify-Clean-35B-A3B` (96,17 % en FinQA pairwise) y `PrismVerify-Clean-27B` (95,69 % en FinQA pairwise).

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en despliegue ONNX CPU; en GPU, el modelo FP32 de 307M parámetros ocupa aproximadamente 1,2 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria para FP32; no se requieren A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier RTX o equivalente con 2 GB o más de VRAM; también funciona íntegramente en CPU.
- Opciones de despliegue: Transformers (PyTorch), ONNX Runtime (FP32 o INT8), y cualquier servidor compatible con modelos de clasificación de Transformers.
- Latencia y throughput: 112,9 ms en CPU para batch 2 con el modelo ONNX INT8 según la model card; el resto de cifras de throughput no están disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Clean pairwise | Hard pairwise | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PrismVerify-Clean-Multilingual | 307M | 8K | 70,60 % | 83,49 % | Apache-2.0 | Hugging Face, ONNX INT8 |
| PrismVerify-Clean-Small | no disponible | no disponible | 60,00 % | 77,30 % | Apache-2.0 | Hugging Face, ONNX INT8 |
| PrismVerify-Clean-Large | no disponible | no disponible | 80,20 % | 89,31 % | Apache-2.0 | Hugging Face, ONNX INT8 |

Las alternativas comparables dentro de la misma familia son los otros dos miembros del suite PrismVerify-Clean. No se dispone de datos de benchmarks frente a verificadores de terceros en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento limitado en verificación aritmética o numérica multi-paso (51,67 % pairwise en FinQA): no es adecuado como verificador único en dominios financieros.
- Entrenado exclusivamente sobre corpus sintéticos; la model card advierte que los splits de test usan dominios disjuntos pero comparten el mismo pipeline generador, por lo que la generalización a distribuciones reales no está validada.
- Es un clasificador de tres clases, no un generador: no produce explicaciones ni razonamientos sobre la verificación.
- El contexto declarado es de 8K tokens, pero el ejemplo de uso trunca a 2048; contextos más largos pueden degradar la precisión.
- Riesgo de sesgo heredado del corpus sintético y del modelo base `mmBERT-base`; no se documentan evaluaciones de sesgo.
- La licencia Apache-2.0 permite uso comercial, pero el autor recomienda derivar la verificación numérica y financiera a verificadores generativos mayores.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación independiente de los resultados declarados.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/flintglass/PrismVerify-Clean-Multilingual)
- [Modelo base jhu-clsp/mmBERT-base](https://huggingface.co/jhu-clsp/mmBERT-base)
- [Verificador flintglass/PrismVerify-Clean-35B-A3B](https://huggingface.co/flintglass/PrismVerify-Clean-35B-A3B)
- [Verificador flintglass/PrismVerify-Clean-27B](https://huggingface.co/flintglass/PrismVerify-Clean-27B)
- [Corpus flintglass/PrismVerify-Clean-Corpus](https://huggingface.co/datasets/flintglass/PrismVerify-Clean-Corpus)
- [Corpus flintglass/PrismVerify-Hard-Corpus](https://huggingface.co/datasets/flintglass/PrismVerify-Hard-Corpus)
