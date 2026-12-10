# humintlabs/plinth-transcribe-full-mlx-4bit

## Resumen

Plinth Transcribe Full MLX 4-bit es una conversión cuantizada a 4 bits del modelo de reconocimiento automático del habla Cohere Transcribe 2.0, desarrollado originalmente por Cohere y Cohere Labs (Toronto, Canadá). La conversión la ha realizado Humint Labs con la herramienta mlx-audio 0.6.10 para su uso en Plinth, una aplicación de transcripción local sobre Apple Silicon. El modelo transcribe audio con marcas de tiempo a nivel de palabra en 14 idiomas y está pensado para ejecutarse en el dispositivo, no como servicio en la nube.

El modelo parte de un checkpoint de 2.147.268.983 parámetros (2,15B) y lo reduce a pesos de 4 bits con cuantización afín y tamaño de grupo 64, lo que deja un repositorio de 1,6 GB. La arquitectura subyacente corresponde a la familia `cohere_asr_v2` del modelo original, si bien la model card de esta conversión no detalla la topología interna ni los datos de entrenamiento, que Cohere no ha publicado. La licencia es Apache 2.0, lo que facilita su integración en productos comerciales.

Su relevancia actual reside en que permite transcripción multilingüe con timestamps de palabra en hardware de consumo Apple (chips de la serie M) sin depender de APIs externas, a costa de renunciar a funcionalidades como el sesgo de vocabulario o el prompting libre, limitados a los controles de idioma y modo de transcripción (`clean` o `verbatim`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cohere ASR v2 (familia `cohere_asr_v2`); topología interna no detallada en la model card |
| Parametros totales | 2.147.268.983 (2,15B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit afín, tamaño de grupo 64 (MLX); pesos originales disponibles en el modelo base |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 4-bit; manifiesto `plinth-manifest.json` con rutas, tamaños y SHA-256 |

## Arquitectura y entrenamiento

La model card de esta conversión no describe la arquitectura interna del modelo base más allá de la etiqueta `cohere_asr_v2`; no se especifican capas, mecanismos de atención ni si incorpora componentes híbridos. Se trata de un modelo de reconocimiento automático del habla con salida de texto y marcas de tiempo a nivel de palabra, orientado a transcripción de audio grabado. Los pesos se han convertido desde el checkpoint `CohereLabs/cohere-transcribe-2.0` (commit `48365bd792a8542f8a833ee468c261106a9dc80d`) sin fine-tuning ni alteración adicional más allá de la cuantización.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Cohere no ha publicado los datos de entrenamiento del modelo original. La innovación técnica destacable de esta versión es la cuantización afín de 4 bits con grupo de 64 mediante mlx-audio, que reduce el peso a 1,6 GB para inferencia en Apple Silicon, con el coste de posibles cambios en salidas individuales respecto a los pesos originales.

## Capacidades

- Transcripción automática de voz a texto en 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino).
- Generación de marcas de tiempo a nivel de palabra (`word_timestamps=True`).
- Dos modos de transcripción: `clean` y `verbatim`.
- Selección explícita de idioma mediante el parámetro `language`.
- Ejecución local en Apple Silicon mediante la librería MLX y mlx-audio.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No soporta sesgo de vocabulario ni prompting libre; los únicos controles son idioma y modo de transcripción.
- No incorpora visión, audio de entrada más allá del propio ASR, ni modo de razonamiento explícito.

## Casos de uso

- Re-transcripción de reuniones tras una llamada: el modelo procesa el audio grabado localmente en el Mac del usuario y devuelve texto con timestamps de palabra, útil para actas y búsqueda dentro de la grabación sin enviar datos a la nube.
- Pasada de precisión sobre dictado: dentro de Plinth se usa como segunda pasada opcional para corregir o afinar la transcripción inicial de un dictado, aprovechando el modo `verbatim` cuando se requiere fidelidad literal.
- Subtitulado con marcas temporales: los timestamps a nivel de palabra permiten generar subtítulos sincronizados para vídeo o pódcast en cualquiera de los 14 idiomas soportados.
- Transcripción multilingüe de contenido audiovisual: un mismo flujo puede procesar material en español, inglés, francés, japonés o árabe seleccionando el idioma por parámetro, útil para equipos con contenido en varios idiomas.
- Archivado y búsqueda de audio personal: al ejecutarse en el dispositivo, permite indexar grabaciones privadas (notas de voz, entrevistas) sin exponerlas a servicios externos.
- Herramientas de accesibilidad: transcripción local de audio para personas con dificultades auditivas en aplicaciones de escritorio sobre macOS, con la ventaja de que el audio no sale del equipo.
- Prototipado de pipelines ASR en Apple Silicon: desarrolladores que necesitan validar un flujo de reconocimiento de voz con timestamps antes de escalar a infraestructura mayor, usando un checkpoint de 1,6 GB que cabe en un portátil.

## Benchmarks y rendimiento

La model card incluye una prueba de humo (smoke test) sobre la conversión, con la tasa de error por palabra (WER, menor es mejor). La columna "folded" aplica un plegado ortográfico que unifica ortografía estadounidense y británica y algunas formas numéricas y de títulos, tanto en referencia como en salida.

| Conjunto | Strict | Folded |
|---|---:|---:|
| Voces con acento (AU, GB, IN, US), sintéticas | 4,20% | 0,45% |
| Muestra de LibriSpeech dev-clean, 30 enunciados | 2,70% | 1,44% |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada: al ser un modelo MLX para Apple Silicon, utiliza memoria unificada; el repositorio ocupa 1,6 GB, por lo que la inferencia requiere del orden de 2 GB de memoria disponible, sin cifra oficial publicada.
- GPU recomendadas: chips Apple de la serie M (M1 y posteriores) con soporte MLX; no está pensado para GPU NVIDIA.
- Cabe en hardware de consumo: sí, en equipos Apple Silicon con al menos ~2 GB de memoria libre; no aplica a GPU de consumo NVIDIA en este formato.
- Opciones de despliegue: librería MLX mediante `mlx_audio.stt.load`; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI en esta conversión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Plinth Transcribe Full MLX 4-bit (esta ficha) | 2,15B | No disponible | 14 | Apache 2.0 | safetensors MLX 4-bit |
| CohereLabs/cohere-transcribe-2.0 (modelo base) | 2,15B | No disponible | 14 | Apache 2.0 | safetensors (precisión original) |
| Whisper large-v3 (referencia de la categoría) | ~1,55B | No disponible | ~99 | MIT | safetensors, GGUF, etc. |

La comparación con Whisper large-v3 se incluye como referencia de categoría; no se dispone en la información proporcionada de datos de rendimiento comparativos entre ambos modelos. El modelo base es la alternativa directa cuando se requiere mayor fidelidad que la cuantización de 4 bits o se ejecuta fuera de Apple Silicon.

## Limitaciones y advertencias

- La salida sigue convenciones ortográficas y de puntuación estadounidenses; Plinth aplica un localizador posterior, por lo que fuera de ese flujo hay que gestionar la normalización.
- No admite sesgo de vocabulario ni prompting libre; solo se controlan idioma y modo de transcripción (`clean` o `verbatim`).
- La decodificación voraz (greedy) puede generar texto sobre silencios o audio no verbal; se recomienda aplicar una compuerta de detección de voz antes de transcribir.
- La cuantización a 4 bits puede alterar salidas individuales respecto a los pesos originales.
- La precisión varía según idioma, acento y condiciones de grabación; la evaluación original está en la model card del modelo base.
- Los datos de entrenamiento no están publicados, por lo que no se pueden evaluar sesgos de composición del dataset.
- Riesgo de alucinación en pasajes con ruido o silencio, derivado de la decodificación voraz.
- Licencia Apache 2.0: permite uso comercial, pero deben conservarse `LICENSE` y `NOTICE` con la declaración de atribución y modificación.
- El modelo está pensado para uso dentro de Plinth y no como servicio general de voz; su integración fuera de ese entorno requiere validación propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/humintlabs/plinth-transcribe-full-mlx-4bit
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Commit del modelo base: `48365bd792a8542f8a833ee468c261106a9dc80d`
- Librería mlx-audio: no disponible en la información proporcionada
- Paper, blog o demo del modelo original: no disponibles en la información proporcionada
