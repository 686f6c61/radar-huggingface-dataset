# frankmorales2020/gov-mask-tpu-qwen3p5-4b-text13-gguf

## Resumen

`gov-mask-tpu-qwen3p5-4b-text13-gguf` es un paquete de adaptadores GGUF publicado por frankmorales2020 sobre el modelo base Qwen/Qwen3.5-4B, entrenado con la suite `gov_mask` / `gov_mask_tf5` (F. Morales Aguilera) en un Cloud TPU v5e-1 de Google Colab. El objetivo no es un modelo generativo nuevo, sino un sistema de clasificación de texto que aprende 13 tareas de clasificación de forma secuencial sobre un backbone congelado, con olvido catastrófico nulo cuando la identidad de la tarea se conoce y enrutamiento certificado cuando no se conoce.

La relevancia inmediata es metodológica: demuestra que es posible añadir tareas nuevas a un modelo congelado sin reentrenar el backbone ni degradar las tareas previas, y que el resultado sobrevive a la conversión a GGUF con una diferencia media inferior a 0,1 puntos de precisión frente al checkpoint PyTorch. El repositorio es la variante TPU del release GPU `frankmorales2020/gov-mask-qwen3p5-4b-text13-gguf`.

El paquete incluye el backbone congelado en tres cuantizaciones (F16, Q8_0, Q4_K_M), 13 adaptadores GGUF (uno por tarea), los mismos adaptadores en formato PEFT, las cabezas lineales en `heads.pt` y los ficheros de manifiesto y resultados. El tamaño del repositorio es de 24,7 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-4B) con adaptadores por tarea sobre las 6 capas mas profundas (26 a 31) |
| Parametros totales | No disponible como cifra verificada; el ID del modelo base indica 4B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el ejemplo de la model card usa `max_seq_len=256` y truncado a 128 tokens |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M (solo Q4_K_M evaluado en los test sets completos) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (backbone y adaptadores), safetensors (adaptadores PEFT), PyTorch (`heads.pt`) |

## Arquitectura y entrenamiento

El backbone Qwen3.5-4B permanece congelado. En las 6 capas decoder más profundas (26 a 31), cada tarea posee un conjunto reducido de unidades SwiGLU (entre 16 y 256 por capa, seleccionadas en validación) más una cabeza lineal. Las tareas ya terminadas no se modifican, por lo que el olvido es exactamente 0 en las 13 tareas: en total se asignan 640 de las 9.216 unidades por capa. El método no emplea entrenamiento LoRA; el formato de adaptador es únicamente el mecanismo por el que los cargadores tipo llama.cpp leen los cambios por tarea.

Para el escenario sin identidad de tarea, `gov_mask_tf5` aplica 16 reglas de enrutamiento y una votación sobre estadísticas congeladas por tarea, con puntuaciones calibradas. La regla se certifica cuando la precisión de la última tarea es ≥ 85 y el olvido ≤ 10. El entrenamiento se realizó en un Colab TPU v5e-1 con Google TorchTPU, y la conversión a GGUF se hizo con la versión de llama.cpp registrada en `llama_cpp_commit.txt`. La evaluación GGUF se ejecutó en TPU con `gguf-tpu`.

## Capacidades

- Clasificación de texto en 13 tareas: AG News, SST-2, DBpedia-14, Emotion (6 clases), Spam (Enron), IMDB, TREC, BBC, Subjectivity, Yelp, Banking77, Rotten Tomatoes y Amazon.
- Aprendizaje continuo secuencial con olvido cero cuando se conoce el identificador de tarea.
- Enrutamiento sin identidad de tarea mediante votación de reglas sobre estadísticas congeladas (certificado: última tarea 87,20, olvido 6,52).
- Selección de tarea mediante carga del adaptador correspondiente (`gguf_adapters/task_XX-f32.gguf`) o mediante los ficheros PEFT en `adapters/task_XX/`.
- Extracción de representaciones del backbone congelado (embeddings por token) para alimentar las cabezas lineales.
- No se documentan capacidades de generación de texto libre, razonamiento, código, matemáticas, visión, tool calling ni modo de razonamiento explícito; el pipeline declarado es `text-classification`.

