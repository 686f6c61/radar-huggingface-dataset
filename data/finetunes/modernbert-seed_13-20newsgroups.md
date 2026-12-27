# finetunes/modernbert-seed_13-20newsgroups

## Resumen

modernbert-seed_13-20newsgroups es un modelo de clasificación de texto obtenido mediante ajuste fino de answerdotai/ModernBERT-base sobre el conjunto de datos SetFit/20_newsgroups, que agrupa noticias en 20 categorías temáticas. Lo publica el usuario finetunes dentro de una serie de 20 ejecuciones idénticas en datos, arquitectura base e hiperparámetros que solo difieren en la semilla de entrenamiento (en esta ficha, semilla 13), con el objetivo de estudiar la variabilidad entre semillas.

El modelo resuelve una tarea cerrada de clasificación multietiqueta-excluyente (una clase por documento) con 149,6 millones de parámetros totales y una ventana de contexto de 512 tokens en la configuración de entrenamiento. Su relevancia es metodológica más que de producto: acompaña a los pesos con los logits de evaluación (eval_logits.npy) y las representaciones de la capa lineal final (eval_embeddings.npy) de todo el split de test, lo que permite reproducir y analizar la dispersión de resultados entre semillas.

Está pensado para desarrolladores e investigadores que necesitan un punto de referencia reproducible y ligero de clasificación de texto en inglés, no como un modelo generalista de generación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder con atención bidireccional, base) |
| Parametros totales | 149.620.244 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 512 tokens (max_length usado en entrenamiento y evaluación, con truncado) |
| Tipos de cuantizacion | no disponible (los pesos se publican en safetensors sin cuantizar; admite las cuantizaciones estándar del ecosistema, no documentadas por el autor) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de answerdotai/ModernBERT-base en el commit 8949b909ec900327062f0ebf497f51aef5e6f0c8, un encoder transformer moderno de arquitectura BERT renovada (que sustituye atención tradicional por variantes con rotary positional embeddings y capas de activación modernas), y le añade una cabeza lineal de clasificación para las 20 clases de 20newsgroups. El ajuste fino se hizo sobre el conjunto SetFit/20_newsgroups en el commit f1b91292074e7cfb69be58b642d583ec262f30ed, usando el split train para entrenar y el split test para evaluar.

Los hiperparámetros documentados son: longitud máxima de 512 tokens con truncado, 4 épocas, tamaño de lote 8 con 2 pasos de acumulación, optimizador AdamW con tasa de aprendizaje 5e-5, weight decay 0,01, calendario lineal con 6 % de warmup y precisión bf16. No se realizó selección de modelo: se publica el modelo resultante de la última época. El entrenamiento duró 3,7 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. Se activaron algoritmos deterministas, con igualdad bit a bit esperada únicamente en la misma GPU y el mismo stack software.

La semilla de ajuste fino (inicialización de la cabeza clasificadora, dropout y orden de los datos) es 13. El repositorio incluye además el código de entrenamiento, la configuración y el fichero uv.lock en el directorio training/.

## Capacidades

- Clasificación de texto en inglés en 20 categorías de noticias (etiqueta única por documento).
- Razonamiento semántico limitado a la tarea de clasificación: no es un modelo generativo.
- No soporta tool calling ni function calling.
- No soporta uso como agente ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.
- Ventana de 512 tokens con truncado, adecuada a documentos cortos y medios.
- Incluye artefactos de evaluación (eval_logits.npy y eval_embeddings.npy) para análisis de variabilidad entre semillas.

## Casos de uso

- Estudio de reproducibilidad y variabilidad entre semillas: es el uso principal; el modelo forma parte de una serie de 20 ejecuciones con la misma configuración, y los logits de test permiten comparar dispersión de predicciones entre semillas sin necesidad de reentrenar.
- Clasificación de noticias y documentos de prensa: en un sistema de ingestión, se puede usar una tubería de transformers para etiquetar artículos en las 20 categorías de 20newsgroups y dirigirlos a flujos de curación editorial.
- Enrutamiento de tickets o correos a departamentos: con 512 tokens de contexto, funciona bien con mensajes breves si las categorías de destino se mapean a las 20 clases del dataset.
- Análisis exploratorio de corpus académicos: permite estudiar cómo se comporta un encoder moderno con attention renovada en una tarea de clasificación multiclase clásica, útil como referencia en experimentos de investigación.
- Filtrado de contenido en pipelines de datos: se puede integrar como etapa previa de selección por temática en procesos de construcción de datasets.
- Modelo base para experimentos de destilación o comparativa de arquitecturas: al ser un encoder de 149,6 M de parámetros con licencia Apache 2.0, sirve como punto de partida ligero para quienes quieran comparar ModernBERT frente a BERT-vanilla en tareas similares.

