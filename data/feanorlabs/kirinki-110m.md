# FeanorLabs/Kirinki-110M

## Resumen

Kirinki-110M es un modelo de reconocimiento automático del habla (ASR) en inglés desarrollado por FeanorLabs, con 110 millones de parámetros y construido sobre la arquitectura FastConformer con decodificación híbrida TDT/CTC heredada de NVIDIA Parakeet. La innovación principal no está en la arquitectura acústica, sino en el posprocesado: integra eliminación de disfluencias, resolución de autocorrecciones y normalización inversa de texto (ITN) para producir transcripciones limpias y listas para usar, en lugar de transcripciones literales.

El modelo está empaquetado específicamente para el ecosistema Apple: pesos en Core ML orientados a Neural Engine en Apple Silicon, con exportaciones adicionales en ONNX y safetensors. Su caso de uso declarado es la dictación en iOS y macOS mediante extensiones de teclado, donde la latencia y el consumo energético son críticos y no es viable depender de la nube.

Es relevante ahora porque combina un backbone de 110M parámetros (muy compacto) con calidad competitiva en ASR en inglés (WER de 2,54 en LibriSpeech test-clean) y añade el tratamiento de disfluencias, un problema práctico que la mayoría de modelos ASR dejan sin resolver y que degrada la experiencia de dictado en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder-conformer) con decodificador híbrido TDT + CTC; modelo base NVIDIA Parakeet TDT/CTC 110M; módulo de edición basado en google/electra-small-discriminator |
| Parametros totales | 110M (modelo ASR) + ~14M (componente Edit, según nomenclatura "Edit-14M" en los benchmarks); el total combinado no está detallado explícitamente |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio no especificada en la información disponible) |
| Tipos de cuantizacion | no disponible (el repositorio incluye exportaciones Core ML y ONNX; niveles de cuantización no especificados) |
| Idiomas soportados | inglés (en); evaluado adicionalmente en acento en-IN (Voice Arena Monsoon) |
| Licencia | cc-by-4.0-and-apache-2.0 (CC BY 4.0 + Apache 2.0) |
| Formato de pesos | Core ML (library_name: coreml), ONNX, safetensors |

## Arquitectura y entrenamiento

Kirinki-110M reutiliza el backbone de NVIDIA Parakeet TDT/CTC 110M: un encoder FastConformer con decodificación híbrida, que combina Token-and-Duration Transducer (TDT) con CTC. El TDT decodifica simultáneamente tokens y duraciones, lo que reduce el número de pasos de decodificación e incorpora implicitamente capacidad de modelado temporal, mientras que la rama CTC actúa como alternativa o complemento. Sobre esta base, FeanorLabs añadió un componente de edición de 14M parámetros (denominado Edit-14M) derivado de google/electra-small-discriminator, encargado de eliminar disfluencias, resolver autocorrecciones del hablante y aplicar ITN. Los benchmarks de disfluencias y dictación declaran explícitamente que se evaluaron con el modelo combinado Kirinki-110M + Edit-14M (+ ITN v2 en el caso del dataset de dictación).

No consta información sobre el número de tokens de audio utilizados en el entrenamiento, la composición del dataset de entrenamiento (los datasets listados —LibriSpeech, ESB, DisfluencySpeech, VoiceArena Dictation y Entity ASR— aparecen asociados al repositorio, mayoritariamente como conjuntos de evaluación) ni sobre el uso de RLHF o DPO. No se mencionan innovaciones como decodificación especulativa o attention linear. El repositorio ocupa 0,9 GB, coherente con múltiples exportaciones (Core ML, ONNX y safetensors) del modelo de 110M parámetros.

## Capacidades

