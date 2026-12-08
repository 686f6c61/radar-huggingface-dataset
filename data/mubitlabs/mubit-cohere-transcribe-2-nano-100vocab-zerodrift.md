# MubitLabs/Mubit-Cohere-Transcribe-2-Nano-100Vocab-ZeroDrift

## Resumen

Mubit-Cohere-Transcribe-2-Nano-100Vocab-ZeroDrift es un checkpoint de reconocimiento automático del habla (ASR) de 450 millones de parámetros publicado por MubitLabs, un ajuste fino del modelo base CohereLabs/cohere-transcribe-2.0-nano. Su objetivo es resolver un problema muy concreto: la transcripción fiable de vocabulario de dominio fuera del vocabulario habitual (nombres de fármacos clínicos, herramientas de infraestructura y SKUs de hardware) por parte de hablantes no vistos durante el entrenamiento, sin degradar el rendimiento general del modelo base.

El modelo se distribuye como un checkpoint autónomo, sin adaptadores ni hooks en tiempo de ejecución, en precisión BF16 y con licencia Apache 2.0. La innovación principal es el enfoque "zero-drift": el ajuste fino eleva la recuperación exacta de términos OOV en voces no vistas del 11,5 % al 81,0 % (+69,5 puntos porcentuales) y reduce el WER de dominio del 20,54 % al 3,69 %, manteniendo el WER de LibriSpeech test.clean prácticamente intacto (de 1,93 % a 2,02 %, es decir, +0,090 pp) y preservando alineación temporal de palabras a 10 ms con paridad exacta respecto al base.

