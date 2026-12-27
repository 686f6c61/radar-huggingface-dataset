# finetunes/modernbert-seed_4-20newsgroups

## Resumen

modernbert-seed_4-20newsgroups es un ajuste fino (fine-tuning) de ModernBERT-base, el encoder transformer de answerdotai disenado para sustituir a BERT con soporte de contexto largo y arquitectura moderna. El modelo se ha entrenado para clasificacion de texto en las 20 clases del dataset 20newsgroups, un corpus clasico de mensajes de grupos de noticias en ingles usado como referencia en investigacion de clasificacion documental.

Lo relevante de esta publicacion no es el rendimiento aislado, sino su caracter reproducible: forma parte de una serie de 20 ejecuciones identicas en modelo base, datos e hiperparametros que solo difieren en la semilla de ajuste (en este caso, la semilla 4). Esto permite estudiar la variacion entre semillas, un fenomeno poco documentado que afecta a la fiabilidad de los resultados publicados en tareas de clasificacion. El autor publica ademas los logits de evaluacion (`eval_logits.npy`) y las representaciones previas a la capa lineal final (`eval_embeddings.npy`) para todo el split de test, lo que facilita analisis posteriores de calibracion, ensembles o comparativas entre semillas.

El modelo tiene 149.620.244 parametros, no es de tipo MoE, y se distribuye en formato safetensors con licencia Apache 2.0. Su uso principal es la clasificacion de documentos en ingles, no la generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer con atencion de contexto largo y rotary positional embeddings, segun la arquitectura del modelo base) |
| Parametros totales | 149.620.244 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | No confirmado en la informacion disponible; el ajuste fino se realizo con max_length 512 (truncado). ModernBERT-base soporta hasta 8192 tokens segun su arquitectura, pero no se indica en la ficha si el modelo ajustado conserva esa ventana |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base` en el commit `8949b909ec900327062f0ebf497f51aef5e6f0c8`, un encoder transformer moderno con atencion bidireccional, decodificacion de posiciones mediante RoPE y mecanismos de eficiencia computacional. Sobre esa base se anade una cabeza de clasificacion lineal para 20 clases, inicializada con la semilla 4, junto con dropout cuyo muestreo tambien depende de esa semilla.

El ajuste se realizo sobre el split `train` de `SetFit/20_newsgroups` (commit `f1b91292074e7cfb69be58b642d583ec262f30ed`) y se evaluo en `test`. Los hiperparametros documentados son: max_length 512 con truncado, 4 epocas, batch 8 con acumulacion de gradientes x2 (batch efectivo 16), optimizador AdamW con learning rate 5e-05, weight decay 0.01, scheduler lineal con 6% de warmup y precision bf16. No hubo seleccion de modelo: se publica el checkpoint de la ultima epoca. El entrenamiento completo duro 3.7 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, sobre Python 3.13.18. Se activaron algoritmos deterministas, aunque la igualdad bit a bit solo se garantiza en el mismo modelo de GPU y stack de software.

La publicacion incluye el codigo de entrenamiento completo, la configuracion y el `uv.lock` en el directorio `training/` del repositorio. Un detalle tecnico relevante: con `train_sampling_strategy: group_by_length`, transformers 5 agrupa tambien los lotes de evaluacion por longitud, por lo que los logits se guardaron inicialmente en el orden del sampler `LengthGroupedSampler`; el archivo publicado se reordeno al orden del split de test invirtiendo ese sampler con la semilla fijada, y su accuracy coincide con la reportada en `metrics.json`.

## Capacidades

- Clasificacion de texto en ingles en 20 categorias tematicas de grupos de noticias.
- Extraccion de representaciones: se publican las embeddings de entrada de la capa lineal final para todo el split de test, utiles para analisis de separabilidad, clustering o entrenamiento de cabezas alternativas.
- Analisis de incertidumbre y calibracion: la disponibilidad de logits por ejemplo permite estudiar la distribucion de probabilidades y comparar entre semillas.
- Inferencia mediante `pipeline("text-classification")` de transformers y compatibilidad con text-embeddings-inference y endpoints compatibles (segun los tags del repositorio).
- No soporta generacion de texto, tool calling, agentes, vision, audio ni razonamiento multi-paso: es un modelo exclusivamente discriminativo.
- Capacidades multilingues: no, solo ingles.

## Casos de uso

- Estudio de variabilidad entre semillas en clasificacion: el modelo es una de 20 ejecuciones identicas salvo por la semilla, por lo que sirve para cuantificar cuanto oscila el accuracy y el macro F1 de un mismo ajuste y estimar intervalos de confianza realistas.
- Analisis de calibracion y ensembles: con `eval_logits.npy` y `eval_embeddings.npy` se pueden comparar predicciones entre semillas, construir ensembles por votacion o promedio de logits y medir si la varianza entre semillas se reduce.
- Clasificacion de documentos tecnicos o foros en ingles: para prototipos que necesiten categorizar mensajes o articulos en un conjunto fijo de 20 tematicas (informatica, ciencia, deportes, politica, religion, etc.) en pipelines de bajo coste.
- Investigacion sobre representaciones internas: las embeddings de la penultima capa permiten estudiar la geometria del espacio de caracteristicas antes de la capa de clasificacion, util para trabajos de interpretabilidad o transferencia.
- Baseline reproducible en benchmarks de clasificacion: al documentarse commits exactos, versiones de librerias y semilla, es adecuado como referencia replicable para comparar nuevos metodos de ajuste fino sobre 20newsgroups.
- Filtrado y etiquetado en pipelines de datos: como etapa de clasificacion en procesos de curacion de corpus en ingles, por ejemplo separar mensajes de foros por tematica antes de un analisis posterior.
- Docencia y aprendizaje de buenas practicas de reproducibilidad: el repositorio incluye codigo, configuracion, lockfile y artefactos de evaluacion, lo que lo convierte en un ejemplo practico de como documentar un ajuste fino determinista.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados externamente), sobre el split `test` de `SetFit/20_newsgroups`:

| Metrica | Valor |
|---|---|
| Accuracy | 0.7261 |
| Macro F1 | 0.7170 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparativas con otros modelos. Tampoco se documenta la desviacion tipica entre las 20 semillas de la serie.

## Requisitos de hardware

- VRAM estimada para inferencia: con 149.620.244 parametros en bf16, los pesos ocupan aproximadamente 300 MB; sumando activaciones y overhead de runtime, la inferencia cabe holgadamente en alrededor de 0.6-1 GB de VRAM para secuencias de hasta 512 tokens. En caso de usar la ventana completa de ModernBERT-base (8192 tokens) el consumo de activaciones crece, pero no se documenta una medicion concreta.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente para inferencia. Para entrenamiento, el autor uso una NVIDIA GeForce RTX 5070 Ti, con un entrenamiento de 3.7 minutos para 4 epocas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 30xx/40xx/50xx, e incluso en CPU para lotes pequenos).
- Opciones de despliegue: `transformers` con `pipeline("text-classification")`, Text Embeddings Inference (tag `text-embeddings-inference`), y endpoints compatibles. No se publican variantes GGUF ni cuantizadas para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible. No se han publicado mediciones de latencia ni de ejemplos por segundo.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. Como referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento en 20newsgroups |
|---|---|---|---|---|---|
| modernbert-seed_4-20newsgroups | 149.620.244 | No confirmado en la ficha (ajuste a 512 tokens) | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) | Accuracy 0.7261, macro F1 0.7170 (test) |
| ModernBERT-base (base sin ajustar) | ~149M | 8192 tokens | Apache 2.0 | Hugging Face | No es un clasificador de 20 clases; requiere ajuste |
| BERT-base-uncased ajustado a 20newsgroups | ~110M | 512 tokens | Apache 2.0 | Multiples checkpoints en Hugging Face | No disponible en la informacion proporcionada |
| Otras semillas de la misma serie | 149.620.244 | Igual que este modelo | Apache 2.0 | Hugging Face (serie de 20 ejecuciones) | No disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Rendimiento moderado: un accuracy del 72,61% y un macro F1 del 71,70% en 20 clases dejan un margen amplio de error; no es adecuado para aplicaciones donde la precision por clase sea critica sin una validacion previa en el dominio objetivo.
- Sesgos del dataset: 20newsgroups refleja el contenido y los sesgos de los grupos de noticias de los anos 90 en ingles; el modelo hereda posibles sesgos tematicos, de genero, religion o nacionalidad presentes en ese corpus.
- Riesgo de alucinacion: al ser un clasificador discriminativo no genera texto, pero puede asignar etiquetas con alta confianza a entradas fuera de distribucion. Los logits publicados permiten calibrar umbrales de rechazo.
- Limitaciones de idioma y dominio: solo ingles. Los textos en otros idiomas o de dominios distintos a los grupos de noticias pueden degradar notablemente el rendimiento.
- Truncado a 512 tokens durante el ajuste: los documentos mas largos se truncan, por lo que la informacion posterior a 512 tokens no influye en la prediccion durante el entrenamiento. No se documenta si el modelo ajustado mantiene un comportamiento correcto con secuencias mas largas.
- Ausencia de seleccion de modelo: se publica el checkpoint de la ultima epoca sin validacion intermedia, asi que no hay garantia de que sea el mejor punto del entrenamiento.
- Determinismo limitado: la igualdad bit a bit solo se garantiza en el mismo modelo de GPU y stack de software; en otros entornos los resultados pueden variar ligeramente.
- Licencia: Apache 2.0 permite uso comercial y modificacion con atribucion y aviso de cambios; no obstante, conviene verificar las condiciones del dataset `SetFit/20_newsgroups` para usos derivados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion independiente de los resultados declarados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/modernbert-seed_4-20newsgroups
- Modelo base ModernBERT-base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset SetFit/20_newsgroups: https://huggingface.co/datasets/SetFit/20_newsgroups
- Codigo de entrenamiento, configuracion y `uv.lock`: directorio `training/` del repositorio del modelo
