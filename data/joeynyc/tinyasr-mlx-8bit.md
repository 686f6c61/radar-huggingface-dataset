# joeynyc/TinyASR-MLX-8bit

## Resumen

TinyASR-MLX-8bit es una conversión no oficial a MLX en cuantización de 8 bits del modelo TinyASR de Telegram, un sistema de reconocimiento automático del habla (ASR) multilingüe diseñado para ejecutarse íntegramente en local sobre Apple silicon. El paquete lo publica el usuario joeynyc en Hugging Face y deriva del checkpoint oficial TelegramMessenger/TinyASR (relación de cuantización), con licencia Apache 2.0.

El modelo resuelve la transcripción de voz offline en Macs con chip Apple, sin depender de servicios en la nube, mediante 28 paquetes de idioma independientes que cubren 52 códigos de idioma (con dialectos y sistemas de escritura). Cada paquete pesa entre 68,1 MB y 74,9 MB en safetensors, y el conjunto completo ocupa 2,07 GB, lo que lo hace viable en equipos de consumo con poca memoria.

Su relevancia actual radica en la combinación de tamaño reducido, soporte multilingüe amplio (incluido español dentro del paquete en-es-it-pt) y una implementación en Python sobre MLX que procesa audio de forma local con latencia muy baja: 481,03 segundos de audio inglés en 3,96 segundos en un Mac mini M4 de 24 GB.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (paquetes multilingües) y Zapformer (paquetes de un solo idioma) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; entrada de audio mono 16 kHz, 16-bit PCM) |
| Tipos de cuantizacion | 8-bit (esta edición); existe edición 4-bit separada |
| Idiomas soportados | 52 códigos: am, as, ba, be, bn, cs, el, en, es, et, fa, fi, gu, hu, hy, id, it, ka, kk, km, kn, ko, ku, ky, lo, lt, lv, ml, mn, ms, or, pa, pl, pt, ro, ru, si, sk, sq, ta, te, tg, th, tk, tt, uk, uz, vi, yue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con runner Python incluido |

## Arquitectura y entrenamiento

La arquitectura pertenece a la familia de codificadores convolucionales y de atención eficiente para ASR: los paquetes multilingües (en-es-it-pt, en-fa, en-km, en-ru-uk) usan Zipformer, mientras que los paquetes de un solo idioma (am, be, bn, el, etc.) usan Zapformer. El modelo funciona como un conjunto de paquetes de idioma separados que el usuario selecciona antes de decodificar, de modo que no hay un único modelo monolítico multilingüe, sino pesos especializados por grupo de idiomas.

La edición de 8 bits se construyó a partir de 28 de los paquetes con checkpoints originales de entrenamiento en float32; los otros diez paquetes están disponibles en la edición de 4 bits. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre el uso de RLHF o DPO. La decodificación es greedy y el runner incluido realiza extracción de características y decodificación en Python con MLX y NumPy.

## Capacidades

- Reconocimiento automático del habla offline en Apple silicon mediante MLX.
- Transcripción en 52 códigos de idioma repartidos en 28 paquetes, con selección explícita del idioma antes de decodificar.
- Soporte de dialectos y sistemas de escritura (por ejemplo, yue para cantonés).
- Procesamiento de audio mono a 16 kHz, 16-bit PCM en formato WAV, con opción de conversión previa mediante FFmpeg para otros formatos.
- Segmentación de clips largos en el runner incluido (el runner de MLX puede dividir clips largos, a diferencia de la referencia en Rust).
- Uso programático mediante la clase `TinyASR` y el método `transcribe`, admitiendo tanto rutas WAV como arrays NumPy unidimensionales de floats entre −1 y 1.
- No dispone de tool calling, capacidades de agente, visión, audio bidireccional ni modo de razonamiento: es exclusivamente un modelo ASR.

## Casos de uso

- Transcripción local de notas de voz en Mac: convertir grabaciones m4a con FFmpeg a WAV 16 kHz y transcribirlas con el paquete correspondiente al idioma, sin enviar audio a la nube, lo que resulta adecuado por privacidad y por el tamaño reducido de los paquetes (74,9 MB para en-ru-uk).
- Subtitulado de reuniones y entrevistas en español: usar el paquete en-es-it-pt con `--lang es`, aprovechando que el runner divide clips largos en segmentos.
- Aplicaciones de accesibilidad en tiempo casi real: la velocidad medida (481,03 s de audio en 3,96 s en M4) permite transcripción interactiva de dictado en portátiles Apple.
- Dictado multilingüe en herramientas de productividad: conmutar entre los 28 paquetes según el idioma del usuario para asistentes de escritura o edición de documentos.
- Procesamiento por lotes de archivos históricos de audio: el bajo consumo de memoria (paquetes de ~70 MB) permite encadenar transcripciones de grandes volúmenes en un solo Mac.
- Integración en pipelines de datos para investigadores: el runner expone `TinyASR.transcribe` sobre arrays NumPy, lo que facilita incorporarlo a notebooks y scripts de evaluación.
- Evaluación y desarrollo de modelos ASR: la existencia de ediciones 4-bit y 8-bit con un conjunto de evaluación reproducible sobre LibriSpeech dummy permite comparar cuantizaciones en hardware de consumo.

