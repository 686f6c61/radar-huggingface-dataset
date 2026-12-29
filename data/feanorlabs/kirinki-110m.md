# FeanorLabs/Kirinki-110M

## Resumen

Kirinki-110M es un modelo de reconocimiento automático del habla (ASR) en inglés desarrollado por FeanorLabs, construido a partir de `nvidia/parakeet-tdt_ctc-110m` y del discriminador `google/electra-small-discriminator`. Está pensado para dictado en dispositivo (on-device): se distribuye en Core ML, ONNX y safetensors, con etiquetas explícitas para Apple Silicon, Neural Engine, iOS, macOS, Android y extensiones de teclado. Resuelve un problema muy concreto del dictado real: eliminar muletillas y autocorrecciones espontáneas del habla, aplicar normalización inversa de texto (ITN) para entidades y números, y hacerlo con un modelo de ~110 M de parámetros que quepa en un dispositivo móvil.

La relevancia actual está en que la mayoría de los ASR de alta precisión (Whisper large, Parakeet grandes) no son viables en un teclado de iOS o en un móvil sin conexión. Kirinki-110M mantiene una arquitectura FastConformer con decodificación TDT/CTC y añade módulos auxiliares de edición/limpieza (referidos en la model card como Edit-14M e ITN v2) para convertir transcripciones literales en texto dictado utilizable.

El modelo se publica bajo licencia doble CC-BY-4.0 y Apache-2.0, con 1,0 GB de tamaño de repositorio y 517 descargas y 34 likes en el momento de la consulta. Solo soporta inglés.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) con decodificación híbrida TDT y CTC, estilo NeMo/Parakeet; pipeline con módulos auxiliares de edición de disfluencias e ITN |
| Parametros totales | aproximadamente 110 M (según el nombre y el modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no se especifica la ventana de audio máxima en la información proporcionada) |
| Tipos de cuantizacion | no disponible (se publican artefactos Core ML, ONNX y safetensors, pero no se detallan las precisiones) |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 y Apache-2.0 (doble) |
| Formato de pesos | Core ML, ONNX, safetensors, NeMo |

## Arquitectura y entrenamiento

Kirinki-110M parte de `nvidia/parakeet-tdt_ctc-110m`, un modelo FastConformer con capas de decodificación TDT (Token-and-Duration Transducer) y CTC, y de `google/electra-small-discriminator` como componente adicional. La tubería de inferencia incluye etapas posteriores de edición orientadas al dictado: eliminación de disfluencias y autocorrección de habla, y normalización inversa de texto (ITN) para números y entidades. Estos módulos se citan en los resultados como "Edit-14M" e "ITN v2", lo que sugiere un componente adicional de unos 14 M de parámetros para la edición.

Los datos de entrenamiento y evaluación declarados incluyen `openslr/librispeech_asr`, `hf-audio/esb-datasets-test-only-sorted`, `amaai-lab/DisfluencySpeech`, `VoiceArena/Dictation_Dataset` y `VoiceArena/Entity_ASR_Dataset`. No se especifican en la información disponible el número total de horas de audio, la composición exacta del dataset de entrenamiento ni si se aplicó RLHF o DPO (no son técnicas habituales en ASR). Tampoco se detallan innovaciones adicionales más allá del pipeline de edición sobre TDT/CTC.

## Capacidades

- Reconocimiento automático del habla en inglés con salida de texto plano.
- Decodificación híbrida TDT y CTC, lo que permite opciones de baja latencia (transductor) y de simplicidad de implementación (CTC).
- Eliminación de muletillas y autocorrecciones en dictado (disfluency removal / self-correction).
- Normalización inversa de texto (ITN) para números, fechas y entidades.
- Ejecución en dispositivo en Apple Silicon con Neural Engine, además de exportaciones a ONNX para Android.
- Integración pensada para extensiones de teclado en iOS y Android y apps de escritorio en macOS.
- No dispone de tool calling, razonamiento multi-paso, capacidades de agente, visión, audio (más allá del propio ASR) ni modo de razonamiento explícito, por su naturaleza de modelo ASR pequeño y específico.

## Casos de uso

- Dictado por voz en teclados móviles (iOS/Android): el modelo está empaquetado en Core ML y ONNX y su tamaño de ~110 M permite ejecutarlo en el dispositivo sin depender de la nube. El módulo de disfluencias convierte un dictado con "eh, perdón, quiero decir martes" en "martes", que es exactamente el comportamiento esperado por un usuario de teclado.
- Transcripción de notas de voz en apps de productividad para macOS y iOS: al usar Neural Engine y Core ML, se puede integrar en una app nativa sin enviar audio a servidores, reduciendo latencia y cumpliendo requisitos de privacidad.
- Subtitulado o transcripción de reuniones en inglés con limpieza de habla espontánea: los benchmarks en AMI (WER 12,97) y TED-LIUM v3 (WER 3,97) indican que es utilizable en grabaciones limpias y moderadamente limpias de discurso continuo.
- Extracción de entidades y normalización en dictado de contactos o direcciones: la pipeline con ITN v2 se evalúa en `VoiceArena/Entity_ASR_Dataset` (WER 19,62 en siete acentos ingleses), por lo que puede servir para formularios de entrada por voz con post-procesado de entidades.
- Transcripción de audio de podcast o entrevistas en inglés para indexación: con WER 2,54 en LibriSpeech test-clean y 5,41 en test-other, el modelo ofrece una relación precisión/tamaño adecuada para pipelines de bajo coste.
- Transcripción en dispositivos edge sin GPU: las exportaciones ONNX permiten ejecutarlo en CPUs ARM de Android o en mini-PC, útil para aplicaciones embebidas de captura de voz.
- Filtrado de muletillas para entrenar o anotar datos de habla espontánea: el módulo de edición puede usarse como paso de limpieza previo a otros pipelines de datos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, métrica WER con Open ASR norm):

