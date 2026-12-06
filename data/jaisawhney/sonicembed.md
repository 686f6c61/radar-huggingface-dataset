# jaisawhney/SonicEmbed

## Resumen

SonicEmbed es un fine-tune de EmbeddingGemma 2 desarrollado por jaisawhney que proyecta texto y musica en un unico espacio de 768 dimensiones mediante un solo modelo, manteniendo ademas capacidad funcional para texto general. El modelo resuelve el problema de la recuperacion texto-a-audio musical (text-to-music retrieval) sin necesidad de desplegar un modelo acustico separado tipo CLAP: reutiliza la torre de texto de EmbeddingGemma 2 y anade procesamiento de audio, de modo que una misma infraestructura sirve para busqueda semantica de texto y de musica.

Con 576,6 millones de parametros, licencia Apache-2.0 y pesos en safetensors, el checkpoint resulta ligero para los estandares actuales y desplegable en GPU de consumo. Sobre el benchmark Song Describer supera a LAION-CLAP en recuperacion texto-a-musica (R@10 de 42,9 frente a 33,5 con tres clips de 10 segundos por pista), a costa de una perdida moderada en texto general (MTEB eng v2 de 65,77 frente a 68,46 del modelo base). Es relevante ahora porque demuestra que un modelo de embeddings de texto puede absorber audio musical con un fine-tune relativamente economico, simplificando arquitecturas de busqueda multimodal.

La limitacion principal es el idioma: el entrenamiento uso exclusivamente captions en ingles y otros idiomas no han sido evaluados. El checkpoint no incluye la torre de vision del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (EmbeddingGemma 2 fine-tuneado; torre de texto + procesamiento de audio, sin torre de vision) |
| Parametros totales | 576.613.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio truncado a los primeros 30 s por entrada) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizacion GGUF no confirmada) |
| Idiomas soportados | en (solo ingles; otros idiomas no evaluados) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria sentence-transformers) |
| Dimension del embedding | 768 |
| Tamano del repo | 4,6 GB |
| Modelo base | google/embeddinggemma-2 |

## Arquitectura y entrenamiento

SonicEmbed parte de EmbeddingGemma 2, un modelo de embeddings basado en transformer, y lo fine-tunea con la libreria Sentence Transformers para aceptar audio ademas de texto. El resultado es un unico modelo que produce embeddings de 768 dimensiones compartidos entre modalidades: el texto se codifica con la torre de texto del modelo base y el audio se procesa a 16 kHz, tomando solo los primeros 30 segundos de cada entrada. El checkpoint excluye la torre de vision del modelo base.

El entrenamiento uso 1.234.845 pares de caption y clip procedentes del dataset IAMD (Telecom-Paris/iamd_v0), excluyendo las grabaciones no comerciales, con MusicCaps aportando el 10 % de los pares. Para recuperar parte de la calidad en texto general, los pesos fine-tuneados se mezclaron con los originales en una proporcion del 85 % fine-tuneado, ratio elegido sobre un split de validacion. Se verifico con huellas de audio que ni IAMD ni MusicCaps contuvieran pistas de Song Describer, y las coincidencias se excluyeron del entrenamiento. No se documenta el uso de RLHF ni DPO; el ajuste es de tipo contrastivo para similitud de embeddings.

## Capacidades

- Generacion de embeddings de texto con prompts diferenciados: `prompt_name="query"` para consultas y `prompt_name="document"` para documentos indexados.
- Embeddings de audio musical a partir de arrays en memoria (obligatoriamente a 16 kHz) o de enlaces a ficheros `.mp3`, `.wav`, `.ogg`, `.flac` y `.aac`, que se descargan y tratan como audio.
- Recuperacion texto-a-musica (text-to-audio retrieval) en un espacio vectorial compartido.
- Recuperacion de texto general y similitud semantica de frases, heredadas del modelo base.
- Agregacion de pistas completas promediando tres clips de 10 segundos tomados al 25 %, 50 % y 75 % de la pista.
- Normalizacion de embeddings (`normalize_embeddings=True`) para similitud coseno.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de embeddings, no generativo.
- No soporta vision (torre de vision no incluida) ni audio fuera de musica en ingles.

## Casos de uso

- Busqueda texto-a-musica en catalogos: indexar las pistas de una biblioteca musical promediando tres clips de 10 segundos y responder consultas como "calm piano" con similitud coseno, usando un unico modelo para toda la plataforma.
- Motor de recomendacion musical por descripcion: generar embeddings de las descripciones de usuario y de las pistas para recuperar candidatos afinados al estilo descrito, con la ventaja de compartir espacio con embeddings de texto.
- Etiquetado y organizacion automatica de archivos de audio: recorrer un directorio de ficheros `.flac` o `.mp3`, calcular embeddings y agrupar por similitud para playlists o categorias tematicas.
- Busqueda unificada en plataformas de contenido: al mantener calidad razonable en texto general (MTEB eng v2 de 65,77), el mismo modelo puede indexar articulos, fichas y pistas de audio en un solo indice vectorial.
- Sincronizacion de letras o criticas con pistas: dado un texto descriptivo en ingles, recuperar la pista correspondiente en una base de datos de referencia, util en tareas de alineacion de metadatos.
- Prototipado rapido de recuperacion multimodal: al pesar 576 millones de parametros y caber en GPU de consumo, sirve para validar pipelines de busqueda audio-texto antes de invertir en infraestructura mayor.
- Investigacion en music information retrieval: benchmark reproducible con los scripts de `eval/` para comparar estrategias de agregacion de clips o de mezcla de pesos.

