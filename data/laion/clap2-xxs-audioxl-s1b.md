# laion/clap2-xxs-audioxl-s1B

## Resumen

CLAP2-XXS es un modelo contrastivo audio-texto desarrollado por LAION, la variante mas pequena de la familia CLAP2 (cinco modelos de 27M a 340M parametros). Proyecta clips de audio y descripciones en ingles a un espacio de embeddings compartido, lo que permite clasificacion de audio zero-shot, recuperacion audio-texto y extraccion de embeddings de audio para clasificadores posteriores. Se entrena desde cero sobre LAION-Audio-XL, un corpus de 366M de pares audio-texto.

La arquitectura combina una torre de audio y una torre de texto. La torre de audio es un vision transformer NaFlex que opera sobre parches de log-mel, lo que permite aceptar audio de cualquier duracion sin recorte ni padding a una longitud fija. La torre de texto es un transformer con tokenizador BPE estilo GPT-2 de 256 tokens de contexto, solo para ingles. El modelo completo suma 27.293.040 parametros y se distribuye en formato safetensors bajo licencia Apache 2.0.

Es relevante por su tamano reducido (repo de 0,3 GB) y su licencia permisiva, que lo hacen apto para despliegue en entornos con recursos limitados y para tareas de curaduria de datos a gran escala, donde se necesita filtrar o rankear audio por consultas de texto sin depender de modelos grandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Contrastiva audio-texto: vision transformer NaFlex sobre parches de log-mel (torre de audio) + transformer de texto BPE estilo GPT-2 |
| Parametros totales | 27.293.040 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Audio: sin limite fijo, entrenado hasta 30 s; texto: 256 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors, inferencia en float32) |
| Idiomas soportados | Ingles (texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato OpenCLIP y Transformers) |

## Arquitectura y entrenamiento

El modelo sigue un esquema contrastivo de dos torres. La torre de audio procesa un espectrograma log-mel de 128 bins (50 Hz a 16 kHz, hop de 320 muestras) cortado en parches no solapados de 16x16, lo que produce 50 tokens por segundo de audio. Al ser un vision transformer NaFlex, acepta clips de cualquier duracion y devuelve un unico embedding por clip. La torre de texto es un transformer con tokenizador BPE estilo GPT-2 y 256 tokens de contexto, entrenado solo con texto en ingles.

El entrenamiento se realizo desde cero sobre LAION-Audio-XL (366M de pares audio-texto) durante 1.024M de muestras vistas, con schedule de learning rate WSD y checkpoint final. Los clips de entrenamiento se agruparon en buckets de longitud de 6,9, 9,0, 13,0, 22,6 y 30,1 segundos. Se uso autocast en bf16 durante el entrenamiento, aunque la inferencia publicada opera en float32. El coste computacional crece de forma cuadratica con la longitud del audio debido a la atencion completa.

## Capacidades

- Clasificacion de audio zero-shot mediante comparacion de embeddings de audio con embeddings de texto.
- Recuperacion audio-texto (audio-text retrieval) en ambos sentidos.
- Extraccion de embeddings de audio y de texto normalizados para clasificadores posteriores.
- Procesamiento de audio de cualquier frecuencia de muestreo y numero de canales (se promedia a mono y se remuestrea a 32 kHz).
- Procesamiento de clips de cualquier duracion, aunque el rendimiento solo esta evaluado hasta 30 s.
- Curaduria de datos: filtrado y ranking de audio por consultas de texto.
- Soporte de batch con padding enmascarado (patch_valid) que preserva los embeddings individuales.
- No soporta tool calling, agentes ni generacion de texto: es un modelo de embeddings, no generativo.
- Capacidad multilingue limitada al ingles en la torre de texto.

## Casos de uso

- Etiquetado de audio zero-shot: dado un catalogo de clases descritas con frases completas, el modelo puntua cada clip contra cada clase sin entrenamiento adicional, util para organizar archivos de sonido o musicotecas.
- Curaduria de datasets de audio: filtrar y rankear millones de clips por consultas de texto para construir corpus de entrenamiento o eliminar contenido no deseado.
- Recuperacion audio-texto en buscadores: indexar embeddings de audio y permitir busquedas por descripcion textual, o al reves, buscar el audio que corresponde a una frase.
- Clasificacion de eventos sonoros en produccion: usar los embeddings como entrada a un clasificador ligero entrenado con pocas muestras, aprovechando el tamano reducido del modelo.
- Monitorizacion de entornos: detectar eventos acusticos concretos (cristales rotos, ladridos, aplausos) en flujos de audio segmentados en ventanas de hasta 30 s.
- Moderacion y analisis de contenido multimedia: puntuar automaticamente clips frente a categorias de interes para priorizar revision humana.
- Prototipado rapido en entornos con recursos limitados: el modelo cabe en memoria de CPU y permite iterar sobre pipelines de audio sin GPU dedicada.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes, mayor es mejor):

