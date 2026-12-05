# imberator/roberta-base-finetuned-mrpc

## Resumen

`imberator/roberta-base-finetuned-mrpc` es un ajuste fino (fine-tuning) de `FacebookAI/roberta-base` sobre la tarea MRPC (Microsoft Research Paraphrase Corpus) del benchmark GLUE. Lo desarrolla el usuario de Hugging Face `imberator` en el contexto de la asignatura "EEE 486/586 Assignment 2, Part 1", por lo que se trata de un modelo academico y no de un lanzamiento de produccion de un laboratorio.

El modelo resuelve una tarea concreta de clasificacion de pares de frases: determinar si dos oraciones son parafrasis semantica (equivalencia de significado). No es un modelo generativo ni un LLM conversacional; es un encoder RoBERTa base con una cabeza de clasificacion binaria de una sola capa.

Su relevancia es limitada: sirve como referencia didactica de fine-tuning y como baseline ligero para tareas de similitud textual en ingles. Con 124,6 millones de parametros y un repositorio de 0,5 GB, es desplegable en CPU y en GPUs de consumo, pero no debe confundirse con un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa base) con cabeza de clasificacion binaria |
| Parametros totales | 124.647.170 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (maximo de RoBERTa); entrenado con max. 80 tokens de entrada |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (el modelo base RoBERTa esta orientado a ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de `roberta-base`: un transformer encoder de 12 capas, 768 dimensiones ocultas, 12 cabezas de atencion y vocabulario BPE de 50.265 tokens. Sobre la representacion del token `[CLS]` se anade una cabeza de clasificacion (pooler + capa lineal) con dos clases para la tarea de parafrasis. El dropout de la cabeza de clasificacion se fijo a 0.

El ajuste fino se realizo sobre el dataset `nyu-mll/glue`, subconjunto MRPC, con los siguientes hiperparametros: learning rate 2,32e-05, 4 epocas, longitud maxima de entrada de 80 tokens, batch size 16 y semilla 42. No se documenta el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si hubo tecnicas adicionales (RLHF, DPO, destilacion). No se reporta ninguna innovacion tecnica destacable; es un fine-tuning estandar supervisado con metrica de exactitud.

## Capacidades

- Clasificacion binaria de pares de frases: determina si dos oraciones son parafrasis (equivalencia semantica).
- Deteccion de similitud textual en ingles, util para deduplicacion y agrupacion de frases.
- No genera texto: es un encoder discriminativo, no un modelo causal.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no documentadas; el modelo base esta entrenado principalmente en ingles.
- No dispone de modo de razonamiento (thinking), vision ni audio.

## Casos de uso

- Deduplicacion de preguntas en foros o bases de conocimiento: dado un par de preguntas, el modelo clasifica si son equivalentes y permite agrupar duplicados antes de indexar.
- Deteccion de parafrasis en pipelines de calidad de datos: filtrar pares de frases casi identicas en corpus de entrenamiento para reducir redundancia.
- Agrupacion de titulares o resumenes: comparar pares de titulares y marcar los que expresan la misma noticia.
- Evaluacion de respuestas en sistemas de QA: comprobar si una respuesta candidata es semanticamente equivalente a la respuesta de referencia.
- Moderacion de contenido basada en similitud: comparar mensajes de usuario contra una lista de frases prohibidas reformuladas.
- Baseline academico y docente: servir como referencia reproducible de fine-tuning de RoBERTa en tareas GLUE para comparar con otros ajustes.
- Clasificacion de equivalencia en pares de traducciones: verificar si dos traducciones de una misma frase son equivalentes.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card sobre el subconjunto MRPC de GLUE:

| Split | Loss | Accuracy (%) | F1 (%) |
|---|---|---|---|
| Validacion | 0,4646 | 89,95 | 92,61 |
| Test | 0,5194 | 87,48 | 90,62 |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que no aplican a un encoder de clasificacion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en FP32 (124,6 M de parametros); menos de 0,3 GB en FP16.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona tambien en CPU.
- Cabe en GPU de consumo: si, en cualquier modelo moderno (RTX 3060, RTX 4090, GTX 1650, etc.) e incluso en CPU.
- Opciones de despliegue: `transformers` (PyTorch), `sentence-transformers` para similitud, ONNX Runtime, TorchScript; no hay variantes GGUF publicadas para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano, se espera del orden de milisegundos por lote en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| imberator/roberta-base-finetuned-mrpc | 124,6 M | 512 tokens (entrenado a 80) | Clasificacion de parafrasis (MRPC) | no disponible | Hugging Face |
| FacebookAI/roberta-base | 124,6 M | 512 tokens | Encoder base sin ajuste | MIT | Hugging Face |
| textattack/roberta-base-MRPC | 124,6 M | 512 tokens | Clasificacion de parafrasis (MRPC) | no disponible | Hugging Face |
| microsoft/deberta-base-mrpc | ~139 M | 512 tokens | Clasificacion de parafrasis (MRPC) | MIT | Hugging Face |

Los datos de rendimiento de los modelos comparables no estan disponibles en la informacion proporcionada; no se ofrece comparacion numerica de exactitud.

## Limitaciones y advertencias

- Modelo academico: desarrollado para una asignatura, sin validacion adicional ni mantenimiento documentado.
- Licencia no especificada: no se puede confirmar el uso comercial; conviene contactar con el autor o asumir restricciones.
- Entrenado con longitud maxima de 80 tokens: las entradas mas largas pueden degradar el rendimiento aunque el encoder soporte 512.
- Orientado a ingles: el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- Riesgo de alucinacion no aplica directamente (no genera texto), pero puede producir falsos positivos y falsos negativos en la clasificacion de parafrasis.
- Sesgos heredados de RoBERTa y de MRPC: el corpus MRPC proviene de noticias en ingles, con posible sesgo de dominio y de estilo.
- Sin datos de calibracion ni de robustez fuera de dominio; no recomendado como unico componente en produccion sin evaluacion propia.
- No dispone de variantes cuantizadas ni de formatos optimizados publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/imberator/roberta-base-finetuned-mrpc
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
- Dataset GLUE (nyu-mll/glue): https://huggingface.co/datasets/nyu-mll/glue
- Paper de RoBERTa: https://arxiv.org/abs/1907.11692
- Paper de GLUE: https://arxiv.org/abs/1804.07461
