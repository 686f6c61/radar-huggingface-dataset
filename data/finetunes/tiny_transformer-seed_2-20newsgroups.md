# finetunes/tiny_transformer-seed_2-20newsgroups

## Resumen

`tiny_transformer-seed_2-20newsgroups` es un clasificador de texto de 9,53 millones de parámetros entrenado desde cero por el usuario `finetunes` sobre el conjunto de datos `SetFit/20_newsgroups` (clasificación de documentos en 20 categorías de grupos de noticias en inglés). El modelo forma parte de una familia de cinco ejecuciones (semillas 0 a 4) que solo difieren en la semilla aleatoria, diseñadas para estudiar la multiplicidad predictiva en clasificación de texto.

Arquitectura transformer elemental: embeddings de tokens y posicionales aprendidos, dos capas de encoder, mean pooling y una capa lineal de clasificación. No es un modelo generativo ni un modelo de lenguaje preentrenado: es un experimento reproducible de clasificación supervisada con una ventana máxima de 512 tokens y entrenamiento completo en 2,7 minutos sobre una NVIDIA GeForce RTX 5070 Ti.

Su relevancia es metodológica, no de producto: sirve como referencia controlada para investigar cómo la semilla de inicialización afecta a las predicciones de un mismo modelo, y como banco de pruebas ligero de pipelines de clasificación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas), embedding de tokens + embedding posicional aprendido, mean pooling y capa lineal de clasificación |
| Parametros totales | 9.529.876 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado; `max_length=512`) |
| Tipos de cuantizacion | no disponible (entrenado y publicado en fp32) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (librería PyTorch) |

## Arquitectura y entrenamiento

Transformer encoder de dos capas con `d_model` 256, 4 cabezas de atención, FFN de 1024, pre-LayerNorm, activación GELU y dropout 0,1. La clasificación se obtiene mediante mean pooling sobre la secuencia y una capa lineal de 20 clases. El tokenizador proviene de `google/multiberts-seed_0` (WordPiece sin distinguir mayúsculas, commit `1d4bb03ab3a40f4c935a4efbd57917eb9e8d74d5`), pero no se reutilizan pesos del modelo: el entrenamiento es desde cero.

Entrenamiento sobre el split `train` de `SetFit/20_newsgroups` (commit `f1b91292074e7cfb69be58b642d583ec262f30ed`), con 20 épocas, batch 32, AdamW con lr 0,0005 y weight decay 0,01 (excluido en embeddings, sesgos y normas), 6 % de warmup lineal seguido de decaimiento lineal, gradient clipping 1,0 y precisión fp32. No hay selección de modelo: se publica el resultado tras la última época. La ejecución completa duró 2,7 minutos en una RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, con algoritmos deterministas activados (la igualdad bit a bit solo se garantiza con la misma GPU y stack de software). La semilla global (Python, NumPy, PyTorch, inicialización, dropout y orden de datos) es 2. El repositorio incluye `eval_logits.npy` con los logits de cada ejemplo del split de test en orden de dataset.

## Capacidades

