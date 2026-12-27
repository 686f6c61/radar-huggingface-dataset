# finetunes/multiberts-seed_19-imdb

## Resumen

`finetunes/multiberts-seed_19-imdb` es un clasificador binario de sentimiento en ingles obtenido al afinar el modelo `google/multiberts-seed_19` sobre el conjunto de datos `stanfordnlp/imdb`. Lo publica el espacio de usuario `finetunes` como parte de una serie de 20 ejecuciones independientes destinadas a estudiar la variabilidad entre semillas (seed-to-seed variation) en el ajuste fino de modelos BERT.

El modelo resuelve una tarea concreta: clasificar resenas de peliculas en dos clases (positiva o negativa). Su interes no reside en el rendimiento absoluto, sino en su caracter reproducible y controlado: cada ejecucion `k` emplea la semilla de preentrenamiento `k` de MultiBERTs y la misma semilla `k` para el ajuste fino, de modo que las diferencias entre ejecuciones reflejan conjuntamente ambas fuentes de aleatoriedad.

Arquitectonicamente es un transformer BERT de 109,48 millones de parametros con ventana de 512 tokens, pesos en safetensors, licencia Apache 2.0 y soporte para la libreria `transformers` y para `text-embeddings-inference`. Su relevancia actual es metodologica: sirve como pieza de un banco de pruebas reproducible para medir incertidumbre y estabilidad de resultados en clasificacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder) |
| Parametros totales | 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max_length de entrenamiento, con truncado) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,4 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura BERT de `google/multiberts-seed_19`, un transformer encoder bidireccional preentrenado dentro de la familia MultiBERTs, disenada precisamente para reproducir el preentrenamiento con distintas semillas. Sobre esa base se anade una cabeza de clasificacion lineal para dos clases y se ajusta el conjunto completo sobre `stanfordnlp/imdb` (split `train`, evaluacion en `test`), con una longitud maxima de 512 tokens truncada.

El ajuste fino se realizo durante 2 epocas con batch efectivo de 16 (8 x 2 de acumulacion), optimizador AdamW con tasa de aprendizaje 2e-05, weight decay 0.01, planificador lineal con 6 % de warmup y precision bf16. No hubo seleccion de modelo: se publica el estado tras la ultima epoca. La ejecucion completa duro 3,6 minutos sobre una NVIDIA GeForce RTX 5070 Ti. Las semillas de preentrenamiento y de ajuste fino son ambas 19, y el autor documenta el commit del repositorio, las versiones exactas de las dependencias y el kernel GELU empleado (`kernels-community/activation`) para permitir la reproduccion bit a bit en el mismo stack de software y GPU. Ademas se publican `eval_logits.npy` (logits de cada ejemplo de test en orden del dataset) y `eval_embeddings.npy` en float16 (entrada de la capa lineal final).

## Capacidades

- Clasificacion binaria de sentimiento en ingles (positivo/negativo) sobre texto de hasta 512 tokens.
- Generacion de logits y embeddings por ejemplo, utiles para analisis de calibracion y de representaciones.
- Inferencia mediante `transformers` (`pipeline("text-classification")`).
- Compatible con `text-embeddings-inference` y con endpoints estandar del Hub.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio.
- No es un modelo generativo: no produce texto libre.
- Multilingue: no; solo ingles.

## Casos de uso

- Analisis de resenas de productos o peliculas en ingles: el modelo clasifica polaridad en un solo paso con 512 tokens de contexto, suficiente para resenas largas truncadas.
- Monitorizacion de sentimiento en redes sociales o foros: permite procesar lotes de comentarios con un modelo de 109 M de parametros, ligero y desplegable en CPU o GPU de gama media.
- Estudio de variabilidad entre semillas: al existir 20 ejecuciones equivalentes sobre la misma tarea, se puede medir la dispersion de metricas y de logits entre semillas.
- Calibracion y deteccion de incertidumbre: los archivos `eval_logits.npy` y `eval_embeddings.npy` permiten entrenar capas de calibracion o analizar la separabilidad de clases sin reejecutar la inferencia.
- Filtrado de datos en pipelines de curación: clasificar documentos o resenas como positivos/negativos antes de alimentar otros modelos o para equilibrar datasets.
- Linea base en experimentos de investigacion: sirve como referencia reproducible (commit, versiones y semillas documentadas) frente a la que comparar tecnicas de ajuste fino.
- Clasificacion de encuestas abiertas: procesar respuestas textuales cortas en ingles para obtener una etiqueta de polaridad agregable.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados por un tercero), sobre el split `test` de `stanfordnlp/imdb`:

