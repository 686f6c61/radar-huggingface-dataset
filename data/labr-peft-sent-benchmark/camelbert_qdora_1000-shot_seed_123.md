# LABR-PEFT-Sent-Benchmark/CAMeLBERT_qdora_1000-shot_seed_123

## Resumen

CAMeLBERT_qdora_1000-shot_seed_123 es un adaptador PEFT (LoRA con variante QDoRA) sobre el modelo base CAMeL-Lab/bert-base-arabic-camelbert-mix, un transformer encoder de tipo BERT entrenado para árabe por el CAMeL Lab de la Universidad de Nueva York en Abu Dhabi. El adaptador ha sido publicado por el usuario LABR-PEFT-Sent-Benchmark, presumiblemente como parte de un banco de pruebas de ajuste fino con PEFT para tareas de análisis de sentimiento en árabe, con un régimen de 1000-shot y semilla 123.

El artefacto no contiene pesos completos del modelo, sino únicamente los pesos del adaptador LoRA en formato safetensors, que deben cargarse junto al modelo base mediante la librería PEFT (versión 0.22.0 según la model card). El repositorio tiene un tamaño de 0.0 GB, lo que confirma que se trata de un adaptador de dimensiones reducidas.

La relevancia de esta ficha es limitada: la model card es una plantilla sin rellenar, no hay pipeline declarado, no se especifican idiomas ni licencia, y no se han publicado resultados de evaluación. Se documenta aquí como artefacto de investigación reproducible para experimentos de ajuste fino eficiente en árabe, no como modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA/QDoRA) sobre BERT base (encoder transformer) |
| Parámetros totales | no disponible (el adaptador no declara recuento; el modelo base CAMeLBERT-Mix es un BERT base, ~110M parámetros) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base BERT admite típicamente 512 tokens, no confirmado en la información) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (el modelo base está orientado a árabe) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador de bajo rango (LoRA, con la variante QDoRA indicada en el nombre del repositorio) aplicado sobre CAMeL-Lab/bert-base-arabic-camelbert-mix. El modelo base es un BERT base entrenado sobre corpus árabes mixtos (MSA, dialectal y clásico), según la documentación pública de CAMeL-Lab. El adaptador modifica las matrices de atención y proyección del encoder mediante descomposición de bajo rango, sin alterar la arquitectura subyacente.

No se dispone de información sobre el conjunto de datos de ajuste fino, el número de tokens, la composición del dataset, hiperparámetros de entrenamiento, ni si hubo técnicas de alineación como RLHF o DPO. El nombre del repositorio sugiere un ajuste con 1000 ejemplos por clase (1000-shot) y semilla 123, pero este extremo no está confirmado en la model card. La única referencia técnica explícita es la versión de PEFT utilizada (0.22.0) y el paper de LoRA citado en los tags (arXiv:1910.09700).

## Capacidades

- Clasificación de texto y análisis de sentimiento en árabe, presumiblemente, dado el nombre del repositorio y el modelo base.
- Extracción de representaciones contextuales del árabe mediante el encoder BERT subyacente.
- Ajuste fino adicional sobre el adaptador para tareas downstream.
- No se declara soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se declara capacidad multilingüe más allá del árabe del modelo base.
- No se declara modo thinking, visión ni audio.

## Casos de uso

- Análisis de sentimiento en árabe: el adaptador puede cargarse sobre CAMeLBERT-Mix para clasificar polaridad en reseñas o redes sociales, aprovechando el ajuste 1000-shot del repositorio.
- Reproducción de experimentos de PEFT: sirve como punto de partida para replicar el régimen 1000-shot con semilla 123 y comparar variantes LoRA/QDoRA.
- Clasificación de documentos árabes: el encoder base permite tareas de clasificación multietiqueta tras un ajuste ligero adicional.
- Filtrado de contenido en pipelines de moderación en árabe: clasificación binaria de toxicidad o spam mediante un cabezal lineal sobre las representaciones del adaptador.
- Investigación en eficiencia de ajuste fino: comparación del coste y rendimiento de QDoRA frente a LoRA completo sobre el mismo modelo base.
- Base para evaluación de sesgos en NLP árabe: el adaptador permite estudiar cómo el ajuste con pocos ejemplos afecta a la equidad entre dialectos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en sí ocupa pocos megabytes; el modelo base BERT (~110M parámetros) requiere aproximadamente 0.5 GB en fp32 y 0.25 GB en fp16.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente para el modelo base; A100 o H100 no son necesarias.
- Cabe en GPU consumer: sí, en tarjetas como GTX 1650, RTX 3060 o superiores.
- Opciones de despliegue: transformers con PEFT, vLLM (soporte de adaptadores LoRA), TGI y llama.cpp no aplican directamente al ser un encoder BERT; se recomienda transformers + PEFT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CAMeLBERT_qdora_1000-shot_seed_123 (este) | Adaptador sobre BERT base (~110M) | no disponible | no disponible | Hugging Face |
| CAMeL-Lab/bert-base-arabic-camelbert-mix | ~110M | 512 tokens (típico BERT) | no disponible en esta ficha | Hugging Face |
| aubmindlab/bert-base-arabertv2 | ~110M | 512 tokens | MIT (según su model card pública) | Hugging Face |
| UBC-NLP/MARBERT | ~110M | 512 tokens | MIT (según su model card pública) | Hugging Face |

La comparación es aproximada: los modelos alternativos son encoders árabes completos, mientras que este artefacto es solo un adaptador que requiere el modelo base.

## Limitaciones y advertencias

- La model card es una plantilla sin rellenar: no hay información sobre sesgos, datos de entrenamiento ni evaluación.
- Riesgo de alucinación no aplica directamente al ser un encoder de clasificación, pero el adaptador puede producir clasificaciones erróneas en dominios no vistos.
- Licencia no declarada: no se puede garantizar uso comercial sin consultar la licencia del modelo base y del adaptador.
- El adaptador solo funciona junto a CAMeL-Lab/bert-base-arabic-camelbert-mix; no es un modelo autónomo.
- El régimen 1000-shot y la semilla 123 sugieren alta varianza en el rendimiento; no hay métricas publicadas que lo confirmen.
- No se especifican idiomas ni dominios cubiertos; el uso fuera del árabe no está respaldado.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/LABR-PEFT-Sent-Benchmark/CAMeLBERT_qdora_1000-shot_seed_123
- Modelo base: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-mix
- Paper de LoRA: https://arxiv.org/abs/1910.09700
- Documentación de PEFT: https://huggingface.co/docs/peft
