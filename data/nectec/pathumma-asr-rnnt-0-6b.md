# nectec/Pathumma-asr-rnnt-0.6b

## Resumen

Pathumma ASR RNNT 0.6B (TH) es un modelo de reconocimiento automático del habla (ASR) desarrollado por NECTEC (Centro Nacional de Electrónica y Tecnología Informática de Tailandia) para transcribir audio en tailandés e inglés, incluyendo habla con alternancia de idiomas (code-switching). Está construido sobre nvidia/parakeet-rnnt-0.6b, un modelo FastConformer-Transducer de aproximadamente 600 millones de parámetros, y ha sido ajustado finamente con un nuevo tokenizador que cubre vocabulario tailandés e inglés mixto.

El modelo aborda un problema práctico y poco cubierto: el reconocimiento de voz en tailandés real, con ruido de fondo, audio telefónico de banda estrecha (8 kHz), llamadas de centro de contacto y mezcla frecuente de palabras y frases en inglés dentro de discursos en tailandés. La arquitectura FastConformer emplea un downsampling convolucional depthwise-separable de 8x para reducir la secuencia de entrada antes del encoder, con un decoder Transducer (RNNT) que permite decodificación en streaming y alineamientos temporales.

Su relevancia radica en que la mayoría de modelos ASR multilingües de gran tamaño no optimizan el tailandés ni el code-switching tailandés-inglés, y este modelo ofrece una alternativa compacta (0,6B parámetros) con licencia CC-BY-4.0 que permite uso comercial, con soporte de timestamps a nivel de palabra, carácter y segmento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer-Transducer (RNNT), encoder XL FastConformer con downsampling convolucional 8x |
| Parámetros totales | ~0,6B (600 millones) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | Tailandés (th), inglés (en), incluyendo code-switching th-en |
| Licencia | CC-BY-4.0 |
| Formato de pesos | NeMo (PyTorch); tamaño del repo 2,5 GB |
| Tokenizador | SentencePiece Unigram, vocabulario de 2.048 tokens |
| Modelo base | nvidia/parakeet-rnnt-0.6b |
| Librería | NVIDIA NeMo |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura FastConformer, una variante optimizada de Conformer que aplica un downsampling convolucional depthwise-separable de 8x para reducir la longitud de la secuencia antes del encoder. El encoder es la variante XL (~600M parámetros) y el decoder es un Transducer (RNNT) con red conjunta, heredados de nvidia/parakeet-rnnt-0.6b. Respecto al modelo base se realizaron tres cambios: se sustituyó el tokenizador inglés por un tokenizador SentencePiece Unigram tailandés-inglés de 2.048 tokens construido a partir de las transcripciones del conjunto de entrenamiento; se adaptaron el decoder RNNT y la red conjunta al nuevo vocabulario (la model card indica como TODO confirmar si se reinicializaron); y se ajustó finamente el modelo completo con datos de habla tailandesa y tailandesa-inglesa.

El ajuste fino se realizó con NVIDIA NeMo usando el script de ejemplo para transductores BPE y la configuración base de FastConformer-Transducer. El optimizador fue AdamW (betas 0,9 y 0,98, weight decay 0,001) con learning rate 3e-4, 5.000 pasos de warmup y annealing coseno hasta 1e-6. Se usaron clips de 0,1 a 40 segundos con bucketing dinámico de Lhotse (30 buckets, batch_duration de 1.000 s) y SpecAugment con 2 máscaras de frecuencia y 10 máscaras de tiempo. El número total de horas de entrenamiento y la composición exacta del dataset figuran como TODO en la model card.

## Capacidades

- Reconocimiento automático del habla en tailandés e inglés, con manejo explícito de code-switching tailandés-inglés (palabras y frases en inglés insertadas en habla tailandesa).
- Robustez frente a ruido de fondo y condiciones de grabación difíciles.
- Procesamiento de audio telefónico y VoIP de banda estrecha (8 kHz), grabaciones de centros de contacto y reuniones en línea.
- Cobertura de múltiples dominios: tecnología, noticias, finanzas, ciencia, salud y derecho.
- Generación de timestamps a nivel de palabra, carácter y segmento mediante la opción `timestamps=True`.
- Decodificación greedy sin necesidad de modelo de lenguaje externo ni word boosting.
- No se menciona soporte de tool calling, agentes ni capacidades multimodales más allá del audio de entrada.

## Casos de uso

- Transcripción de centros de contacto y llamadas telefónicas: el modelo está entrenado específicamente para audio de banda estrecha (8 kHz) y grabaciones de call-center, por lo que puede transcribir conversaciones de atención al cliente con mezcla de tailandés e inglés sin necesidad de preprocesado adicional.
- Subtitulado y generación de actas de reuniones en línea: gracias a los timestamps a nivel de palabra y segmento, permite alinear la transcripción con el audio para generar subtítulos sincronizados en reuniones con hablantes bilingües tailandés-inglés.
- Análisis de contenido audiovisual en dominios especializados: con cobertura declarada de tecnología, noticias, finanzas, ciencia, salud y derecho, puede emplearse para indexar y buscar en archivos de audio de estos sectores.
- Sistemas de atención al cliente por voz: el modelo puede integrarse como capa ASR en pipelines de asistentes telefónicos, transcribiendo la entrada del usuario para su posterior procesamiento por un LLM.
- Documentación clínica y legal dictada: para profesionales que dictan en tailandés con terminología inglesa intercalada, el tokenizador mixto evita los errores típicos de modelos solo ingleses o solo tailandeses.
- Transcripción de audio con ruido de campo: entrevistas, grabaciones ambientales o material periodístico capturado en condiciones no controladas, donde la robustez frente a ruido es un requisito declarado del modelo.
- Investigación en ASR multilingüe: como modelo de referencia compacto (0,6B) con licencia CC-BY-4.0 para experimentos de code-switching y comparación con modelos mayores.

