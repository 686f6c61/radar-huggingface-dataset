# finetunes/tiny_transformer-seed_7-20newsgroups

## Resumen

`tiny_transformer-seed_7-20newsgroups` es un clasificador de texto en inglés entrenado desde cero por el usuario `finetunes` sobre el conjunto de datos `SetFit/20_newsgroups` (20 clases temáticas de grupos de noticias). No es un modelo de propósito general: es una pieza de un experimento de reproducibilidad y multiplicidad predictiva, concretamente la ejecución número 7 (de 20, con semillas 0 a 19) de un mismo pipeline de entrenamiento que solo varía en la semilla aleatoria.

La arquitectura es un transformer encoder elemental de 9,5 millones de parámetros: embeddings de tokens y posiciones aprendidas, dos capas de encoder, mean pooling y una cabeza lineal de clasificación. Se entrenó en 2,7 minutos sobre una NVIDIA GeForce RTX 5070 Ti, con tokenizador WordPiece sin caja de `google/multiberts-seed_0` y sin selección de modelo (se publica el estado tras la última época).

Su relevancia es metodológica más que de rendimiento: sirve para estudiar cuánto varían las predicciones entre semillas sobre el mismo dataset y para disponer de un clasificador ligero, determinista y totalmente reproducible como línea base. El repositorio incluye además `eval_logits.npy` con los logits de cada ejemplo de test en el orden del dataset, lo que facilita análisis de ensamblados, calibración y comparación entre semillas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas, d_model 256, 4 cabezas, FFN 1024, pre-LayerNorm, GELU, dropout 0.1) con mean pooling y cabeza lineal |
| Parametros totales | 9.529.876 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado) |
| Tipos de cuantizacion | no disponible (pesos en fp32; no se documentan variantes cuantizadas) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

El modelo sigue el esquema clásico de encoder bidireccional para clasificación: embedding de tokens más embedding posicional aprendido, dos bloques de transformer encoder con atención multi-cabeza de 4 cabezas y dimensión de modelo 256, normalización previa a cada subcapa (pre-LayerNorm), activación GELU y dropout de 0,1. Sobre la secuencia se aplica mean pooling y una capa lineal que proyecta a las 20 clases del dataset. El tokenizador es un WordPiece sin distinción de mayúsculas tomado de `google/multiberts-seed_0` (commit `1d4bb03ab3a40f4c935a4efbd57917eb9e8d74d5`), sin reutilizar pesos del modelo original.

El entrenamiento se realizó sobre la partición `train` de `SetFit/20_newsgroups` (commit `f1b91292074e7cfb69be58b642d583ec262f30ed`) y se evaluó en `test`, con `max_length` 512, 20 épocas, batch 32, AdamW con lr 0,0005, weight decay 0,01 (excluyendo embeddings, sesgos y normas), warmup lineal del 6 % seguido de decaimiento lineal, clipping de gradiente 1,0 y precisión fp32. No hubo selección de checkpoint: se publica el modelo tras la última época. La ejecución completa tardó 2,7 minutos en una RTX 5070 Ti con CUDA 13.2.

La reproducibilidad es un objetivo explícito del proyecto: la semilla global (Python, NumPy, PyTorch, inicialización, dropout y orden de datos) es 7, se habilitaron algoritmos deterministas y se documentan versiones exactas de dependencias (`torch` 2.16.0, `transformers` 5.27.1, `datasets` 5.2.0, `accelerate` 1.16.0, `scikit-learn` 1.10.0, `numpy` 2.5.5, `huggingface-hub` 2.8.0), commit del repositorio (`ed77409e8a17d8bbd0000a4fdbac315de17e131a`) y stack de software. La igualdad bit a bit solo se garantiza en la misma GPU y el mismo stack.

## Capacidades

- Clasificación de texto en inglés en 20 categorías temáticas de grupos de noticias (clasificación multiclase de un solo etiqueta).
- Entrada de hasta 512 tokens con truncado; no hay mecanismo de ventana deslizante ni de fragmentación.
- Inferencia determinista en modo `eval()` con logits exportados para todo el conjunto de test (`eval_logits.npy`).
- No soporta tool calling, function calling ni uso como agente.
- No tiene modo de razonamiento ni etiquetas think.
- No es un modelo generativo: no produce texto libre, solo logits por clase.
- Multilingüe: no; únicamente inglés.

## Casos de uso

