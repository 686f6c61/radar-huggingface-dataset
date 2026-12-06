# masahiroid/clap-htsat-fused-coreai

## Resumen

`masahiroid/clap-htsat-fused-coreai` es una conversion de formato del checkpoint CLAP (Contrastive Language-Audio Pretraining) original de LAION, `laion/clap-htsat-fused`, al runtime Apple Core AI en formato `*.aimodel` con precision F32. No introduce nuevos pesos ni fine-tuning: es una reexportacion fiel del modelo base, revisión `365dea6ef167def6676140ed93bbc43f84dabb28`, orientada a ejecucion en Apple Silicon mediante `coreai-core`. El objetivo es permitir inferencia nativa de CLAP en macOS sin depender de PyTorch en tiempo de ejecucion, manteniendo la paridad numerica con el modelo original.

El modelo conserva la arquitectura completa de CLAP: torre de texto, torre de audio (HTSAT), ambas cabezas de proyeccion, las rutas de audio corto (sin fusion) y largo (con fusion), y las escalas logit entrenadas. Produce embeddings L2-normalizados en un espacio compartido de 512 dimensiones, lo que permite calcular similitud coseno entre texto y audio. Es relevante para desarrolladores que quieran integrar busqueda o clasificacion audio-texto en aplicaciones macOS nativas con Core AI.

La validacion reportada por el autor frente al checkpoint PyTorch original muestra una diferencia absoluta maxima de 1.1324883e-06 y una similitud coseno minima de 0.99999999998, lo que confirma la fidelidad de la conversion. El repositorio ocupa 0.7 GB e incluye scripts de reproduccion, vectores de validacion y metadatos de procedencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLAP con torre de audio HTSAT y torre de texto transformer, proyeccion a espacio compartido de 512 dimensiones |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 77 tokens de texto; ventana de audio de 10 segundos con fusion para clips largos |
| Tipos de cuantizacion | F32 (baseline, no cuantizado a 4 bits) |
| Idiomas soportados | no disponible (modelo multimodal audio-texto; el autor no declara lista de idiomas) |
| Licencia | Apache-2.0 (pesos originales); MIT para el codigo de conversion y runtime |
| Formato de pesos | `*.aimodel` (Apple Core AI), F32 |
| Tamano del repositorio | 0.7 GB |
| Entrada de texto | `input_ids` [1, 77], `attention_mask` [1, 77] |
| Entrada de audio | `input_features` [1, 4, 1001, 64] (log-mel) |
| Frecuencia de muestreo | 48.000 Hz, mono, float |
| Batch size | 1 (formas fijas) |

## Arquitectura y entrenamiento

El modelo base es CLAP en su variante "fused", que combina una torre de audio HTSAT (Hierarchical Token-Semantic Audio Transformer) con una torre de texto transformer. Ambas torres proyectan a un espacio latente comun de 512 dimensiones donde texto y audio son comparables mediante producto escalar o similitud coseno. El checkpoint incluye dos rutas de audio: `audio_short` para clips que no requieren fusion y `audio_long` para clips largos con fusion de ventanas desplazadas. La seleccion de ruta la determina el flag `is_longer` devuelto por el procesador original, no la duracion real del clip.

La conversion a Core AI implica varias adaptaciones tecnicas documentadas en `common.py`: exportacion estatica con batch uno, precomputo de la seleccion de ruta de fusion y de las mascaras de ventana desplazada, y sustitucion de la interpolacion bicubica por operaciones `gather` con el mismo kernel (a=-0.75, align_corners=True) para evitar un operador no soportado en la exportacion. El autor no aporta informacion sobre el dataset de entrenamiento original ni sobre el proceso de RLHF/DPO, ya que no entrena el modelo, solo lo convierte. La validacion se realizo con seis entradas de texto y tres senales de audio por cada ruta (fusion y no fusion), con vectores deterministas en ficheros `*_validation_vectors.npz`.

## Capacidades

