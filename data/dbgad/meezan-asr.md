# DBGad/Meezan-ASR

## Resumen

Meezan-ASR es un modelo de reconocimiento automático del habla (ASR) obtenido mediante ajuste fino supervisado de OpenAI Whisper Medium, desarrollado por Gad Amr, Osama Mohamed y Rojeh Wael como proyecto de graduación académico autofinanciado. El modelo parte de la arquitectura encoder-decoder transformer de Whisper y aplica LoRA (rank 8, alpha 16) sobre los módulos de atención del encoder, con el objetivo de mejorar la precisión de transcripción en audio conversacional y de dominio específico.

El checkpoint publicado pesa aproximadamente 1,5 GB y contiene 763.857.920 parámetros, coherente con el tamaño medium de la familia Whisper. La model card declara soporte para árabe e inglés, aunque los metadatos del Hub solo registran el idioma inglés; esta discrepancia debe tenerse en cuenta al evaluar el modelo. La licencia es Apache-2.0 y los pesos están en formato safetensors, listos para su uso con la librería `transformers`.

Su relevancia es limitada pero concreta: se trata de un ajuste fino ligero (LoRA) sobre una base conocida, orientado a acentos egipcios y audio conversacional, lo que lo hace útil como ejemplo reproducible de fine-tuning eficiente en parámetros y como punto de partida para dominios específicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Medium (encoder-decoder transformer, seq2seq) con adaptadores LoRA |
| Parametros totales | 763.857.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion estándar de transformers, no documentada por el autor) |
| Idiomas soportados | inglés (metadatos del Hub); la model card declara árabe e inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de OpenAI Whisper Medium: un encoder que procesa espectrogramas log-mel de 30 segundos y un decoder autorregresivo que genera tokens de texto. Sobre esta base se aplicó un ajuste fino con LoRA de rango 8, alpha 16 y dropout 0,1, dirigido a los módulos `encoder_attn.q_proj`, `encoder_attn.v_proj` y `encoder_attn.out_proj`. El entrenamiento se realizó durante 12 épocas con batch efectivo de 128 (16 por dispositivo con acumulación de gradiente de 8), learning rate de 5e-4, 150 pasos de warmup y evaluación cada 200 pasos, seleccionando el mejor checkpoint por Word Error Rate (WER) mínimo.

El preprocesado incluyó remuestreo a 16 kHz, eliminación de muestras corruptas, extracción de características con `WhisperFeatureExtractor`, normalización de texto, tokenización con `WhisperTokenizer` y padding dinámico con `DataCollatorSpeechSeq2SeqWithPadding`. Se emplearon precisión mixta FP16/BF16, gradient checkpointing y PEFT para reducir el consumo de memoria. El autor no publica el número de tokens de audio ni la composición detallada del dataset de entrenamiento.

## Capacidades

- Transcripción de voz a texto (speech-to-text) en inglés, con soporte declarado en la model card para árabe.
- Ajuste orientado a audio conversacional y a acentos egipcios, según la model card.
- Integración directa con el pipeline `automatic-speech-recognition` de Hugging Face Transformers.
- No se documenta soporte de traducción, detección de idioma, tool calling, agentes, visión ni modo de razonamiento.

## Casos de uso

- Transcripción de reuniones y entrevistas en inglés: el modelo convierte audio de 30 segundos por ventana en texto, adecuado para notas automáticas con calidad de audio razonable.
- Subtitulado de vídeo en inglés: puede generar transcripciones para contenido grabado con un único hablante y sin solapamiento de voces.
- Procesamiento de audio conversacional de dominio específico: el ajuste fino busca mejorar la precisión en el tipo de audio usado durante el entrenamiento (proyecto Meezan).
- Transcripción de acentos egipcios en inglés: la model card indica cobertura de acentos egipcios, útil para hablantes de esa variante.
- Prototipado académico de ASR: sirve como ejemplo reproducible de fine-tuning con LoRA sobre Whisper, con hiperparámetros documentados.
- Integración en pipelines de transcripción con `transformers`: al estar en safetensors y ser compatible con endpoints, puede desplegarse en servicios de inferencia estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona evaluación por WER cada 200 pasos y selección del mejor checkpoint por WER, pero no reporta valores numéricos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB en FP16 para 763,9 M de parámetros, más overhead de activaciones; no disponible de forma oficial.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; NVIDIA T4, A10, A100 o H100 para lotes grandes.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más (por ejemplo RTX 3060, RTX 4070); en cuantización de 8 bits puede reducirse a unos 2 GB.
- Opciones de despliegue: pipeline de `transformers`, `vLLM` no aplica a ASR, `whisper.cpp` o `faster-whisper` si se convierte el checkpoint, y servidores de inferencia compatibles con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Licencia | Disponibilidad |
|---|---|---|---|---|
| DBGad/Meezan-ASR | 763,9 M | 30 s (Whisper) | Apache-2.0 | Hugging Face |
| openai/whisper-medium | 769 M | 30 s | MIT | Hugging Face |
| openai/whisper-small | 244 M | 30 s | MIT | Hugging Face |
| faster-whisper medium (CTranslate2) | 769 M | 30 s | MIT | Hugging Face / GitHub |

Meezan-ASR comparte arquitectura y tamaño con Whisper Medium, con la diferencia de un ajuste fino LoRA orientado a acentos egipcios y audio conversacional. Frente a Whisper Small, ofrece mayor capacidad a costa de más VRAM. No se dispone de datos comparativos de rendimiento (WER) entre estos modelos.

## Limitaciones y advertencias

- La model card declara árabe e inglés, pero los metadatos del Hub solo registran inglés; el alcance multilingüe real no está verificado.
- Precisión dependiente de la calidad del audio, ruido de fondo, micrófono y velocidad de habla.
- Menor precisión en acentos no vistos durante el entrenamiento; la model card solo menciona cobertura de acentos egipcios.
- Dificultad con hablantes solapados.
- Riesgo de alucinación típico de Whisper en audio silencioso o ruidoso.
- No se publican métricas de WER ni detalles del dataset de entrenamiento, lo que dificulta evaluar la mejora frente a la base.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Whisper tiene licencia MIT; conviene revisar ambas.
- Uso previsto principalmente académico y de transcripción directa; la model card deja vacías las secciones de uso fuera de alcance y recomendaciones.

## Enlaces

- Hugging Face: https://huggingface.co/DBGad/Meezan-ASR
- GitHub Gad Amr: https://github.com/DBGad
- GitHub Osama Mohamed: https://github.com/Osamamoo
- GitHub Rojeh Wael: https://github.com/Rojeh-wael
- Modelo base: https://huggingface.co/openai/whisper-medium
