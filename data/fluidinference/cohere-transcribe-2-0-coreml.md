# FluidInference/cohere-transcribe-2.0-coreml

## Resumen

Cohere Transcribe 2.0 Core ML es la conversión a formato Core ML del modelo de reconocimiento automático del habla (ASR) Cohere Transcribe 2.0, desarrollado originalmente por Cohere Labs y adaptado por FluidInference para su uso en FluidAudio, una librería de audio para el ecosistema Apple. El modelo resuelve el problema de la transcripción de voz multilingüe en dispositivos Apple, aprovechando el Neural Engine y la CPU mediante Core ML, sin necesidad de conexión a servicios en la nube.

La arquitectura combina un codificador FastConformer de 48 capas con un decodificador autorregresivo de 8 capas con atención GQA (grouped-query attention), operando sobre ventanas de 35 segundos y soportando 14 idiomas con detección automática de lengua. El modelo base es la versión completa (no la variante Nano de 450M), y se distribuye exclusivamente en FP16 debido a que los pesos no toleran cuantización INT8 sin degradación severa de la salida del codificador.

La relevancia actual radica en que permite transcripción local, privada y de baja latencia en hardware Apple (iOS 17 / macOS 14 en adelante), con un rendimiento de hasta 22 veces tiempo real en un M5 Pro y una paridad token a token verificada contra la implementación de referencia en transformers sobre 28 clips de prueba FLEURS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador FastConformer (48 capas) + decodificador autorregresivo GQA (8 capas) con KV cache estática de 256 slots |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de 35 s; máximo 251 tokens de salida por ventana (prompt y salida comparten 256 slots) |
| Tipos de cuantizacion | Solo FP16 (INT8 descartado por colapso del codificador) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (`.mlmodelc` / `.mlpackage`), FP16; vocab.json con 16.384 entradas SentencePiece |

## Arquitectura y entrenamiento

El modelo es un sistema ASR encoder-decoder. El codificador es un FastConformer de 48 capas que procesa log-mel de 128 bins (ventana de 25 ms, hop de 10 ms, preénfasis 0.97, normalización por media/varianza sobre frames válidos) y proyecta la salida a la anchura del decodificador (1024 dimensiones, 438 frames válidos por ventana de 35 s). El decodificador es autorregresivo con 8 capas y atención GQA, con una KV cache estática de 256 slots compartida entre prompt y salida, y decodificación greedy hasta el token de fin de texto.

La conversión se realizó con transformers 5.27.0 (arquitectura `cohere_asr_v2`), coremltools 9.0 y torch 2.15. Se aplicaron tres cambios en tiempo de exportación para preservar la exactitud en FP16: las RMSNorm escalan por `max|x|` antes de elevar al cuadrado (el codificador presenta canales de activación masiva cercanos a 7.000 desde la capa 8, fuera del rango cuadrático de FP16), el decodificador obtiene cos/sin de RoPE desde tablas FP32 indexadas por `position_id`, y la atención del codificador se reexpresó con formas estáticas. No se dispone de información sobre el dataset de entrenamiento original, número de tokens ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Transcripción de voz a texto en 14 idiomas con detección automática de idioma (`<|unklang|>` o idioma forzado).
- Modo verbatim o clean (transcripción literal o con limpieza de muletillas y puntuación).
- Procesamiento de ventanas de audio de hasta 35 segundos por pasada, con encadenamiento para audio largo (chunks alineados por pausas en FluidAudio).
- Ejecución local en Neural Engine y CPU de Apple, sin dependencia de red.
- Integración mediante FluidAudio `CoherePipeline` con `model: .transcribe2`, o carga directa según el contrato de entrada/salida documentado.
- No se documenta soporte de tool calling, function calling, agentes ni multi-step reasoning (es un modelo ASR puro).
- No se documenta soporte de visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones en local: el modelo procesa audio en ventanas de 35 s con chunks alineados por pausas, permitiendo transcribir reuniones largas en un Mac sin enviar datos a la nube; en un M5 Pro, 147 s de inglés se transcriben en 6,6 s (22x tiempo real).
- Subtitulado y actas en aplicaciones iOS/macOS: al ejecutarse sobre Neural Engine con un footprint máximo de 4,2 GB, se integra en apps nativas para generar subtítulos o actas con privacidad por diseño.
- Atención al cliente y análisis de llamadas: la detección automática de idioma y el soporte de 14 lenguas permiten transcribir conversaciones multilingües sin seleccionar idioma manualmente, facilitando el análisis posterior.
- Documentación clínica o legal dictada: el modo verbatim preserva la literalidad del habla, adecuado para registros donde la fidelidad textual es requisito.
- Investigación lingüística y corpus multilingües: la paridad token a token con la referencia FP32 (28/28 en FLEURS) permite generar transcripciones reproducibles para estudios comparativos entre idiomas.
- Preprocesado de pipelines de voz en producción: la salida en texto estructurado y la latencia baja (8,5 ms por token en decodificador) permiten encadenar ASR con sistemas de resumen, búsqueda o moderación en el propio dispositivo.
- Accesibilidad: transcripción en tiempo casi real para personas con discapacidad auditiva en entornos Apple, con soporte de 14 idiomas y ejecución offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (WER, MMLU, etc.) en la información disponible. Los datos de rendimiento reportados son:

