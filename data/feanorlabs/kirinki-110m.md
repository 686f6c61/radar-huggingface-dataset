# FeanorLabs/Kirinki-110M

## Resumen

Kirinki-110M es un modelo de reconocimiento automático del habla (ASR) en inglés desarrollado por FeanorLabs, con 110 millones de parámetros y orientado a la transcripción de dictado en dispositivos Apple. Se construye sobre `nvidia/parakeet-tdt_ctc-110m` (arquitectura FastConformer con decodificador TDT/CTC) y emplea `google/electra-small-discriminator` como componente auxiliar, probablemente para una etapa de corrección o edición de transcripciones. El modelo se distribuye en formato Core ML (además de ONNX y safetensors), lo que permite ejecutarlo en el Neural Engine de Apple Silicon, en iOS y macOS, incluso dentro de extensiones de teclado.

Su rasgo diferencial no es solo la transcripción: incorpora eliminación de disfluencias (muletillas, repeticiones, autocorrecciones del hablante) e ITN (inverse text normalization, es decir, convertir "veinticinco por ciento" en "25 %"), capacidades poco habituales en modelos ASR pequeños. El interés actual reside en que demuestra que un modelo de 110M puede ofrecer transcripción con WER del 2,54 % en LibriSpeech test-clean y, al mismo tiempo, limpiar el texto para dictado real, todo ejecutándose en local sin conexión ni GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador TDT/CTC (heredada de nvidia/parakeet-tdt_ctc-110m); componente auxiliar basado en google/electra-small-discriminator |
| Parametros totales | 110M (modelo base Kirinki-110M); el pipeline completo incluye además un módulo de edición de 14M (Edit-14M) y una etapa ITN v2 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR por segmentos de audio; la longitud máxima de audio no se especifica) |
| Tipos de cuantizacion | no disponible (se distribuyen artefactos Core ML, ONNX y safetensors; no se detallan niveles de cuantización) |
| Idiomas soportados | inglés (en) |
| Licencia | cc-by-4.0-and-apache-2.0 (CC BY 4.0 y Apache 2.0) |
| Formato de pesos | Core ML, ONNX, safetensors, NeMo |

## Arquitectura y entrenamiento

Kirinki-110M parte de `nvidia/parakeet-tdt_ctc-110m`, un modelo FastConformer (variante de Conformer optimizada para eficiencia en ASR) con decodificador híbrido TDT (Token-and-Duration Transducer) y CTC. El modelo se ha ajustado o extendido con un módulo adicional de edición de 14M parámetros ("Edit-14M") y una etapa de normalización inversa de texto ("ITN v2"), que en conjunto permiten no solo transcribir sino también eliminar disfluencias del habla espontánea y normalizar números, entidades y formatos. El componente `google/electra-small-discriminator` figura como modelo base secundario, lo que apunta a su uso como clasificador o corrector en la etapa de edición.

Los datos de ajuste y evaluación mencionados en la model card incluyen `openslr/librispeech_asr`, `hf-audio/esb-datasets-test-only-sorted` (conjunto estándar de evaluación ASR de Hugging Face), `amaai-lab/DisfluencySpeech` (habla con disfluencias), `VoiceArena/Dictation_Dataset` y `VoiceArena/Entity_ASR_Dataset`. No se especifica el número de tokens de audio, la composición exacta del dataset de entrenamiento ni si se emplearon técnicas de RLHF o DPO (poco habituales en ASR). El repositorio pesa 0,9 GB e incluye artefactos Core ML para Apple Silicon, ONNX y safetensors.

## Capacidades

- Reconocimiento automático del habla en inglés con decodificación TDT/CTC.
- Eliminación de disfluencias y autocorrecciones del hablante (filler removal), orientada a dictado.
- Normalización inversa de texto (ITN): conversión de números, porcentajes, fechas y entidades a formatos escritos.
- Reconocimiento de entidades en el flujo de transcripción (tag `Entity_ASR_Dataset`).
- Ejecución en Neural Engine de Apple Silicon (iOS, macOS), incluida la integración en extensiones de teclado.
- Exportación a Core ML, ONNX y safetensors para distintos entornos de despliegue.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de visión o audio más allá de ASR.
- Capacidad multilingüe: limitada a inglés.

## Casos de uso

- Dictado en iOS y macOS: el modelo puede ejecutarse en el Neural Engine dentro de una extensión de teclado, transcribiendo voz a texto sin conexión y limpiando muletillas, lo que lo hace adecuado para apps de notas y correo en dispositivos Apple.
- Transcripción de reuniones y llamadas: con WER del 12,97 % en AMI Meeting Corpus y 10,13 % en Earnings22, es viable para actas automáticas en inglés donde se tolera cierto error y se valora la eliminación de disfluencias.
- Subtitulado y transcripción de contenido audiovisual: el WER de 3,97 % en TED-LIUM v3 y 3,89 % en VoxPopuli lo hace apto para charlas y discursos en inglés con buena calidad de audio.
- Atención al cliente y centros de contacto: la etapa ITN y el reconocimiento de entidades permiten extraer números de pedido, importes y fechas directamente del habla del cliente en inglés.
- Accesibilidad y entrada por voz en apps móviles: al caber en un dispositivo con Neural Engine y pesar menos de 1 GB en el repo, se integra en apps de accesibilidad para personas con movilidad reducida.
- Pipelines de transcripción por lotes en servidor: la exportación a ONNX permite desplegar el modelo en entornos Linux con CPU o GPU para procesar grabaciones en inglés (pódcast, soporte, formación).
- Evaluación de calidad de audio y agentes de voz: el WER en URGENT 2024 (7,07 % limpio, 15,70 % ruidoso) sirve como referencia para medir robustez en condiciones reales.