## Casos de uso

- Moderación y clasificación de spam en correo: la tarea 4 (Enron Spam) alcanza 97,10 de precisión en Q4_K_M; se cargaría el adaptador `task_04` y se aplicaría la cabeza lineal sobre el vector de embeddings, con latencia baja al ejecutarse sobre un backbone de 4B cuantizado.
- Análisis de sentimiento en reseñas de producto: las tareas 1 (SST-2, 89,70), 5 (IMDB, 82,80), 9 (Yelp, 91,00), 11 (Rotten Tomatoes, 82,80) y 12 (Amazon, 91,10) cubren dominios distintos sin interferencia entre ellas, lo que permite desplegar un único backbone con cinco cabezas y seleccionar la adecuada por dominio.
- Enrutamiento de tickets de atención al cliente: la tarea 10 (Banking77, 77 clases de intención) obtiene 71,80; sirve como primer clasificador de intención antes de derivar a un agente o a un flujo automatizado, con la ventaja de que añadir una intención nueva no degrada las existentes.
- Catalogación y etiquetado de contenidos editoriales: las tareas 0 (AG News, 88,00), 2 (DBpedia-14, 96,50) y 7 (BBC, 95,70) permiten clasificar noticias y artículos enciclopédicos por temática en un pipeline de ingesta documental.
- Detección de emociones en encuestas o redes sociales: la tarea 3 (Emotion, 6 clases) obtiene 69,40, el resultado más bajo del conjunto; es adecuada como señal auxiliar combinada con otras métricas, no como clasificador único en producción.
- Clasificación de preguntas para sistemas de búsqueda o FAQ: la tarea 6 (TREC, 91,80) permite etiquetar el tipo de pregunta antes de recuperar documentos o enrutar a un motor de respuesta.
- Investigación en aprendizaje continuo: el repositorio sirve como banco de pruebas reproducible para comparar métodos de adaptación congelada y medir olvido catastrófico con 13 tareas secuenciales y métricas publicadas por tarea.

## Benchmarks y rendimiento

Precisión de identificación de tarea del GGUF Q4_K_M medida en TPU con `gguf-tpu`, frente al checkpoint PyTorch del que se construyó:

| Metrica | Q4_K_M | Checkpoint TPU | Diferencia media | Diferencia absoluta maxima |
|---|---|---|---|---|
| Precisión media (13 tareas) | 87,86 | 87,93 | -0,07 | 0,90 |

| # | Tarea | GGUF Q4_K_M | Checkpoint | Diferencia |
|---|---|---|---|---|
| 0 | News topic (AG News) | 88,00 | 88,10 | -0,10 |
| 1 | Sentiment (SST-2) | 89,70 | 89,30 | +0,40 |
| 2 | Wikipedia topic (DBpedia-14) | 96,50 | 96,50 | +0,00 |
| 3 | Emotion (6) | 69,40 | 68,60 | +0,80 |
| 4 | Spam (Enron) | 97,10 | 97,50 | -0,40 |
| 5 | Movie review (IMDB) | 82,80 | 82,70 | +0,10 |
| 6 | Question type (TREC) | 91,80 | 92,60 | -0,80 |
| 7 | News topic (BBC) | 95,70 | 95,60 | +0,10 |
| 8 | Subjectivity | 94,50 | 95,20 | -0,70 |
| 9 | Business review (Yelp) | 91,00 | 91,10 | -0,10 |
| 10 | Banking intent (77) | 71,80 | 71,10 | +0,70 |
| 11 | Movie review (Rotten Tomatoes) | 82,80 | 83,70 | -0,90 |
| 12 | Product review (Amazon) | 91,10 | 91,10 | +0,00 |

