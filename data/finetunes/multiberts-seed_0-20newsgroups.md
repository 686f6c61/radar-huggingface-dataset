# finetunes/multiberts-seed_0-20newsgroups

## Resumen

`finetunes/multiberts-seed_0-20newsgroups` es un modelo de clasificacion de texto basado en `google/multiberts-seed_0` (una variante de BERT preentrenada con una semilla concreta dentro del proyecto MultiBERTs de Google Research) y ajustado sobre el conjunto de datos `SetFit/20_newsgroups`, que contiene documentos de grupos de noticias en ingles distribuidos en 20 clases. El modelo tiene 109.497.620 parametros y una longitud maxima de entrada de 512 tokens, con truncado.

Su interes no es tanto el rendimiento absoluto como la reproducibilidad: forma parte de una serie de cinco ejecuciones (semillas 0 a 4) en las que la semilla de preentrenamiento y la de ajuste coinciden, lo que permite estudiar la variacion de resultados atribuible al azar en el pipeline completo. El autor publica semillas, commits, versiones exactas de librerias y hardware, de modo que el experimento se puede replicar y auditar.

Es un modelo pequeno, entrenado en 2,6 minutos sobre una RTX 5070 Ti, orientado a investigacion sobre estabilidad de entrenamiento y a tareas de clasificacion de documentos en ingles, no a generacion de texto ni a razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder-only), base MultiBERTs |
| Parametros totales | 109.497.620 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion dinamica posible via transformers/bitsandbytes, no documentada por el autor) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `google/multiberts-seed_0` (commit `1d4bb03ab3a40f4c935a4efbd57917eb9e8d74d5`), un BERT-base preentrenado con la semilla 0 dentro del proyecto MultiBERTs. Sobre esa base se anade una cabeza de clasificacion para 20 clases y se ajusta sobre `SetFit/20_newsgroups` (commit `f1b91292074e7cfb69be58b642d583ec262f30ed`), usando el split `train` para entrenamiento y `test` para evaluacion.

El ajuste emplea `max_length` de 512 con truncado, 4 epocas, tamano de lote 8 con 2 pasos de acumulacion, AdamW con tasa de aprendizaje 2e-05, weight decay 0.01, planificador lineal con 6% de warmup y precision bf16. No se realiza seleccion de modelo: se publica el estado tras la ultima epoca. El entrenamiento completo duro 2,6 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801. Se activaron algoritmos deterministas, aunque la igualdad bit a bit solo se garantiza en la misma GPU y pila de software. Las versiones usadas incluyen `transformers` 5.27.1, `torch` 2.16.0, `datasets` 5.2.0 y `scikit-learn` 1.10.0.

La innovacion metodologica es la reproducibilidad controlada: la ejecucion `k` usa la semilla de preentrenamiento `k` y la semilla de ajuste `k`, de forma que las cinco ejecuciones difieren en ambas fuentes de aleatoriedad y permiten medir la varianza entre semillas.

## Capacidades

- Clasificacion de texto en 20 categorias de grupos de noticias en ingles (etiquetas del dataset `SetFit/20_newsgroups`).
- Inferencia mediante `transformers` con `pipeline("text-classification")` o con la API de `AutoModelForSequenceClassification`.
- Compatible con Text Embeddings Inference y con endpoints de Hugging Face (tags `text-embeddings-inference`, `endpoints_compatible`).
- Entrada de hasta 512 tokens con truncado automatico.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento extendido.
- Multilingue: no; solo ingles.

## Casos de uso