- Estudio de multiplicidad predictiva: entrenar y comparar las 20 semillas del proyecto para medir el desacuerdo entre modelos con idéntica arquitectura y datos, usando los logits de test ya publicados.
- Línea base de clasificación de texto: referencia rápida y barata (9,5 M de parámetros, 2,7 minutos de entrenamiento) frente a la cual medir mejoras de modelos más grandes en tareas de clasificación de 20 clases.
- Enseñanza y depuración de pipelines: el código de entrenamiento, el `uv.lock` y las versiones exactas permiten reproducir el experimento de principio a fin en un aula o laboratorio.
- Clasificación de documentos cortos en inglés en entornos con recursos muy limitados (CPU, dispositivos embebidos), donde un encoder de 9,5 M de parámetros es suficiente para un primer filtrado temático.
- Detección de desacuerdo y ensembles: combinar los logits de varias semillas para construir un ensemble o estimar incertidumbre por voto mayoritario en un clasificador de 20 clases.
- Análisis de calibración y robustez: al disponer de logits por ejemplo en orden de dataset, se pueden calcular métricas de calibración, matrices de confusión y curvas de cobertura sin volver a ejecutar el modelo.
- Filtrado previo en pipelines de datos: descartar o etiquetar de forma aproximada documentos en inglés por temática antes de pasarlos a un modelo mayor.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy (test, SetFit/20_newsgroups) | 0.5659 |
| Macro F1 (test, SetFit/20_newsgroups) | 0.5575 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El modelo no está diseñado para esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 40 MB en fp32 (9,5 M de parámetros × 4 bytes), más el overhead de activaciones y del tokenizador; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: ninguna en particular; el entrenamiento documentado se hizo en una NVIDIA GeForce RTX 5070 Ti, pero la inferencia funciona en CPU sin problema.
- Cabe en GPU consumer: sí, en cualquier GPU con unos pocos cientos de MB libres, y también en CPU.
- Opciones de despliegue: PyTorch con la clase `TinyTransformerClassifier` del repositorio de entrenamiento y `transformers.AutoTokenizer`; no se documentan exportaciones a GGUF, ONNX ni integración con vLLM, TGI, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Como referencia, el entrenamiento completo (20 épocas sobre `train`) tardó 2,7 minutos en una RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy en 20newsgroups | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny_transformer-seed_7-20newsgroups | 9,5 M | 512 | 0,5659 (test, macro F1 0,5575) | MIT | Hugging Face |
| Otras semillas del mismo proyecto (seeds 0-19) | 9,5 M | 512 | no disponible en esta ficha | MIT | Hugging Face |
| Encoders preentrenados tipo BERT base ajustados a 20newsgroups | ~110 M | 512 | no disponible en la información proporcionada | variable | Hugging Face |

No se dispone de datos comparativos de rendimiento con modelos alternativos en la información proporcionada. La comparación natural es con las otras 19 ejecuciones del mismo pipeline, que difieren únicamente en la semilla.

## Limitaciones y advertencias

- Rendimiento moderado: accuracy de 0,5659 y macro F1 de 0,5575 en test, lejos de lo que suele obtenerse con encoders preentrenados ajustados; no es apto para producción en tareas donde se exija alta precisión.
- Entrenado desde cero sobre un único dataset: no tiene conocimiento general del lenguaje ni capacidad de generalizar fuera de la distribución de `20newsgroups`.
- Solo inglés; cualquier texto en otro idioma quedará mal representado.
- Contexto limitado a 512 tokens con truncado: los documentos largos pierden información sin aviso.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí hay riesgo de etiquetas erróneas con alta confianza en clases poco representadas; la métrica macro F1 inferior a la accuracy sugiere desequilibrio entre clases.
- Sin selección de checkpoint: se publica el estado tras la última época, por lo que no hay garantía de que sea el mejor punto de la curva de validación.
- Reproducibilidad bit a bit solo garantizada en la misma GPU (RTX 5070 Ti) y el mismo stack de software documentado.
- Licencia MIT: permite uso comercial y modificación con atribución y aviso de licencia; no hay restricciones adicionales documentadas.
- El repositorio aparece con 0 descargas y 0 likes y un tamaño de repo de 0,0 GB en los metadatos; conviene verificar la integridad de los pesos antes de reutilizarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_7-20newsgroups
- Dataset: https://huggingface.co/datasets/SetFit/20_newsgroups
- Tokenizador de origen: https://huggingface.co/google/multiberts-seed_0
- Código de entrenamiento: carpeta `training/` del repositorio del modelo (https://huggingface.co/finetunes/tiny_transformer-seed_7-20newsgroups/tree/main/training)
