# FunAudioLLM/Fun-ASR-Nano-2512

## Resumen

Fun-ASR-Nano-2512 es un modelo de reconocimiento automático del habla (ASR) end-to-end de tipo "nano", con 800 millones de parámetros, desarrollado por el equipo FunAudioLLM dentro del ecosistema FunASR. Resuelve la transcripción de voz a texto en chino, inglés y japonés, incluyendo variedades regionales: 26 acentos regionales del chino y siete grupos dialectales (wu, cantonés, min, hakka, gan, xiang y jin), además de acentos regionales en inglés y japonés.

Su relevancia radica en que ofrece una alternativa abierta a Whisper con licencia Apache 2.0, soporte de streaming y de hotwords (listas de palabras clave para sesgar la decodificación), y despliegue tanto en GPU con vLLM como en CPU mediante archivos GGUF y llama.cpp. El checkpoint hermano Fun-ASR-MLT-Nano-2512 amplía la cobertura a 31 idiomas.

El modelo se publicó en diciembre de 2025 y está entrenado con decenas de millones de horas de audio. La longitud de contexto, la arquitectura interna detallada y los formatos exactos de cuantización no están disponibles en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | end-to-end (ASR); arquitectura interna no disponible |
| Parámetros totales | 800M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (existen archivos GGUF para CPU) |
| Idiomas soportados | chino, inglés, japonés (checkpoint MLT: 31 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 6,1 GB; variante GGUF publicada aparte) |

## Arquitectura y entrenamiento

No se dispone de detalle sobre la arquitectura interna (transformer, encoder-decoder, etc.) en la información proporcionada. El modelo se describe como ASR end-to-end, con soporte de decodificación en streaming y de hotwords. El entrenamiento empleó decenas de millones de horas de audio para chino, inglés y japonés, cubriendo 26 acentos regionales chinos, siete grupos dialectales y acentos regionales de inglés y japonés. No se indica si hubo RLHF, DPO u otras fases de ajuste.

El checkpoint hermano Fun-ASR-MLT-Nano-2512, con los mismos 800M de parámetros, se entrenó con cientos de miles de horas y cubre 31 idiomas (entre ellos coreano, vietnamita, indonesio, tailandés, malayo, filipino, árabe, hindi y varios idiomas europeos). El ruso queda fuera de las listas publicadas de ambos modelos. El argumento de idioma guía la transcripción pero no cambia de checkpoint.

## Capacidades

- Reconocimiento de voz a texto en chino, inglés y japonés.
- Cobertura de 26 acentos regionales chinos y siete grupos dialectales, incluido el cantonés.
- Reconocimiento de letras de canciones y de rap.
- Decodificación en streaming para transcripción en tiempo real.
- Soporte de hotwords para sesgar el reconocimiento hacia términos concretos.
- Despliegue en GPU con vLLM y en CPU con GGUF y llama.cpp.
- No se indica soporte de tool calling, agentes ni otras modalidades (visión, audio generativo) en la información disponible.

## Casos de uso

- Subtitulado y transcripción de vídeo en chino con acentos regionales: el modelo cubre 26 acentos y siete dialectos, por lo que puede transcribir contenido de creadores de distintas regiones sin modelos separados.
- Atención al cliente por voz en chino e inglés: el soporte de streaming y hotwords permite reconocer nombres de producto y términos de dominio en tiempo real.
- Actas y notas de reuniones multilingües: con chino, inglés y japonés en un mismo checkpoint, se pueden transcribir reuniones mixtas sin cambiar de modelo.
- Reconocimiento de letras y contenido musical: la capacidad declarada de reconocimiento de letras y rap sirve para indexar catálogos musicales o generar subtítulos de vídeos musicales.
- Despliegue en dispositivos sin GPU: la variante GGUF con llama.cpp permite transcripción en CPU sin Python, útil en entornos de borde o servidores sin acelerador.
- Integración en pipelines de procesado de audio: al formar parte del ecosistema FunASR (ASR, VAD, puntuación, diarización de hablantes), se puede encadenar con detección de actividad de voz y diarización para transcribir grabaciones de múltiples hablantes.
- Transcripción de audio en japonés e inglés con acentos regionales: útil para archivos de centros de llamadas o contenido multimedia en esas lenguas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El model-index del autor aparece con la lista de resultados vacía.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 800M de parámetros, la inferencia en precisión completa requiere del orden de unos pocos GB, pero no se confirma el dato.
- GPU recomendadas: no disponible.
- Ejecución en CPU: sí, mediante archivos GGUF y llama.cpp, según la model card.
- Opciones de despliegue: vLLM (etiqueta del modelo), FunASR, llama.cpp con GGUF; no se mencionan Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Notas |
|---|---|---|---|---|
| Fun-ASR-Nano-2512 | 800M | chino, inglés, japonés (con dialectos y acentos) | Apache 2.0 | Streaming, hotwords, GGUF para CPU |
| Fun-ASR-MLT-Nano-2512 | 800M | 31 idiomas | Apache 2.0 | Checkpoint hermano para cobertura multilingüe amplia |
| Whisper (variantes) | no disponible en la información | multilingüe | no disponible en la información | La model card lo cita como alternativa ("whisper-alternative") |
| SenseVoiceSmall | no disponible en la información | no disponible en la información | no disponible en la información | Citado en la model card como ejemplo del demo |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint principal solo reconoce chino, inglés y japonés; para coreano, griego y el resto de los 31 idiomas hay que cargar Fun-ASR-MLT-Nano-2512.
- El ruso no está soportado en ninguno de los dos modelos.
- Cambiar el argumento de idioma no cambia de checkpoint: si se carga el modelo Nano, no se obtiene la cobertura multilingüe del MLT.
- No hay benchmarks publicados que permitan verificar el rendimiento frente a Whisper u otras alternativas.
- No se dispone de información sobre sesgos, tasas de alucinación ni límites de longitud de audio.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las dependencias del ecosistema FunASR.
- La arquitectura interna y los formatos de cuantización no están documentados en la información disponible, lo que dificulta estimar requisitos de hardware con precisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512
- Modelo en ModelScope: https://modelscope.cn/models/FunAudioLLM/Fun-ASR-Nano-2512
- Checkpoint multilingüe: https://huggingface.co/FunAudioLLM/Fun-ASR-MLT-Nano-2512
- Archivos GGUF: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-GGUF
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/FunAudioLLM/Fun-ASR-Nano
- Demo en ModelScope Studio: https://modelscope.cn/studios/FunAudioLLM/Fun-ASR-Nano
- Repositorio FunASR: https://github.com/modelscope/FunASR
- Repositorio Fun-ASR: https://github.com/QwenAudio/Fun-ASR
- Repositorio SenseVoice: https://github.com/QwenAudio/SenseVoice
- Repositorio FunClip: https://github.com/modelscope/FunClip
- Documentación FunASR: https://www.funasr.com/en/docs/
- Blog de despliegue con llama.cpp: https://www.funasr.com/en/blog/funasr-llama-cpp-whisper-cpp-alternative.html
- Guía de ejecución en CPU: https://github.com/QwenAudio/Fun-ASR/tree/main/runtime/llama.cpp#first-cpu-transcript
- Paper: https://arxiv.org/abs/2509.12508
