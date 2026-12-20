# finetunes/multiberts-seed_3-20newsgroups

## Resumen

`multiberts-seed_3-20newsgroups` es un modelo de clasificación de texto en inglés obtenido al afinar el checkpoint `google/multiberts-seed_3` sobre el conjunto de datos `SetFit/20_newsgroups`, que contiene 20 categorías de grupos de noticias. Lo publica el usuario `finetunes` bajo licencia Apache 2.0 y forma parte de una serie de cinco ejecuciones (semillas 0 a 4) diseñadas para estudiar la variación entre semillas, tanto en el preentrenamiento (MultiBERTs) como en el ajuste fino.

El modelo es un BERT de 109.497.620 parámetros (unos 110 millones) con arquitectura transformer encoder y una ventana de contexto de 512 tokens, la longitud máxima usada durante el entrenamiento. Su relevancia no reside en el rendimiento absoluto, sino en su valor metodológico: permite medir cuánta varianza introducen las semillas aleatorias en el preentrenamiento y en el ajuste fino sobre una tarea de clasificación multiclase bien definida.

Alcanza una exactitud de 0,712 y un macro F1 de 0,6981 en el split de test, según los resultados declarados por el autor. Es un modelo pequeño, de 0,4 GB en el repositorio, pensado para experimentos de reproducibilidad y para servir como línea base controlada, no como un sistema de clasificación de producción de alta precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (MultiBERTs) |
| Parametros totales | 109.497.620 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (truncado durante el entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion a 8 y 4 bits viable con herramientas estándar, no documentada por el autor) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (biblioteca transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder de tipo BERT, heredada de `google/multiberts-seed_3`, un checkpoint de la familia MultiBERTs que reproduce el entrenamiento de BERT con distintas semillas aleatorias para permitir estudios de robustez y reproducibilidad. El modelo base se fijó en el commit `e7349d42b02a2c42b87f6a01046f3f4278361e37` y el dataset en el commit `f1b91292074e7cfb69be58b642d583ec262f30ed`.

El ajuste fino se realizó sobre el split `train` de `SetFit/20_newsgroups` (20 clases) y se evaluó en `test`. Los hiperparámetros documentados son: longitud máxima de 512 tokens con truncado, 4 épocas, tamaño de lote 8 con 2 pasos de acumulación (lote efectivo de 16), optimizador AdamW con tasa de aprendizaje 2e-05, weight decay de 0,01, planificador lineal con un 6 % de warmup y precisión bf16. No se aplicó selección de modelo: se publica el checkpoint tras la última época. El entrenamiento completo tardó 2,5 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.

La reproducibilidad está documentada con detalle: semilla de preentrenamiento 3 (MultiBERTs) y semilla de ajuste fino 3 (inicialización de la cabeza clasificadora, dropout y orden de los datos). El código, la configuración y el `uv.lock` están en el directorio `training/` del repositorio, con algoritmos deterministas activados; la igualdad bit a bit solo se garantiza en la misma GPU y pila de software.

## Capacidades

- Clasificación de texto multiclase en inglés sobre 20 categorías de grupos de noticias (temas como deportes, política, tecnología, religión, automoción, etc.).
- Generación de embeddings de frase a partir de la representación del token `[CLS]` o de la media de tokens, útil para búsqueda semántica y agrupamiento.
- Inferencia mediante la pipeline `text-classification` de transformers y compatibilidad con Text Embeddings Inference y endpoints compatibles.
- No dispone de modo de razonamiento, tool calling, capacidades de agente, visión ni audio.
- Soporte multilingüe limitado al inglés; no se ha entrenado ni evaluado en otros idiomas.

## Casos de uso

- Estudio de reproducibilidad y varianza entre semillas: comparar este run (semilla 3) con los runs de semillas 0 a 4 para cuantificar cuánto cambian la exactitud y el macro F1 por efecto de la aleatoriedad del preentrenamiento y del ajuste fino.
- Línea base en experimentos de clasificación de noticias: servir como referencia controlada frente a modelos más grandes o a enfoques de ajuste fino alternativos sobre 20newsgroups.
- Enrutamiento de documentos por temática: clasificar correos, artículos o tickets en las 20 categorías de grupos de noticias para dirigirlos al equipo correspondiente, con la salvedad de que la precisión es moderada (0,712).
- Etiquetado asistido en anotación de datos: preetiquetar grandes volúmenes de texto en inglés para que anotadores humanos revisen y corrijan, reduciendo el coste inicial.
- Extracción de embeddings para búsqueda y agrupamiento: usar las representaciones del encoder para agrupar documentos por similitud temática o construir índices vectoriales en inglés.
- Filtrado de contenido en pipelines de datos: descartar o marcar documentos de dominios concretos (por ejemplo, spam o categorías no deseadas) antes de alimentar un sistema mayor.
- Docencia y validación de pipelines de transformers: el modelo es pequeño (0,4 GB), se entrena en minutos y su configuración está completamente documentada, lo que lo hace adecuado para enseñar ajuste fino y evaluación reproducible.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split `test` de `SetFit/20_newsgroups` (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,7120 |
| Macro F1 | 0,6981 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB para los pesos (110 M de parámetros), más el overhead de activaciones y del framework; en la práctica, menos de 1 GB.
- En bf16 o fp16: alrededor de 0,22 GB de pesos, con un consumo total inferior a 1 GB.
- Cabe holgadamente en cualquier GPU de consumo, incluidas RTX 3060, RTX 4070, RTX 4090 y RTX 5070 Ti (esta última se usó para el entrenamiento), así como en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: pipeline de transformers, Text Embeddings Inference (TEI), vLLM (soporte de modelos encoder), ONNX Runtime y cuantización a 8 o 4 bits con las herramientas habituales.
- Latencia y throughput: no se han publicado mediciones. El entrenamiento completo de 4 épocas tardó 2,5 minutos en una RTX 5070 Ti, lo que da una idea del coste computacional reducido del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy en 20newsgroups | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| multiberts-seed_3-20newsgroups | 109,5 M | 512 | 0,712 (test, declarado) | Apache 2.0 | Hugging Face |
| google/multiberts-seed_3 (base sin ajustar) | 109,5 M | 512 | No disponible | Apache 2.0 | Hugging Face |
| BERT-base-uncased afinado en 20newsgroups | 110 M | 512 | No disponible | Apache 2.0 | Hugging Face (múltiples variantes) |
| DeBERTa-v3-base afinado en 20newsgroups | 184 M | 512 | No disponible | MIT | Hugging Face (múltiples variantes) |

La comparación directa con otras variantes afinadas en 20newsgroups no está disponible en la información proporcionada; los valores de los modelos alternativos no se han verificado en esta ficha.

## Limitaciones y advertencias

- El rendimiento es moderado: un accuracy de 0,712 y un macro F1 de 0,6981 dejan margen considerable frente a modelos más grandes o mejor ajustados; no es adecuado para producción sin validación adicional.
- Solo admite inglés; cualquier texto en otro idioma producirá clasificaciones poco fiables.
- La ventana de contexto está limitada a 512 tokens y los textos más largos se truncan, lo que puede perder información relevante en documentos extensos.
- No se aplicó selección de modelo: se publica el checkpoint de la última época, por lo que no hay garantía de que sea el mejor punto de la curva de entrenamiento.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas confiadas en clases ambiguas o con solapamiento temático.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base MultiBERTs y el dataset 20newsgroups tienen sus propias condiciones que conviene revisar.
- El modelo está pensado para estudiar variación entre semillas; su uso como clasificador final debe considerarse experimental.
- La reproducibilidad bit a bit solo está garantizada en la misma GPU y pila de software documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_3-20newsgroups
- Modelo base: https://huggingface.co/google/multiberts-seed_3
- Dataset: https://huggingface.co/datasets/SetFit/20_newsgroups
- Repositorio de código de entrenamiento: directorio `training/` dentro del repositorio del modelo en Hugging Face
- Paper de MultiBERTs: no disponible en la información proporcionada