- Clasificación de texto en 20 categorías de grupos de noticias (tarea `text-classification`).
- Entrada en inglés, con truncado a 512 tokens.
- Inferencia por lotes con PyTorch y `transformers` mediante la clase `TinyTransformerClassifier`.
- Exportación de logits por ejemplo para análisis de calibración, multiplicidad predictiva y ensembles.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso, visión ni audio.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar las predicciones de esta semilla (2) con las de las semillas 0, 1, 3 y 4 sobre el mismo split de test para cuantificar la varianza de decisión entre ejecuciones idénticas salvo la semilla.
- Construcción de ensembles baratos: combinar los logits de las cinco ejecuciones (disponibles en `eval_logits.npy`) para reducir la varianza y mejorar la precisión frente a un único modelo.
- Referencia de línea base en investigación de clasificación de texto: usar los 9,5 M de parámetros y los 2,7 minutos de entrenamiento como suelo contra el que medir modelos preentrenados o arquitecturas más grandes sobre 20newsgroups.
- Enseñanza y docencia de transformers: el modelo es lo bastante pequeño (menos de 10 M de parámetros, 2 capas) para inspeccionar pesos, embeddings y mapas de atención en un portátil sin GPU dedicada.
- Pruebas de integración de pipelines de clasificación: validar el flujo tokenizador, truncado a 512, inferencia y métricas (accuracy y macro F1) en entornos de CI sin dependencias pesadas.
- Análisis de robustez frente a truncado: al limitar a 512 tokens, sirve para medir cuánto se degrada la clasificación de documentos largos de 20newsgroups cuando se recorta el cuerpo del mensaje.
- Auditoría de reproducibilidad: el repositorio documenta commit, versiones exactas de paquetes y hardware, lo que permite verificar bit a bit la ejecución en el mismo stack.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`), sobre el split `test` de `SetFit/20_newsgroups`:

| Metrica | Valor |
|---|---|
| Accuracy | 0,5548 |
| Macro F1 | 0,5458 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 1 GB en fp32 (9,53 M de parámetros, unos 38 MB de pesos) más el coste de activaciones con secuencias de hasta 512 tokens; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquiera con soporte CUDA; el entrenamiento de referencia se realizó en una NVIDIA GeForce RTX 5070 Ti en 2,7 minutos. No requiere A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier RTX o GTX con al menos unos pocos cientos de MB libres; también es viable en CPU para inferencia.
- Opciones de despliegue: PyTorch con `transformers` (carga mediante `TinyTransformerClassifier.from_pretrained`); no se documentan exportaciones a ONNX, GGUF, vLLM, TGI, llama.cpp ni Ollama, y el modelo no es compatible con motores de generación de texto.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny_transformer-seed_2-20newsgroups | 9,53 M | 512 tokens | Clasificación 20 clases (20newsgroups) | MIT | Hugging Face, safetensors |
| tiny_transformer-seed_0-20newsgroups | no disponible | 512 tokens | Igual, semilla 0 | MIT (según familia) | Repositorio de la familia de 5 ejecuciones |
| tiny_transformer-seed_1-20newsgroups | no disponible | 512 tokens | Igual, semilla 1 | MIT (según familia) | Repositorio de la familia de 5 ejecuciones |
| tiny_transformer-seed_3-20newsgroups | no disponible | 512 tokens | Igual, semilla 3 | MIT (según familia) | Repositorio de la familia de 5 ejecuciones |
| tiny_transformer-seed_4-20newsgroups | no disponible | 512 tokens | Igual, semilla 4 | MIT (según familia) | Repositorio de la familia de 5 ejecuciones |

No se dispone de datos de benchmarks de las otras semillas ni de modelos comparables de terceros en la información proporcionada.

## Limitaciones y advertencias

- Precisión moderada: accuracy 0,5548 y macro F1 0,5458 sobre 20 clases implican un margen de error amplio; no es apto para producción sin un modelo de mayor capacidad.
- Sesgos: entrenado exclusivamente con mensajes de grupos de noticias en inglés de los años 90; el vocabulario y las categorías reflejan ese dominio y no generalizan a otros corpus ni a otros idiomas.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí hay riesgo de clasificaciones erróneas con confianza alta; los logits deben calibrarse antes de usarse en decisiones automáticas.
- Limitación de contexto: truncado a 512 tokens; los documentos más largos pierden información y su clasificación se degrada.
- Restricción de licencia: MIT permite uso comercial, pero el modelo no está pensado para ello y su rendimiento no lo justifica.
- Caveats de producción: sin selección de modelo (se publica la última época), sin validación independiente, métricas no verificadas, y reproducibilidad bit a bit limitada al mismo modelo de GPU y stack de software (Python 3.13.18, torch 2.16.0, transformers 5.27.1, CUDA 13.2, cuDNN 92801).
- Dependencia de código externo: la carga requiere la clase `TinyTransformerClassifier` de `training/models/tiny_transformer_text_classification/`, no incluida en el repositorio del Hub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_2-20newsgroups
- Dataset: https://huggingface.co/datasets/SetFit/20_newsgroups
- Tokenizador de referencia: https://huggingface.co/google/multiberts-seed_0 (commit `1d4bb03ab3a40f4c935a4efbd57917eb9e8d74d5`)
- Commit del repositorio de entrenamiento: `8594a30ea4cc87990db51df1e7f11bb06cbf6ac5`
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la información disponible.