## Benchmarks y rendimiento

Song Describer (1.106 captions humanas sobre 706 pistas; cada caption se usa como consulta para recuperar su pista):

| Clips por pista | Modelo | R@1 | R@5 | R@10 | Rango mediano |
|---|---|---|---|---|---|
| Tres de 10 s | SonicEmbed | 10,9 | 29,2 | 42,9 | 14 |
| Tres de 10 s | CLAP music | 5,0 | 21,8 | 33,5 | 24 |
| Tres de 10 s | EmbeddingGemma 2 | 2,7 | 8,9 | 14,3 | 81 |
| Uno de 10 s | SonicEmbed | 10,0 | 26,9 | 37,6 | 19 |
| Uno de 10 s | CLAP music | 4,9 | 16,8 | 27,5 | 29 |
| Uno de 10 s | EmbeddingGemma 2 | 1,4 | 6,1 | 11,4 | 89 |

Texto general (MTEB eng v2, Mean(Task)):

| Modelo | Puntuacion |
|---|---|
| EmbeddingGemma 2 (segun su model card) | 68,46 |
| SonicEmbed (medido con `eval/mteb_tasks.py`) | 65,77 |

Las dos cifras de MTEB provienen de ejecuciones distintas con configuraciones posiblemente diferentes, por lo que la comparacion es orientativa. Los resultados de Song Describer pueden variar entre maquinas en decimas o hasta medio punto.

## Requisitos de hardware

- VRAM estimada: en fp32 los 576,6 millones de parametros ocupan aproximadamente 2,3 GB; en fp16/bf16 alrededor de 1,2 GB. El repo completo pesa 4,6 GB.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son suficientes con holgura.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 4-6 GB de VRAM.
- Opciones de despliegue: sentence-transformers (via principal y documentada), con posibilidad de exportar a otros runtimes de embeddings; vLLM, llama.cpp, Ollama y TGI no estan documentados para este checkpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada. La carga requiere Pillow y torchvision aunque no se usen imagenes, porque el procesador del modelo base construye sus partes de imagen y video al inicializarse.
- Nota operativa: el audio en memoria debe estar ya remuestreado a 16 kHz; el campo `sampling_rate` se ignora.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Song Describer R@10 (3 clips) | MTEB eng v2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SonicEmbed | 576,6 M | primeros 30 s por entrada | 42,9 | 65,77 | Apache-2.0 | Hugging Face |
| LAION-CLAP (music) | no disponible | no disponible | 33,5 | no aplica (solo audio-texto) | no disponible en la informacion | GitHub / pesos publicos |
| EmbeddingGemma 2 | no disponible | no soporta audio | 14,3 | 68,46 | no disponible en la informacion | Hugging Face |

SonicEmbed combina en un solo modelo lo que en el caso de CLAP requiere un modelo exclusivamente audio-texto, a cambio de una perdida de unos 2,7 puntos en MTEB frente a EmbeddingGemma 2. La ventaja frente a CLAP en recuperacion musical es de 9,4 puntos de R@10 con tres clips.

## Limitaciones y advertencias

- Entrenado solo con captions en ingles; el rendimiento en otros idiomas no esta evaluado y previsiblemente sera deficiente.
- Perdida de calidad en texto general respecto al modelo base (65,77 frente a 68,46 en MTEB eng v2), con la salvedad de que las cifras provienen de ejecuciones distintas.
- Solo se procesan los primeros 30 segundos de audio; las pistas largas requieren promediar clips manualmente, lo que anade coste y complejidad.
- El audio en memoria debe estar a 16 kHz; pasar otra frecuencia sin remuestrear produce embeddings incorrectos sin aviso.
- No incluye torre de vision: no puede procesar imagenes pese a heredar el procesador del modelo base.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de recuperaciones irrelevantes cuando la consulta cae fuera del dominio musical o del idioma de entrenamiento.
- Sesgos conocidos: no documentados en la model card; al derivar de EmbeddingGemma 2 y de datasets musicales (IAMD, MusicCaps) puede heredar sesgos de representacion de generos y artistas.
- Uso comercial permitido por Apache-2.0, pero las grabaciones de entrenamiento que requieren atribucion estan listadas en `CREDITS.csv`; conviene revisarlas antes de redistribuir derivados.
- Modelo con muy poca adopcion (87 descargas, 0 likes en el momento de la consulta), sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jaisawhney/SonicEmbed
- Modelo base EmbeddingGemma 2: https://huggingface.co/google/embeddinggemma-2
- Dataset IAMD: https://huggingface.co/datasets/Telecom-Paris/iamd_v0
- Dataset MusicCaps: https://huggingface.co/datasets/google/MusicCaps
- Song Describer dataset: https://github.com/mulab-mir/song-describer-dataset
- LAION-CLAP: https://github.com/LAION-AI/CLAP
- MTEB: https://github.com/embeddings-benchmark/mteb
- Creditos de grabaciones (CREDITS.csv): https://huggingface.co/jaisawhney/SonicEmbed/blob/main/CREDITS.csv
- Lista de solapamiento con Song Describer (eval/song_describer_overlap.csv): https://huggingface.co/jaisawhney/SonicEmbed/blob/main/eval/song_describer_overlap.csv