| Dataset | WER |
|---|---|
| LibriSpeech (test-clean) | 2,54 |
| LibriSpeech (test-other) | 5,41 |
| SPGISpeech (test) | 2,61 |
| VoxPopuli (AA-Cleaned) | 3,89 |
| TED-LIUM v3 (test) | 3,97 |
| Voice Arena Monsoon (en-IN) | 5,97 |
| URGENT 2024 (Clean) | 7,07 |
| GigaSpeech (Cleaned) | 9,49 |
| Earnings22-Cleaned-AA-chunked | 10,13 |
| AMI Meeting Corpus (Cleaned) | 12,97 |
| URGENT 2024 (Noisy) | 15,70 |
| DisfluencySpeech, transcript_c (Kirinki-110M + Edit-14M) | 8,93 (filler-preserving: 10,08) |
| VoiceArena Dictation, intended_text (+ Edit-14M + ITN v2) | 7,88 (ITN-normalized: 8,69; Basic: 8,91) |
| VoiceArena Entity ASR (7 acentos ingleses, + ITN v2) | 19,62 |

No hay comparación directa publicada en la información disponible contra otros modelos de la misma categoría; los resultados son únicamente los declarados por el autor y están marcados como "verified: false".

## Requisitos de hardware

- VRAM/huella de memoria estimada: no disponible de forma explícita; con 110 M de parámetros, la inferencia cabría en pocos cientos de MB en FP16/int8, pero la model card no publica cifras de pico de memoria.
- Dispositivos recomendados: Apple Silicon (Neural Engine) para iOS/macOS, y Android con ejecución ONNX en CPU o NPU.
- Cabe en GPU de consumo: no se han publicado pruebas con RTX 4090, etc., pero el tamaño lo haría viable en cualquier GPU moderna; no obstante, el formato principal (Core ML) apunta a ejecución en dispositivo, no a servidor GPU.
- Opciones de despliegue: Core ML (runtime nativo de Apple), ONNX Runtime (Android y multiplataforma), NeMo (modelo base), y previsiblemente llama.cpp/Ollama/vLLM no aplican porque no es un modelo de lenguaje generativo. TGI no aplica.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kirinki-110M | ~110 M | no disponible | en | CC-BY-4.0 y Apache-2.0 | Core ML, ONNX, safetensors, NeMo |
| nvidia/parakeet-tdt_ctc-110m | 110 M | no disponible | en | no disponible en esta ficha | Hugging Face (modelo base) |
| Whisper small (referencia de categoría) | ~244 M | 30 s de audio | multilingüe | MIT (habitual) | amplia |
| Moonshine / modelos edge similares | no disponible | no disponible | en | no disponible | no disponible |

La comparación se limita al modelo base declarado (Parakeet 110M) y a referencias de categoría; no hay cifras de WER de los competidores en la información disponible para una comparación cuantitativa directa.

## Limitaciones y advertencias

- Solo inglés: no soporta castellano ni otros idiomas, pese a que la ficha y el público objetivo puedan tener esa expectativa.
- Los WER empeoran notablemente en audio ruidoso (URGENT Noisy: 15,70) y en reuniones con solapamiento (AMI: 12,97), además de en acentos no estadounidenses (Entity ASR: 19,62).
- Las métricas de la model card están declaradas por el autor y figuran como no verificadas (`verified: false`).
- La licencia es doble (CC-BY-4.0 y Apache-2.0), lo que permite uso comercial con atribución; conviene revisar el archivo LICENSE del repositorio para las condiciones exactas de cada artefacto.
- El modelo está orientado a dictado y ASR de línea corta/media; no es un modelo de lenguaje y no debe usarse para generación, razonamiento o agentes.
- Riesgo de alucinación en segmentos de silencio o ruido extremo, como es habitual en TDT/CTC entrenados sobre datasets limpios y de habla espontánea.
- La cadena de módulos (Edit-14M, ITN v2) implica varias etapas; los resultados que combinan Kirinki-110M con esos módulos no equivalen al rendimiento del modelo base por sí solo.
- No se documentan sesgos por acento, género o edad más allá de las métricas por dataset; los resultados en VoiceArena Monsoon (en-IN) y URGENT sugieren una degradación fuera de inglés estadounidense.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FeanorLabs/Kirinki-110M
- Modelo base NVIDIA Parakeet TDT/CTC 110M: https://huggingface.co/nvidia/parakeet-tdt_ctc-110m
- Modelo base Electra small discriminator: https://huggingface.co/google/electra-small-discriminator
- Datasets citados: https://huggingface.co/datasets/openslr/librispeech_asr, https://huggingface.co/datasets/hf-audio/esb-datasets-test-only-sorted, https://huggingface.co/datasets/amaai-lab/DisfluencySpeech, https://huggingface.co/datasets/VoiceArena/Dictation_Dataset, https://huggingface.co/datasets/VoiceArena/Entity_ASR_Dataset
- No se han encontrado papers, blogs o repositorios adicionales en la información proporcionada.