- Clasificacion de documentos tecnicos y articulos en ingles: el modelo asigna uno de los 20 temas del corpus 20 Newsgroups, util como linea base en experimentos de clasificacion de texto.
- Estudio de variabilidad por semilla: al existir cinco ejecuciones con semillas emparejadas, sirve para cuantificar cuanto cambia la exactitud por azar en el preentrenamiento y en el ajuste.
- Validacion de pipelines de entrenamiento reproducibles: el repositorio incluye codigo, configuracion y `uv.lock`, por lo que se puede usar como referencia para verificar que un entorno de entrenamiento produce resultados comparables.
- Filtrado y enrutado de tickets o correos en ingles hacia categorias tematicas predefinidas, siempre que las clases se mapeen a las 20 etiquetas del dataset o se reentrene la cabeza.
- Generacion de embeddings de frases o documentos cortos para busqueda semantica o agrupamiento, extrayendo la representacion del token `[CLS]` o la media de estados ocultos.
- Evaluacion comparativa de tecnicas de ajuste (learning rate, epocas, truncado) usando esta ejecucion como referencia fija de semilla 0.
- Docencia y practicas de fine-tuning: el coste de entrenamiento (2,6 minutos en una GPU de consumo) permite reproducir el experimento completo en un portatil con GPU.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (split `test` de `SetFit/20_newsgroups`, no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,7110 |
| Macro F1 | 0,6954 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB solo de pesos (109,5 M de parametros); en bf16/fp16, unos 0,22 GB. Con activaciones y overhead de framework, menos de 1 GB en la practica.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, RTX 5070 Ti, e incluso en CPU para lotes pequenos.
- GPU recomendadas para entrenamiento: el autor uso una NVIDIA GeForce RTX 5070 Ti; cualquier GPU con al menos 4 GB de VRAM es suficiente para el ajuste con lote 8 y `max_length` 512.
- Opciones de despliegue: `transformers` (pipeline), Text Embeddings Inference, endpoints de Hugging Face, ONNX Runtime y cuantizacion dinamica con bitsandbytes. No se documenta soporte GGUF ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento completo (4 epocas sobre el split `train`) tardo 2,6 minutos en una RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy en 20 Newsgroups | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/multiberts-seed_0-20newsgroups` | 109,5 M | 512 | 0,7110 (test, autor) | Apache 2.0 | Hugging Face |
| `google/multiberts-seed_0` (base sin ajustar) | 109,5 M | 512 | no disponible | Apache 2.0 | Hugging Face |
| Otras ejecuciones de la serie (`multiberts-seed_1` a `seed_4`) | 109,5 M | 512 | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| BERT-base sin ajustar (`bert-base-uncased`) | 110 M | 512 | no disponible | Apache 2.0 | Hugging Face |

La comparativa con alternativas de la misma tarea no esta documentada en la informacion disponible; el autor solo publica los resultados de esta ejecucion.

## Limitaciones y advertencias

- Solo ingles: el modelo no esta entrenado ni evaluado en castellano ni en otros idiomas.
- Ventana de 512 tokens con truncado: los documentos mas largos pierden informacion sin aviso.
- Accuracy de 0,7110 y macro F1 de 0,6954 en el split de test: el rendimiento es moderado y no apto para decisiones criticas sin validacion adicional.
- No se realizo seleccion de modelo; se publica el estado tras la ultima epoca, lo que puede no ser el mejor punto de la curva de entrenamiento.
- Riesgo de alucinacion no aplica en sentido generativo, pero si hay riesgo de clasificaciones erroneas confiadas en textos fuera de dominio.
- Sesgos del corpus 20 Newsgroups (textos de los anos 90, vocabulario y temas desactualizados) que se trasladan al clasificador.
- La reproducibilidad bit a bit solo esta garantizada en la misma GPU y pila de software; en otro hardware los resultados pueden variar.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero el modelo no incluye garantias.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni de validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/multiberts-seed_0-20newsgroups
- Modelo base: https://huggingface.co/google/multiberts-seed_0
- Dataset: https://huggingface.co/datasets/SetFit/20_newsgroups
- Codigo de entrenamiento: directorio `training/` dentro del repositorio del modelo
- Repositorio MultiBERTs (referencia del modelo base): no disponible en la informacion proporcionada