## Benchmarks y rendimiento

La model card reporta CER medio sobre 12 conjuntos de test en tailandés para la familia Pathumma: Pathumma Parakeet RNNT 8,74%, Pathumma ASR Streaming (ajuste de atención 1,12 s) 9,67%, Pathumma FastConformer 9,79% y Pathumma Whisper 12,58%. Los resultados por conjunto de test (parciales en la información disponible) son:

| Conjunto de test | WER (%) | CER (%) |
|---|---:|---:|
| Common Voice TH | 5,14 | 1,67 |
| GigaSpeech 2 | 17,47 | 11,12 |
| LOTUS Far (truncado en la información disponible) | no disponible | no disponible |

La evaluación usa normalización común (unificación de variantes de codificación tailandesa, eliminación de puntuación ASCII, minúsculas en letras latinas), segmentación de palabras con PyThaiNLP 5.4.0 `newmm` para WER y CER ignorando espacios. Los resultados de Parakeet se decodifican en una sola pasada con `transcribe()`, greedy, sin modelo de lenguaje externo ni word boosting. No se han publicado en la información disponible resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K (no aplicables a un modelo ASR).

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 2,5 GB; en precisión completa (bf16) se estima en torno a 1,2-1,5 GB de pesos, más overhead de activaciones y buffers de audio; en fp32 el doble. No se dispone de cifras oficiales de VRAM pico.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; el modelo se ejecuta en bf16 en GPU y en fp32 en CPU según el quickstart.
- Cabe en GPU de consumo: sí, por tamaño (0,6B parámetros) es apto para GPUs de consumo tipo RTX 3060/4060 en adelante, aunque no se han publicado requisitos oficiales.
- Opciones de despliegue: NVIDIA NeMo (`nemo_toolkit['asr']`) es la vía oficial; el modelo es un checkpoint NeMo `.nemo`, no se mencionan exportaciones a GGUF, ONNX ni soporte en llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | CER medio (12 test TH) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pathumma ASR RNNT 0.6B (TH) | ~0,6B | th, en (code-switching) | 8,74% | CC-BY-4.0 | Hugging Face (NeMo) |
| Pathumma ASR Streaming | no disponible | th, en | 9,67% (atención 1,12 s) | no disponible | Hugging Face |
| Pathumma FastConformer | no disponible | th, en | 9,79% | no disponible | Hugging Face |
| Pathumma Whisper | no disponible | th, en | 12,58% | no disponible | Hugging Face |

Los cuatro modelos pertenecen a la misma familia Pathumma de NECTEC y se evaluaron con el mismo método CER. No se dispone en la información proporcionada de comparación con modelos ASR externos (por ejemplo, Whisper de OpenAI o Parakeet original) más allá de la mención al modelo base.

## Limitaciones y advertencias

- La model card contiene varios TODO sin resolver: horas totales de entrenamiento, datasets y dominios exactos, y confirmación de si el decoder RNNT y la red conjunta se reinicializaron al cambiar el vocabulario. Esto limita la reproducibilidad.
- El modelo está especializado en tailandés e inglés; no se declara soporte para otros idiomas y probablemente degrade fuera de ese par.
- Riesgo de alucinación y errores en audio muy ruidoso, acentos no representados en el dataset de entrenamiento o solapamiento de hablantes; no se documentan tasas de error por condición.
- La evaluación se limita a 12 conjuntos de test en tailandés; no hay resultados publicados para inglés puro ni para code-switching medido de forma aislada.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero requiere citar adecuadamente al autor (NECTEC) y el modelo base (NVIDIA).
- Dependencia del ecosistema NeMo: no hay formatos alternativos (GGUF, ONNX) documentados, lo que puede complicar el despliegue en entornos no NVIDIA o en inferencia en CPU a gran escala.
- El número de descargas (68) y likes (4) es bajo, lo que sugiere poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nectec/Pathumma-asr-rnnt-0.6b
- Modelo base: https://huggingface.co/nvidia/parakeet-rnnt-0.6b
- NVIDIA NeMo (repositorio): https://github.com/NVIDIA/NeMo
- Script de entrenamiento RNNT BPE: https://github.com/NVIDIA/NeMo/blob/main/examples/asr/asr_transducer/speech_to_text_rnnt_bpe.py
- Configuración base FastConformer-Transducer: https://github.com/NVIDIA/NeMo/blob/main/examples/asr/conf/fastconformer/fast-conformer_transducer_bpe.yaml
- Script de construcción del tokenizador: https://github.com/NVIDIA/NeMo/blob/main/scripts/tokenizers/process_asr_text_tokenizer.py
