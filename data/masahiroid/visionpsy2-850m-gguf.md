# masahiroid/VisionPsy2-850M-GGUF

## Resumen

VisionPsy2-850M-GGUF es una conversión comunitaria a formato GGUF del modelo VisionPsy2-850M, un modelo de lenguaje y visión (image-text-to-text) desarrollado por Tether AI Research. El repositorio lo publica el usuario masahiroid y añade tres cuantizaciones (Q4_K_M, Q8_0 y F16) junto con un proyector visual independiente en F16, lo que permite ejecutar el modelo en llama.cpp sobre hardware de consumo.

El modelo original parte de Qwen3.5-0.8B (Apache-2.0) y lo extiende con capacidades multimodales de entrada de imagen. Con 752.393.024 parámetros reales según los pesos en safetensors, se sitúa en la gama ultraligera de modelos visión-lenguaje, pensada para tareas de extracción de texto, descripción de imágenes y conversación sobre documentos en entornos con recursos limitados.

Su relevancia actual radica en la disponibilidad de pesos GGUF listos para llama.cpp con soporte de las capas de atención lineal de Qwen3.5, algo que requiere compilaciones recientes del runtime. La conversión valida la paridad de salida frente a los pesos originales en un único fixture sintético, pero no aporta benchmarks de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas de atención lineal (Qwen3.5), multimodal image-text-to-text |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0, F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-0.8B e incorpora capas de atención lineal cuyos tensores se almacenan en la conversión GGUF como un tensor fusionado `blk.N.ssm_beta_alpha`. Esta particularidad obliga a usar compilaciones recientes de llama.cpp: los archivos se convirtieron y probaron con la versión `1.1.0-dev` (build 12960, commit `82b9d9157`), y compilaciones antiguas fallan con el error `tensor 'blk.0.ssm_beta.weight' not found`. El componente visual se distribuye por separado como `mmproj-f16.gguf`, obligatorio para todas las variantes.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card del repositorio derivado no documenta el proceso de entrenamiento del modelo original más allá de su procedencia (Qwen3.5-0.8B) y su naturaleza multimodal.

## Capacidades

- Generación de texto e imagen-a-texto (pipeline image-text-to-text).
- Lectura y extracción de texto en imágenes, incluyendo tablas y documentos estructurados.
- Conversación multi-turno sobre contenido visual (tag conversational).
- Descripción y análisis de imágenes de entrada.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; la validación solo cubre un fixture en inglés y advierte que no se ha probado en otros idiomas, incluido el japonés.
- Modo thinking, visión adicional o audio: no disponible.

## Casos de uso

- Extracción de texto de facturas y recibos: el modelo puede leer documentos escaneados y devolver cadenas y celdas de tabla, como demuestra la validación con una factura sintética de 768x768 con encabezado, dirección, fecha, tabla 3x3 y línea de total.
- Digitalización de formularios y documentos administrativos: al ejecutarse en llama.cpp con cuantización Q4_K_M (513 MB), puede desplegarse en equipos de sobremesa o portátiles para procesar lotes de imágenes sin GPU dedicada.
- Asistencia en accesibilidad: descripción de imágenes para usuarios con discapacidad visual en aplicaciones locales, gracias al reducido tamaño del modelo y su licencia permisiva.
- Procesamiento en el borde (edge computing): su huella de memoria (Q4_K_M de 513 MB más proyector de 205 MB) permite integrarlo en dispositivos con recursos limitados donde no caben modelos visión-lenguaje de mayor tamaño.
- Moderación y clasificación de contenido visual: análisis de imágenes para etiquetado o filtrado en pipelines automatizados, con la ventaja de poder ejecutarse en CPU o GPU de consumo.
- Prototipado de aplicaciones multimodales: al ser Apache-2.0 y compatible con llama.cpp, sirve para validar rápidamente flujos image-text-to-text antes de migrar a modelos mayores.
- Investigación educativa: el modelo original se declara para exploración investigadora y educativa, por lo que encaja en experimentos docentes sobre modelos visión-lenguaje de pequeño tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se ejecutó ningún benchmark de calidad y que no se reclaman puntuaciones de benchmarks upstream para esta derivación.

La única validación es una prueba de paridad sobre un fixture sintético (factura de 768x768) con decodificación greedy, comparando los pesos originales en transformers 5.26 (fp32, CPU) con cada GGUF en llama-mtmd-cli (Metal, Apple M2 Pro, macOS 27.2):

| Variante | Tiempo de ejecución (incluye carga en frío) | Paridad de contenido |
|---|---|---|
| Q4_K_M | 4,0 s | Exacta en todas las cadenas y celdas |
| Q8_0 | 4,0 s | Exacta en todas las cadenas y celdas |
| F16 | 5,1 s | Exacta en todas las cadenas y celdas |

La única diferencia observada es de formato: la fuente imprime la línea "Total" tras la tabla y las tres variantes GGUF la imprimen como fila adicional de la tabla, con contenido idéntico.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB para Q4_K_M (513 MB + 205 MB del proyector), 1,0 GB para Q8_0 (812 MB + 205 MB) y 1,7 GB para F16 (1,52 GB + 205 MB).
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria libre; la validación se realizó en Apple M2 Pro con Metal. En el ecosistema NVIDIA, tarjetas de gama de entrada como GTX 1650 o superiores son suficientes.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna e incluso en CPU.
- Opciones de despliegue: llama.cpp mediante `llama-mtmd-cli` (requiere build 12960 o superior); no se documentan otras opciones como vLLM, Ollama o TGI en la información disponible.
- Latencia y throughput: en la validación, 4,0 s por ejecución para Q4_K_M y Q8_0, y 5,1 s para F16, incluyendo la carga en frío del modelo en un Apple M2 Pro. No hay datos de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| VisionPsy2-850M-GGUF (este) | 752 M | no disponible | Apache-2.0 | GGUF | Hugging Face (comunidad) |
| qvac/VisionPsy2-850M | no disponible | no disponible | Apache-2.0 | safetensors | Hugging Face (oficial) |
| qvac/VisionPsy2-850M-GGUF | no disponible | no disponible | Apache-2.0 | GGUF | Hugging Face (oficial) |
| Qwen3.5-0.8B | no disponible | no disponible | Apache-2.0 | safetensors | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada. La diferencia principal entre este repositorio y las builds oficiales de qvac es la inclusión de variantes Q4_K_M, Q8_0 y F16 con proyector visual separado.

## Limitaciones y advertencias

- La validación se limita a un único fixture sintético; no establece precisión en otros documentos, idiomas (incluido el japonés) ni tareas.
- No se han publicado benchmarks de calidad, por lo que el rendimiento real en producción es desconocido.
- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Qwen3.5-0.8B, hereda los sesgos de su dataset de entrenamiento, no documentados aquí.
- Riesgo de alucinación: no cuantificado; en tareas de extracción de texto conviene validar las salidas.
- Requiere una compilación reciente de llama.cpp (build 12960 o superior); versiones antiguas fallan al cargar los tensores de atención lineal.
- El proyector visual `mmproj-f16.gguf` es obligatorio para todas las variantes; sin él no hay capacidades multimodales.
- La model card upstream declara los modelos para investigación y exploración educativa; conviene revisarla antes de cualquier otro uso, aunque la licencia declarada es Apache-2.0.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/masahiroid/VisionPsy2-850M-GGUF
- Modelo base: https://huggingface.co/qvac/VisionPsy2-850M
- GGUF oficial del autor original: https://huggingface.co/qvac/VisionPsy2-850M-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