- Reconocimiento automático del habla en inglés (pipeline: automatic-speech-recognition).
- Decodificación híbrida TDT/CTC en la arquitectura base FastConformer.
- Eliminación de disfluencias (muletillas y falsos arranques) y resolución de autocorrecciones en la transcripción.
- Normalización inversa de texto (ITN): conversión de texto hablado a forma escrita canónica (números, entidades, formatos).
- Evaluación con acento variado: el dataset VoiceArena Entity ASR cubre 7 acentos del inglés y el modelo reporta resultados en acento هندي (en-IN, Voice Arena Monsoon).
- Empaquetado orientado a inferencia en dispositivo: Core ML para Neural Engine en Apple Silicon, con ONNX y safetensors como alternativas.
- No consta soporte de tool calling, function calling, agentes, visión, audio de entrada multimodal ni modo de razonamiento; es un sistema puramente ASR y postprocesado de texto.

## Casos de uso

- Dictado en iOS y macOS mediante extensión de teclado: el modelo está exportado a Core ML para ejecutarse en Apple Silicon y Neural Engine, y su tamaño de 110M parámetros permite inferencia en dispositivo con baja latencia y sin conexión, requisito clave para dictado asíncrono en teclados de sistema.
- Limpieza de transcripciones de reuniones: el componente Edit-14M elimina muletillas ("eh", "este", repeticiones) y resuelve autocorrecciones ("quiero decir…"), entregando texto publicable sin pasar por una etapa de limpieza adicional; los resultados en AMI Meeting Corpus (12,97 WER) indican que el modelo está evaluado en este dominio.
- Transcripción de llamadas de atención al cliente: la combinación de ASR con eliminación de disfluencias y ITN produce transcripciones directamente utilizables para análisis de calidad, búsqueda y resumen posterior, reduciendo el pipeline de postprocesado.
- Dictado de entidades y datos estructurados: los benchmarks de VoiceArena Entity ASR y el entrenamiento con VoiceArena Dictation e ITN v2 apuntan a escenarios donde los números, nombres propios y formatos deben salir correctamente normalizados en una sola pasada.
- Transcripción de discursos y material editorial: resultados de 3,89 WER en VoxPopuli y 3,97 en TED-LIUM v3 lo sitúan como opción para subtitulado y transcripción de contenido largo en inglés con un modelo de tamaño reducido.
- Transcripción de audio con ruido de fondo en dispositivos móviles: los datos de URGENT 2024 (7,07 WER en limpio, 15,70 en ruidoso) documentan el comportamiento en audio degradado, útil para aplicaciones de campo, periodismo o notas de voz.
- Pipeline híbrido de ingestión de voz en servidores: con exportación ONNX y safetensors, puede desplegarse en servidores con un backend de inferencia ONNX Runtime, mientras que la misma versión Core ML se distribuye a los clientes Apple.

## Benchmarks y rendimiento

Resultados declarados por el autor (WER, Open ASR norm; no verificados por terceros):

| Dataset | WER |
|---|---|
| LibriSpeech (test-clean) | 2,54 |
| LibriSpeech (test-other) | 5,41 |
| SPGISpeech (test) | 2,61 |
| VoxPopuli (AA-Cleaned) | 3,89 |
| TED-LIUM v3 (test) | 3,97 |
| Voice Arena Monsoon (en-IN) | 5,97 |
| GigaSpeech (Cleaned) | 9,49 |
| Earnings22-Cleaned-AA-chunked | 10,13 |
| AMI Meeting Corpus (Cleaned) | 12,97 |
| URGENT 2024 (Clean) | 7,07 |
| URGENT 2024 (Noisy) | 15,70 |
| DisfluencySpeech (cleaned transcript_c, Kirinki-110M + Edit-14M) | 8,93 (preservando muletillas: 10,08) |
| VoiceArena Dictation (intended_text, Kirinki-110M + Edit-14M + ITN v2) | 7,88 (ITN-normalized: 8,69; Basic: 8,91) |
| VoiceArena Entity ASR (7 acentos, + ITN v2) | 19,62 |

