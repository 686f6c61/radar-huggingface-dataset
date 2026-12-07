# mowaab/xlm-roberta-large-xnli-onnx

## Resumen

`mowaab/xlm-roberta-large-xnli-onnx` es una exportación a formato ONNX del modelo `joeddav/xlm-roberta-large-xnli`, un cross-encoder para inferencia de lenguaje natural (NLI) y clasificación zero-shot. No se trata de un modelo nuevo ni reentrenado: los pesos son los originales de XLM-RoBERTa Large ajustados sobre MNLI y XNLI, convertidos a ONNX y optimizados con el transformer optimizer de ONNX Runtime, que fusiona las operaciones de atención y layer-norm. El objetivo es acelerar la inferencia en CPU manteniendo la precisión en fp32.

El modelo resuelve la tarea de determinar si un par de frases mantiene una relación de implicación (entailment), neutralidad o contradicción, lo que permite usarlo como clasificador zero-shot asignando etiquetas candidatas como hipótesis. Al estar basado en XLM-RoBERTa, conserva la cobertura multilingüe del modelo original (100 idiomas en el preentrenamiento), aunque la model card no declara una lista explícita de idiomas soportados.

Es relevante para despliegues en producción sobre CPU donde no hay GPU disponible y se necesita baja latencia en pares de frases cortas: el autor reporta una mejora de velocidad de aproximadamente 1,7x frente a PyTorch fp32 con 4 hilos, con decisiones idénticas al modelo original en un conjunto de 654 pares en inglés y sueco. La licencia es MIT, aunque existe una advertencia sobre el uso comercial derivada de los datos de entrenamiento XNLI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa Large) con cabeza de clasificación NLI de 3 etiquetas |
| Parametros totales | no disponible (XLM-RoBERTa Large, aproximadamente 560M según el modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (XLM-RoBERTa soporta hasta 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (exportación en fp32; el autor indica explícitamente que no hay cuantización) |
| Idiomas soportados | no disponible (modelo base XLM-RoBERTa multilingüe; validado por el autor en inglés y sueco) |
| Licencia | MIT |
| Formato de pesos | ONNX (`ce_fused.onnx` + `ce_fused.onnx.data`), tokenizer fast en `tok/` |

## Arquitectura y entrenamiento

La arquitectura subyacente es XLM-RoBERTa Large, un transformer encoder de tipo RoBERTa entrenado sobre corpus multilingües (Conneau et al., 2019). Sobre esta base, el modelo original `joeddav/xlm-roberta-large-xnli` fue ajustado para NLI con tres etiquetas de salida (entailment, neutral, contradiction) usando los datasets MNLI y XNLI. La exportación a ONNX no introduce cambios en los pesos ni reentrenamiento: solo se aplica el transformer optimizer de ONNX Runtime para fusionar operaciones de atención y layer-norm.

La innovación técnica de esta ficha es exclusivamente de despliegue: el grafo ONNX fusionado acepta `input_ids` y `attention_mask` y devuelve `logits`, ejecutándose con `CPUExecutionProvider`. El autor verifica que las puntuaciones coinciden con el modelo PyTorch original hasta al menos tres decimales y que las decisiones umbralizadas son idénticas en 654 pares de preguntas y reformulaciones en inglés y sueco. No se documentan detalles adicionales sobre el dataset de ajuste, número de tokens o técnicas de RLHF/DPO, que corresponden al modelo original y no se reproducen aquí.

## Capacidades

- Inferencia de lenguaje natural (NLI): clasificación de pares de frases en entailment, neutral o contradiction.
- Clasificación zero-shot: uso como cross-encoder para puntuar etiquetas candidatas formuladas como hipótesis.
- Procesamiento multilingüe heredado del modelo base XLM-RoBERTa (sin lista explícita de idiomas en la model card).
- Ejecución en CPU mediante ONNX Runtime con el proveedor `CPUExecutionProvider`.
- Compatibilidad con el tokenizer fast original y el orden de etiquetas expuesto en `id2label`.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Clasificación zero-shot de tickets de soporte: formular cada categoría como una hipótesis y usar el cross-encoder para asignar la etiqueta más probable, aprovechando la inferencia en CPU sin GPU.
- Detección de contradicciones en bases de conocimiento: comparar pares de afirmaciones extraídas de documentos para marcar inconsistencias antes de publicarlas.
- Filtrado de duplicados semánticos en pipelines de datos: puntuar pares de frases y umbralizar la decisión de entailment para consolidar registros.
- Enrutamiento de consultas en asistentes conversacionales: decidir si una pregunta del usuario implica una intención predefinida, con latencia baja en servidores sin acelerador.
- Validación de respuestas en sistemas RAG: comprobar si la respuesta generada está implicada por el contexto recuperado y descartar las que lo contradicen.
- Moderación de contenido basada en reglas semánticas: evaluar si un mensaje implica una política prohibida formulada como hipótesis, con decisiones reproducibles respecto al modelo PyTorch.
- Procesamiento por lotes en entornos de CI/CD: ejecutar la validación NLI como paso de un pipeline sobre CPU, sin dependencias de CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor reporta únicamente comprobaciones de equivalencia y velocidad: coincidencia de puntuaciones con el modelo PyTorch hasta al menos tres decimales, decisiones idénticas en 654 pares inglés/sueco y una velocidad aproximadamente 1,7x superior a PyTorch fp32 con 4 hilos en CPU para pares de frases cortas.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso principal, ya que el modelo está pensado para CPU; el repositorio ocupa 2,3 GB en fp32.
- GPU recomendadas: no documentadas; el proveedor de ejecución indicado es `CPUExecutionProvider`.
- Cabe en GPU de consumo: no confirmado; al ser fp32 y de aproximadamente 560M de parámetros, requeriría alrededor de 2,2 GB de memoria, pero no se documenta el uso con `CUDAExecutionProvider`.
- Opciones de despliegue: ONNX Runtime con `CPUExecutionProvider`; el repositorio incluye `export_onnx.py` para reproducir la conversión.
- Latencia y throughput: el autor reporta aproximadamente 1,7x más rápido que PyTorch fp32 con 4 hilos en CPU para pares de frases cortas; no se publican cifras absolutas de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| mowaab/xlm-roberta-large-xnli-onnx | no disponible (base XLM-R Large) | no disponible | ONNX fp32 fusionado | MIT | Exportación optimizada para CPU |
| joeddav/xlm-roberta-large-xnli | no disponible (base XLM-R Large) | no disponible | PyTorch (safetensors/bin) | MIT | Modelo original, referencia de precisión |
| FacebookAI/xlm-roberta-large | no disponible (aprox. 560M) | no disponible | PyTorch | MIT | Modelo base sin ajuste NLI |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada; la única comparación documentada es la equivalencia de puntuaciones y la mejora de velocidad de 1,7x frente a PyTorch fp32.

## Limitaciones y advertencias

- No es un modelo nuevo: cualquier limitación del modelo original `joeddav/xlm-roberta-large-xnli` se hereda sin cambios.
- Riesgo de alucinación: al ser un clasificador NLI, no genera texto libre, pero puede producir decisiones erróneas en pares ambiguos o fuera de dominio.
- Cobertura de idiomas no declarada explícitamente en la model card; la validación del autor se limita a inglés y sueco.
- Longitud de contexto no documentada en la ficha; el modelo base XLM-RoBERTa está limitado a 512 tokens.
- Advertencia de licencia: el modelo original se ajustó sobre XNLI, publicado bajo CC BY-NC 4.0 (no comercial); el autor señala que no está resuelto si esa restricción se aplica a los modelos entrenados con él y recomienda verificarlo antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción por terceros.
- La fecha de creación indicada (2026-12-07) es posterior a la fecha habitual de consulta; conviene verificar la vigencia de los artefactos antes de integrarlos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mowaab/xlm-roberta-large-xnli-onnx
- Modelo original: https://huggingface.co/joeddav/xlm-roberta-large-xnli
- Modelo base XLM-RoBERTa Large: https://huggingface.co/FacebookAI/xlm-roberta-large
- Paper XLM-RoBERTa (Conneau et al., 2019): https://arxiv.org/abs/1911.02116
- Dataset MNLI: https://huggingface.co/datasets/nyu-mll/multi_nli
- Dataset XNLI: https://huggingface.co/datasets/facebook/xnli
