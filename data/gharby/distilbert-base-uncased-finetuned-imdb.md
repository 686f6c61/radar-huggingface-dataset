# Gharby/distilbert-base-uncased-finetuned-imdb

## Resumen

`distilbert-base-uncased-finetuned-imdb` es un ajuste fino (fine-tuning) del modelo `distilbert-base-uncased` de Hugging Face, publicado por el usuario Gharby. DistilBERT es una version destilada de BERT que reduce el numero de capas a la mitad y conserva aproximadamente el 97 % del rendimiento de BERT en tareas de comprension del lenguaje, con un coste computacional notablemente menor. Este checkpoint concreto se presenta como un ajuste sobre un dataset no especificado (el nombre sugiere IMDb, el corpus de resenas de cine) y se publica con la pipeline `fill-mask`.

La relevancia de esta ficha es limitada: se trata de un modelo derivado de un clasico de la NLP encoder-only, con cero descargas y cero likes en el momento de la consulta, sin resultados de benchmarks declarados y con una model card autogenerada por el `Trainer` de Hugging Face que no documenta ni el dataset de entrenamiento ni los usos previstos. Es util, por tanto, como referencia tecnica del checkpoint y como ejemplo de ajuste ligero sobre DistilBERT, pero no como modelo listo para produccion sin validacion adicional.

