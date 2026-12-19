# ConwayResearch/Underdog-Bark-3.0-Plus

## Resumen

Underdog Bark 3.0 Plus es un modelo de reconocimiento automático del habla (ASR) en inglés desarrollado por ConwayResearch (Loyal AI), afinado a partir de nvidia/parakeet-tdt-0.6b-v3. Con 0,6 mil millones de parámetros y un paquete de pesos de 180 MB, el modelo se posiciona como el sistema de transcripción open source más preciso por debajo de 1 GB en los siete conjuntos ingleses del Open ASR Leaderboard, con un WER medio del 4,76 %.

Su relevancia radica en la combinación de precisión y tamaño: supera a Parakeet TDT 0.6B v3 (4,94 %) y a Qwen3-ASR-0.6B (5,16 %), modelos entre 10 y 14 veces más grandes en descarga, y también a Whisper large-v3 (6,04 %). Está diseñado para inferencia en dispositivo (on-device), con soporte nativo para Apple Silicon mediante MLX y un runtime en Swift que no requiere Python. La licencia es CC-BY-NC-4.0, por lo que su uso comercial está restringido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo derivado de Parakeet TDT, arquitectura transformer con decodificación TDT) |
| Parametros totales | 0,6 B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos empaquetados en formato propietario `model.bark` de 180 MB, etiquetado como low-bit) |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-NC-4.0 (no comercial) |
| Formato de pesos | `model.bark` (formato propio empaquetado), carpeta MLX (`mlx/`), safetensors no disponible |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de nvidia/parakeet-tdt-0.6b-v3, un sistema ASR basado en transformer con decodificación Token-and-Duration Transducer (TDT). No se dispone de información detallada sobre la composición del dataset de ajuste, el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica destacable es el empaquetado de pesos en un único archivo `model.bark` de 180 MB que se descomprime en memoria en aproximadamente 2 segundos en Apple Silicon, produciendo pesos bit-idénticos a los que genera `bark_loader.py`. El modelo se ejecuta tanto con PyTorch (CPU, CUDA, MPS) como con MLX en Apple Silicon, y existe un runtime nativo en Swift que lo ejecuta sin Python. La versión Plus está orientada a transcripción literal, incluyendo muletillas y falsos arranques, a diferencia de la variante Clean.

## Capacidades

- Transcripción de voz a texto en inglés con alta precisión (WER medio del 4,76 % en el Open ASR Leaderboard).
- Manejo de habla disfluente: transcribe muletillas ("um", "uh"), reinicios y repeticiones tal como se pronuncian (WER del 3,21 % en DisfluencySpeech).
- Inferencia on-device en Apple Silicon mediante MLX, con un rendimiento de aproximadamente 41x tiempo real en un M2 (un minuto de audio en ~1,5 segundos).
- Ejecución con PyTorch en CUDA, CPU y MPS.
- Runtime nativo en Swift sin dependencia de Python, con verificación de integridad por SHA-256.
- No dispone de tool calling, capacidades de agente, visión, audio generativo ni modo de razonamiento; es exclusivamente un modelo ASR.

## Casos de uso

- Dictado en dispositivo para aplicaciones de escritorio en macOS: el modelo cabe en 180 MB y se ejecuta con MLX a 41x tiempo real en un M2, lo que permite transcripción local sin enviar audio a la nube.
- Transcripción de reuniones y llamadas: con un WER del 7,76 % en AMI, es adecuado para generar actas automáticas de reuniones en inglés, aunque los archivos largos deben dividirse en fragmentos por el crecimiento de memoria en mlx-audio.
- Subtitulado y transcripción de contenido audiovisual: el WER del 1,92 % en VoxPopuli lo hace apto para discurso parlamentario y contenido formal en inglés.
- Procesamiento de audio en pipelines de servidor con CUDA: la API de Python (`load_model` con `device="cuda"`) permite integrarlo en servicios de transcripción por lotes.
- Aplicaciones de accesibilidad: transcripción en tiempo real de conversaciones para personas con discapacidad auditiva, ejecutándose localmente en portátiles Apple.
- Análisis de grabaciones de atención al cliente: el modelo transcribe literalmente el habla disfluente, lo que resulta útil cuando se necesita el contenido exacto de la conversación para auditoría o análisis de calidad.
- Investigación en ASR: como referencia open source de 0,6 B parámetros con resultados competitivos frente a modelos de 2 a 24 B, sirve de base para experimentos de destilación y cuantización.

## Benchmarks y rendimiento

Word error rate (%) en los siete conjuntos ingleses del Open ASR Leaderboard (menor es mejor):

