# j-m-h/whisper-base-language-coreml

## Resumen

`j-m-h/whisper-base-language-coreml` es una conversión a Core ML del modelo `openai/whisper-base` de OpenAI, orientada específicamente a la identificación del idioma hablado (language identification, LID). El autor, j-m-h, extrae el codificador de Whisper base junto con un único paso del decodificador tras la etiqueta de inicio de transcripción, restringido a los 99 tokens de idioma de Whisper. El resultado se empaqueta en dos programas ML compilados para macOS 15 o superior, diseñados para ejecutarse en el Neural Engine de Apple.

El modelo resuelve un problema concreto: determinar el idioma de una grabación de audio de forma rápida y local en macOS, sin depender de PyTorch ni de servicios en la nube. Se creó para Rigo, una aplicación de macOS para transcribir entrevistas que lo utiliza para seleccionar el modelo de reconocimiento de voz adecuado para cada grabación. Su relevancia radica en la eficiencia: 33 ms por ventana en el Neural Engine de un M3 frente a 185 ms en CPU con PyTorch fp32, con una fidelidad prácticamente idéntica al modelo de referencia.

La conversión mantiene la licencia MIT del trabajo original de OpenAI y se distribuye como pesos Core ML cuantizados con paletas de 8 bits, reduciendo el tamaño del modelo de idioma de 80 MB a 42 MB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper base), recortado a codificador + un paso de decodificador para clasificación de idioma |
| Parámetros totales | no disponible (pesos del modelo de idioma: 42 MB tras paletización de 8 bits; 80 MB antes) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s (480.000 muestras a 16 kHz, rellenadas con ceros); espectrograma log-mel de 80 x 3000 |
| Tipos de cuantización | Paletas k-means de 8 bits (tabla de 256 valores fp16 por tensor) en el modelo de idioma; fp32 en el extractor de características |
| Idiomas soportados | 99 tokens de idioma de Whisper (lista en la clave `languages` de los metadatos del modelo) |
| Licencia | MIT |
| Formato de pesos | Core ML (`.mlmodelc`, programas ML compilados para macOS 15+) |

## Arquitectura y entrenamiento

El modelo deriva de `openai/whisper-base` (commit `e37978b90ca9030d5170a5c07aadb050351a65bb`), un transformer encoder-decoder entrenado por OpenAI para reconocimiento de voz. La conversión no reentrena: recorta el modelo para conservar el codificador y un único paso del decodificador tras la etiqueta `<|startoftranscript|>`, limitando la salida a los 99 tokens de idioma y produciendo log-probabilidades sobre esos 99 idiomas.

La conversión se divide en dos modelos para evitar problemas de precisión. El extractor de características (`whisper-base-features.mlmodelc`) procesa audio de 30 s a 16 kHz en fp32 sobre CPU y genera el espectrograma log-mel (80 x 3000) con un error de 2e-5 respecto al `WhisperFeatureExtractor` de referencia. El clasificador de idioma (`whisper-base-language.mlmodelc`) consume ese espectrograma y se ejecuta en el Neural Engine en fp16 con pesos paletizados a 8 bits. El autor documenta que ejecutar la extracción de características en fp16 sobre el Neural Engine introduce una deriva (error medio 0,06, máximo 0,84) suficiente para degradar una ventana en alemán de 0,89 a 0,39, de ahí la separación. Los archivos se generan con torch 2.7.0 y coremltools 9.0 sobre macOS 27.0.1 mediante el script `tools/whisper-lid-coreml` del repositorio de Rigo.

## Capacidades

- Identificación del idioma hablado entre los 99 idiomas de Whisper, devolviendo log-probabilidades por idioma.
- Procesamiento de ventanas de audio de 30 s a 16 kHz mono, rellenadas con ceros si son más cortas.
- Ejecución local en macOS 15 o superior, con aceleración por Neural Engine (fp16) y CPU (fp32).
- Extracción de características log-mel compatible con `WhisperFeatureExtractor`.
- No incluye transcripción, traducción, detección de actividad de voz ni otras capacidades de Whisper: el decodificador está restringido a un paso y a tokens de idioma.
- No soporta tool calling, agentes ni razonamiento multi-paso (es un clasificador de audio).

## Casos de uso

- Selección automática de modelo de reconocimiento de voz: en aplicaciones de transcripción como Rigo, el modelo identifica el idioma de una grabación en 33 ms por ventana y permite cargar el modelo ASR adecuado antes de transcribir.
- Transcripción de entrevistas en macOS: al ejecutarse en el Neural Engine, el modelo procesa audio localmente sin enviar datos a la nube, lo que es adecuado para entrevistas con contenido sensible.
- Enrutamiento multilingüe en pipelines de audio: un servicio que recibe grabaciones de usuarios puede clasificar el idioma antes de derivar el audio a un motor ASR o a un traductor específico.
- Indexación y archivado de grabaciones: etiquetar automáticamente bibliotecas de audio por idioma para búsqueda y organización, aprovechando la ventana de 30 s y el bajo coste por ventana.
- Aplicaciones de accesibilidad en macOS: detectar el idioma de una entrada de micrófono para configurar automáticamente el sistema de dictado o subtítulos.
- Filtrado previo en sistemas de subtitulado: descartar o marcar segmentos en idiomas no deseados antes de invocar modelos ASR más costosos.
- Prototipado de clasificadores de audio en Apple Silicon: servir como componente reutilizable en aplicaciones Swift/Core ML que necesiten LID sin integrar PyTorch.