El modelo cuenta con 66.985.530 parametros (segun los pesos en safetensors), un repositorio de 0,3 GB y licencia Apache 2.0, lo que permite uso comercial con las condiciones habituales de dicha licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (DistilBERT, destilado de BERT) |
| Parametros totales | 66.985.530 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (DistilBERT base admite hasta 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo base es `uncased` en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | fill-mask |
| Modelo base | distilbert-base-uncased |
| Tamano del repositorio | 0,3 GB |
| Dataset de entrenamiento | no disponible (la model card indica "unknown dataset") |

## Arquitectura y entrenamiento

La arquitectura subyacente es DistilBERT, un transformer encoder-only obtenido por destilacion de conocimiento de BERT-base: 6 capas en lugar de 12, 768 dimensiones ocultas, 12 cabezas de atencion y aproximadamente 66 millones de parametros. El modelo base esta preentrenado de forma no supervisada sobre texto en ingles sin distincion de mayusculas (`uncased`). Sobre esta base, el autor ha realizado un ajuste fino supervisado con la libreria `transformers` y el `Trainer` estandar.

Los hiperparametros documentados en la model card son: learning rate 2e-05, batch de entrenamiento y evaluacion de 64, semilla 42, optimizador AdamW (variante `ADAMW_TORCH_FUSED`) con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal, 3 epocas y entrenamiento con precision mixta nativa (AMP). El entrenamiento consta de 471 pasos (157 por epoca). La perdida de validacion evoluciona de 2,4929 en la epoca 1 a 2,4480 en la epoca 2 y 2,4823 en la epoca 3, con una perdida final reportada de 2,4891. No se especifica el dataset, la composicion de los datos ni si hubo etapas de RLHF o DPO (no aplicables, en principio, a un encoder de este tipo). No se documenta ninguna innovacion tecnica adicional mas alla de la propia destilacion del modelo base.

## Capacidades

- Enmascaramiento de tokens (fill-mask): el modelo esta configurado en la pipeline `fill-mask`, por lo que su uso previsto es predecir tokens enmascarados en una secuencia.
- Representaciones contextuales: al ser un encoder, puede emplearse para extraer embeddings de frases o documentos y para tareas de clasificacion con una cabeza adicional.
- Comprension del lenguaje en ingles: hereda del modelo base `uncased` el conocimiento del ingles; no hay evidencia de capacidades multilingues.
- Generacion de texto: no soportada de forma nativa (no es un modelo causal).
- Razonamiento, codigo, matematicas: no documentado ni esperable en un encoder de este tamano.
- Tool calling / function calling: no soportado.
- Agentes y razonamiento multi-paso: no soportado.
- Vision o audio: no soportado.
- Modo thinking: no disponible.

## Casos de uso

- Prediccion de tokens enmascarados: dado que la pipeline declarada es `fill-mask`, el uso directo es completar huecos en frases en ingles, por ejemplo para tareas de completado controlado o generacion de candidatos lexicos en experimentos.
- Extraccion de embeddings para busqueda semantica: usar las representaciones del encoder para indexar documentos y recuperar por similitud, aprovechando el bajo coste de un modelo de 66 millones de parametros.
- Clasificacion de texto con fine-tuning adicional: anadir una cabeza de clasificacion para analisis de sentimiento o categorizacion de resenas, dado el origen probable del ajuste (IMDb).
- Prototipado rapido en entornos con pocos recursos: su tamano reducido permite iterar en CPU o en GPUs de gama baja sin infraestructura dedicada.
- Filtrado y preprocesado en pipelines de datos: usar el modelo como componente ligero para enmascarar o normalizar texto antes de pasarlo a un modelo mayor.
- Investigacion educativa sobre destilacion: sirve como ejemplo reproducible de ajuste fino de DistilBERT con hiperparametros documentados y trazabilidad en la model card.
- Baseline en experimentos de NLP: punto de partida barato para comparar con modelos encoder de mayor tamano en tareas de comprension.

## Benchmarks y rendimiento

La model card declara un `model-index` con la lista de resultados vacia. No se han publicado resultados de benchmarks (MMLU, GLUE, etc.) en la informacion disponible. El unico dato cuantitativo es la perdida de validacion final de 2,4891, que no es comparable directamente con metricas estandar de tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (fp32) para los 66,9 millones de parametros; en fp16 o int8 se reduce aun mas.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100. Una RTX 3060, RTX 4090 o incluso una GPU integrada puede ejecutar el modelo.
- Cabe en GPU consumer: si, con amplio margen, y tambien en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: `transformers` (pipeline `fill-mask`), ONNX Runtime, y servidores de inferencia compatibles con modelos encoder. No se documenta soporte especifico para vLLM, llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gharby/distilbert-base-uncased-finetuned-imdb | 66,9 M | no disponible (base: 512) | fill-mask | apache-2.0 | Hugging Face |
| distilbert-base-uncased (Hugging Face) | 66,9 M | 512 | encoder general | apache-2.0 | Hugging Face |
| bert-base-uncased | 110 M | 512 | encoder general | apache-2.0 | Hugging Face |
| roberta-base | 125 M | 512 | encoder general | mit | Hugging Face |

La comparativa se limita a caracteristicas estructurales, ya que no hay benchmarks publicados para este checkpoint que permitan comparar rendimiento.

## Limitaciones y advertencias

- Model card autogenerada e incompleta: no documenta dataset, usos previstos ni limitaciones; el autor no ha completado la informacion.
- Cero descargas y cero likes: no hay evidencia de uso o validacion por parte de la comunidad.
- Sesgos: al derivar de `distilbert-base-uncased`, hereda los sesgos del corpus de preentrenamiento en ingles, no documentados en esta ficha.
- Riesgo de alucinacion: bajo en el sentido generativo (es un encoder), pero las predicciones de tokens enmascarados pueden ser incorrectas o estereotipadas.
- Limitaciones de idioma: el modelo base es `uncased` en ingles; no hay soporte multilingue documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda conservar el aviso de licencia y verificar la procedencia del dataset de ajuste, que no se especifica.
- Caveat para produccion: la perdida de validacion de 2,4891 y la ausencia de metricas de tarea impiden garantizar calidad; requiere evaluacion propia antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gharby/distilbert-base-uncased-finetuned-imdb
- Modelo base: https://huggingface.co/distilbert-base-uncased
- Documentacion de DistilBERT en transformers: https://huggingface.co/docs/transformers/model_doc/distilbert