## Benchmarks y rendimiento

Datos de evaluación proporcionados por el autor sobre 73 clips de la muestra de validación de LibriSpeech (hf-internal-testing/librispeech_asr_dummy), con decodificación greedy y el paquete en-ru-uk en inglés:

| Implementación | Ediciones / palabras de referencia | Tasa de error de palabra (WER) |
|---|---:|---:|
| TinyASR Rust (INT4 original) | 91 / 1.150 | 7,91 % |
| MLX 8-bit | 92 / 1.150 | 8,00 % |

Rendimiento medido en un Mac mini M4 de 24 GB con Python 3.12.12, MLX 0.32.2 y NumPy 2.5.3: 481,03 segundos de audio inglés procesados en 3,96 segundos en una ejecución en caliente (incluye extracción de características y decodificación greedy; excluye descargas, carga del modelo, decodificación de WAV y un clip de calentamiento). El autor no atribuye resultados de benchmarks oficiales del modelo original a estas conversiones, y no se midió precisión específica por idioma salvo para inglés.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; los pesos de un paquete ocupan entre 68,1 MB y 74,9 MB en safetensors, y el conjunto completo 2,07 GB.
- Hardware de referencia: Mac mini M4 con 24 GB (entorno de la medición del autor).
- Solo compatible con Apple silicon (MLX); no se ofrecen pesos para GPU CUDA ni CPU convencional en esta edición.
- Cabe en cualquier Mac con chip Apple de memoria unificada moderada, dado el tamaño de los paquetes.
- Opciones de despliegue: runner Python incluido (`tinyasr.py`) con MLX; se instala con `huggingface_hub` y las dependencias de `requirements.txt`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 481,03 s de audio en 3,96 s (factor aproximado de 121× tiempo real) en M4 de 24 GB, según la medición del autor en una ejecución en caliente.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño por paquete | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyASR-MLX-8bit | ASR cuantizado 8-bit (Zipformer/Zapformer) | 68,1–74,9 MB | 52 códigos en 28 paquetes | Apache 2.0 | Hugging Face, MLX (Apple silicon) |
| TinyASR (TelegramMessenger) | ASR original con checkpoints float32 | no disponible | 52 códigos | Apache 2.0 | Hugging Face |
| TinyASR Rust (INT4) | Implementación de referencia en Rust con cuantización INT4 | no disponible | 52 códigos | no disponible en la información proporcionada | GitHub (dkaraush/tinyasr) |
| TinyASR-MLX-4bit | ASR cuantizado 4-bit (38 paquetes) | 47,0 MB (paquete inglés) | 52 códigos | Apache 2.0 | Hugging Face, MLX (Apple silicon) |

No se dispone de datos sobre modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión no oficial: el autor no atribuye benchmarks oficiales del modelo original a estos pesos.
- Exige Apple silicon y la librería MLX; no funciona en GPU NVIDIA/AMD ni entornos CPU estándar con esta edición.
- Las mediciones de precisión por idioma solo se realizaron para inglés y con 73 clips; los valores no son representativos de otros hablantes ni idiomas.
- Es obligatorio elegir el idioma antes de decodificar; no hay detección automática documentada, y un idioma incorrecto degrada la transcripción.
- La cuantización de 8 bits no aporta mejora de precisión frente a la referencia INT4 en la prueba de regresión (8,00 % frente a 7,91 % de WER), aunque sí hay diferencias de tamaño y soporte de paquetes.
- La edición 8-bit cubre 28 paquetes, frente a 38 en la edición 4-bit; algunos idiomas solo están en una u otra.
- El formato de audio de entrada debe ser WAV mono a 16 kHz y 16-bit PCM; otros formatos requieren conversión previa con FFmpeg.
- Riesgo de errores en audio con ruido, solapamiento de hablantes o acentos no representados; no se documentan sesgos específicos en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia del modelo base TelegramMessenger/TinyASR antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joeynyc/TinyASR-MLX-8bit
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Edición 4-bit: https://huggingface.co/joeynyc/TinyASR-MLX-4bit
- Implementación de referencia en Rust: https://github.com/dkaraush/tinyasr
- Dataset de evaluación: https://huggingface.co/datasets/hf-internal-testing/librispeech_asr_dummy
- FFmpeg: https://ffmpeg.org/
