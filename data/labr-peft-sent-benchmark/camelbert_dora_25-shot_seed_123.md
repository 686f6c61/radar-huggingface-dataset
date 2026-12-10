# LABR-PEFT-Sent-Benchmark/CAMeLBERT_dora_25-shot_seed_123

## Resumen

CAMeLBERT_dora_25-shot_seed_123 es un adaptador PEFT (LoRA con inicialización DoRA) entrenado sobre el modelo base CAMeL-Lab/bert-base-arabic-camelbert-mix, un encoder BERT de tipo base especializado en árabe. El adaptador forma parte de un benchmark de clasificación de sentimiento en árabe (identificado por el nombre del repositorio, LABR-PEFT-Sent-Benchmark) y se ha entrenado en un régimen de 25 ejemplos por clase (few-shot) con la semilla 123.

El modelo base CAMeLBERT-Mix es un BERT-base de aproximadamente 110 millones de parámetros, preentrenado por el CAMeL Lab de la Universidad de Nueva York en Abu Dabi sobre una mezcla de corpus árabes (MSA, dialectal y clásico). El adaptador en sí no modifica el encoder: añade matrices de bajo rango entrenadas para la tarea concreta de clasificación de sentimiento, por lo que su huella es mínima y su repo ocupa 0.0 GB.

La relevancia de esta ficha es acotada: no se trata de un modelo generativo de propósito general, sino de un artefacto de investigación para reproducir experimentos few-shot de PEFT sobre árabe. La model card está prácticamente vacía (todos los campos marcados como "More Information Needed"), de modo que gran parte de las especificaciones no están disponibles y deben deducirse del modelo base y de las etiquetas del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA/DoRA) sobre BERT-base (transformer encoder) |
| Parametros totales | No disponible (adaptador de bajo rango; el base CAMeLBERT-Mix ronda los 110 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el base BERT admite 512 tokens; no confirmado en la card) |
| Tipos de cuantizacion | No disponible (pesos safetensors del adaptador; el base admite cuantización estándar de transformers) |
| Idiomas soportados | Árabe (por el modelo base); no confirmado explícitamente en la card |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se construye sobre CAMeLBERT-Mix, un BERT-base con 12 capas, 768 dimensiones ocultas y 12 cabezas de atención, preentrenado con objetivos MLM y NSP sobre una mezcla de corpus árabes que incluye árabe estándar moderno, dialectos y árabe clásico. El adaptador utiliza LoRA según la etiqueta del repo, con el sufijo "dora" que sugiere inicialización DoRA (Weight-Decomposed Low-Rank Adaptation), una variante que descompone los pesos en magnitud y dirección para mejorar la adaptación con pocos parámetros entrenables.

El entrenamiento se realizó en régimen few-shot: 25 ejemplos por clase y semilla 123, lo que indica un protocolo de evaluación de robustez frente a variaciones de muestreo. No se dispone de información sobre el número de tokens, la composición exacta del dataset, hiperparámetros (rango LoRA, alpha, learning rate) ni si hubo validación cruzada. La librería declarada es PEFT 0.22.0 y transformers. No hay innovaciones técnicas documentadas más allá del uso de DoRA en un escenario de bajos recursos.

## Capacidades

- Clasificación de sentimiento en árabe (tarea principal inferida del nombre del repo y del modelo base).
- Extracción de representaciones contextuales del árabe mediante el encoder BERT subyacente.
- Adaptación few-shot: el adaptador está entrenado con 25 ejemplos por clase, por lo que está pensado para escenarios con pocos datos etiquetados.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-step: es un encoder discriminativo, no un modelo causal.
- Capacidades multilingües limitadas al árabe (y posiblemente variantes dialectales) según el preentrenamiento del base.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Clasificación de opiniones en árabe en redes sociales: el adaptador puede etiquetar polaridad (positiva/negativa/neutra) en tuits o comentarios, aprovechando el preentrenamiento de CAMeLBERT-Mix en dialectos árabes.
- Moderación de contenido en foros árabes: filtrar mensajes con tono negativo o tóxico como primera etapa de un pipeline, dado el bajo coste de inferencia de un BERT-base.
- Análisis de encuestas abiertas en árabe: procesar respuestas de texto libre y agregar sentimiento por segmento con un modelo ligero que cabe en CPU.
- Reproducción de experimentos few-shot: servir como punto de partida para comparar DoRA frente a LoRA estándar en tareas árabes con 25 ejemplos por clase.
- Etiquetado asistido en anotación: pre-etiquetar grandes volúmenes de texto árabe para que anotadores humanos revisen, reduciendo el coste de anotación.
- Clasificación de reseñas de productos en mercados árabes: integrar el adaptador en un servicio de análisis de feedback de cliente con latencia baja.
- Investigación en PEFT: usar el adaptador como baseline en estudios sobre robustez de semillas en regímenes few-shot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador es de bajo rango y ocupa prácticamente nada; el modelo base BERT-base en fp32 requiere aproximadamente 440 MB, y en fp16 unos 220 MB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también funciona en CPU para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers con PEFT, vLLM (soporte de adaptadores LoRA), TGI, o exportación a ONNX. llama.cpp y Ollama no aplican a un encoder BERT de este tipo.
- Latencia y throughput: no disponibles; para un BERT-base se esperan decenas de milisegundos por lote en GPU y cientos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CAMeLBERT_dora_25-shot_seed_123 | Adaptador sobre BERT-base (~110 M) | No disponible | Clasificación de sentimiento árabe few-shot | No disponible | Hugging Face |
| CAMeL-Lab/bert-base-arabic-camelbert-mix | ~110 M | 512 tokens (BERT estándar) | Encoder árabe general | No disponible en esta ficha | Hugging Face |
| aubmindlab/bert-base-arabertv2 | ~110 M | 512 tokens | Encoder árabe general | Apache 2.0 (según su card) | Hugging Face |
| UBC-NLP/MARBERT | ~110 M | 512 tokens | Encoder árabe dialectal | MIT (según su card) | Hugging Face |

La comparación se limita a encoders árabes de tamaño similar; no hay datos de rendimiento del adaptador para comparar métricas de clasificación.

## Limitaciones y advertencias

- La model card está vacía: no hay información sobre sesgos, datos de entrenamiento ni evaluación, lo que impide auditar el modelo.
- Riesgo de sobreajuste severo: con 25 ejemplos por clase, el adaptador puede memorizar el conjunto de entrenamiento y generalizar mal a datos nuevos.
- Licencia no declarada: no se puede garantizar el uso comercial; hay que contactar con el autor o asumir la licencia del modelo base.
- Sesgos potenciales heredados de CAMeLBERT-Mix: el corpus árabe puede infrarrepresentar ciertos dialectos o registros.
- Limitación de contexto: si el base es BERT estándar, la ventana máxima es de 512 tokens, insuficiente para documentos largos.
- No es un modelo generativo: no debe usarse para chat, resumen ni traducción.
- El nombre del repo sugiere un benchmark interno; los resultados no son comparables con métricas públicas sin reproducir el protocolo.
- Repo de 0.0 GB y 0 descargas: artefacto de investigación sin mantenimiento ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/LABR-PEFT-Sent-Benchmark/CAMeLBERT_dora_25-shot_seed_123
- Modelo base: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-mix
- Paper de DoRA (referencia del sufijo dora): https://arxiv.org/abs/2402.09353
- Paper de LoRA: https://arxiv.org/abs/2106.09685
- Paper de PEFT citado en tags: https://arxiv.org/abs/1910.09700
- Repositorio PEFT: https://github.com/huggingface/peft
