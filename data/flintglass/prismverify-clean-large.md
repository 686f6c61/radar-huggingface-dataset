# flintglass/PrismVerify-Clean-Large

## Resumen

PrismVerify-Clean-Large es un modelo encoder de clasificación de texto desarrollado por Flintglass Labs, especializado en la detección de alucinaciones y verificación de groundedness en pipelines de generación aumentada por recuperación (RAG). Se trata de un fine-tuning de answerdotai/ModernBERT-large, un transformer encoder de 395 millones de parámetros con una ventana de contexto de 8.192 tokens, adaptado para clasificar una afirmación frente a un contexto de referencia en tres categorías: FAITHFUL (fiel al contexto), CONTRADICTION (contradice el contexto) y UNSUPPORTED (no respaldada por el contexto).

El modelo resuelve un problema concreto y recurrente en sistemas RAG: determinar automáticamente si la respuesta generada por un LLM está respaldada por los documentos recuperados. A diferencia de aproximaciones generativas que requieren un LLM completo, este encoder ofrece una verificación ultrarrápida en CPU gracias a su exportación ONNX con cuantización INT8, lo que lo hace adecuado para triaje a gran escala o entornos sin GPU.

Es relevante porque combina una licencia permisiva (Apache-2.0), un entrenamiento estrictamente sobre datos sintéticos también Apache-2.0 (sin contaminación de RAGTruth, HaluEval, MS MARCO ni DocNLI) y un rendimiento verificado en emparejamiento de pares del 80,20% en el split Clean y del 89,31% en el split Hard. La model card advierte explícitamente de sus límites en verificación aritmética y recomienda enrutar ese tipo de tareas a verificadores generativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-large), clasificación de secuencias |
| Parametros totales | 395.834.371 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (uso recomendado en la model card: max_length 2048) |
| Tipos de cuantizacion | FP32 (ONNX), QUInt8 per-channel (ONNX INT8) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (model.onnx y model_quantized.onnx) |

## Arquitectura y entrenamiento

El modelo parte de ModernBERT-large, un encoder transformer con atención de soporte para secuencias largas y 395 millones de parámetros. Sobre esa base se añade una cabeza de clasificación de tres clases (FAITHFUL, CONTRADICTION, UNSUPPORTED) que recibe un par afirmación-contexto y devuelve logits por clase. El entrenamiento combina una pérdida de entropía cruzada conjunta de tres clases con una pérdida de margen de ranking pairwise contrafactual, diseñada para separar pares donde la afirmación es fiel de aquellos donde se contradice o carece de respaldo.

Los datos de entrenamiento son exclusivamente sintéticos y Apache-2.0: 4.000 pares contrafactuales (8.000 filas) de flintglass/PrismVerify-Clean-Corpus y 2.536 pares (5.072 filas) de flintglass/PrismVerify-Hard-Corpus. La model card declara explícitamente cero contaminación con RAGTruth, Yelp, MS MARCO, HaluEval/OpenDialKG y DocNLI. La selección de la época 4 se hizo estrictamente sobre el split de validación de PrismVerify-Clean-Corpus (n=800, pairwise 83,75%), y solo después se evaluó una única vez sobre los splits de test intactos. La exportación ONNX FP32 presenta una diferencia máxima absoluta frente a PyTorch de 8,11e-06; la versión INT8 mantiene la coincidencia de argmax y una diferencia máxima de 0,1842.

## Capacidades

- Clasificación de groundedness en tres clases: FAITHFUL, CONTRADICTION y UNSUPPORTED para pares afirmación-contexto.
- Detección de alucinaciones en respuestas generadas por LLM dentro de pipelines RAG.
- Verificación de fidelidad a la evidencia recuperada, con contexto de hasta 8.192 tokens.
- Inferencia ultrarrápida en CPU mediante ONNX INT8 (latencia de 300,3 ms por batch de 2 en CPU).
- Soporte de despliegue en PyTorch/Transformers y en runtime ONNX.
- Capacidad de ranking pairwise gracias al entrenamiento con pérdida de margen contrafactual.
- No soporta tool calling, agentes, visión, audio ni generación de texto: es un clasificador puro.
- Capacidades multilingües limitadas al inglés (existe una variante Multilingual separada del mismo autor).

## Casos de uso

- Verificación de respuestas RAG en producción: cada respuesta generada se empareja con los fragmentos recuperados y el encoder clasifica si es fiel, contradictoria o no respaldada, permitiendo filtrar o marcar respuestas antes de mostrarlas al usuario.
- Triaje masivo en CPU: al ejecutarse en ONNX INT8 con latencia de milisegundos por batch, permite verificar miles de pares afirmación-contexto por minuto en servidores sin GPU.
- Moderación de contenido factual en asistentes: detectar afirmaciones no respaldadas por la base documental antes de publicarlas en un chatbot de atención al cliente.
- Auditoría de bases de conocimiento: procesar por lotes pares pregunta-respuesta frente a la documentación interna para identificar respuestas contradictorias o sin soporte.
- Filtrado previo en pipelines de evaluación de LLM: usar el encoder como primera etapa rápida y derivar solo los casos dudosos o numéricos a un verificador generativo más costoso.
- Control de calidad en generación de resúmenes: comprobar que cada frase del resumen está respaldada por el documento original.
- Enrutamiento híbrido: combinar este encoder para triaje rápido con verificadores generativos como PrismVerify-Clean-35B-A3B o PrismVerify-Clean-27B para casos de aritmética o finanzas, donde el encoder tiene límites inherentes.