## Benchmarks y rendimiento

Resultados declarados por el autor (WER con normalización Open ASR, no verificados):

| Dataset | WER (%) |
|---|---|
| LibriSpeech test-clean | 2,54 |
| LibriSpeech test-other | 5,41 |
| SPGISpeech test | 2,61 |
| VoxPopuli (AA-Cleaned) | 3,89 |
| TED-LIUM v3 test | 3,97 |
| Voice Arena Monsoon (en-IN) | 5,97 |
| GigaSpeech (Cleaned) | 9,49 |
| Earnings22-Cleaned-AA-chunked | 10,13 |
| AMI Meeting Corpus (Cleaned) | 12,97 |
| URGENT 2024 (Clean) | 7,07 |
| URGENT 2024 (Noisy) | 15,70 |
| DisfluencySpeech (transcript_c, Kirinki-110M + Edit-14M) | 8,93 (Open ASR) / 10,08 (filler-preserving) |
| VoiceArena Dictation (intended_text, + Edit-14M + ITN v2) | 7,88 (Open ASR) / 8,69 (ITN-normalized) / 8,91 (Basic) |
| VoiceArena Entity ASR (7 acentos ingleses, + ITN v2) | 19,62 (Open ASR) |

No se han publicado en la información disponible resultados comparativos con otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo de 110M parámetros, la inferencia en FP32 ronda los 440 MB de pesos; en FP16 aproximadamente 220 MB. El repo completo ocupa 0,9 GB por incluir múltiples formatos y módulos auxiliares.
- GPU recomendadas: no requiere GPU dedicada; está diseñado para Neural Engine de Apple Silicon (M1 y posteriores, A-series recientes en iOS). En servidor, cualquier GPU con más de 1 GB de VRAM es suficiente.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (RTX 3060 o superior) y en GPUs integradas.
- Opciones de despliegue: Core ML (iOS/macOS), ONNX Runtime, NeMo (formato original), y potencialmente llama.cpp no aplica (no es un modelo de lenguaje). Para servidor, ONNX Runtime o NeMo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / audio | WER LibriSpeech clean | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kirinki-110M | 110M | no disponible | 2,54 % | CC BY 4.0 + Apache 2.0 | Core ML, ONNX, safetensors |
| nvidia/parakeet-tdt_ctc-110m | 110M | no disponible | no disponible en esta ficha | no disponible | NeMo / Hugging Face |
| Whisper small (OpenAI) | 244M | 30 s por segmento | ~3,4 % (referencia pública) | MIT | múltiples formatos |
| Whisper base (OpenAI) | 74M | 30 s por segmento | ~5,0 % (referencia pública) | MIT | múltiples formatos |

Nota: los valores de Whisper son referencias públicas habituales y no proceden de la información proporcionada; se incluyen solo como orientación. Kirinki-110M destaca por su integración nativa con Apple Silicon y por las etapas de limpieza de disfluencias e ITN, ausentes en Whisper.

## Limitaciones y advertencias

- Solo soporta inglés; no está entrenado para otros idiomas.
- Los WER declarados no están verificados (`verified: false` en el model-index) y proceden del propio autor.
- El rendimiento cae notablemente en audio ruidoso (URGENT 2024 Noisy: 15,70 %) y en reuniones multiparte (AMI: 12,97 %).
- El WER en VoiceArena Entity ASR con siete acentos ingleses es alto (19,62 %), lo que indica menor robustez ante variación acentual y entidades.
- Riesgo de alucinación en segmentos de silencio o ruido, común en modelos ASR; no se documenta mitigación específica.
- La licencia dual CC BY 4.0 y Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los modelos base (parakeet y electra) por si imponen restricciones adicionales.
- No se documentan sesgos demográficos ni evaluación por género, edad o acento más allá de los datasets citados.
- Al ser un modelo ASR, no debe usarse para generación de texto ni razonamiento; su ámbito es exclusivamente transcripción y normalización.
- La longitud máxima de audio y el comportamiento con audio de larga duración no están especificados.

## Enlaces

- Hugging Face: https://huggingface.co/FeanorLabs/Kirinki-110M
- Modelo base ASR: https://huggingface.co/nvidia/parakeet-tdt_ctc-110m
- Modelo base auxiliar: https://huggingface.co/google/electra-small-discriminator
- Dataset LibriSpeech: https://huggingface.co/datasets/openslr/librispeech_asr
- Dataset ESB (evaluación ASR): https://huggingface.co/datasets/hf-audio/esb-datasets-test-only-sorted
- Dataset DisfluencySpeech: https://huggingface.co/datasets/amaai-lab/DisfluencySpeech
- Dataset VoiceArena Dictation: https://huggingface.co/datasets/VoiceArena/Dictation_Dataset
- Dataset VoiceArena Entity ASR: https://huggingface.co/datasets/VoiceArena/Entity_ASR_Dataset