## Benchmarks y rendimiento

Evaluado sobre 2.422 ventanas de 10 s rellenadas a 30 s, puntuando por el idioma más probable:

| Modelo | FLEURS, 14 idiomas de Cohere Transcribe 2 | FLEURS alemán | Grabaciones erróneas (79, 8 ventanas cada una) | ms por ventana (M3) |
|---|---|---|---|---|
| Whisper base, PyTorch fp32 | 99,3 % | 200 / 200 | 0 | 185 (CPU) |
| Esta conversión | 99,3 % | 200 / 200 | 0 | 33 (Neural Engine) |

FLEURS cubre 1.370 clips de test en 40 idiomas; las 79 grabaciones son audio en alemán e inglés del benchmark de Rigo. Frente a Whisper base de `transformers` en fp32, la probabilidad del idioma más probable difiere como máximo en 0,029 en hasta ocho ventanas por grabación alemana y 15 clips sintetizados en 15 idiomas; un clip en eslovaco (0,48 eslovaco frente a 0,48 checo en la referencia) cambia a checo.

## Requisitos de hardware

- Ejecución en macOS 15 o superior; los archivos son programas ML compilados específicos de esa versión.
- Memoria: el extractor de características ocupa 0,7 MB en CPU (fp32); el modelo de idioma ocupa 42 MB en Neural Engine (fp16, pesos paletizados a 8 bits).
- Aceleración: Neural Engine de Apple Silicon (medido en un M3 a 33 ms por ventana); el extractor de características se ejecuta en CPU.
- No requiere GPU dedicada ni VRAM de tarjetas NVIDIA; no hay artefactos GGUF, safetensors ni versiones para vLLM, llama.cpp, Ollama o TGI.
- Latencia: 33 ms por ventana de 30 s en Neural Engine (M3) frente a 185 ms en CPU con PyTorch fp32.
- Reproducibilidad: los archivos son idénticos byte a byte en macOS 27.0.1, pero otra versión de macOS puede generar `model.mil` y `coremldata.bin` distintos.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Formato / plataforma | Rendimiento LID |
|---|---|---|---|---|---|
| `j-m-h/whisper-base-language-coreml` | Clasificador LID derivado de Whisper base | 99 tokens de idioma | MIT | Core ML (macOS 15+, Neural Engine) | 99,3 % en FLEURS (14 idiomas); 33 ms/ventana en M3 |
| `openai/whisper-base` (referencia) | ASR completo, LID como subproducto | 99 tokens de idioma | MIT | PyTorch / safetensors | 99,3 % en FLEURS (14 idiomas); 185 ms/ventana en CPU |
| Whisper large-v3 | ASR completo | 99 tokens de idioma | MIT | PyTorch / safetensors | no disponible en la información proporcionada |
| Detectores LID dedicados (p. ej. VoxLingua107, SpeechBrain) | Clasificadores LID específicos | variable | variable | PyTorch / ONNX | no disponible en la información proporcionada |

La ventaja de esta conversión frente a Whisper base en PyTorch es la latencia (5,6 veces menor en el M3) y la integración nativa en macOS; su desventaja es que solo funciona en macOS 15+ y no ofrece transcripción.

## Limitaciones y advertencias

- Solo clasifica idioma: no transcribe, traduce ni genera texto; el decodificador está recortado a un paso.
- Restringido a plataformas Apple: los `.mlmodelc` compilados requieren macOS 15 o superior y no son portables a Linux, Windows o Android.
- La reproducibilidad byte a byte depende de la versión de macOS; otras versiones pueden producir artefactos distintos.
- La extracción de características debe ejecutarse en fp32 sobre CPU; en fp16 sobre Neural Engine la deriva degrada la precisión (ejemplo documentado: alemán de 0,89 a 0,39).
- Riesgo de confusión entre idiomas cercanos: un clip en eslovaco con probabilidades empatadas (0,48 eslovaco / 0,48 checo) se clasifica como checo.
- La evaluación se limita a FLEURS (40 idiomas, 1.370 clips) y a grabaciones en alemán e inglés; el rendimiento en los 99 idiomas no está documentado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es un artefacto de nicho sin comunidad establecida.
- Licencia MIT heredada de OpenAI: permite uso comercial con atribución, pero no hay garantías ni soporte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/j-m-h/whisper-base-language-coreml
- Modelo base: https://huggingface.co/openai/whisper-base
- Repositorio Rigo (aplicación y scripts de conversión): https://github.com/janishahn/rigo
- Resultados de búsqueda web: sin enlaces relevantes (solo referencias a la letra J en Wikipedia y YouTube, no relacionadas con el modelo).