| Metrica | Valor |
|---|---|
| Paridad con transformers FP32 (FLEURS, 28 clips, 2 por idioma) | 28/28 token-idénticos (FP16, CPU + Neural Engine) |
| Paridad CLI Swift con front-end mel propio | 28/28 texto-idénticos |
| Codificador (M5 Pro, Neural Engine) | ~1,3 s por ventana de 35 s |
| Decodificador (M5 Pro) | 8,5 ms por token |
| Primer arranque | 29 s |
| Clip de 23,7 s (CLI FluidAudio, transcribeLong) | 1,70 s (14x tiempo real) |
| 147 s de inglés | 6,6 s (22x tiempo real) |
| 107 s de japonés (chunks de 20 s alineados por pausa) | 10,4 s (10x tiempo real) |
| Memoria residente máxima | 4,2 GB |

## Requisitos de hardware

- Almacenamiento: 4,3 GB de repo; codificador FP16 de 3,7 GB y decodificador de 289 MB.
- Memoria: pico residente de 4,2 GB en el CLI de FluidAudio; requiere hardware Apple con al menos esa memoria disponible.
- GPU/SoC recomendados: Apple Silicon (M5 Pro medido); se apoya en Neural Engine y CPU. No se documenta soporte para GPU NVIDIA ni AMD.
- Cabe en hardware consumer Apple: sí, en equipos con Neural Engine y macOS 14 / iOS 17 o superior; no aplica a GPUs de consumo tipo RTX 4090 por el formato Core ML.
- Opciones de despliegue: Core ML (`.mlmodelc`) vía FluidAudio `CoherePipeline` o carga directa; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplica a ASR Core ML).
- Latencia y throughput: ver tabla de benchmarks (hasta 22x tiempo real en inglés, 10x en japonés con chunks alineados por pausa).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Core ML (este) | no disponible | Ventanas 35 s, 251 tokens/ventana | 14 | Apache-2.0 | Core ML FP16 | FP16 obligatorio; 4,2 GB pico |
| Cohere Transcribe 2.0 Nano Core ML | 450M | Ventanas 35 s | 14 | Apache-2.0 | Core ML | ~45 MB footprint; 0,4–2,3 s por clip; tolera INT8 |
| Cohere Transcribe 03-2026 Core ML | no disponible | Ventanas 35 s | no disponible | Apache-2.0 | Core ML | Codificador INT8 ~1,2 s por ventana; referencia FP16 de 3,7 GB |
| Whisper (variantes) | no disponible en esta información | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Solo se distribuye en FP16: la cuantización INT8 colapsa la salida del codificador (coseno por frame hasta -0,66 / 0,01 frente a FP32), por lo que no es viable reducir el tamaño a 3,7 GB del codificador.
- Ventana máxima de 35 s por pasada y 251 tokens de salida por ventana; audios largos requieren chunking (FluidAudio alinea por pausas), lo que puede introducir errores en fronteras.
- Dependencia del ecosistema Apple: requiere iOS 17 / macOS 14 o superior y Neural Engine; no es desplegable en GPU NVIDIA ni en servidores Linux convencionales.
- Riesgo de alucinación inherente a modelos ASR autorregresivos, especialmente en audio con ruido, solapamiento de hablantes o idiomas no cubiertos.
- Sesgos no documentados en la información disponible; el rendimiento por idioma puede variar y solo se verificaron 2 clips por idioma en FLEURS.
- La licencia Apache-2.0 permite uso comercial, pero los pesos derivan de Cohere Transcribe 2.0 y deben respetarse las condiciones del modelo base.
- El primer arranque tarda 29 s, lo que afecta a la experiencia en aplicaciones interactivas si no se precarga el modelo.
- No se documentan capacidades de diarización de hablantes, timestamps por palabra ni tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/FluidInference/cohere-transcribe-2.0-coreml
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Variante Nano: https://huggingface.co/FluidInference/cohere-transcribe-2.0-nano-coreml
- Exportación 03-2026: https://huggingface.co/FluidInference/cohere-transcribe-03-2026-coreml
- FluidAudio (GitHub): https://github.com/FluidInference/FluidAudio
- Código de conversión: https://github.com/Alex-Wengg/model-lab/tree/main/models/cohere-transcribe-2.0-coreml
- Issue de FluidAudio: https://github.com/FluidInference/FluidAudio/issues/49#issuecomment-7488092745
