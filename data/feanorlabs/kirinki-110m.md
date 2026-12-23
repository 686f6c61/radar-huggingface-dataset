# FeanorLabs/Kirinki-110M

## Resumen

Kirinki-110M es un modelo de reconocimiento automático del habla (ASR) en inglés desarrollado por FeanorLabs, orientado específicamente a la dictación en dispositivos Apple. Se construye sobre el modelo base nvidia/parakeet-tdt_ctc-110m (arquitectura FastConformer con decodificación TDT/CTC) y añade componentes de post-procesado para eliminar disfluencias, gestionar autocorrecciones del hablante e invertir la normalización de texto (ITN). El modelo se distribuye en formato Core ML, con variantes ONNX y safetensors, y está optimizado para ejecutarse en el Neural Engine de Apple Silicon, tanto en iOS como en macOS.

Con 110 millones de parámetros, Kirinki-110M ocupa un nicho muy concreto: la transcripción de voz de baja latencia y alta precisión en teclados virtuales y extensiones de teclado. Su relevancia actual radica en que combina un modelo ASR compacto con módulos adicionales (Edit-14M e ITN v2) que resuelven problemas típicos de la dictación real, como las muletillas, las repeticiones y la corrección espontánea, sin necesidad de un modelo de lenguaje externo de gran tamaño.

La licencia dual cc-by-4.0 y Apache-2.0 y el tamaño reducido del repositorio (0,9 GB) lo hacen atractivo para integración en aplicaciones de terceros, aunque su alcance se limita al inglés y a un ecosistema de despliegue muy específico (Core ML y Apple Silicon).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) con decodificacion TDT/CTC; pipeline con modulos Edit-14M e ITN v2 |
| Parametros totales | 110M (modelo ASR base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR, ventana de audio no especificada) |
| Tipos de cuantizacion | no disponible (se distribuye en Core ML, ONNX y safetensors; no se detallan niveles de cuantizacion) |
| Idiomas soportados | ingles (en) |
| Licencia | cc-by-4.0-and-apache-2.0 |
| Formato de pesos | Core ML, ONNX, safetensors, NeMo |

## Arquitectura y entrenamiento

Kirinki-110M parte de nvidia/parakeet-tdt_ctc-110m, un modelo FastConformer de 110M parámetros con decodificación híbrida TDT (Token-and-Duration Transducer) y CTC. Sobre esa base, FeanorLabs incorpora un módulo de edición denominado Edit-14M, entrenado para eliminar disfluencias y gestionar autocorrecciones del hablante, y un módulo de normalización inversa de texto (ITN v2) que convierte formas habladas en representaciones escritas canónicas (números, entidades, formatos). También se menciona google/electra-small-discriminator como modelo base auxiliar, presumiblemente para tareas de discriminación o clasificación dentro del pipeline.

Los datos de entrenamiento y ajuste incluyen openslr/librispeech_asr, hf-audio/esb-datasets-test-only-sorted, amaai-lab/DisfluencySpeech, VoiceArena/Dictation_Dataset y VoiceArena/Entity_ASR_Dataset. No se especifica el número total de tokens de audio ni la composición exacta del dataset de entrenamiento. La model card no detalla si hubo RLHF, DPO ni otras técnicas de alineación; al tratarse de un modelo ASR, el entrenamiento se basa en objetivos supervisados de transcripción y edición.

## Capacidades

- Reconocimiento automático del habla en inglés con decodificación TDT/CTC.
- Eliminación de disfluencias (muletillas, repeticiones, falsos arranques) mediante el módulo Edit-14M.
- Gestión de autocorrecciones del hablante (el hablante se corrige a sí mismo y el modelo produce la transcripción final corregida).
- Normalización inversa de texto (ITN v2): conversión de formas habladas a formatos escritos (números, entidades, fechas, etc.).
- Optimización para Apple Silicon: ejecución en Neural Engine, integración en iOS y macOS, y uso en extensiones de teclado.
- Exportación a Core ML, ONNX y safetensors para distintos entornos de despliegue.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de ASR.

## Casos de uso

