# argonrobotics-ai/corvo-mini

## Resumen

Corvo Mini es un modelo de reconocimiento automático del habla (ASR) en inglés desarrollado por argonrobotics-ai, derivado mediante ajuste fino de CohereLabs/cohere-transcribe-2.0-nano. Su propuesta principal es la eficiencia extrema: el checkpoint empaquetado ocupa 98,2 MB (99,5 MB con el runtime original) mientras mantiene 437,8 millones de parámetros cargados, gracias a una combinación de empaquetado ternario, de 3 y 4 bits con tensores FP16.

La arquitectura es un codificador Conformer de 24 capas con un decodificador Transformer autorregresivo de 4 capas. El autor reporta un WER medio de 7,266% en siete splits públicos de inglés evaluados localmente, lo que lo sitúa como una alternativa muy compacta frente a modelos de varios gigabytes como Whisper large-v3 (7,84% a 3,09 GB).

Es relevante para despliegues con restricciones severas de memoria o ancho de banda (dispositivos embebidos, edge, entornos sin GPU), aunque con caveats importantes: el archivo de pesos usa un formato binario propietario, no se puede cargar con un pipeline genérico de Transformers y requiere el lector incluido en el repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador Conformer de 24 capas + decodificador Transformer autorregresivo de 4 capas |
| Parámetros totales | 437.784.576 (embeddings atados contados una vez) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventanas de 30 segundos; entradas de hasta 35 segundos sin dividir; 256 tokens nuevos máximo por ventana |
| Tipos de cuantización | Empaquetado ternario + 3 bits + 4 bits con tensores FP16; inferencia FP16 (CUDA), FP32 (CPU) o BF16 opcional |
| Idiomas soportados | Inglés (principal); controles experimentales para es, fr, zh, hi-Latn y detección automática de idioma (unklang) |
| Licencia | Apache 2.0 |
| Formato de pesos | Binario propio empaquetado (model.bin, 98.225.156 bytes) + gate.bin opcional; no compatible con carga directa vía Transformers |

## Arquitectura y entrenamiento

El modelo sigue el esquema encoder-decoder de ASR: un codificador Conformer de 24 capas procesa el audio (mezclado a mono a 16 kHz) y un decodificador Transformer autorregresivo de 4 capas genera la transcripción con decodificación greedy de hasta 256 tokens por ventana. El checkpoint empaqueta los pesos con una mezcla de esquemas ternarios, de 3 bits y de 4 bits junto a tensores FP16; los pesos se descomprimen en memoria durante la carga, por lo que el consumo de memoria supera el tamaño de descarga.

El entrenamiento parte de CohereLabs/cohere-transcribe-2.0-nano e incluye reducción de vocabulario (solo texto latino), eliminación de la cabeza de alineación, aumento de datos de audio, entrenamiento con conciencia de cuantización (QAT), optimización de preferencias y destilación desde Cohere Transcribe 2.0. El modelo Mini excluye las filas de entrenamiento de hindi romanizado. El lector verificas el SHA-256 antes de cargar y no produce timestamps ni etiquetas de hablante.

## Capacidades

- Transcripción de audio a texto en inglés en modo `verbatim` (literal) y `clean` (limpio).
- Reconocimiento con vocabulario reducido a texto latino, orientado a transcripciones en inglés.
- Procesamiento por lotes de múltiples grabaciones (`batch_size` configurable) con mezcla automática a mono 16 kHz.
- Detección automática de idioma (`unklang`) y controles experimentales para español, francés, mandarín y hindi romanizado.
- Puerta de voz opcional (`gate.bin`) para discriminación de habla frente a no habla en el módulo de reconocimiento.
- Soporte de decodificación en FP16 (CUDA por defecto), FP32 (CPU) y BF16 en hardware compatible.
- No genera marcas de tiempo ni etiquetas de hablante.
- No dispone de tool calling, capacidades de agente ni razonamiento multimodales.

## Casos de uso

- Subtitulado y transcripción de reuniones en entornos sin GPU: el modelo cabe en 100 MB y con FP32 en CPU procesa grabaciones de hasta 35 segundos sin dividir, útil para sistemas embebidos de transcripción en directo.
- Asistentes de voz en dispositivos edge: el tamaño permite cargar el modelo en memoria en Raspberry Pi y móviles, con latencia reducida y sin dependencia de la nube.
- Gestión de llamadas en centros de contacto: el modo `clean` y la puerta de voz permiten filtrar tramos sin habla y transcribir llamadas de forma por lotes.
- Accesibilidad y transcripción para cumplimiento normativo: el modelo Apache 2.0 permite uso comercial sin restricciones, adecuado para pipelines de accesibilidad que graban audiencias públicas.
- Generación de datos para entrenamiento de otros modelos de voz: los 220,5x de velocidad en A100 (cuatro extractos de diez minutos en PCM, sin carga ni red) lo hacen adecuado para transcripción masiva offline de corpus.
- Clasificación y enrutado basado en contenido de audio: la transcripción permite extraer palabras clave de grabaciones cortas (códigos postales, nombres) en aplicaciones de logística o atención telefónica.
- Evaluación de calidad de audio y pruebas de estrés: el autor reporta WER del 32,32% con babble a 0 dB y 6,47% a -35 dBFS (Expresso), útil como referencia para procesos que necesiten robustez frente a ruido.

## Benchmarks y rendimiento

