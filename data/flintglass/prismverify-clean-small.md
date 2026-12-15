# flintglass/PrismVerify-Clean-Small

## Resumen

PrismVerify-Clean-Small es un encoder de clasificación de texto desarrollado por Flintglass Labs, afinado a partir de `jhu-clsp/mmBERT-small` (MIT) y distribuido bajo licencia Apache 2.0. Resuelve una tarea muy concreta en pipelines de generación aumentada por recuperación (RAG): verificar si una afirmación generada por un LLM está respaldada por el contexto recuperado, clasificándola en tres clases (`FAITHFUL`, `CONTRADICTION`, `UNSUPPORTED`). Es relevante porque ofrece una alternativa de 140 M de parámetros, ejecutable en CPU en decenas de milisegundos, para filtrar alucinaciones antes de mostrar respuestas al usuario.

El modelo se entrenó exclusivamente con corpus sintéticos contrafactuales de licencia Apache 2.0 (PrismVerify-Clean-Corpus y PrismVerify-Hard-Corpus), sin datos como RAGTruth, MS MARCO, HaluEval o DocNLI. Soporta más de 1.800 idiomas según la model card, con una ventana de contexto declarada de 8.000 tokens, y se publica en formatos safetensors y ONNX (FP32 e INT8 por canal). Su uso previsto es el triaje ultrarrápido en CPU, dejando la verificación numérica o financiera a verificadores generativos de mayor tamaño de la misma familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / mmBERT-small) |
| Parametros totales | 140.642.691 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.000 tokens (la model card indica 8K; el ejemplo de uso trunca a 2.048) |
| Tipos de cuantizacion | FP32 y INT8 (QUInt8 por canal) en ONNX |
| Idiomas soportados | Inglés y multilingüe (más de 1.800 idiomas según la model card) |
| Licencia | Apache 2.0 (modelo base MIT) |
| Formato de pesos | safetensors, ONNX (FP32 e INT8) |

## Arquitectura y entrenamiento

Se trata de un encoder transformer derivado de `jhu-clsp/mmBERT-small`, especializado en clasificación de secuencias con tres etiquetas (`FAITHFUL`, `CONTRADICTION`, `UNSUPPORTED`). La entrada combina una afirmación (claim) y un contexto (context) mediante el tokenizador del modelo base, con truncado del contexto cuando excede la ventana configurada.

El entrenamiento se realizó sobre dos corpus sintéticos contrafactuales propiedad de Flintglass: `PrismVerify-Clean-Corpus/train` (4.000 pares contrafactuales, 8.000 filas) y `PrismVerify-Hard-Corpus/train` (2.536 pares, 5.072 filas). La función de pérdida combina entropía cruzada de tres clases con una pérdida de margen de ranking por pares contrafactuales. La selección de la época 5 se hizo exclusivamente sobre `PrismVerify-Clean-Corpus/validation` (n = 800, pairwise 64,75 %) y la evaluación final se ejecutó una sola vez sobre los splits de test no tocados. No se menciona RLHF ni DPO; el ajuste es supervisado con pérdida conjunta de clasificación y ranking.

## Capacidades

- Clasificación de texto en tres clases para verificación de groundedness: `FAITHFUL`, `CONTRADICTION`, `UNSUPPORTED`.
- Detección de alucinaciones en respuestas generadas por LLM frente a un contexto recuperado.
- Verificación de pares claim/context con contexto largo (hasta 8.000 tokens según la model card).
- Soporte multilingüe declarado (más de 1.800 idiomas).
- Inferencia en CPU con exportación ONNX cuantizada en INT8 (latencia de 52,7 ms por batch de 2 según la model card).
- No dispone de generación de texto, tool calling, capacidades de agente ni multimodalidad: es un clasificador encoder puro.

## Casos de uso

- Filtrado de alucinaciones en pipelines RAG: antes de devolver una respuesta al usuario, se evalúa cada afirmación frente a los fragmentos recuperados y se descartan o marcan las que resulten `CONTRADICTION` o `UNSUPPORTED`. La latencia de decenas de milisegundos en CPU permite ejecutarlo en línea sin GPU.
- Triaje ultrarrápido en CPU en entornos sin acelerador: gracias a la exportación ONNX INT8 (534,3 MB), puede desplegarse en servidores estándar o en el borde para prefiltrar grandes volúmenes de pares claim/context.
- Verificación de resúmenes automáticos: se compara cada frase del resumen con el documento fuente para detectar afirmaciones no respaldadas antes de publicarlo.
- Control de calidad en generación de respuestas de atención al cliente: se comprueba que las respuestas del bot estén respaldadas por la documentación interna antes de enviarlas.
- Auditoría de bases de conocimiento: se procesan pares pregunta/respuesta frente a la documentación de referencia para señalar entradas desactualizadas o contradictorias.
- Prefiltrado en pipelines de evaluación de LLM: se usa como primera etapa para descartar respuestas claramente infieles y reservar verificadores generativos más costosos para los casos dudosos, en especial los numéricos y financieros.
- Moderación de contenido factual en foros o wikis: se valida que las ediciones estén respaldadas por las fuentes citadas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre splits de test no tocados:

