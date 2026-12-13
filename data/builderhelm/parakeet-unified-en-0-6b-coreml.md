# BuilderHelm/Parakeet-Unified-EN-0.6B-CoreML

## Resumen

Parakeet Unified EN 0.6B Core ML es una conversión del checkpoint NVIDIA Parakeet Unified (0,6 mil millones de parámetros) al formato Core ML, orientada a reconocimiento automático del habla (ASR) totalmente offline en dispositivos Apple. Lo publica BuilderHelm como parte de su SDK BuilderHelmAudio, y no incluye entrenamiento adicional: es una reempaquetadura del modelo original de NVIDIA para ejecutarse sobre Apple Neural Engine (ANE) en Macs con Apple Silicon (M1 o posterior, macOS 15+) y en iOS 18+.

El modelo base es un sistema RNN-T (transducer) con encoder FastConformer, predictor LSTM de dos capas y 640 unidades, y joint de 1.024 tokens más blank. La conversión expone únicamente el modo offline (atención de contexto completo); el modo streaming del checkpoint original no está incluido. Se distribuyen dos variantes: FP16 sin cuantizar (1,34 GB, encoder dividido en dos programas secuenciales de menos de 1 GB cada uno) e INT8 con cuantización simétrica por canal de salida y cómputo en FP16 (0,71 GB).

La relevancia actual reside en que permite transcripción de voz con puntuación y mayúsculas, marcas de tiempo por palabra y confianza, sin enviar audio a la nube, con una precisión prácticamente idéntica al modelo NeMo original en las evaluaciones publicadas. Está pensado para aplicaciones de dictado, notas de reuniones y subtitulado local en el ecosistema Apple.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RNN-T (transducer): encoder FastConformer + predictor LSTM de 2 capas (640 unidades) + joint de 1.024 tokens y blank |
| Parámetros totales | 0,6 mil millones (modelo base) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de audio de 5, 10, 15, 20 o 30 s; grabaciones largas se segmentan en ventanas de 30 s con cortes en pausas silenciosas, sin límite fijo de duración |
| Tipos de cuantización | FP16 (sin cuantizar) e INT8 (weight-only simétrico por canal de salida, cómputo FP16) |
| Idiomas soportados | inglés (en) |
| Licencia | NVIDIA Open Model License (etiquetada como "other" en Hugging Face) |
| Formato de pesos | Core ML (.mlpackage) más RnntDecoder.bin (FP32), vocab.json y config.json |
| Tamaño de descarga | FP16: 1,34 GB; INT8: 0,71 GB |
| Frontend | FP32, con funciones de ventana normalize_w5 a normalize_w30 |
| Plataformas | Apple Silicon M1 o posterior, macOS 15+; iOS 18+ |
| Librería | coreml (SDK Swift BuilderHelmAudio 0.4.0+) |

## Arquitectura y entrenamiento

El modelo es un transducer RNN-T compuesto por un encoder FastConformer (en la conversión, en FP16 y dividido en dos etapas secuenciales, Encoder y EncoderTail, que comparten pesos entre las cinco funciones de ventana w5, w10, w15, w20 y w30), un predictor LSTM de dos capas con 640 unidades y un joint que produce 1.024 tokens más blank. El frontend es FP32 y calcula características acotadas junto con normalizaciones por ventana completa. Las cinco funciones de ventana comparten pesos, por lo que añaden aproximadamente un 3 % al tamaño de descarga en lugar de duplicar el encoder.

No hay entrenamiento adicional en esta conversión: los pesos proceden del checkpoint original nvidia/parakeet-unified-en-0.6b, y la model card no detalla la composición del dataset de entrenamiento original ni si hubo RLHF o DPO. La innovación técnica de esta publicación es la reempaquetadura para Apple Neural Engine: dos variantes (FP16 e INT8), compilación local de los paquetes portables (sin modelos precompilados por chip), verificación SHA-256 de cada fichero, caché de compilación y decodificador RNN-T en CPU con pesos FP32 (RnntDecoder.bin). La decodificación es greedy, con marcas de tiempo siguiendo el esquema de timestamps RNN-T de NeMo y confianza calculada como max_prob sobre los 1.024 tokens y blank, agregada por palabra con el mínimo.

## Capacidades

- Reconocimiento automático del habla en inglés, en modo offline con atención de contexto completo.
- Generación de puntuación y mayúsculas en la transcripción.
- Marcas de tiempo a nivel de token y de palabra (inicio, fin y confianza por palabra).
- Segmentación automática de grabaciones largas en ventanas de 30 s con cortes en pausas silenciosas, solapamiento y consenso de tokens, y recuperación acotada de ventanas en blanco; sin límite fijo de duración.
- Ejecución totalmente en dispositivo: el audio y las transcripciones no salen del equipo.
- Uso de la ventana más pequeña que contiene cada petición (5, 10, 15, 20 o 30 s) para reducir cómputo.
- No soporta CTC, keyword spotting, alternativas clasificadas, timestamps por segmento ni resultados parciales en vivo.
- No incluye modo streaming.
- No soporta tool calling, agentes ni razonamiento multi-turno: es un modelo puramente ASR.
- Capacidad multilingüe: únicamente inglés.

## Casos de uso

