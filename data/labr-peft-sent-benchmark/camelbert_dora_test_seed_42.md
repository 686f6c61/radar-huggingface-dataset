# LABR-PEFT-Sent-Benchmark/CAMeLBERT_dora_Test_seed_42

## Resumen

CAMeLBERT_dora_Test_seed_42 es un adaptador PEFT (LoRA con variante DoRA) publicado por el usuario LABR-PEFT-Sent-Benchmark sobre el modelo base CAMeL-Lab/bert-base-arabic-camelbert-mix, un encoder BERT de arquitectura transformer entrenado para árabe. El repositorio no contiene pesos completos del modelo, sino únicamente los pesos del adaptador en formato safetensors, que deben cargarse junto al modelo base mediante la librería PEFT (versión 0.22.0 según la model card).

Por el nombre del repositorio ("Sent-Benchmark") y la naturaleza del adaptador, todo apunta a un experimento de ajuste fino para una tarea de clasificación de sentimiento en árabe, probablemente dentro de un benchmark comparativo de técnicas PEFT. El sufijo "seed_42" sugiere que forma parte de una batería de ejecuciones con semillas controladas para medir reproducibilidad. No obstante, la model card está prácticamente vacía: no documenta el dataset de entrenamiento, hiperparámetros, métricas ni licencia.

Su relevancia es limitada y de carácter experimental: no es un modelo listo para producción, sino un artefacto de investigación que solo resulta útil a quien quiera reproducir o inspeccionar el ajuste concreto. Cualquier dato sobre rendimiento, contexto o capacidades del modelo base debe consultarse en la model card de CAMeL-Lab/bert-base-arabic-camelbert-mix, no en este repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT) con adaptador PEFT de tipo LoRA/DoRA |
| Parámetros totales | no disponible (el adaptador no declara recuento; el modelo base es BERT-base, ~110 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base BERT suele operar con 512 tokens; no confirmado en esta ficha) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible en esta ficha; el modelo base está orientado al árabe |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT, no un modelo completo. La técnica declarada en las etiquetas es LoRA, mientras que el nombre del repositorio indica DoRA (Weight-Decomposed Low-Rank Adaptation), una variante de LoRA que descompone los pesos en magnitud y dirección para mejorar la estabilidad del ajuste. El adaptador se aplica sobre CAMeL-Lab/bert-base-arabic-camelbert-mix, un BERT-base preentrenado con corpus árabes mixtos (MSA, dialectal y clásico) por el CAMeL Lab de la Universidad de Nueva York en Abu Dabi.

No hay información sobre el dataset de ajuste, el número de pasos, la tasa de aprendizaje, la composición de los datos ni si se aplicaron técnicas de alineación. La model card no incluye hiperparámetros ni detalles del procedimiento. El único dato técnico verificable es la versión de PEFT utilizada (0.22.0) y el uso de safetensors como formato de serialización.

## Capacidades

- Clasificación de texto: por el nombre del repositorio, el adaptador está orientado a análisis de sentimiento en árabe, aunque la tarea exacta no está documentada.
- Procesamiento de árabe: hereda del modelo base la cobertura de árabe moderno estándar, dialectos y árabe clásico.
- Codificación de frases: al ser un encoder BERT, produce representaciones contextuales utilizables en tareas downstream.
- No se documenta soporte de tool calling, agentes, generación de texto libre, visión, audio ni modo de razonamiento extendido.
- No se documentan capacidades multilingües más allá de las del modelo base.

## Casos de uso

- Reproducción de experimentos PEFT: cargar el adaptador junto al modelo base con PEFT 0.22.0 para replicar la ejecución con semilla 42 y comparar con otras variantes del benchmark.
- Análisis de sentimiento en árabe (uso previsto probable): clasificar opiniones o reseñas en árabe moderno estándar o dialectal, siempre que se valide previamente la calidad del adaptador con un conjunto de evaluación propio.
- Investigación sobre DoRA frente a LoRA: usar este adaptador como punto de comparación en estudios de eficiencia de ajuste fino sobre encoders árabes.
- Extracción de representaciones para clustering: emplear el encoder ajustado para agrupar documentos árabes por temática o polaridad.
- Filtrado de contenido en pipelines de datos: clasificar grandes volúmenes de texto árabe por sentimiento como paso de preprocesado.
- Docencia y formación: ejemplo práctico de cómo se publica y consume un adaptador PEFT sobre un modelo base de Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador en sí ocupa pocos megabytes; el coste real lo determina el modelo base BERT-base (~110 M de parámetros).
- VRAM estimada para inferencia en fp32: en torno a 0,5 GB; en fp16: en torno a 0,25 GB, sin contar overhead del framework.
- Cabe holgadamente en cualquier GPU de consumo (GTX 1650, RTX 3060, RTX 4090) e incluso en CPU para lotes pequeños.
- Despliegue posible con transformers + PEFT; también convertible a GGUF para llama.cpp u Ollama, aunque no se documenta dicha conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CAMeLBERT_dora_Test_seed_42 (este) | Adaptador sobre BERT-base (~110 M) | no disponible | no disponible | Hugging Face, 0 descargas |
| CAMeL-Lab/bert-base-arabic-camelbert-mix | ~110 M | no disponible en esta ficha | no disponible en esta ficha | Hugging Face, modelo base |
| aubmindlab/bert-base-arabertv2 | ~135 M | 512 tokens (típico en BERT) | no disponible en esta ficha | Hugging Face |

La comparación de rendimiento no es posible porque este repositorio no publica métricas. Cualquier comparación seria debe hacerse a nivel del modelo base o de adaptadores con evaluación documentada.

## Limitaciones y advertencias

- La model card está vacía: no hay información sobre datos de entrenamiento, sesgos, métricas ni uso previsto.
- No se declara licencia, lo que impide determinar si el uso comercial está permitido; hay que consultar la licencia del modelo base y del adaptador por separado.
- Riesgo alto de alucinación o clasificaciones erróneas si se usa fuera del dominio para el que fue ajustado, que además se desconoce.
- El adaptador solo funciona junto al modelo base CAMeL-Lab/bert-base-arabic-camelbert-mix y la versión de PEFT indicada; cambios de versión pueden romper la carga.
- Cero descargas y cero likes: no hay evidencia de validación por parte de la comunidad.
- No apto para producción sin una evaluación independiente sobre datos propios.
- El nombre sugiere una ejecución de benchmark con semilla fija; no debe interpretarse como un modelo final optimizado.

## Enlaces

- Hugging Face: https://huggingface.co/LABR-PEFT-Sent-Benchmark/CAMeLBERT_dora_Test_seed_42
- Modelo base: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-mix
- Paper de LoRA (referenciado en las etiquetas): https://arxiv.org/abs/1910.09700
- Repositorio PEFT: https://github.com/huggingface/peft