| Modelo | Clean pairwise | Clean F1 | Clean FPR | Clean 3-class | Clean FinQA pairwise | Hard pairwise | Hard F1 | Tamano ONNX INT8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| PrismVerify-Clean-Small (mmBERT-small) | 60,00 % | 76,28 % | 13,20 % | 77,70 % | 41,63 % | 77,30 % | 88,21 % | 534,3 MB |
| PrismVerify-Clean-Multilingual (mmBERT-base) | 70,60 % | 82,43 % | 8,40 % | 83,10 % | 51,67 % | 83,49 % | 91,21 % | 1.114,4 MB |
| PrismVerify-Clean-Large (ModernBERT-large) | 80,20 % | 89,07 % | 6,60 % | 89,00 % | 61,24 % | 89,31 % | 94,67 % | 1.320,6 MB |

Datos de exportación ONNX verificados:
- `onnx/model.onnx`: 563,1 MB, diferencia máxima absoluta frente a PyTorch de 5,48e-06.
- `onnx/model_quantized.onnx`: 534,3 MB, QUInt8 por canal, coincidencia de argmax con PyTorch: sí, diferencia máxima de 0,1111, latencia en CPU de 52,7 ms por batch de 2.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 140,6 M de parámetros en FP32 ocupa aproximadamente 563 MB de pesos, y en INT8 unos 534 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el modelo está optimizado para ejecución en CPU mediante ONNX.
- Cabe en GPU consumer: sí, en cualquier tarjeta con más de 1 GB de memoria (por ejemplo, GTX 1650, RTX 3050, RTX 4090).
- Opciones de despliegue: Transformers (PyTorch) y ONNX Runtime; la model card no menciona vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un encoder de clasificación de este tipo.
- Latencia y throughput: 52,7 ms por batch de 2 en CPU con la versión ONNX INT8 (dato de la model card).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Clean pairwise | Hard pairwise | Licencia | Formato |
|---|---|---:|---:|---:|---|---|
| PrismVerify-Clean-Small | 140,6 M | 8.000 | 60,00 % | 77,30 % | Apache 2.0 | safetensors, ONNX |
| PrismVerify-Clean-Multilingual | no disponible (base mmBERT-base) | no disponible | 70,60 % | 83,49 % | Apache 2.0 | ONNX |
| PrismVerify-Clean-Large | no disponible (base ModernBERT-large) | no disponible | 80,20 % | 89,31 % | Apache 2.0 | ONNX |

No se han publicado comparativas frente a verificadores externos (por ejemplo, clasificadores entrenados sobre RAGTruth o HaluEval) en la información disponible.

## Limitaciones y advertencias

- Los datos de evaluación proceden de corpus sintéticos generados por el mismo pipeline que los de entrenamiento, aunque con dominios disjuntos; el rendimiento en datos reales de producción puede diferir.
- En verificación numérica y financiera (FinQA) el rendimiento cae a 41,63 % pairwise, muy por debajo de los verificadores generativos de la familia (96,17 % y 95,69 %); la model card recomienda derivar esos casos a un verificador LLM.
- Tasa de falsos positivos del 13,20 % en el split Clean, la más alta de la familia; puede marcar como no fieles afirmaciones correctas.
- Es un encoder de clasificación: no genera texto, no razona de forma explícita ni soporta tool calling; su alcance se limita a clasificar pares claim/context.
- Aunque se declara soporte multilingüe (más de 1.800 idiomas), los corpus de entrenamiento y evaluación son sintéticos y en inglés, por lo que el rendimiento real en otros idiomas no está verificado en la información disponible.
- Uso comercial permitido bajo Apache 2.0, con la atribución MIT del modelo base `jhu-clsp/mmBERT-small` preservada en `LICENSE-mmBERT` y `NOTICE`.
- El ejemplo de la model card trunca a 2.048 tokens pese a declararse 8.000 de contexto; conviene verificar el comportamiento real con contextos largos antes de confiar en el límite máximo.
- Riesgo de alucinación del propio clasificador: al ser un modelo pequeño, puede producir falsos negativos en afirmaciones sutilmente contradictorias.

## Enlaces

- Hugging Face: https://huggingface.co/flintglass/PrismVerify-Clean-Small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset Clean: https://huggingface.co/datasets/flintglass/PrismVerify-Clean-Corpus
- Dataset Hard: https://huggingface.co/datasets/flintglass/PrismVerify-Hard-Corpus
- Verificador generativo 35B-A3B: https://huggingface.co/flintglass/PrismVerify-Clean-35B-A3B
- Verificador generativo 27B: https://huggingface.co/flintglass/PrismVerify-Clean-27B