| Modelo | Descarga | LS clean | LS other | AMI | Earnings-22 | GigaSpeech | SPGISpeech | VoxPopuli | Media |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Bark 3.0 Pro | 1.254 MB | 1,38 | 3,11 | 7,16 | 5,65 | 7,46 | 3,54 | 1,70 | 4,29 |
| **Bark 3.0 Plus** | **180 MB** | 1,71 | 3,82 | 7,76 | 6,70 | 7,77 | 3,64 | 1,92 | 4,76 |
| Bark 3.0 | 163 MB | 1,89 | 4,08 | 7,82 | 7,05 | 7,95 | 3,72 | 2,05 | 4,94 |
| Phonon-2 | 164 MB | 1,73 | 3,92 | 9,32 | 6,96 | 8,35 | 3,70 | 2,46 | 5,21 |
| Granite Speech 5.0 470M (NC) | 946 MB | 1,45 | 2,67 | 7,31 | 8,23 | 8,37 | 1,75 | 4,67 | 4,92 |
| Parakeet TDT 0.6B v3 | 2.508 MB | 1,52 | 3,13 | 9,42 | 5,85 | 7,99 | 3,63 | 3,05 | 4,94 |
| Qwen3-ASR-0.6B | 1.876 MB | 1,70 | 4,01 | 9,33 | 7,83 | 7,62 | 2,74 | 2,90 | 5,16 |
| Whisper large-v3 | 9.261 MB | 1,56 | 3,52 | 13,63 | 7,99 | 8,35 | 2,71 | 4,53 | 6,04 |
| Whisper large-v3-turbo | 1.618 MB | 2,13 | 3,71 | 13,88 | 8,09 | 8,47 | 2,79 | 7,02 | 6,58 |

En DisfluencySpeech (250 clips de conversación no guionizada con muletillas contadas): Bark 3.0 Pro 2,95 %, Bark 3.0 3,15 %, Bark 3.0 Plus 3,21 %, Phonon-2 3,39 %.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 0,6 B parámetros y pesos de 180 MB, la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no disponible; el modelo se ha validado en Apple Silicon (M2) con MLX y soporta CUDA y CPU vía PyTorch.
- Cabe en GPU consumer: sí, por tamaño (0,6 B parámetros).
- Opciones de despliegue: `bark_loader.py` (PyTorch, dispositivos cuda/cpu/mps), `bark_mlx.py` (MLX en Apple Silicon), runtime nativo Swift de Loyal (sin Python), y mlx-audio estándar.
- Latencia y throughput: ~1,5 segundos por minuto de audio en un Apple M2 (41x tiempo real) con mlx-audio. En un M2 de 16 GB, un archivo de 10 minutos alcanzó un pico de ~15 GB de memoria con mlx-audio, por lo que se recomienda dividir grabaciones largas.

## Comparativa con modelos similares

| Modelo | Parámetros | Descarga | WER medio (Open ASR LB, EN) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bark 3.0 Plus | 0,6 B | 180 MB | 4,76 % | CC-BY-NC-4.0 | Hugging Face |
| Parakeet TDT 0.6B v3 | 0,6 B | 2.508 MB | 4,94 % | no disponible en la información | Hugging Face (NVIDIA) |
| Qwen3-ASR-0.6B | 0,6 B | 1.876 MB | 5,16 % | no disponible en la información | Hugging Face |
| Whisper large-v3 | no disponible | 9.261 MB | 6,04 % | no disponible en la información | Hugging Face (OpenAI) |
| Whisper large-v3-turbo | no disponible | 1.618 MB | 6,58 % | no disponible en la información | Hugging Face (OpenAI) |

Bark 3.0 Plus ofrece el mejor WER medio de la comparativa con el menor tamaño de descarga, pero su licencia no comercial limita su adopción frente a alternativas con licencias más permisivas.

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: prohibido el uso comercial sin autorización expresa del titular.
- Solo soporta inglés; no hay capacidades multilingües.
- El modelo transcribe literalmente el habla disfluente (muletillas, repeticiones); si se necesita texto limpio, debe usarse la variante Underdog Bark 3.0 Clean.
- Riesgo de alucinación en segmentos de audio con ruido, silencios prolongados o habla solapada; no se han publicado análisis específicos.
- Sesgos conocidos: no disponible.
- En mlx-audio estándar, la memoria crece con la duración del audio (pico de ~15 GB para 10 minutos en un M2 de 16 GB); es necesario trocear grabaciones largas.
- El formato de pesos `model.bark` es propietario y requiere `bark_loader.py` o el runtime de Loyal para desempaquetarse; no es directamente compatible con vLLM, llama.cpp, Ollama ni TGI.
- Los resultados de benchmarks de Bark no están publicados aún en el Open ASR Leaderboard; se han calculado con el código de puntuación del leaderboard.
- No se dispone de información sobre el dataset de ajuste ni sobre posibles sesgos de dominio.

## Enlaces

- Hugging Face: https://huggingface.co/ConwayResearch/Underdog-Bark-3.0-Plus
- Variante Clean: https://huggingface.co/ConwayResearch/Underdog-Bark-3.0-Clean
- Loyal AI: https://loyal.ai/
- Model Overview: https://loyal.ai/bark
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
