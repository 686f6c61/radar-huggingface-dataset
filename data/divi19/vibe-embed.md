# Divi19/vibe-embed

## Resumen
vibe-embed v1.3 es un sistema de recuperación texto-audio y audio-a-audio desarrollado por el usuario Divi19. Su objetivo es buscar música por descripción semántica ("rainy Sunday coffee shop", "upbeat but melancholic, no vocals") o por similitud sonora: tanto las canciones como las etiquetas de texto se proyectan a un mismo espacio vectorial de 512 dimensiones, de modo que puedas buscar en una biblioteca musical por texto o encontrar temas con un "vibe" similar a otro.

El sistema combina dos piezas: un codificador de audio EfficientAT mn20_as (35 MB en 8 bits) que corre en CPU, y un codificador de texto basado en Qwen3-Embedding-0.6B con una capa adicional entrenada (664 MB en 8 bits). El conjunto se distribuye en formato ONNX, bajo licencia Apache-2.0, entrenado solo con música CC0, CC BY y de dominio público. Su relevancia actual radica en que permite búsqueda semántica musical autoalojada en hardware muy modesto, incluyendo Raspberry Pi, y desde la versión 1.3 añade soporte para 8 idiomas (inglés, español, alemán, francés, portugués brasileño, japonés, malayo e indonesio).

La versión 1.3 amplía el codificador de texto entrenándolo con 98.548 búsquedas nuevas y traducciones, reduciendo el tamaño del fichero de búsqueda en 8 bits de 818 MB a 664 MB sin requerir reindexado del audio, ya que el codificador de audio no cambió respecto a v1.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual encoder (EfficientAT mn20_as para audio + Qwen3-Embedding-0.6B con capa entrenada para texto), proyección a espacio vectorial compartido de 512 dimensiones |
| Parametros totales | Audio: EfficientAT mn20_as (35 MB en 8 bits / 72 MB full precision); Texto: Qwen3-Embedding-0.6B + capa entrenada (664 MB en 8 bits / 2396 MB full precision) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Audio: ventanas de 10 s (32 kHz mono, ventana mínima final de 2 s); Texto: máximo 256 tokens |
| Tipos de cuantizacion | int8 (8 bits) y full precision (float32/float16 según fichero) |
| Idiomas soportados | Inglés, español, alemán, francés, portugués brasileño, japonés, malayo e indonesio |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (ficheros `.onnx` con datos `.data` externos), tokenizer separado |
| Repo | 6.4 GB |
| Pipeline | feature-extraction |
| Librería | onnx (onnxruntime >= 1.28 para el fichero de búsqueda en 8 bits) |

## Arquitectura y entrenamiento
El modelo es un sistema dual encoder: el componente de audio es EfficientAT mn20_as, un codificador ligero optimizado para CPU que procesa audio a 32 kHz mono en ventanas de 10 segundos (conservando ventanas finales de al menos 2 s), promedia los vectores de ventana y los normaliza. El componente de texto se basa en Qwen3-Embedding-0.6B quantizado, con una capa adicional entrenada que lo alinea con el espacio vectorial del codificador de audio (512 dimensiones). El texto de búsqueda recibe un prompt de instrucción definido en `config.json`, con padding a la izquierda y un máximo de 256 tokens.

El entrenamiento se realizó exclusivamente sobre música CC0, CC BY y de dominio público, con cada canción acreditada en `CREDITS.csv`. En v1.3 el codificador de texto se reentrenó con 98.548 búsquedas y traducciones adicionales, incorporando malayo e indonesio. No se menciona uso de RLHF o DPO en la información disponible. El codificador de audio no se modificó respecto a v1.2, por lo que las canciones ya indexadas conservan sus vectores.

## Capacidades
- Generación de embeddings de audio: codifica pistas musicales en vectores de 512 dimensiones normalizados.
- Generación de embeddings de texto: codifica descripciones musicales ("rainy Sunday coffee shop") en el mismo espacio vectorial de 512 dimensiones.
- Búsqueda texto-a-audio: recupera canciones por descripción semántica con similitud coseno.
- Búsqueda audio-a-audio: encuentra canciones con un "vibe" similar a otra canción.
- Multilingüe en 8 idiomas para la parte de texto (inglés, español, alemán, francés, portugués brasileño, japonés, malayo, indonesio).
- Ejecución en CPU, incluyendo hardware de bajo consumo como Raspberry Pi.
- Distribución en ONNX con ficheros de paridad (`parity.json`) para validación de la carga.
- Integración lista para el plugin Vibe Search de AudioMuse-AI (autoalojado).
- No es un modelo generativo: no produce texto ni música, solo representaciones vectoriales.