| Modelo | Parametros | MAEB-30 | HEAR-17 | MSEB |
|---|---|---|---|---|
| CLAP2-L | 340,1M | 53,6 | 81,9 | 30,3 |
| CLAP2-M | 152,8M | 52,3 | 81,4 | 29,4 |
| CLAP2-S | 103,9M | 51,8 | 81,8 | 29,8 |
| CLAP2-XS | 48,3M | 49,1 | 80,6 | 27,6 |
| CLAP2-XXS (este modelo) | 27,3M | 46,2 | 79,1 | 28,0 |

MAEB-30 es la media sobre 30 tareas del Massive Audio Embedding Benchmark (voz, musica y sonido; clasificacion, zero-shot, pair classification, clustering y retrieval). HEAR-17 es la media sobre 17 tareas HEAR (todas excepto Beehive y Maestro 5h). MSEB es la media sobre 62 puntuaciones MSEB en ingles. Los benchmarks usan solo los primeros 30 s de cada clip.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 para los 27,3M de parametros; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050 en adelante); tambien funciona en CPU para lotes pequenos.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e integradas.
- Opciones de despliegue: libreria `open_clip_torch` (>= 4.2.1) para inferencia nativa; el modelo tambien se ofrece en formato Transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El coste crece de forma cuadratica con la duracion del audio por la atencion completa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | MAEB-30 | HEAR-17 | Licencia |
|---|---|---|---|---|---|
| CLAP2-XXS | 27,3M | sin limite fijo, evaluado a 30 s | 46,2 | 79,1 | Apache 2.0 |
| CLAP2-XS | 48,3M | sin limite fijo, evaluado a 30 s | 49,1 | 80,6 | Apache 2.0 |
| CLAP2-S | 103,9M | sin limite fijo, evaluado a 30 s | 51,8 | 81,8 | Apache 2.0 |
| CLAP2-M | 152,8M | sin limite fijo, evaluado a 30 s | 52,3 | 81,4 | Apache 2.0 |

La comparativa con modelos de otros autores (por ejemplo, CLAP original de LAION o modelos de audio-texto de terceros) no esta disponible en la informacion proporcionada; el paper referencia comparaciones adicionales.

## Limitaciones y advertencias

- Solo procesa texto en ingles; no hay soporte multilingue en la torre de texto.
- El tokenizador es sensible a mayusculas: el texto todo en mayusculas se tokeniza en piezas raras y puntua peor. Se recomienda pasar a minusculas textos todo en mayusculas de al menos tres palabras.
- El rendimiento solo esta evaluado hasta 30 s por clip; con clips mas largos el comportamiento no esta validado y el coste crece de forma cuadratica.
- Al ser la variante mas pequena, obtiene las puntuaciones mas bajas de la familia (MAEB-30 de 46,2 frente a 53,6 del modelo L).
- No es un modelo generativo: no produce texto, etiquetas ni explicaciones; solo embeddings y puntuaciones de similitud.
- Riesgo de alucinacion no aplica en el sentido generativo, pero las puntuaciones de similitud pueden ser poco fiables en clases ambiguas o con descripciones pobres; se recomienda usar varias frases por clase y restar la media por clase antes de tomar la decision.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del corpus LAION-Audio-XL para usos derivados.
- En produccion conviene segmentar grabaciones largas en ventanas de hasta 30 s y agregar los embeddings por media o comparacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/laion/clap2-xxs-audioxl-s1B
- Paper: https://arxiv.org/abs/2611.11592
- Codigo: https://github.com/LAION-AI/clap2
- Pagina del proyecto: https://projects.laion.ai/clap2/
- Demo: https://huggingface.co/spaces/Spatenfe/LAION-Audio-XL_Demo
- Modelo L: https://huggingface.co/laion/clap2-large-audioxl-s1B
- Modelo M: https://huggingface.co/laion/clap2-medium-audioxl-s1B
- Modelo S: https://huggingface.co/laion/clap2-small-audioxl-s1B
- Modelo XS: https://huggingface.co/laion/clap2-xs-audioxl-s1B