## Benchmarks y rendimiento

Resultados verificados sobre splits de test intactos, según la model card:

| Modelo | Clean pairwise | Clean F1 | Clean FPR | Clean 3 clases | Clean FinQA pairwise | Hard pairwise | Hard F1 | Tamano ONNX INT8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| PrismVerify-Clean-Small (mmBERT-small) | 60,00% | 76,28% | 13,20% | 77,70% | 41,63% | 77,30% | 88,21% | 534,3 MB |
| PrismVerify-Clean-Multilingual (mmBERT-base) | 70,60% | 82,43% | 8,40% | 83,10% | 51,67% | 83,49% | 91,21% | 1.114,4 MB |
| PrismVerify-Clean-Large (ModernBERT-large) | 80,20% | 89,07% | 6,60% | 89,00% | 61,24% | 89,31% | 94,67% | 1.320,6 MB |

Datos adicionales de la exportación ONNX: model.onnx FP32 ocupa 1.584,1 MB con diferencia máxima absoluta frente a PyTorch de 8,11e-06; model_quantized.onnx INT8 ocupa 1.320,6 MB con coincidencia de argmax y latencia de 300,3 ms por batch de 2 en CPU.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,6 GB de pesos más activaciones; en INT8, unos 1,3 GB.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU sin GPU dedicada.
- GPU recomendadas para alto throughput: A100, H100 o L4 para servir lotes grandes; en consumer, RTX 4090 o RTX 3090 son suficientes.
- Despliegue en CPU mediante ONNX Runtime con el modelo INT8; despliegue en GPU mediante Transformers o TGI.
- Opciones de despliegue: Transformers (PyTorch), ONNX Runtime, y potencialmente vLLM o TGI para servir el encoder, aunque la model card solo documenta Transformers y ONNX.
- Latencia documentada: 300,3 ms por batch de 2 en CPU con ONNX INT8; el throughput en GPU no está documentado en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Clean pairwise | Hard pairwise | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| PrismVerify-Clean-Large | 395,8 M | 8.192 | 80,20% | 89,31% | Apache-2.0 | Hugging Face |
| PrismVerify-Clean-Multilingual | no disponible (mmBERT-base) | no disponible | 70,60% | 83,49% | Apache-2.0 | Hugging Face |
| PrismVerify-Clean-Small | no disponible (mmBERT-small) | no disponible | 60,00% | 77,30% | Apache-2.0 | Hugging Face |
| PrismVerify-Clean-27B (verificador generativo) | 27 B | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| PrismVerify-Clean-35B-A3B (verificador generativo MoE) | 35 B (A3B) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

Los verificadores generativos del mismo autor alcanzan un 95,69% (27B) y un 96,17% (35B-A3B) en pairwise de FinQA, frente al 61,24% del encoder Large, lo que ilustra el compromiso entre velocidad en CPU y precisión en tareas aritméticas.

## Limitaciones y advertencias

- Solo soporta inglés; no está entrenado para otros idiomas.
- Limitación aritmética inherente: en financial_numerical_qa (verificación aritmética multi-paso) obtiene un 61,24% pairwise, muy por debajo de los verificadores generativos del mismo autor; la model card recomienda enrutar esas tareas a un LLM verificador.
- Entrenado exclusivamente sobre datos sintéticos; el rendimiento en dominios reales puede diferir del reportado en los splits sintéticos.
- Es un clasificador de tres clases, no un generador: no produce texto ni explicaciones, solo etiquetas y probabilidades.
- Riesgo de falsos positivos y negativos: la tasa de falsos positivos en Clean es del 6,60%, y el modelo puede clasificar erróneamente afirmaciones ambiguas o que requieran razonamiento implícito.
- La cuantización INT8 introduce una diferencia máxima de 0,1842 en los logits frente a FP32, aunque mantiene la coincidencia de argmax.
- Licencia Apache-2.0 permisiva para uso comercial, pero sin garantías; verificar la procedencia de los datos sintéticos si se requiere trazabilidad completa.
- No dispone de soporte documentado para tool calling, agentes ni multi-step reasoning; su uso debe limitarse a verificación de pares afirmación-contexto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismVerify-Clean-Large
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-large
- Dataset Clean Corpus: https://huggingface.co/datasets/flintglass/PrismVerify-Clean-Corpus
- Dataset Hard Corpus: https://huggingface.co/datasets/flintglass/PrismVerify-Hard-Corpus
- Verificador generativo 35B-A3B: https://huggingface.co/flintglass/PrismVerify-Clean-35B-A3B
- Verificador generativo 27B: https://huggingface.co/flintglass/PrismVerify-Clean-27B
- No se han encontrado papers, blogs ni demos adicionales en la búsqueda web proporcionada.