## Casos de uso
- Búsqueda semántica en bibliotecas musicales personales: indexar una colección de canciones con el codificador de audio (35 MB en 8 bits) y recuperar pistas mediante descripciones de texto o mediante otra canción como consulta, usando similitud coseno sobre 512 dimensiones.
- Recomendación musical por "vibe" en apps de streaming o radios: dado un tema de referencia, recuperar temas con vectores cercanos en el espacio compartido, sin depender de metadatos curados.
- Análisis autoalojado de bibliotecas en AudioMuse-AI: instalar el plugin Vibe Search (versión 0.2.0) que indexa la biblioteca en la máquina del usuario y añade búsqueda por texto y por sonido.
- Despliegue en dispositivos de bajo consumo (Raspberry Pi): el codificador de audio en 8 bits ocupa 35 MB y corre en CPU, lo que permite búsqueda semántica musical embebida sin GPU.
- Organización y etiquetado de colecciones musicales: agrupar pistas por clusters en el espacio de 512 dimensiones para generar etiquetas descriptivas o playlists temáticas.
- Búsqueda multilingüe: consultas en inglés, español, alemán, francés, portugués brasileño, japonés, malayo o indonesio recuperan la misma biblioteca con un promedio de IncompeBench de 68.9 (test) en esos 5 idiomas adicionales.
- Prototipado de sistemas de recuperación multimodal en investigación: usar el par de encoders ONNX junto con `parity.json` para validar reproducibilidad en pipelines de evaluación (evaluado con VibeBench, IncompeBench y Song Describer).

## Benchmarks y rendimiento
Mediciones del autor sobre IncompeBench (500 búsquedas escritas sobre 1.574 canciones con licencias permisivas, nDCG@10 × 100) y Song Describer (una descripción por grabación, recall@10):

| Modelo | Tamaño | Licencia | IncompeBench lenient | IncompeBench strict | Song Describer R@10 |
|---|---|---|---|---|---|
| vibe-embed v1.3, ficheros 8-bit (este repo) | 35 MB audio + 664 MB búsqueda | Apache-2.0 | 72.1 | 62.4 | 47.5 |
| vibe-embed v1.2, ficheros 8-bit | 35 MB audio + 818 MB búsqueda | Apache-2.0 | 71.8 | 62.0 | 47.1 |
| vibe-embed v1.2, full precision | 72 MB + 2396 MB | Apache-2.0 | 72.0 | 62.2 | 47.1 |

Comparativa v1.2 vs v1.3 (mismo código, 8-bit):

| Métrica | v1.2 | v1.3 |
|---|---|---|
| IncompeBench lenient (all / test) | 71.8 / 72.7 | 72.1 / 72.8 |
| IncompeBench strict (all / test) | 62.0 / 63.2 | 62.4 / 63.4 |
| Song Describer R@10 (all / test) | 47.6 / 45.3 | 47.6 / 45.1 |
| VibeBench nDCG@10 rescaled (all / test) | 0.732 / 0.717 | 0.734 / 0.719 |
| IncompeBench 5 idiomas extra, test (media) | 68.6 | 68.9 |
| Fichero de búsqueda (8-bit) | 818 MB | 664 MB |
| Una búsqueda, 4 hilos de AMD EPYC 7B12 (Colab) | 221 ms | 219 ms |

Nota: la tabla de resultados principales mide Song Describer con el codificador de audio en full precision, por lo que sus cifras varían ligeramente respecto a la tabla de versiones. El modelo maestro (`vibe-embed-teacher`, 2 × 7B: LCO-Omni-7B + LoRA con e5-omni-7B) es la referencia de destilación; sus números concretos no aparecen completos en la información disponible.

