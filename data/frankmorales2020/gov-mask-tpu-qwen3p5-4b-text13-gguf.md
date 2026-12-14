# frankmorales2020/gov-mask-tpu-qwen3p5-4b-text13-gguf

## Resumen

`gov-mask-tpu-qwen3p5-4b-text13-gguf` es un artefacto de investigación publicado por el usuario frankmorales2020 que empaqueta un Qwen3.5-4B congelado junto con 13 adaptadores de clasificación de texto, uno por tarea, entrenados de forma secuencial sobre una Cloud TPU v5e-1 (Google TorchTPU). El objetivo del autor es demostrar aprendizaje continuo sin olvido catastrófico: tras aprender 13 tareas de clasificación una detrás de otra, el método reporta un olvido de exactamente 0 en las 13 tareas cuando la tarea es conocida, y un enrutamiento sin identificador de tarea certificado (última tarea 87,20 y olvido 6,52).

El repositorio no contiene un modelo de chat ni un modelo de generación: es un conjunto de pesos GGUF (base F16, Q8_0 y Q4_K_M), adaptadores por tarea en formato GGUF, cabezas lineales en `heads.pt` y un `manifest.json` con nombres, clases y tamaños. La evaluación publicada se limita al clasificador Q4_K_M sobre 13 conjuntos de test, con una precisión media de 87,86 frente a 87,93 del checkpoint PyTorch original.