| Benchmark | WER |
|---|---|
| AMI-Cleaned | 8,28% |
| Earnings22-Cleaned-AA-chunked | 10,72% |
| GigaSpeech-Cleaned | 8,22% |
| SPGISpeech | 3,80% |
| URGENT24 | 12,72% |
| Voice Arena Monsoon en-IN | 4,27% |
| VoxPopuli-AA-Cleaned | 2,85% |
| Media de los siete anteriores | 7,266% |
| VoiceCodeBench (300 grabaciones) | 7,76% |
| Open ASR, 8 splits (scorer actual, 82.115 filas) | 5,92% |
| Open ASR, scorer histórico (82.185 filas) | 6,13% |
| Baseline FP16 Cohere Transcribe 2.0 (4,30 GB, 8 splits) | 4,65% |
| Artificial Analysis (media ponderada de 2 subsets) | 6,407% |
| Babble en inglés a 0 dB | 32,32% |
| Expresso a -35 dBFS | 6,47% |
| Whisper large-v3 (referencia del leaderboard, 3,09 GB) | 7,84% |

El checkpoint domina a 14 de los 63 checkpoints con tamaño reportado en la instantánea del leaderboard Open ASR del 30 de diciembre de 2026; ninguno de los 63 lo domina. En velocidad, el autor reporta 220,5x en tiempo real (cuatro extractos de diez minutos en A100 caliente, PCM hasta texto final sincronizado, sin carga ni latencia de red). Mediana de velocidad y comparativa con modelos de tamaño similar no disponibles.

## Requisitos de hardware

- Huella en disco de 98,2 MB en el archivo empaquetado; memoria en tiempo de ejecución mayor porque la decodificación descomprime los pesos.
- La VRAM exacta de inferencia no está desglosada; con 437,8 millones de parámetros y FP16 sería del orden de 1 GB, pero el dato oficial no está disponible.
- GPU recomendada: A100 para rendimiento máximo (220,5x en tiempo real medido); cualquier GPU CUDA compatible con FP16 para inferencia general.
- Cabe con holgura en GPU de consumo (RTX 4090, RTX 3060 y similares) y en CPU con FP32.
- Opciones de despliegue: no hay integración con vLLM, llama.cpp, Ollama ni TGI, porque el formato `model.bin` es propio y requiere el lector `recognize.py` del repositorio y las dependencias indicadas (torch 2.10.0, transformers 5.27.1, numpy 2.3.5, soundfile 0.14.0, soxr 0.5.0, librosa 0.11.0, Python 3.12).
- Latencia y throughput: 220,5x en A100 caliente como referencia; latencia exacta no disponible.

## Comparativa con modelos similares

| Modelo | Tamaño | WER (referencia) | Licencia | Comentario |
|---|---|---|---|---|
| Corvo Mini | 98,2 MB empaquetado (437,8 M parámetros) | 7,266% media de siete splits locales | Apache 2.0 | Formato propietario, requiere lector incluido |
| Cohere Transcribe 2.0 (base FP16) | 4,30 GB | 4,65% en ocho splits | no disponible | Mejor precisión, 43x más pesado |
| Whisper large-v3 | 3,09 GB | 7,84% en el leaderboard | no disponible | Precisión peor que Corvo Mini con 30x más peso |

No se dispone de otros modelos comparables con datos medidos en la información disponible.

## Limitaciones y advertencias

- El formato de pesos es binario propietario; no se puede cargar con un pipeline estándar de Transformers ni con herramientas habituales. Requiere el lector `recognize.py` y versiones concretas de dependencias (torch 2.10.0, transformers 5.27.1), lo que complica la integración en stacks existentes.
- Solo se soporta inglés de forma principal; los controles para es, fr, zh e hi-Latn son experimentales y el autor advierte de peor comportamiento en mandarín.
- Los resultados de los siete splits son evaluaciones locales de preview, no rankings oficiales del leaderboard.
- Se han reportado borrados de clips: 11 de 7.936 clips de habla perdidos (incluidos cuatro a 0 dB); el ruido intenso puede eliminar el contenido hablado (32,32% WER con babble a 0 dB).
- Las entradas largas pueden truncarse por el límite de 256 tokens o dividirse a mitad de palabra en ventanas de 30 segundos; los resultados pueden variar en los bordes.
- No produce timestamps ni etiquetas de hablante, lo que limita su uso en diarización o transcripción con marcas temporales.
- Riesgo de error en detalles críticos: las cantidades firmadas coincidieron 15/15 tras normalización pero solo 10/15 literalmente. El autor recomienda contrastar cantidades, nombres y otros datos relevantes con el audio.
- La evaluación local no establece el rendimiento en conjuntos de prueba privados; los subsets propietarios de Artificial Analysis (AA-AgentTalk) no se han medido.
- Licencia Apache 2.0 sin restricciones para uso comercial, pero la distribución depende de la disponibilidad del repositorio y del mantenimiento del formato binario.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, por lo que la comunidad no ha validado el rendimiento de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/argonrobotics-ai/corvo-mini
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano/tree/d99838e261282b5198596c33d7a106ca66230ff0
- Modelo multilingüe relacionado: https://huggingface.co/argonrobotics-ai/corvo
- Leaderboard Open ASR (instantánea del 30 de diciembre de 2026): https://huggingface.co/spaces/hf-audio/open_asr_leaderboard/tree/3502a5fd9026d4e7b3e2d436087ea08e88c88fb1
- Metodología de Artificial Analysis para speech-to-text: https://artificialanalysis.ai/methodology/speech-to-text