- Generacion de embeddings de audio y de texto en un espacio compartido de 512 dimensiones.
- Calculo de similitud coseno audio-texto para recuperacion y clasificacion zero-shot.
- Clasificacion de audio zero-shot mediante prompts de texto.
- Procesamiento de clips cortos (ruta `audio_short`) y largos con fusion (ruta `audio_long`).
- Calculo de logits CLAP mediante `clap_logits`, que aplica las escalas logit exponenciales entrenadas del checkpoint original.
- Extraccion de caracteristicas de texto (`get_text_features`) y de audio (`get_audio_features`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de representacion, no generativo.
- No soporta vision ni audio generativo; solo codifica audio y texto.

## Casos de uso

- Busqueda audio-a-texto en aplicaciones macOS nativas: indexar una biblioteca de sonidos con embeddings de audio y consultar mediante descripciones textuales, aprovechando la ejecucion nativa en Core AI sin dependencia de PyTorch.
- Etiquetado automatico de efectos de sonido: clasificar clips de una libreria de produccion audiovisual comparando sus embeddings con prompts de texto predefinidos, con la ruta `audio_long` para clips de mas de 10 segundos.
- Deteccion de eventos sonoros en grabaciones: procesar ventanas de 10 segundos y comparar contra un vocabulario de eventos para monitorizacion ambiental o de seguridad.
- Clasificacion zero-shot de generos musicales o ambientes: usar prompts textuales como "musica clasica" o "ruido de trafico" y seleccionar la etiqueta con mayor similitud coseno.
- Filtrado de contenido audiovisual: detectar segmentos que coincidan con categorias de audio definidas por texto en pipelines de moderacion.
- Prototipado de interfaces de busqueda por sonido en apps de escritorio: integrar el helper sincrono de Core AI en scripts de linea de comandos o utilidades de escritorio para consultas rapidas de similitud audio-texto.
- Validacion de pipelines de conversion: usar los vectores de validacion incluidos para verificar que una exportacion propia mantiene paridad numerica con el checkpoint original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas de paridad de conversion frente al checkpoint PyTorch original:

| Metrica de validacion | Valor |
|---|---|
| Diferencia absoluta maxima de salida | 1.1324883e-06 |
| Similitud coseno minima | 0.99999999998 |
| Casos de prueba | 6 entradas de texto y 3 senales de audio por ruta (fusion y no fusion) |

El autor declara explicitamente que no reclama mejoras de calidad de tarea, robustez ni velocidad de dispositivo. No hay datos de latencia ni throughput.

## Requisitos de hardware

- Entorno de ejecucion: Apple Silicon con macOS 27.2 y `coreai-core==1.0.0b3`, ejecucion en GPU mediante Core AI.
- Exportacion validada con `coreai-torch==0.4.3`; entorno de conversion probado con PyTorch 2.14.1, Transformers 4.57.3, NumPy 1.26.4 y coremltools 9.0.
- No es un paquete Core ML; requiere el runtime Core AI especifico.
- VRAM estimada: no disponible. El repositorio ocupa 0.7 GB en F32, lo que da una referencia del orden de magnitud de memoria necesaria para cargar los pesos.
- GPU recomendadas: no disponible; el autor solo valida en Apple Silicon con GPU via Core AI.
- No cabe en GPU consumer NVIDIA mediante este formato; para CUDA habria que usar el checkpoint original `laion/clap-htsat-fused` en PyTorch.
- Opciones de despliegue: Core AI (`coreai-core`) en macOS; el autor publica tambien conversiones a MLX (`masahiroid/clap-htsat-fused-mlx`) y Core ML (`masahiroid/clap-htsat-fused-coreml`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| masahiroid/clap-htsat-fused-coreai | no disponible | 77 tokens texto / 10 s audio | `*.aimodel` (Core AI, F32) | Apache-2.0 (pesos) + MIT (codigo) | Hugging Face, requiere Apple Silicon |
| laion/clap-htsat-fused (original) | no disponible | 77 tokens texto / 10 s audio | PyTorch (safetensors/bin) | Apache-2.0 | Hugging Face, multiplataforma |
| masahiroid/clap-htsat-fused-mlx | no disponible | 77 tokens texto / 10 s audio | MLX | Apache-2.0 (pesos) + MIT (codigo) | Hugging Face, Apple Silicon |
| masahiroid/clap-htsat-fused-coreml | no disponible | 77 tokens texto / 10 s audio | Core ML | Apache-2.0 (pesos) + MIT (codigo) | Hugging Face, Apple Silicon |

Las tres conversiones de masahiroid comparten pesos y arquitectura con el original; la diferencia es el runtime objetivo. Para CUDA o servidores Linux, el checkpoint original es la opcion natural.

## Limitaciones y advertencias

- Modelo de representacion, no generativo: no produce texto, codigo ni razonamiento; solo embeddings.
- Formas fijas y batch uno: no admite batching dinamico ni secuencias de texto de mas de 77 tokens sin reexportar.
- Audio debe entregarse ya remuestreado a 48.000 Hz, mono, float; el modelo exportado acepta caracteristicas del procesador, no waveforms crudos.
- El flag `is_longer` puede marcar un clip corto como largo si el lote no contiene clips largos; hay que enrutar por el flag devuelto, no por la duracion.
- Las ventanas de fusion son aleatorizadas por el procesador original; para reproducibilidad hay que fijar la semilla de NumPy.
- No hay benchmark de calidad de recuperacion en audio natural; la validacion es sintetica (sinusoides y ruido).
- No se declaran sesgos conocidos ni lista de idiomas soportados; el comportamiento multilingue depende del checkpoint original y no esta documentado en esta conversion.
- Licencia Apache-2.0 para los pesos y MIT para el codigo de conversion; revisar los terminos del checkpoint original antes de uso comercial.
- El helper sincrono de Core AI esta pensado para scripts independientes; dentro de un event loop asincrono hay que adaptar la corrutina `predict` en lugar de anidar `asyncio.run`.
- El autor recomienda revisar el codigo Python incluido antes de ejecutarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/masahiroid/clap-htsat-fused-coreai
- Modelo base: https://huggingface.co/laion/clap-htsat-fused
- Revision del checkpoint original: https://huggingface.co/laion/clap-htsat-fused/tree/365dea6ef167def6676140ed93bbc43f84dabb28
- Conversion MLX: https://huggingface.co/masahiroid/clap-htsat-fused-mlx
- Conversion Core ML: https://huggingface.co/masahiroid/clap-htsat-fused-coreml