## Benchmarks y rendimiento

| Dataset | Split | Metrica | Valor |
|---|---|---|---|
| SetFit/20_newsgroups | test | Accuracy | 0,7313 |
| SetFit/20_newsgroups | test | Macro F1 | 0,7214 |

Los autores indican que estos resultados no están verificados externamente ("verified: false"). No hay más datos de benchmarks publicados de este modelo concreto; al tratarse de una ejecución individual de una serie de 20 semillas, la cifra debe interpretarse como un punto de variación más que como un techo de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,6 GB en fp32 para los pesos y 1-2 GB adicionales de margen con lotes pequeños; en fp16/bf16 baja a algo más de 0,3 GB.
- GPU recomendadas: cualquier GPU con más de 2 GB de VRAM, desde RTX 3060/4060 hasta A100 o H100 si se buscan lotes grandes o baja latencia.
- Cabe en GPU de consumo: sí, incluso en GPUs modestas; el entrenamiento de referencia se realizó en una RTX 5070 Ti.
- Opciones de despliegue: transformers (pipeline de text-classification), Text Embeddings Inference (el modelo declara la etiqueta text-embeddings-inference y endpoints_compatible), y otros servidores compatibles con Hugging Face. El autor no documenta soporte específico para llama.cpp ni Ollama, y al ser un encoder con cabeza de clasificación esos formatos no son la vía natural.
- Latencia y throughput estimados: no se han publicado mediciones específicas de latencia o throughput para este fine-tune; el dato más cercano disponible es el tiempo de entrenamiento de 3,7 minutos en la RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento en 20newsgroups | Disponibilidad |
|---|---|---|---|---|---|---|
| modernbert-seed_13-20newsgroups | 149,6 M | 512 tokens en este fine-tune | inglés | Apache 2.0 | accuracy 0,7313, macro F1 0,7214 | Hugging Face (repo público) |
| answerdotai/ModernBERT-base (base sin ajustar) | 149,6 M | hasta 8192 tokens en la arquitectura base | multilingüe limitado; inglés como principal | Apache 2.0 | no aplica sin cabeza de clasificación | Hugging Face |
| SetFit/20_newsgroups sobre BERT-base estándar | alrededor de 110 M | 512 tokens | inglés | Apache 2.0 (según el modelo base) | no disponible en esta ficha | Hugging Face |

No se han documentado comparaciones directas publicadas por el autor frente a otras arquitecturas en este mismo dataset; la serie de 20 semillas es el material comparativo más directo.

## Limitaciones y advertencias

- Rendimiento acotado: accuracy 0,7313 y macro F1 0,7214, cifras no verificadas y obtenidas sin selección de modelo (se publica la última época), lo que no garantiza que sea la mejor configuración posible.
- Sesgos conocidos del dataset: 20newsgroups es un corpus de noticias estadounidenses de principios de los 90, y sus categorías reflejan las temáticas y el vocabulario de ese contexto.
- Riesgo de alucinación: al ser un clasificador discriminativo, no genera texto, pero puede asignar clases de forma errónea en documentos ambiguos o fuera de las 20 categorías del dataset.
- Limitaciones de contexto e idioma: la ventana efectiva es de 512 tokens con truncado y el modelo solo está entrenado en inglés; los documentos más largos o en otros idiomas sufrirán pérdida de información y errores de etiquetado.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, pero conviene revisar las condiciones del dataset y del modelo base.
- Caveats de reproducibilidad: los resultados bit a bit solo se garantizan en la misma GPU y el mismo stack software; el orden de las filas de eval_logits.npy se reordenó de vuelta al orden del split de test invirtiendo el LengthGroupedSampler con semilla, y las versiones posteriores del código de entrenamiento guardan ya en orden de dataset.
- Uso en producción: al ser un fine-tune pensado para estudiar variabilidad entre semillas, no es un modelo optimizado ni validado para despliegues reales; su utilidad principal es metodológica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/modernbert-seed_13-20newsgroups
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset: https://huggingface.co/datasets/SetFit/20_newsgroups
- Código de entrenamiento y configuración: directorio training/ del repositorio del modelo