Es relevante para desarrolladores que necesitan ASR especializado en dominios técnicos y sanitarios con marcas de tiempo a nivel de palabra, y que no pueden permitirse el colapso de rendimiento general típico de un ajuste fino ingenuo (el baseline naive dispara el WER de LibriSpeech a 161,96 %). El modelo está pensado para inglés y se integra vía `transformers` con `AutoModelForSpeechSeq2Seq`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (ASR seq2seq basada en CohereLabs/cohere-transcribe-2.0-nano) |
| Parametros totales | 455.985.527 (~450M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, 898,8 MB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado del checkpoint CohereLabs/cohere-transcribe-2.0-nano, un ASR seq2seq de aproximadamente 450M parámetros. MubitLabs no detalla en la model card la arquitectura interna del modelo base (número de capas, dimensión oculta, mecanismo de atención), por lo que ese dato queda como no disponible. El checkpoint se publica como modelo autónomo, sin adaptadores LoRA ni hooks de ejecución, con `trust_remote_code=False`, lo que simplifica el despliegue.

El entrenamiento se centró en 100 términos de dominio del mundo real (54 fármacos clínicos, 26 sistemas de infraestructura y bases de datos, 20 SKUs de semiconductores y redes), con el objetivo de mejorar la recuperación exacta en hablantes no vistos. La evaluación se realizó con decodificación greedy sobre 1x NVIDIA H100 80GB HBM3, recargando el checkpoint desde disco, sobre 200 enunciados hablados por dos voces no vistas (en-US-EmmaNeural y en-GB-RyanNeural) en plantillas de frase no vistas, 100 clips reales de LibriSpeech test.clean de 20 hablantes no vistos y pruebas de alineación temporal a 10 ms. La innovación técnica destacable es el control del "drift": el ajuste preserva el comportamiento del base en dominios generales (variación de WER de +0,090 pp) y mantiene paridad exacta de alineación forzada (0,000 ms de diferencia máxima), algo que el baseline de ajuste fino ingenuo no consigue.

## Capacidades

- Transcripción automática del habla en inglés con decodificación greedy.
- Reconocimiento exacto de vocabulario de dominio fuera de vocabulario: fármacos clínicos (ustekinumab, secukinumab, epcoritamab, glofitamab, mosunetuzumab, mirvetuximab, tisotumab), infraestructura (KubeVirt, Cilium, Milvus) y SKUs de hardware.
- Marcas de tiempo a nivel de palabra con resolución de 10 ms (`align_word_timestamps`).
- Alineación forzada (forced alignment) con paridad exacta respecto al modelo base.
- Generalización a hablantes no vistos y plantillas de frase no vistas.
- Preservación del rendimiento ASR general en inglés (LibriSpeech test.clean).
- Integración nativa con `transformers` mediante `AutoModelForSpeechSeq2Seq` y `AutoProcessor`.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de ASR.

## Casos de uso

- Documentación clínica dictada: transcripción de notas médicas donde aparecen nombres de fármacos biológicos y anticuerpos monoclonales; el modelo recupera términos como ustekinumab o secukinumab con una recall del 71,3 % en el subconjunto clínico, muy por encima del 7,4 % del base.
- Atención al cliente en soporte técnico: transcripción de llamadas donde se citan herramientas de infraestructura (KubeVirt, Cilium, Milvus) con una recall del 92,3 %, adecuada para generar tickets y bases de conocimiento a partir de audio.
- Gestión de inventario y soporte de hardware: identificación de SKUs de semiconductores y redes en grabaciones de almacén o soporte, con recall del 92,5 % en ese subconjunto.
- Subtitulado y búsqueda con marcas de tiempo: generación de transcripciones con timestamps de palabra a 10 ms para indexación y búsqueda dentro de vídeo o audio, útil en pipelines de medios.
- Verificación y control de calidad de transcripciones: uso de la alineación forzada para comparar transcripciones contra un glosario y detectar términos mal transcritos antes de publicar.
- Asistentes de voz para desarrolladores: dictado de comandos y nombres de sistemas en entornos de ingeniería, donde la exactitud de términos técnicos es crítica.
- Pipelines de datos de contacto sanitario: procesamiento por lotes de grabaciones de pacientes con vocabulario farmacológico, manteniendo un WER de dominio del 3,69 % frente al 20,54 % del base.

## Benchmarks y rendimiento

Evaluación con decodificación greedy sobre 1x NVIDIA H100 80GB HBM3, checkpoint recargado desde disco, `trust_remote_code=False`.

| Modelo | 100-Term Exact (voces no vistas) | Case-Exact (voces no vistas) | Domain WER (200 clips) | LibriSpeech test.clean WER (100 clips) | WER drift vs. base | Paridad alineación 10 ms |
|---|---:|---:|---:|---:|---:|---:|
| CohereLabs/cohere-transcribe-2.0-nano (base) | 11,5 % (23/200) | 6,0 % (12/200) | 20,54 % | 1,93 % | +0,000 pp | 100,0 % (0,000 ms) |
| Baseline de ajuste fino ingenuo | 87,0 % (174/200) | n/a | 104,08 % | 161,96 % | +160,027 pp | n/a |
| Mubit-Cohere-Transcribe-2-Nano-100Vocab-ZeroDrift | 81,0 % (162/200) | 76,0 % (152/200) | 3,69 % | 2,02 % | +0,090 pp | 100,0 % (0,000 ms) |

Desglose de recall en voces no vistas:

| Desglose | Recall base | Recall Mubit |
|---|---:|---:|
| Voz no vista U1 (en-US-EmmaNeural, 100 clips) | 6,0 % | 83,0 % |
| Voz no vista U2 (en-GB-RyanNeural, 100 clips) | 17,0 % | 79,0 % |
| Términos clínicos y farmacéuticos (108 clips) | 7,4 % | 71,3 % |
| Infraestructura y sistemas de desarrollo (52 clips) | 15,4 % | 92,3 % |
| SKUs de hardware y semiconductores (40 clips) | 17,5 % | 92,5 % |

Verificación de alineación temporal de palabras (`align_word_timestamps`, resolución 10 ms):

| Comprobación | Base | Mubit |
|---|---:|---:|
| Clips LibriSpeech autoalineados no vacíos (50 clips) | 100,0 % | 100,0 % |
| Clips LibriSpeech autoalineados sin error (50 clips) | 100,0 % (1.028/1.028 palabras) | 100,0 % (1.028/1.028 palabras) |
| Paridad exacta de alineación forzada vs. base | 100,0 % | 100,0 % (0,000 ms diff máx.) |
| Términos de vocabulario personalizado bien temporizados (30 clips) | 6,7 % (2/30) | 80,0 % (24/30) |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 1 GB para los pesos (898,8 MB) más overhead de activaciones y procesador de audio; cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: el modelo se evaluó en 1x NVIDIA H100 80GB HBM3, pero por tamaño es viable en RTX 4090, RTX 4080, RTX 3090, RTX 3060 (12 GB) y GPUs de portátil con 6-8 GB.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 4 GB de VRAM en BF16 o FP16.
- Opciones de despliegue: `transformers` con `AutoModelForSpeechSeq2Seq` y `AutoProcessor` (vía `dtype="auto"` y `device_map="auto"`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mubit-Cohere-Transcribe-2-Nano-100Vocab-ZeroDrift | ~450M | no disponible | 81,0 % recall exacta en voces no vistas; 3,69 % WER de dominio; 2,02 % WER LibriSpeech test.clean | apache-2.0 | Hugging Face (MubitLabs) |
| CohereLabs/cohere-transcribe-2.0-nano (base) | ~450M | no disponible | 11,5 % recall exacta en voces no vistas; 20,54 % WER de dominio; 1,93 % WER LibriSpeech test.clean | no disponible en la información | Hugging Face (CohereLabs) |
| Baseline de ajuste fino ingenuo | ~450M | no disponible | 87,0 % recall exacta; 104,08 % WER de dominio; 161,96 % WER LibriSpeech test.clean | no disponible | no disponible |

No se dispone de datos de otros modelos ASR comparables (por ejemplo Whisper) en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés (`en`); no se documentan otros idiomas.
- El vocabulario especializado está limitado a los 100 términos concretos del ajuste (54 fármacos, 26 sistemas de infraestructura, 20 SKUs); términos fuera de esa lista no se benefician de la mejora.
- La recall exacta en voces no vistas es del 81,0 %, no del 100 %; quedan fallos en términos de dominio, especialmente en el subconjunto clínico (71,3 %).
- Riesgo de alucinación y de transcripciones plausibles pero incorrectas en nombres propios y términos técnicos no cubiertos.
- El baseline de ajuste fino ingenuo muestra que un entrenamiento mal controlado puede degradar gravemente el rendimiento general (WER de LibriSpeech del 161,96 %); conviene validar cualquier reentrenamiento con conjuntos de retención.
- No se documentan sesgos demográficos ni acústicos específicos; la evaluación usa solo dos voces sintéticas no vistas y hablantes de LibriSpeech.
- Licencia Apache 2.0, que permite uso comercial, pero se recomienda revisar los términos del modelo base CohereLabs/cohere-transcribe-2.0-nano.
- No se documentan requisitos de contexto, latencia ni throughput, lo que limita la planificación de producción.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de uso en producción por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/MubitLabs/Mubit-Cohere-Transcribe-2-Nano-100Vocab-ZeroDrift
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio de transformers: https://github.com/huggingface/transformers
