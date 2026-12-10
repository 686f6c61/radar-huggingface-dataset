# moizmansoori/xlm-roberta-base-roman-urdu-abusive-lora

## Resumen

El modelo `moizmansoori/xlm-roberta-base-roman-urdu-abusive-lora` es un adaptador LoRA de clasificación de texto construido sobre `FacebookAI/xlm-roberta-base`. Su tarea es la detección binaria de lenguaje abusivo u ofensivo en roman urdu, la variante del urdu escrita con alfabeto latino que se usa de forma masiva en redes sociales, aplicaciones de mensajería y canales de atención al cliente de Pakistán y el sur de Asia. La etiqueta `0` corresponde a abusivo/ofensivo y la `1` a normal.

El adaptador es extremadamente ligero: pesa unos 3,55 MB y entrena únicamente 887.042 de los 278.932.228 parámetros totales (un 0,3180 %), incluyendo la cabeza de clasificación. Se entrenó sobre el corpus `haroonshakeel/roman_urdu_hate_speech` (posts de Twitter de 2020) con un protocolo explícito de deduplicación y prevención de fuga entre particiones, y se evaluó con tres semillas aleatorias frente a una línea base transformer sin entrenar y a una línea base TF-IDF + regresión logística.

Su relevancia práctica es doble: por un lado, cubre un hueco que los modelos de moderación en inglés o en escritura urdu suelen dejar pasar; por otro, demuestra que un adaptador de menos de 4 MB puede igualar o superar ligeramente a una línea base léxica clásica en este dominio, con la ventaja de ser portable y barato de desplegar. La ganancia sobre TF-IDF es modesta (+0,0074 de Macro-F1 medio), lo que el propio autor reconoce.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con adaptador LoRA para clasificación de secuencias |
| Parámetros totales | 278.932.228 (modelo base) |
| Parámetros activos | No aplica (no es MoE); entrenables: 887.042 (0,3180 %) |
| Longitud de contexto | 128 tokens (`max_length` de entrenamiento; el base soporta hasta 512) |
| Tipos de cuantización | No disponible (el adaptador se publica en safetensors; el base admite las cuantizaciones habituales de transformers) |
| Idiomas soportados | Urdu romanizado (ur) e inglés (en), según la model card |
| Licencia | MIT (adaptador y modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el base en safetensors desde Hugging Face |
| Tarea | Clasificación de texto binaria (`sequence-classification`) |
| Etiquetas | `0`: Abusive/Offensive, `1`: Normal |
| Librería | `peft` |
| Tamaño del repo | ~0,0 GB (3,55 MB el adaptador) |
| Hardware de entrenamiento | Google Colab, GPU Tesla T4 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre XLM-RoBERTa base, un transformer encoder multilingüe con 278,9 M de parámetros. La configuración LoRA usa `r=8`, `lora_alpha=16`, `lora_dropout=0.1` y módulos objetivo `query` y `value`, con `TaskType.SEQ_CLS` y una cabeza de clasificación incluida en `modules_to_save`. El entrenamiento se hizo con `max_length=128`, batch de 16 por dispositivo, tasa de aprendizaje 2e-4, 4 épocas, 180 pasos de calentamiento (10 % de 1.800 pasos), weight decay 0,01 y `fp16=True`.

Los datos provienen de los TSV oficiales de la tarea 1 (granularidad gruesa) del corpus `haroonshakeel/roman_urdu_hate_speech`, no del espejo de Hugging Face, que tiene etiquetas `None` en el split de test por un artefacto de conversión. El pipeline `prepare_data.py` normaliza textos (`" ".join(text.lower().split())`), comprueba duplicados con etiquetas contradictorias (0 encontrados), elimina 16 filas duplicadas intra-split (14 en train, 2 en heldout_test) y 7 filas solapadas entre splits (1 entre dev y heldout_test, 6 entre train y dev/heldout_test). Las particiones finales quedan en 7.189 filas de entrenamiento (3.345 de clase 0, 3.844 de clase 1), 800 de validación (373/427) y 2.001 de test retenido (931/1.070), sin solapamiento entre splits. La selección del checkpoint se hizo exclusivamente por Macro-F1 en dev con `load_best_model_at_end=True`; el checkpoint publicado corresponde a la semilla 2026, la mejor en dev.

## Capacidades

- Clasificación binaria de texto en roman urdu: distingue lenguaje abusivo/ofensivo de texto normal.
- Manejo de entradas cortas (hasta 128 tokens), típicas de posts y mensajes.
- Cobertura de roman urdu y, por herencia del modelo base multilingüe, cierto soporte de inglés.
- Integración sencilla con `transformers` + `peft` para inferencia por lotes o en línea.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene modo thinking, visión ni audio.
- No genera texto: es exclusivamente un clasificador.
- No distingue subtipos de discurso de odio, sarcasmo ni contra-discurso.

## Casos de uso

- Moderación asistida en comunidades en línea: el modelo puede puntuar comentarios en roman urdu antes de la revisión humana, reduciendo la carga de moderadores que no dominan esa variante lingüística; su tamaño (3,55 MB de adaptador) permite desplegarlo junto al base en una sola GPU pequeña.
- Filtrado previo en canales de atención al cliente: clasificar mensajes entrantes de clientes paquistaníes para derivar los abusivos a un flujo separado, aprovechando que el corpus de entrenamiento proviene de interacciones reales de redes sociales.
- Enrutado en sistemas de mensajería: etiquetar mensajes en tiempo real con un coste de inferencia bajo (encoder de 278 M de parámetros, entradas de 128 tokens) y decidir si se aplica una política de respuesta automática o se escala a un humano.
- Investigación en procesamiento de lenguas de bajos recursos: servir como línea base reproducible para estudios sobre roman urdu, con particiones libres de fuga y métricas por semilla publicadas.
- Análisis de toxicidad en corpus históricos: procesar conjuntos de tweets o foros en roman urdu para cuantificar la prevalencia de lenguaje ofensivo, dado que el modelo está entrenado sobre datos de Twitter de 2020.
- Prototipado rápido de moderación multilingüe: combinar el adaptador con otros clasificadores sobre el mismo XLM-RoBERTa base para construir un pipeline de moderación por idioma sin multiplicar el coste de memoria.
- Evaluación comparativa de técnicas: usar el par TF-IDF + regresión logística y LoRA como referencia para medir cuándo merece la pena el fine-tuning neuronal frente a métodos léxicos en dominios con señales léxicas fuertes.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test retenido (2.001 filas), publicados en la model card:

| Modelo | Accuracy | Macro-F1 |
|---|---|---|
| XLM-RoBERTa base sin entrenar (SEQ_CLS) | 0,465267 | 0,317531 |
| TF-IDF + regresión logística (ngram 1-2, C=1.0) | 0,864068 | 0,862818 |
| LoRA semilla 42 (dev Macro-F1 0,843938) | 0,869565 | 0,868768 |
| LoRA semilla 123 (dev Macro-F1 0,846390) | 0,867066 | 0,866610 |
| LoRA semilla 2026 (dev Macro-F1 0,851295) | 0,876062 | 0,875333 |
| Media LoRA 3 semillas ± desviación | 0,870898 ± 0,004643 | 0,870237 ± 0,004543 |

El recall en la clase abusiva/ofensiva mejora de 0,8260 (TF-IDF) a un rango de 0,8507–0,8690 según semilla. La mejora media sobre TF-IDF es de +0,007419 de Macro-F1, con desviación entre semillas de 0,004543, lo que indica estabilidad pero también un margen estrecho frente al método léxico.

## Requisitos de hardware

- VRAM para inferencia: el adaptador ocupa 3,55 MB; el modelo base en fp16 ronda los 560 MB, por lo que en total se puede ejecutar con menos de 1 GB de VRAM en fp16.
- GPU recomendadas: cualquier GPU consumer moderna sirve; una T4 (la usada para entrenar), RTX 3060, RTX 4090 o superiores son más que suficientes. En A100/H100 el cuello de botella será el preprocesado, no el modelo.
- Cabe en GPU consumer: sí, holgadamente, incluidas GPUs de 4 GB o incluso CPU para lotes pequeños.
- Opciones de despliegue: `transformers` + `peft` (flujo oficial de la model card), exportación a ONNX Runtime para inferencia en CPU, o `text-embeddings-inference`/servidores propios de clasificación. Para clasificación no aplican vLLM, llama.cpp ni Ollama en su forma habitual, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del encoder y la longitud de 128 tokens, se espera latencia de milisegundos por lote en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Macro-F1 (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (XLM-R base + LoRA) | 278,9 M (0,887 M entrenables) | 128 tokens | 0,870237 (media 3 semillas) | MIT | Hugging Face |
| TF-IDF + regresión logística (línea base del autor) | No aplica | No aplica | 0,862818 | No especificada | Receta reproducible |
| XLM-RoBERTa base sin entrenar | 278,9 M | 512 tokens | 0,317531 | MIT | Hugging Face |
| Otros modelos de moderación en roman urdu | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de comparaciones con otros adaptadores o modelos especializados en roman urdu en la información proporcionada.

## Limitaciones y advertencias

- Variación ortográfica: el entrenamiento usa posts de Twitter de 2020; formas no estándar como `kya`/`kia` o `nhi`/`nahi`, jerga reciente o comentarios largos pueden degradar la precisión.
- Marco binario grueso: solo separa abusivo/ofensivo de normal; no distingue subtipos de discurso de odio, sarcasmo ni contra-discurso.
- Riesgo de falsos positivos: puede marcar como abusivas expresiones coloquiales benignas, crítica política o texto abusivo citado, por lo que debe usarse como señal asistiva con revisión humana y no como puerta automática de sanción.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas confiadas en entradas fuera de distribución.
- Contexto limitado a 128 tokens: textos más largos se truncan y pueden perder la parte relevante.
- Idiomas: aunque la model card declara ur y en, el entrenamiento es específicamente roman urdu; el rendimiento en inglés o en urdu en escritura árabe no está evaluado.
- Licencia: MIT, lo que permite uso comercial, pero el modelo base y el dataset de origen también son MIT y conviene verificar la procedencia de los datos de Twitter subyacentes para usos sensibles.
- Datos de 2020: la distribución lingüística y de jerga ha podido cambiar, lo que afecta a la vigencia del clasificador.
- Métricas modestas frente a TF-IDF: la mejora sobre una línea base léxica es pequeña, así que en producción conviene evaluar ambas opciones antes de asumir el coste del modelo neuronal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moizmansoori/xlm-roberta-base-roman-urdu-abusive-lora
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Dataset de origen (upstream): https://huggingface.co/datasets/haroonshakeel/roman_urdu_hate_speech
- Espejo del dataset en Hugging Face: https://huggingface.co/datasets/community-datasets/roman_urdu_hate_speech
- Librería PEFT: https://github.com/huggingface/peft