## Requisitos de hardware
- VRAM estimada: no requiere GPU; el sistema está pensado para inferencia en CPU con ficheros ONNX int8 (35 MB + 664 MB).
- GPU recomendadas: no se especifican; el modelo es apto para CPU. La versión teacher (2 × 7B) sí requiere GPUs grandes.
- Cabe en hardware de consumo: sí, incluso en Raspberry Pi (declarado en las etiquetas del repo).
- Opciones de despliegue: onnxruntime (>= 1.28 para el fichero de búsqueda int8), integración vía plugin Vibe Search de AudioMuse-AI, o carga directa en Python con `huggingface_hub.snapshot_download` y el loader del plugin (`vibemodel.VibeModel`).
- Latencia: una búsqueda tarda 219 ms con 4 hilos de un AMD EPYC 7B12 en Colab (v1.3, 8-bit).
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tamaño | Licencia | Contexto | Rendimiento / notas | Disponibilidad |
|---|---|---|---|---|---|
| vibe-embed v1.3 (este) | 35 MB audio + 664 MB búsqueda (8-bit) | Apache-2.0 | Audio 10 s ventanas; texto 256 tokens | IncompeBench strict 62.4; Song Describer R@10 47.5 | Hugging Face (ONNX) |
| vibe-embed v1.2 | 35 MB + 818 MB (8-bit) | Apache-2.0 | igual | IncompeBench strict 62.0; R@10 47.1 | Hugging Face (revisión v1.2) |
| vibe-embed-teacher | 2 × 7B | no disponible en la información | no disponible | Modelo maestro de destilación (LCO-Omni-7B + LoRA con e5-omni-7B) | Hugging Face |
| Qwen3-Embedding-0.6B (base textual) | 0.6B | no disponible en la información | no disponible | Solo texto; sin capacidad de audio | Hugging Face |

Observación: los benchmarks del teacher y de modelos alternativos de recuperación audio-texto no están completos en la información proporcionada; la comparación cuantitativa solo es posible con las versiones v1.2 y v1.3 del propio vibe-embed.

## Limitaciones y advertencias
- Sesgos: el entrenamiento se limita a música CC0, CC BY y de dominio público, lo que puede sesgar la representación hacia géneros y orígenes sobre-representados en esas colecciones.
- Riesgo de alucinación: no aplica directamente (no es generativo), pero las recuperaciones por texto pueden devolver resultados falsamente relevantes cuando la consulta no tiene correspondencia clara en la biblioteca; la métrica strict de IncompeBench baja ~10 puntos respecto a lenient (62.4 vs 72.1).
- Limitaciones de contexto: el audio se procesa en ventanas de 10 s (mínimo 2 s la última) y se promedian; canciones con cambios estructurales fuertes pueden perder matices. En texto, máximo 256 tokens con padding a la izquierda.
- Idiomas: aunque soporta 8 idiomas, los datos son traducciones de textos de entrenamiento; el rendimiento en idiomas distintos del inglés es inferior (68.9 de media en 5 idiomas extra frente a ~72.8 en test global).
- Compatibilidad: onnxruntime >= 1.28 es obligatorio para el fichero de búsqueda int8. Los ficheros en raíz del repo corresponden a v1.2; v1.3 se encuentra en `v1.3/`. Actualizar de plugin 0.1.0 a 0.2.0 no requiere reindexado, pero cambiar de codificador de audio sí.
- Licencia: Apache-2.0 permite uso comercial, pero los datos de entrenamiento (CC0, CC BY, dominio público) imponen atribución en el caso de las obras CC BY; consultar `CREDITS.csv`.
- Ecosistema pequeño: el repo tiene 195 descargas y 1 like en el momento de la consulta, con autor único; sin garantías de mantenimiento continuo.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/Divi19/vibe-embed
- Demo (Space): https://huggingface.co/spaces/Divi19/vibe-search
- Dataset de benchmark VibeBench: https://huggingface.co/datasets/Divi19/vibebench
- Modelo teacher: https://huggingface.co/Divi19/vibe-embed-teacher
- Modelo base textual: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Plugin AudioMuse-AI (manifest): https://huggingface.co/Divi19/vibe-embed/resolve/main/plugin/manifest.json
- Artículo arXiv referenciado: arxiv:2502.10362