| Metrica | Valor |
|---|---|
| Accuracy | 0,9423 |
| Macro F1 | 0,9423 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con modelos similares dentro de la propia model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 109,48 M de parametros en float32 (unos 0,44 GB de pesos) el modelo cabe con holgura en cualquier GPU consumer y en CPU.
- GPU recomendadas: no hay requisitos especificos publicados; el entrenamiento se realizo en una NVIDIA GeForce RTX 5070 Ti en 3,6 minutos.
- Cabe en GPU consumer: si, practicamente en cualquiera (por ejemplo RTX 3060, RTX 4060, RTX 4090) y tambien en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: `transformers` (pipeline de text-classification), `text-embeddings-inference` (compatibilidad declarada en los tags), y en general cualquier runtime que cargue safetensors de BERT.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.
- Nota de reproducibilidad: la igualdad bit a bit solo se garantiza con la misma GPU y el mismo stack de software documentado, incluido el kernel GELU de `kernels-community/activation`; con `USE_HUB_KERNELS=0` los resultados difieren ligeramente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado en IMDB test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/multiberts-seed_19-imdb` | 109,48 M | 512 tokens | Accuracy 0,9423 / F1 macro 0,9423 | Apache 2.0 | Hub, 0 descargas, 0 likes |
| `finetunes/multiberts-seed_k-imdb` (otras semillas de la misma serie) | 109,48 M | 512 tokens | no disponible | Apache 2.0 | Hub (misma serie de 20 ejecuciones) |
| `google/multiberts-seed_19` (base, sin ajustar) | 109,48 M | 512 tokens | no disponible (no clasificador) | no disponible en la informacion | Hub |
| Otros clasificadores BERT afinados en IMDB | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a lo documentado: el propio autor indica que existen 20 ejecuciones sobre la misma tarea, cada una con su par de semillas, pero no se aportan los resultados de las demas semillas en la informacion disponible.

## Limitaciones y advertencias

- Solo ingles: no debe esperarse rendimiento en castellano ni en otros idiomas.
- Clasificacion binaria de sentimiento: el dominio es resenas de peliculas; la transferencia a otros dominios (soporte tecnico, redes sociales, textos legales) no esta validada.
- Truncado a 512 tokens: las resenas o documentos mas largos pierden informacion al final del texto.
- Riesgo de alucinacion no aplica en sentido generativo, pero si hay riesgo de clasificaciones erroneas en textos ambiguos, ironicos o de polaridad mixta; los valores de F1 y accuracy son los del autor y no estan verificados.
- Sesgos: no se documentan analisis de sesgo; el modelo hereda los sesgos del preentrenamiento MultiBERTs y del corpus IMDB.
- Reproduccion bit a bit limitada: depende de la GPU (RTX 5070 Ti) y de las versiones exactas de librerias y del kernel GELU; en otro hardware o stack los resultados variaran ligeramente.
- Orden de `eval_logits.npy`: el autor advierte que el archivo se reordeno tras el entrenamiento para restaurar el orden del split de test; versiones posteriores del codigo de entrenamiento ya guardan en ese orden.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar las atribuciones y revisar las condiciones del dataset `stanfordnlp/imdb` y del modelo base.
- Modelo con 0 descargas y 0 likes en el Hub: no ha sido ampliamente validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_19-imdb
- Modelo base: https://huggingface.co/google/multiberts-seed_19
- Dataset: https://huggingface.co/datasets/stanfordnlp/imdb
- Kernel GELU empleado: https://huggingface.co/kernels-community/activation
- Codigo de entrenamiento: carpeta `training/` dentro del repositorio del modelo