- Dictado en teclados virtuales de iOS y macOS: el modelo se integra como extensión de teclado y transcribe voz en tiempo real en el Neural Engine, con latencia baja y sin salir del dispositivo, lo que preserva la privacidad del usuario.
- Transcripción de notas de voz en aplicaciones de productividad: al eliminar disfluencias y aplicar ITN, el texto resultante es directamente utilizable en documentos, listas y correos sin post-edición manual.
- Accesibilidad para personas con movilidad reducida: sustituye la entrada por teclado en formularios y campos de texto mediante dictado continuo con corrección de autocorrecciones.
- Procesamiento de grabaciones de reuniones en inglés: el modelo transcribe audio de reuniones (evaluado en AMI Meeting Corpus con WER de 12,97) y produce texto limpio para actas o búsqueda.
- Transcripción de contenido audiovisual en inglés: aplicable a subtitulado y generación de transcripciones de podcasts, entrevistas o vídeos, con la ventaja de ejecutarse localmente en Mac.
- Integración en pipelines de datos de voz: al exportarse a ONNX y safetensors, puede usarse en servidores para preprocesar corpus de audio en inglés antes de tareas de etiquetado o análisis.
- Dictado de entidades y datos estructurados: el módulo ITN v2 y el dataset VoiceArena/Entity_ASR_Dataset apuntan a escenarios donde el usuario dicta nombres, direcciones o cifras que deben normalizarse correctamente.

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
| DisfluencySpeech (cleaned transcript_c, Kirinki-110M + Edit-14M) | 8,93 (Open ASR) / 10,08 (filler-preserving) |
| VoiceArena Dictation (intended_text, Kirinki-110M + Edit-14M + ITN v2) | 7,88 (Open ASR) / 8,69 (ITN-normalized) / 8,91 (Basic) |
| VoiceArena Entity ASR (7 acentos ingleses, + ITN v2) | 19,62 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 110M parámetros, la huella de memoria es reducida; en FP16 rondaría los 220-250 MB de pesos, más buffers de activación. No se proporcionan cifras oficiales de VRAM.
- GPU recomendadas: el modelo está optimizado para Apple Silicon (Neural Engine en chips M1/M2/M3/M4 y equivalentes en iPhone/iPad). No se documentan requisitos para GPU NVIDIA o AMD.
- Cabe en GPU consumer: sí, por tamaño; pero el despliegue previsto es Core ML en Apple Silicon, no CUDA.
- Opciones de despliegue: Core ML (iOS/macOS), ONNX Runtime, NeMo (formato original), safetensors para integración en frameworks Python. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ASR de este tipo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER LibriSpeech test-clean | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kirinki-110M | 110M | no disponible | 2,54 | cc-by-4.0 + Apache-2.0 | Hugging Face, Core ML, ONNX |
| nvidia/parakeet-tdt_ctc-110m | 110M | no disponible | no disponible en esta ficha | no disponible | Hugging Face, NeMo |
| Whisper small (OpenAI) | 244M | 30 s de audio | ~3,4 (referencia habitual) | MIT | Hugging Face, múltiples runtimes |
| Whisper base (OpenAI) | 74M | 30 s de audio | ~5,0 (referencia habitual) | MIT | Hugging Face, múltiples runtimes |

Nota: los valores de Whisper son referencias orientativas de la literatura; no se han extraído de la información proporcionada para este modelo. La comparativa con parakeet-tdt_ctc-110m es directa porque Kirinki-110M se construye sobre él, pero no se dispone de sus métricas en esta ficha.

## Limitaciones y advertencias

- Solo soporta inglés; no está entrenado ni validado para otros idiomas.
- Los WER en dominios ruidosos o conversacionales son elevados (URGENT 2024 Noisy: 15,70; AMI: 12,97; VoiceArena Entity ASR: 19,62), lo que limita su uso en entornos con ruido o acentos no representados.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados; deben tomarse con cautela.
- La licencia dual cc-by-4.0 y Apache-2.0 debe revisarse en el archivo LICENSE del repositorio para confirmar las condiciones exactas de uso comercial y atribución.
- El despliegue está fuertemente orientado a Core ML y Apple Silicon; fuera de ese ecosistema, el rendimiento y la integración pueden no estar optimizados.
- No se documentan mecanismos de mitigación de sesgos ni evaluación de equidad por acento o género; el WER elevado en VoiceArena Entity ASR (7 acentos) sugiere variabilidad entre acentos.
- Riesgo de alucinación en pasajes de audio ambiguo o silencioso, común en modelos ASR; no se documentan medidas específicas para mitigarlo.
- No se especifican límites de longitud de audio ni segmentación; el comportamiento con audios muy largos no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/FeanorLabs/Kirinki-110M
- Modelo base ASR: https://huggingface.co/nvidia/parakeet-tdt_ctc-110m
- Modelo base auxiliar: https://huggingface.co/google/electra-small-discriminator
- Dataset LibriSpeech: https://huggingface.co/datasets/openslr/librispeech_asr
- Dataset ESB: https://huggingface.co/datasets/hf-audio/esb-datasets-test-only-sorted
- Dataset DisfluencySpeech: https://huggingface.co/datasets/amaai-lab/DisfluencySpeech
- Dataset Dictation: https://huggingface.co/datasets/VoiceArena/Dictation_Dataset
- Dataset Entity ASR: https://huggingface.co/datasets/VoiceArena/Entity_ASR_Dataset