La información disponible no incluye una tabla comparativa con otros modelos ASR en estos mismos benchmarks, ni resultados de los baselines NVIDIA Parakeet 110M o Whisper en los mismos conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 110M parámetros en FP16 el modelo base oscila en torno a 0,2-0,3 GB de pesos, más el componente Edit-14M. El tamaño completo del repositorio (0,9 GB) incluye varias exportaciones, no el consumo en ejecución.
- GPU recomendadas: no se especifican; el objetivo primario es Apple Silicon (Neural Engine en M-series, iPhone y iPad vía Core ML). Para la exportación ONNX sería necesaria una backend compatible, pero no hay datos de hardware recomendado en la información disponible.
- Encaje en GPU consumer: cabida razonable por tamaño (110M), aunque no hay cifras de latencia ni de memoria en la documentación.
- Opciones de despliegue: Core ML (principal, para iOS/macOS y Apple Silicon); ONNX Runtime para entornos no Apple; safetensors para conversión a otros frameworks. No consta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo ASR).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | Formato | Licencia | Contexto/idiomas | Rendimiento |
|---|---|---|---|---|---|---|
| Kirinki-110M (FeanorLabs) | 110M (+14M Edit) | FastConformer TDT/CTC + edición de disfluencias + ITN | Core ML, ONNX, safetensors | CC BY 4.0 + Apache 2.0 | inglés (con evaluación multi-acento) | WER 2,54 LibriSpeech test-clean; 5,41 test-other |
| NVIDIA Parakeet TDT/CTC 110M | 110M | FastConformer TDT/CTC | safetensors (NeMo) | no disponible en la información | inglés y multilingüe según versión | base_model declarado; no se aportan cifras comparativas en la información |
| google/electra-small-discriminator | ~14M | encoder estilo BERT para discriminación | safetensors | no disponible en la información | inglés | base del componente de edición, no es un ASR |
| Whisper (tamaños comparable en parámetros: small/base) | ~74M-244M | encoder-decoder transformer | safetensors, GGUF, Core ML (comunidad) | MIT (según versión) | multilingüe | no disponible en la información proporcionada para comparación directa |

Las cifras de los modelos alternativos no se han obtenido de la documentación asociada a esta ficha; se indican únicamente cuando están declaradas en la información disponible.

## Limitaciones y advertencias

- El modelo solo soporta inglés según la model card; no se documenta comportamiento en otros idiomas (la evaluación en en-IN es acento del inglés, no un idioma distinto).
- Los resultados de benchmarks no están verificados por terceros (verified: false en el model-index); deben considerarse cifras del autor.
- En dominios ruidosos o de reuniones el error crece notablemente: URGENT Noisy 15,70 WER, AMI 12,97 WER y Entity ASR con 19,62 WER indican que no es apto para entidades exactas o audio degradado sin postprocesado adicional.
- El componente de edición (Edit-14M) modifica la transcripción literal: elimina muletillas y aplica ITN, lo que puede no ser deseable en aplicaciones forenses, jurídicas o de transcripción textual estricta.
- El repo depende de licencias dobles (CC BY 4.0 y Apache 2.0) y de los modelos base; conviene revisar compatibilidad de atribución para uso comercial y redistribución.
- La arquitectura hereda sesgos y tasas de alucinación del backbone Parakeet y del modelo de edición ELECTRA; no hay evaluación de sesgos en la información proporcionada.
- La ruta principal (Core ML) está optimizada para Apple Silicon y Neural Engine; el rendimiento en otras plataformas (ONNX) no está documentado con métricas.
- No hay información sobre longitud máxima de audio soportada ni sobre segmentación de audio largo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FeanorLabs/Kirinki-110M
- Modelo base NVIDIA Parakeet TDT/CTC 110M: https://huggingface.co/nvidia/parakeet-tdt_ctc-110m
- Modelo base google/electra-small-discriminator: https://huggingface.co/google/electra-small-discriminator
- Dataset LibriSpeech ASR: https://huggingface.co/datasets/openslr/librispeech_asr
- Dataset ESB de evaluación: https://huggingface.co/datasets/hf-audio/esb-datasets-test-only-sorted
- Dataset DisfluencySpeech: https://huggingface.co/datasets/amaai-lab/DisfluencySpeech
- Dataset VoiceArena Dictation: https://huggingface.co/datasets/VoiceArena/Dictation_Dataset
- Dataset VoiceArena Entity ASR: https://huggingface.co/datasets/VoiceArena/Entity_ASR_Dataset
