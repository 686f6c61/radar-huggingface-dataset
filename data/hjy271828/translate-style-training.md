# hjy271828/translate-style-training

## Resumen

translate-style-training es un modelo de lenguaje de 113 millones de parámetros entrenado desde cero por el autor independiente hjy271828. Su propósito no es competir en capacidades generales, sino especializarse en una tarea muy concreta: generar texto en chino con "tono de traducción" (翻译腔), un registro estilístico artificial que imita el de las traducciones literales de obras extranjeras al chino. El modelo emplea tokens de estilo para conmutar entre distintos registros y distingue entre tareas de reescritura y de conversación mediante un token reservado.

Arquitectónicamente es un transformer decoder-only de la familia LLaMA, con 16 capas, dimensión oculta de 768, atención GQA, RMSNorm, RoPE y SwiGLU. El contexto es de solo 1024 tokens y el vocabulario de 16 000 tokens fue entrenado desde cero con BPE. Se entrenó en aproximadamente 4900 millones de tokens, mayoritariamente chino general, seguido de dos fases de SFT centradas en diálogo y en reescritura con estilo de traducción.

Su relevancia es acotada pero clara: es un experimento reproducible de control estilístico fino sobre un modelo pequeño, con datos, código de evaluación y salidas completas publicadas. Resulta útil para investigar transferencia de estilo, ajuste por tokens de control y evaluación de fidelidad en reescritura, más que como modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo LLaMA (RMSNorm, RoPE, SwiGLU, GQA) |
| Parámetros totales | 113 271 552 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantización | no disponible (pesos en safetensors; sin GGUF publicado) |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (y .pt originales en la carpeta `native/`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura LLaMA clásica con 16 capas, hidden size de 768, normalización RMSNorm, embeddings posicionales rotatorios (RoPE), activación SwiGLU y atención con query grouping (GQA). El vocabulario de 16 000 tokens se entrenó desde cero mediante BPE, lo que lo aleja de los tokenizadores estándar de LLaMA y explica parte de su comportamiento particular en chino.

El entrenamiento se dividió en tres etapas. Primero, un preentrenamiento de aproximadamente 4900 millones de tokens con una composición del 77 % de chino general y el resto repartido entre textos clásicos, traducciones del inglés y del japonés al chino, y diálogos; se completó en unas 9 horas en una sola GPU. Después, una primera fase de SFT con cerca de 490 000 conversaciones generales. Finalmente, una segunda fase de SFT específica de estilo, con datos de diálogo y reescritura en tono de traducción clásica generados por qwen-flash y filtrados mediante un clasificador de estilo y plantillas, mezclados con un 10 % de conversaciones normales. No se documenta uso de RLHF ni DPO.

La innovación principal es el control de estilo mediante tokens especiales en el mensaje de sistema: `<|style:classical|>` para el tono clásico (objetivo principal de entrenamiento), `<|style:english|>` para el tono de doblaje inglés y `<|style:japanese|>` reservado pero no entrenado. La tarea de reescritura se activa añadiendo `<|reserved_0|>` tras el token de estilo; sin él, el modelo entra en modo conversación.

## Capacidades

- Generación de texto en chino con control explícito de registro estilístico mediante tokens de estilo.
- Reescritura de frases cortas en tono de traducción clásica (古文翻译腔) y en tono de doblaje inglés.
- Conversación multi-turno breve, con formato de chat basado en plantilla (`<|im_end|>` como token de fin).
- Distinción explícita entre modo reescritura y modo diálogo mediante el token reservado.
- No dispone de tool calling ni function calling.
- No dispone de razonamiento multi-paso ni de modo de pensamiento.
- No soporta visión, audio ni otras modalidades.
- Capacidad multilingüe muy limitada: solo chino; el "tono inglés" es un estilo en chino, no traducción real.

## Casos de uso

- Investigación en transferencia de estilo: permite estudiar cómo un token de control en el prompt de sistema condiciona el registro de salida en un modelo pequeño, con datos y salidas de evaluación publicados para reproducir experimentos.
- Generación de contenido satírico o humorístico: el tono de traducción clásica produce resultados deliberadamente exagerados, útiles para parodias, memes o guiones breves en chino.
- Prototipado de asistentes con personalidad fija: sirve para validar pipelines de chat con un registro muy marcado antes de invertir en modelos mayores.
- Docencia y divulgación sobre estilometría: sus salidas etiquetadas (marker, keep, fidelity) permiten explicar métricas de estilo y fidelidad en reescritura con ejemplos reales.
- Pruebas de sistemas de filtrado y clasificación de estilo: al generar texto con marcadores estilísticos claros, se puede usar como generador de datos sintéticos para entrenar o evaluar clasificadores de registro.
- Reescritura creativa de frases cortas: para frases de una o dos líneas, puede transformar un enunciado neutro en una versión con tono arcaizante, siempre con revisión humana por la pérdida de fidelidad documentada.

## Benchmarks y rendimiento

El autor publica una evaluación propia sobre un conjunto fijo de 60 frases de reescritura y 30 aperturas de diálogo, con métricas de estilo (`style_p`), presencia de marcadores (`marker`), fidelidad por similitud de embeddings de frase (`fidelity`), retención de bigramas del original (`keep`), longitud (`len`) y diversidad (`distinct2`).

| Modelo | Estilo | Tarea | n | style_p | marker | fidelity | keep | len | distinct2 |
|---|---|---|---|---|---|---|---|---|---|
| _input | classical | rewrite | 60 | 0.705 | 0.000 | 1.000 | 1.000 | 14.617 | 1.000 |
| v2 | classical | chat | 30 | 0.892 | 1.000 | — | — | 159.733 | 0.932 |
| v2 | classical | rewrite | 60 | 0.771 | 0.367 | 0.863 | 0.561 | 50.133 | 0.981 |
| v3 | classical | chat | 30 | 0.885 | 1.000 | — | — | 158.400 | 0.927 |
| v3 | classical | rewrite | 60 | 0.898 | 0.917 | 0.703 | 0.555 | 80.867 | 0.961 |
| v4 | classical | chat | 30 | 0.888 | 1.000 | — | — | 172.433 | 0.915 |
| v4 | classical | rewrite | 60 | 0.933 | 0.983 | 0.540 | 0.138 | 46.600 | 0.992 |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,45 GB solo para pesos; en fp16, unos 0,23 GB. Con overhead de activaciones y caché KV para 1024 tokens, cabe holgadamente en menos de 2 GB.
- GPU recomendadas: cualquier GPU consumer moderna sirve; una RTX 3060, RTX 4060 o superior es más que suficiente. También funciona en CPU para inferencia interactiva.
- Cabe en GPU consumer y en hardware de gama baja; incluso es viable en entornos con poca memoria.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (el repo está marcado como `endpoints_compatible`) y, en principio, llama.cpp/Ollama si se convierte a GGUF, aunque no se publican pesos GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; por tamaño, la generación de 200 tokens debería ser de fracciones de segundo en GPU consumer.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| translate-style-training | 113 M | 1024 | zh | Apache 2.0 | Control de estilo de traducción en chino |
| Qwen2.5-0.5B | 494 M | 32 768 | multilingüe | Apache 2.0 | Modelo general pequeño |
| SmolLM2-135M | 135 M | 8192 | inglés principalmente | Apache 2.0 | Modelo general pequeño |
| TinyLlama-1.1B | 1,1 B | 2048 | inglés/chino | Apache 2.0 | Modelo general pequeño |

La comparación es solo orientativa: los tres alternativos son modelos generalistas con contextos mayores y capacidades más amplias, mientras que translate-style-training está especializado en una única tarea estilística en chino. No se dispone de comparaciones directas de rendimiento entre ellos en la información proporcionada.

## Limitaciones y advertencias

- Con 113 M de parámetros, el conocimiento factual es muy escaso y el modelo tiende a inventar hechos, como reconoce el propio autor.
- En reescritura, el modelo añade contenido no presente en el original y altera el significado con frecuencia; la métrica `keep` cae a 0.138 en la versión v4, lo que indica baja retención del texto fuente.
- El contexto de 1024 tokens es muy corto: párrafos largos y conversaciones extensas provocan derivas y pérdida de coherencia.
- Solo está entrenado en chino; no debe usarse para otros idiomas ni como traductor real.
- El token `<|style:japanese|>` está reservado pero no entrenado; su uso produce salidas no fiables.
- No dispone de tool calling, razonamiento multi-paso ni capacidades multimodales.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no es apto para producción en tareas que requieran precisión factual o fidelidad de contenido.
- Los datos de SFT se generaron con qwen-flash y se filtraron con clasificadores; pueden arrastrar sesgos del generador y de las plantillas de filtrado.
- No se han publicado pesos GGUF ni cuantizaciones oficiales; el despliegue en llama.cpp requiere conversión por parte del usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hjy271828/translate-style-training
- Dataset de entrenamiento: https://huggingface.co/datasets/hjy271828/translate-style-training-data