- Dictado por voz en aplicaciones macOS e iOS: el SDK carga el paquete Core ML y transcribe en local con puntuación y mayúsculas, sin conexión y sin enviar audio a servidores, aprovechando la ventana mínima necesaria para cada frase.
- Notas de reuniones y transcripción de grabaciones largas: la segmentación en ventanas de 30 s con cortes en pausas silenciosas y el consenso de tokens permiten procesar audio de duración arbitraria y devolver marcas de tiempo por palabra para indexar o alinear la transcripción.
- Subtitulado y sincronización de vídeo: las marcas de tiempo por palabra con confianza permiten generar subtítulos alineados con el audio en herramientas de edición locales.
- Asistentes de voz integrados en apps de escritorio: al ejecutarse en el Neural Engine y mantener las ventanas cargadas tras el primer uso, las peticiones consecutivas de distinta longitud no recargan el encoder, lo que reduce la latencia en interacción por turnos.
- Procesamiento de audio confidencial (sanitario, legal, financiero): el procesamiento en dispositivo y la ausencia de llamadas de red encajan con requisitos de privacidad y cumplimiento donde no se permite subir grabaciones a la nube.
- Búsqueda y análisis de archivos de audio: la transcripción con timestamps y confianza por palabra permite indexar archivos de voz y localizar fragmentos concretos en una biblioteca local.
- Aplicaciones iOS 18+ de accesibilidad: transcripción en tiempo casi real de audio pregrabado para personas con dificultades auditivas, siempre que no se requieran resultados parciales en vivo (no soportados).

## Benchmarks y rendimiento

Datos de WER de corpus con el normalizador de inglés de Whisper, incluyendo errores y salidas vacías en la puntuación. Referencia: modelo NeMo original en modo offline, decodificación greedy, CPU FP32. Los resultados Swift provienen del SDK en un Mac M5 (Neural Engine).

| Evaluación | NeMo | FP16 | INT8 |
|---|---:|---:|---:|
| 1.304 clips ≤ 15 s (LibriSpeech clean y other, Earnings-22) | 7,28 % | 7,31 % | 7,27 % |
| 937 clips reservados (Common Voice Spontaneous, Earnings-22, LibriSpeech other) | 10,70 % | 10,69 % | 10,72 % |
| 393 clips de LibriSpeech de 15–30 s | 2,02 % | 2,02 % | 2,02 % |
| 97 grabaciones de LibriSpeech | no disponible (dato truncado en la información) | no disponible | no disponible |

Rendimiento de carga: la primera compilación tras la instalación o una actualización de macOS compila todas las funciones de ventana en el Neural Engine y tarda unos 45 s para la descarga INT8 en M5; las cargas posteriores tardan aproximadamente 1,5 s. No se han publicado cifras de latencia por audio ni de throughput (RTF) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica en el sentido de GPU discreta; el modelo se ejecuta en Apple Neural Engine. Tamaño en disco: 1,34 GB (FP16) o 0,71 GB (INT8).
- Hardware soportado: Macs con Apple Silicon M1 o posterior con macOS 15+, y dispositivos iOS 18+.
- No se distribuyen modelos compilados específicos por chip: los paquetes portables se compilan localmente.
- Validación: únicamente en un Mac M5; el rendimiento en otros chips no se ha medido.
- Despliegue: SDK Swift BuilderHelmAudio 0.4.0 o posterior; no se mencionan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este formato Core ML.
- Memoria: la variante FP16 usa dos programas secuenciales de menos de 1 GB cada uno; la INT8 usa un único programa.
- Latencia: primera compilación de aproximadamente 45 s (INT8 en M5); cargas posteriores de aproximadamente 1,5 s. No hay datos de latencia por minuto de audio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Parakeet Unified EN 0.6B Core ML (este) | 0,6 B | ventanas de 5–30 s, sin límite de duración | inglés | NVIDIA Open Model License | Core ML (.mlpackage) | Offline, ANE, FP16/INT8 |
| nvidia/parakeet-unified-en-0.6b (original) | 0,6 B | offline y streaming | inglés | NVIDIA Open Model License | NeMo | Referencia de precisión; incluye streaming |
| Whisper (variantes de tamaño similar) | no disponible en la información | no disponible | multilingüe | licencia MIT (según conocimiento general, no verificado en la información) | múltiples | No se dispone de comparación de WER en la información proporcionada |

No se han publicado en la información disponible comparaciones directas con otros modelos ASR más allá de la referencia al checkpoint NeMo original.

## Limitaciones y advertencias

- Solo inglés: no soporta otros idiomas.
- No incluye modo streaming ni resultados parciales en vivo; únicamente modo offline con atención de contexto completo.
- No soporta CTC, keyword spotting, alternativas clasificadas ni timestamps por segmento.
- El rendimiento solo se ha validado en un Mac M5; el comportamiento en otros chips Apple Silicon es desconocido.
- La primera carga tras instalar o actualizar macOS requiere una compilación de aproximadamente 45 s (INT8 en M5); debe llamarse a prepare() durante la configuración.
- Riesgo de alucinación y errores en audio con ruido, acentos no nativos o vocabulario especializado; los WER publicados en corpus espontáneos rondan el 10,7 %, superior al de audio limpio.
- La licencia NVIDIA Open Model License impone condiciones para uso comercial; debe revisarse antes de distribuir productos basados en el modelo.
- La información de benchmarks está parcialmente truncada (la última fila de la tabla de precisión no está completa).
- No se detallan sesgos conocidos del modelo base en la información disponible.
- El repositorio tiene un uso muy bajo (65 descargas, 0 likes en el momento de la consulta), lo que limita la validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/BuilderHelm/Parakeet-Unified-EN-0.6B-CoreML
- Modelo base: https://huggingface.co/nvidia/parakeet-unified-en-0.6b
- Repositorio del SDK: https://github.com/BuilderHelm/BuilderHelmAudio
- Perfil del autor: https://huggingface.co/BuilderHelm
- ZenVoice (producto del autor): https://getzenvoice.com
- Descarga de ZenVoice para Mac: https://getzenvoice.com/download
- Licencia NVIDIA Open Model: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