Datos adicionales publicados en la model card: el checkpoint PyTorch obtiene 87,93 de precisión media con olvido exactamente 0 en 13 de 13 tareas (640 de 9.216 unidades por capa asignadas en total). El modo sin identidad de tarea (`gov_mask_tf5`, votación de tres reglas) alcanza 75,52 de precisión, 6,52 de olvido y 87,20 en la última tarea, con certificación (última tarea ≥ 85 y olvido ≤ 10); estas cifras de enrutamiento se midieron sobre el checkpoint, no sobre los ficheros GGUF. Solo se evaluó Q4_K_M sobre los test sets completos; Q8_0 y F16 se proporcionan sin evaluar. Una segunda comprobación, descargando el repositorio en un runtime TPU limpio, obtuvo 87,46 sobre 100 textos de test por tarea con Q4_K_M.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra verificada. El repositorio ocupa 24,7 GB e incluye tres cuantizaciones del backbone (F16, Q8_0, Q4_K_M) más adaptadores y cabezas; el tamaño de pesos por fichero no se detalla en la información proporcionada.
- GPU recomendadas: no disponible. El flujo documentado se ejecuta en TPU (Colab TPU v5e-1) con `gguf-tpu`, no en GPU.
- Compatibilidad con GPU de consumo: no disponible. La model card no documenta pruebas en GPU; el release hermano en GPU (`frankmorales2020/gov-mask-qwen3p5-4b-text13-gguf`) existe, pero sus requisitos no se detallan aquí.
- Opciones de despliegue: `gguf-tpu` sobre TPU (flujo verificado en la model card); cargadores GGUF estilo llama.cpp para el backbone y los adaptadores; herramientas PyTorch/PEFT para los adaptadores en `adapters/task_XX/` y `heads.pt`. No se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card no publica tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gov-mask-tpu-qwen3p5-4b-text13-gguf | Base 4B (no verificado) + adaptadores por tarea | No disponible | Clasificacion multitarea con backbone congelado y olvido cero | Apache 2.0 | Hugging Face, GGUF y PEFT |
| gov-mask-qwen3p5-4b-text13-gguf (release GPU) | Base 4B (no verificado) + adaptadores por tarea | No disponible | Mismo metodo, implementacion GPU | Apache 2.0 | Hugging Face, GGUF |
| Qwen/Qwen3.5-4B (modelo base) | 4B (segun ID) | No disponible | Modelo generativo generalista | No disponible en la informacion proporcionada | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no se establece comparación de rendimiento.

## Limitaciones y advertencias

- El sistema está diseñado para clasificación con identidad de tarea conocida o enrutada; no es un modelo de generación de texto libre y no debe usarse como sustituto de un LLM conversacional.
- Las cifras de enrutamiento sin identidad de tarea (75,52 de precisión, 6,52 de olvido) se midieron sobre el checkpoint PyTorch, no sobre los ficheros GGUF; el rendimiento real en GGUF para ese modo no está verificado.
- Solo Q4_K_M fue evaluado sobre los test sets completos; Q8_0 y F16 se distribuyen sin evaluación publicada.
- La tarea 3 (Emotion) obtiene 69,40 y la tarea 10 (Banking77) 71,80, notablemente por debajo del resto; conviene tratarlas con cautela en producción.
- La precisión de identificación de tarea en Q4_K_M varía hasta 0,90 puntos absolutos respecto al checkpoint; en tareas sensibles a ese margen debe validarse el adaptador concreto.
- El ejemplo de la model card usa `max_seq_len=256` y truncado a 128 tokens; el comportamiento con secuencias más largas no está documentado.
- Los idiomas soportados no están especificados; las 13 tareas son conjuntos de datos en inglés, por lo que el rendimiento en castellano no está verificado.
- El repositorio incluye tres cuantizaciones del backbone (24,7 GB en total); descargar solo los ficheros necesarios para evitar transferencias innecesarias.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B puede tener condiciones propias que deben revisarse antes de redistribuir.
- Existe un paper enviado a PNAS (2026-42695) en estado de revisión; los resultados deben considerarse preliminares hasta su publicación definitiva.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/frankmorales2020/gov-mask-tpu-qwen3p5-4b-text13-gguf
- Release GPU hermano: https://huggingface.co/frankmorales2020/gov-mask-qwen3p5-4b-text13-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper (Zenodo): https://zenodo.org/records/25210602
- Pipeline paper: https://doi.org/10.5281/zenodo.25094354
- Notebook TPU: https://github.com/frank-morales2020/AST/blob/main/tpu_hf_gguf.ipynb
- Herramienta de evaluacion GGUF en TPU: https://github.com/frank-morales2020/gguf-tpu