Su relevancia es metodológica más que práctica: sirve como referencia reproducible de un pipeline completo (entrenamiento en TPU, conversión a GGUF y evaluación con `gguf-tpu`) y como evidencia de que los adaptadores por tarea pueden transportarse a GGUF con una degradación media de 0,07 puntos. El tamaño del repositorio (24,7 GB) y la ausencia de licencia explícita son factores a tener en cuenta antes de reutilizarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3.5-4B congelado) con adaptadores por tarea y cabezas lineales de clasificación |
| Parametros totales | No disponible (el recuento de parámetros del repositorio no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens en el ejemplo de uso (`max_seq_len=256`); longitud nativa del modelo base no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M (base); adaptadores en F32 (`task_XX-f32.gguf`) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | GGUF (base y adaptadores), `heads.pt` (PyTorch) y `manifest.json` |

## Arquitectura y entrenamiento

El modelo parte de un Qwen3.5-4B congelado y no entrena LoRA: el autor indica explícitamente que el método no usa entrenamiento LoRA y que el formato de adaptador es únicamente el mecanismo que emplean los cargadores estilo llama.cpp para leer los cambios por tarea. Cada adaptador `task_00` a `task_12` transporta las unidades propiedad de las tareas 0..t, de modo que cargar el adaptador t reproduce el modelo tras la tarea t. Los presupuestos por capa van de 16 a 256 unidades, con 640 de 9.216 unidades por capa en total.

El entrenamiento se realizó en una Colab TPU v5e-1 con Google TorchTPU, con una única semilla (125). Las 13 tareas son de clasificación de texto: temas de noticias (AG News, BBC), sentimiento (SST-2), temas de Wikipedia (DBpedia-14), emoción (6 clases), spam (Enron), reseñas de películas (IMDB, Rotten Tomatoes), tipo de pregunta (TREC), subjetividad, reseñas de negocios (Yelp), intención bancaria (77 clases) y reseñas de productos (Amazon). No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificación de texto en 13 tareas concretas mediante adaptador y cabeza lineal específicos por tarea.
- Enrutamiento sin identificador de tarea mediante las reglas `gov_mask_tf5` (voto de tres reglas), con métricas certificadas en el checkpoint.
- Aprendizaje continuo secuencial con olvido nulo cuando la tarea es conocida (0 en 13 de 13 tareas según el autor).
- Extracción de representaciones: el ejemplo de uso combina la media de los embeddings y el último token (`E.mean(0)` concatenado con `E[-1]`) como entrada a la cabeza lineal.
- Ejecución en TPU mediante la librería `gguf-tpu` y en cargadores estilo llama.cpp para los ficheros GGUF.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo thinking en la información disponible.

## Casos de uso

- Clasificación de temas de noticias: cargando el adaptador `task_00` (AG News) o `task_07` (BBC) y la cabeza correspondiente se obtiene un clasificador de tema con precisión de 88,00 y 95,70 respectivamente en Q4_K_M, adecuado para triaje de contenidos en un pipeline de ingesta.
- Análisis de sentimiento en reseñas: los adaptadores `task_01` (SST-2, 89,70), `task_05` (IMDB, 82,80) y `task_11` (Rotten Tomatoes, 82,80) permiten montar un clasificador de polaridad para moderación o análisis de opinión.
- Detección de spam: el adaptador `task_04` (Enron) alcanza 97,10 en Q4_K_M, lo que lo hace utilizable como filtro de correo no deseado en un entorno controlado.
- Enrutamiento de intenciones bancarias: `task_10` cubre 77 clases de intención con 71,80 de precisión, un punto de partida para clasificación de consultas en atención al cliente, aunque requiere validación adicional por el número de clases.
- Investigación en aprendizaje continuo: el repositorio permite reproducir el experimento de 13 tareas secuenciales y comparar el comportamiento de los adaptadores GGUF frente al checkpoint PyTorch (diferencia media de -0,07).
- Evaluación de cuantización en TPU: los ficheros F16, Q8_0 y Q4_K_M permiten medir el impacto de la cuantización en un clasificador, aunque solo Q4_K_M está evaluado en la documentación.
- Clasificación de reseñas de productos y negocios: `task_09` (Yelp, 91,00) y `task_12` (Amazon, 91,10) sirven para categorizar opiniones en catálogos comerciales.

## Benchmarks y rendimiento

Precisión de task-ID del GGUF Q4_K_M medida en TPU frente al checkpoint PyTorch (semilla 125, conjuntos de test):

| Base | Media task-ID ACC (13 tareas) | Checkpoint TPU | Diferencia media | Diferencia absoluta máxima |
|---|---|---|---|---|
| Q4_K_M | 87,86 | 87,93 | -0,07 | 0,90 |

| # | Tarea | GGUF Q4_K_M | Checkpoint | Diferencia |
|---|---|---|---|---|
| 0 | Tema de noticias (AG News) | 88,00 | 88,10 | -0,10 |
| 1 | Sentimiento (SST-2) | 89,70 | 89,30 | +0,40 |
| 2 | Tema de Wikipedia (DBpedia-14) | 96,50 | 96,50 | +0,00 |
| 3 | Emoción (6 clases) | 69,40 | 68,60 | +0,80 |
| 4 | Spam (Enron) | 97,10 | 97,50 | -0,40 |
| 5 | Reseña de película (IMDB) | 82,80 | 82,70 | +0,10 |
| 6 | Tipo de pregunta (TREC) | 91,80 | 92,60 | -0,80 |
| 7 | Tema de noticias (BBC) | 95,70 | 95,60 | +0,10 |
| 8 | Subjetividad | 94,50 | 95,20 | -0,70 |
| 9 | Reseña de negocio (Yelp) | 91,00 | 91,10 | -0,10 |
| 10 | Intención bancaria (77 clases) | 71,80 | 71,10 | +0,70 |
| 11 | Reseña de película (Rotten Tomatoes) | 82,80 | 83,70 | -0,90 |
| 12 | Reseña de producto (Amazon) | 91,10 | 91,10 | +0,00 |

Métricas adicionales reportadas por el autor:

| Metrica | Valor |
|---|---|
| Checkpoint PyTorch, media task-ID ACC | 87,93 |
| Olvido (checkpoint, 13 tareas) | 0 en 13 de 13 tareas |
| Enrutamiento sin tarea (`gov_mask_tf5`, voto de tres reglas) | ACC 75,52, FGT 6,52, última tarea 87,20, certificado |
| Evaluación de Q8_0 y F16 en GGUF | No realizada |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; el repositorio ocupa 24,7 GB e incluye base en tres cuantizaciones más 13 adaptadores en F32 y `heads.pt`, por lo que el espacio en disco no equivale al consumo en memoria de una ejecución concreta.
- GPU recomendadas: no disponibles. El autor entrenó y evaluó en una Cloud TPU v5e-1 (Google TorchTPU) con la librería `gguf-tpu`.
- Compatibilidad con GPU de consumo: no documentada; los ficheros GGUF son legibles por cargadores estilo llama.cpp, pero no se publican requisitos de VRAM ni pruebas en RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: `gguf-tpu` (TPU) y cargadores estilo llama.cpp para los GGUF; no se documentan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gov-mask-tpu-qwen3p5-4b-text13-gguf | No disponible (base Qwen3.5-4B) | 256 en el ejemplo de uso | 87,86 media task-ID ACC en 13 tareas (Q4_K_M) | No disponible | Hugging Face, 0 descargas, 0 likes |
| gov-mask-qwen3p5-4b-text13-gguf (versión GPU del mismo autor) | No disponible | No disponible | Resultados multi-semilla en el manuscrito; no detallados | No disponible | Hugging Face (referenciado en la model card) |
| Qwen/Qwen3.5-4B (modelo base) | 4B (según nombre) | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos suficientes para comparar con alternativas de clasificación de texto de la misma categoría.

## Limitaciones y advertencias

- La precisión de task-ID exige conocer la tarea: sin identificador hay que aplicar las reglas de enrutamiento `gov_mask_tf5`, cuyas métricas (ACC 75,52, FGT 6,52) son sensiblemente inferiores y se midieron en el checkpoint, no en los GGUF.
- Solo se evaluó el fichero Q4_K_M; Q8_0 y F16 se proporcionan sin resultados.
- Resultados con una única semilla (125); los resultados multi-semilla en GPU están en un manuscrito enviado (PNAS 2026-42695) y no se detallan en la información disponible.
- El repositorio no declara licencia, lo que impide asumir derechos de uso comercial o redistribución.
- No se declaran idiomas soportados; las tareas de evaluación son en inglés.
- La tarea 3 (emoción, 69,40) y la tarea 10 (intención bancaria con 77 clases, 71,80) presentan precisiones bajas para producción.
- El ejemplo de uso limita la secuencia a 256 tokens y a 128 tokens de entrada, lo que restringe textos largos.
- No es un modelo generativo: no debe esperarse diálogo, razonamiento ni tool calling.
- El modelo base se describe como congelado; los cambios residen en adaptadores y cabezas, por lo que un uso incorrecto del adaptador o de la cabeza produce predicciones sin sentido.
- El tamaño del repositorio (24,7 GB) y la ausencia de verificación del recuento de parámetros complican la planificación de recursos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/frankmorales2020/gov-mask-tpu-qwen3p5-4b-text13-gguf
- Versión GPU del mismo autor: `frankmorales2020/gov-mask-qwen3p5-4b-text13-gguf` (referenciada en la model card)
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Librería gguf-tpu: https://github.com/frank-morales2020/gguf-tpu
- Notebook del pipeline completo en TPU: https://github.com/frank-morales2020/AST/blob/main/tpu_hf_gguf.ipynb
