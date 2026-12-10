# LABR-PEFT-Sent-Benchmark/CAMeLBERT_dora_1000-shot_seed_42

## Resumen

CAMeLBERT_dora_1000-shot_seed_42 es un adaptador PEFT (LoRA con variante DoRA) publicado por el usuario LABR-PEFT-Sent-Benchmark sobre el modelo base CAMeL-Lab/bert-base-arabic-camelbert-mix. Se trata, por tanto, de un checkpoint de ajuste fino ligero, no de un modelo completo: el repositorio contiene únicamente los pesos del adaptador en formato safetensors y depende del modelo base para funcionar. El nombre sugiere un entrenamiento en regimen de 1000 ejemplos (few-shot) con semilla 42, presumiblemente orientado a una tarea de análisis de sentimiento en árabe, aunque la model card no lo confirma.

El modelo base, CAMeLBERT Mix, es un encoder BERT de tipo base (arquitectura transformer encoder-only) desarrollado por CAMeL Lab y entrenado sobre grandes corpus de árabe clásico, dialectal y moderno. Al aplicar un adaptador DoRA sobre él, el resultado hereda las capacidades representacionales del encoder árabe y añade una especialización para la tarea concreta del ajuste.

La relevancia de esta ficha es limitada pero ilustrativa: representa el patrón habitual de checkpoints de benchmarking PEFT, con documentación mínima, sin métricas publicadas y sin licencia declarada. Es útil como referencia para reproducir experimentos de ajuste eficiente en árabe, pero no debe tratarse como un modelo listo para producción sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (BERT base) con adaptador PEFT tipo DoRA sobre LoRA |
| Parametros totales | No disponible para el adaptador; el modelo base CAMeLBERT Mix es de tipo base (del orden de 100-110 M, no confirmado en la información) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base BERT suele limitarse a 512 tokens, no confirmado) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el modelo base admitiría cuantizaciones estándar de transformers) |
| Idiomas soportados | No disponible en la model card; el modelo base está orientado al árabe |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se construye sobre CAMeL-Lab/bert-base-arabic-camelbert-mix, un encoder BERT de tipo base entrenado por CAMeL Lab sobre corpus de árabe en varias variantes (clásico, dialectal y moderno). La técnica de ajuste es DoRA (Weight-Decomposed Low-Rank Adaptation), una variante de LoRA que descompone los pesos en magnitud y dirección para mejorar la estabilidad y el rendimiento del ajuste con pocos parámetros. El repositorio declara la librería PEFT 0.22.0 y el tag arxiv:1910.09700, que corresponde al artículo de Lacoste et al. sobre estimación de emisiones de carbono, no a un paper del modelo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, la presencia de RLHF/DPO (poco habitual en encoders de clasificación) ni los hiperparámetros concretos. El sufijo "1000-shot" del identificador sugiere un ajuste con 1000 ejemplos por clase o en total, y "seed_42" indica la semilla de reproducibilidad, pero ninguno de estos extremos está documentado en la model card.

## Capacidades

- Codificación de texto en árabe: el modelo base está especializado en representaciones de árabe clásico, dialectal y moderno.
- Clasificación de secuencias: por el nombre del repositorio (Sent-Benchmark), el adaptador parece orientado a análisis de sentimiento, aunque no se confirma.
- Ajuste eficiente en parámetros: al ser un adaptador DoRA, permite cargar el modelo base y aplicar el delta sin reentrenar el encoder completo.
- Extracción de embeddings: hereda la capacidad del encoder base para generar representaciones vectoriales de frases.
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.

## Casos de uso

- Análisis de sentimiento en árabe: cargar el modelo base CAMeLBERT Mix y aplicar el adaptador para clasificar polaridad en reseñas o comentarios; adecuado si el dominio de despliegue se parece al del ajuste few-shot.
- Clasificación de textos cortos en árabe dialectal: el encoder base cubre variantes dialectales, lo que permite usarlo en moderación de comentarios o triaje de tickets en países del Golfo y Magreb.
- Reproducción de experimentos PEFT: sirve como checkpoint de referencia para comparar DoRA frente a LoRA estándar en tareas de clasificación con 1000 ejemplos.
- Extracción de características para pipelines downstream: usar el encoder ajustado como extractor de embeddings en un clasificador posterior o en un sistema de recuperación.
- Evaluación de robustez few-shot: útil para medir la varianza entre semillas en regimen de pocos datos, dado el sufijo seed_42 del identificador.
- Prototipado rápido en investigación: al ser un adaptador pequeño, se puede cargar y descartar con bajo coste computacional en entornos de experimentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en sí ocupa muy poco (repo de 0.0 GB); el modelo base BERT base requiere del orden de 0.5-1 GB en fp32 y menos en fp16, aunque esta cifra no está confirmada en la información.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente para el encoder base; A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM, dado el tamaño del encoder base.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; el modelo base podría exportarse a ONNX o cuantizarse, pero no hay documentación al respecto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CAMeLBERT_dora_1000-shot_seed_42 (este) | Adaptador sobre BERT base | No disponible | No disponible | Hugging Face |
| CAMeL-Lab/bert-base-arabic-camelbert-mix | BERT base (~110 M, no confirmado) | No disponible | No disponible | Hugging Face |
| aubmindlab/bert-base-arabertv02 | BERT base (~110 M) | 512 tokens (no confirmado) | No disponible | Hugging Face |
| UBC-NLP/MARBERT | BERT base (~110 M) | 512 tokens (no confirmado) | No disponible | Hugging Face |

La comparación se limita a modelos base de la misma familia y tamaño, ya que no se dispone de métricas de rendimiento del adaptador ni de alternativas DoRA comparables en la información proporcionada.

## Limitaciones y advertencias

- La model card está prácticamente vacía: no hay información sobre datos de entrenamiento, hiperparámetros, evaluación ni uso previsto.
- No se declara licencia, lo que impide determinar si el uso comercial está permitido; hay que contactar con el autor o asumir riesgo legal.
- El adaptador depende del modelo base CAMeL-Lab/bert-base-arabic-camelbert-mix, cuyas condiciones de uso también aplican.
- Al ser un ajuste few-shot (1000 ejemplos), el riesgo de sobreajuste y de baja generalización a dominios distintos es alto.
- No hay métricas publicadas, por lo que no se puede estimar la calidad real del adaptador frente a un clasificador entrenado con más datos.
- El sesgo del modelo base (corpus árabe de fuentes concretas) se hereda sin mitigación documentada.
- Riesgo de alucinación bajo en tareas de clasificación, pero el modelo no está pensado para generación de texto libre.
- No se documentan limitaciones de contexto ni de idioma más allá de las del encoder base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LABR-PEFT-Sent-Benchmark/CAMeLBERT_dora_1000-shot_seed_42
- Modelo base: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-mix
- Paper de DoRA (referencia técnica de la variante): https://arxiv.org/abs/2402.09353
- Paper de LoRA: https://arxiv.org/abs/2106.09685
- Referencia citada en los tags (Lacoste et al., emisiones): https://arxiv.org/abs/1910.09700
- Librería PEFT: https://github.com/huggingface/peft
