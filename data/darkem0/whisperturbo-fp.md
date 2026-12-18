# darkem0/whisperturbo-fp

## Resumen

WhisperTurbo-FP es un ajuste fino en turco de OpenAI Whisper Large-v3 Turbo, desarrollado por Emre Aslan (usuario `darkem0` en Hugging Face). El modelo resuelve el reconocimiento automático de voz (ASR) en turco con un enfoque en rendimiento y coste computacional, manteniendo la arquitectura original de Whisper Turbo: 809 millones de parametros, 32 capas de encoder y 4 capas de decoder.

La relevancia del modelo radica en su combinacion de precision (WER del 3,23 % en FLEURS-TR Fixed) con una amplia disponibilidad de runtimes locales: Transformers (FP16), CTranslate2 (FP16, INT8, float32 CPU), whisper.cpp (GGML), MLX 4-bit para Apple Silicon y ONNX Runtime para Android e iOS. Esto lo hace adecuado tanto para servidores como para inferencia en dispositivo.

El modelo se publica bajo licencia Apache 2.0 y esta especializado exclusivamente en turco (`tr`), lo que implica que no esta pensado para transcripcion multilingue generica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Large-v3 Turbo) |
| Parametros totales | 808.878.080 (~809 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | FP16, float32, INT8, INT8-FP16, GGML, MLX 4-bit, ONNX |
| Idiomas soportados | Turco (`tr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers), CTranslate2, GGML, MLX, ONNX |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3-turbo`, un encoder-decoder Transformer con 32 capas de encoder y 4 capas de decoder (frente a las 32 del Large-v3 completo), lo que reduce el coste de decodificacion manteniendo la calidad del encoder. El ajuste fino se ha realizado sobre el modelo base para especializarlo en turco.

La model card no detalla el numero de tokens de audio utilizados, la composicion exacta del dataset de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO. Se mencionan en las etiquetas y en los benchmarks varios corpus turcos: FLEURS-TR, MediaSpeech, Speech-MASSIVE, μ-Bench Turkish y Turkspeak, ademas de un conjunto propio denominado FP-TR-Spoken. El autor publica variantes optimizadas para distintos runtimes (CTranslate2, whisper.cpp, MLX, ONNX Runtime), lo que sugiere un pipeline de exportacion y cuantizacion cuidado para despliegue local.

## Capacidades

- Reconocimiento automatico de voz (ASR) en turco, con transcripcion de audio a texto.
- Evaluacion con normalizacion especifica para turco (configuraciones `tr-norm`, `tr-v1`, `tr-v2`, `tr-v7`, `fp-tr-spoken`).
- Inferencia local en multiples plataformas: servidor (Transformers, CTranslate2), escritorio (whisper.cpp), Apple Silicon (MLX) y movil (ONNX Runtime en Android e iOS).
- Compatible con `faster-whisper` y `ctranslate2` para despliegue de baja latencia.
- No se declaran capacidades de traduccion, diarizacion, tool calling ni agentes; es un modelo puramente ASR.
- No se declara soporte multilingue: el modelo esta orientado a turco.

## Casos de uso

- Transcripcion de llamadas de atencion al cliente en turco: el modelo puede procesar audio telefonico (se menciona la etiqueta `telephony`) y generar transcripciones con WER del 7,30 % en MediaSpeech normalizado, adecuado para analitica de calidad y cumplimiento.
- Subtitulado y transcripcion de contenido audiovisual turco: con WER del 3,23 % en FLEURS-TR Fixed, es viable para generar subtitulos automaticos en plataformas de video con revision humana ligera.
- Asistentes de voz en movil: las variantes ONNX Runtime para Android e iOS permiten integrar ASR en aplicaciones nativas sin depender de la nube.
- Notas de reunion y actas automaticas: la ventana de 30 s de Whisper y el soporte en CTranslate2 permiten procesar grabaciones largas por segmentos con throughput alto.
- Sistemas de dictado en escritorio: la variante GGML para whisper.cpp y MLX 4-bit para Apple Silicon habilitan dictado local en portatiles sin GPU dedicada.
- Analitica de encuestas y entrevistas: el modelo permite transcribir grandes volumenes de audio turco en batch con coste reducido gracias a las cuantizaciones INT8.
- Verificacion de calidad en call centers: comparar transcripciones con guiones o palabras clave para detectar incumplimientos, aprovechando el CER del 2,04 % en Speech-MASSIVE.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Dataset | Metrica | Valor |
|---|---|---|
| FLEURS-TR Fixed (tr_tr, test, 743 clips) | Fixed WER | 3,23 |
| FLEURS-TR Fixed (tr_tr, test, 743 clips) | Fixed CER | 0,89 |
| FLEURS (tr_tr, test, 743 clips) | TR-Norm WER (original references) | 4,06 |
| FLEURS (tr_tr, test, 743 clips) | WER (Std) | 6,77 |
| FLEURS (tr_tr, test, 743 clips) | WER (TR-v1) | 5,26 |
| FLEURS (tr_tr, test, 743 clips) | WER (TR-v2) | 5,00 |
| MediaSpeech (tr, local dev subset, 252 clips) | WER (Std) | 8,94 |
| MediaSpeech (tr, local dev subset, 252 clips) | WER (TR-v1) | 8,42 |
| MediaSpeech (tr, local dev subset, 252 clips) | WER (TR-v2) | 8,18 |
| MediaSpeech (tr, local dev subset, 252 clips) | TR-Norm WER | 7,30 |
| MediaSpeech (tr, local dev subset, 252 clips) | TR-Norm CER | 3,03 |
| Speech-MASSIVE (tr-TR, validation, 1.892 clips) | TR-Norm WER | 7,24 |
| Speech-MASSIVE (tr-TR, validation, 1.892 clips) | TR-Norm CER | 2,04 |
| Speech-MASSIVE (tr-TR, validation, 1.892 clips) | TR-v7 WER | 10,68 |
| μ-Bench Turkish (846 clips) | TR-v7 WER | 18,30 |
| μ-Bench Turkish (846 clips) | FP-Spoken WER | 9,11 |
| μ-Bench Turkish (846 clips) | FP-Spoken CER | 5,08 |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,6 GB para los pesos (809 M parametros) mas overhead de activaciones; en la practica, entre 2 y 3 GB en GPU.
- En cuantizacion INT8 o GGML Q5/Q8, el modelo cabe en menos de 1 GB de memoria, apto para CPU y dispositivos moviles.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 4060, T4). Para alto throughput, A10, L4, A100 o H100 con CTranslate2.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060, RTX 4090 y similares; tambien en Apple Silicon via MLX 4-bit.
- Opciones de despliegue: Transformers, CTranslate2/faster-whisper, whisper.cpp (GGML), MLX (Apple Silicon), ONNX Runtime (Android/iOS).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|
| WhisperTurbo-FP | ~809 M | Turco | Apache 2.0 | HF (multiples runtimes) |
| openai/whisper-large-v3-turbo | ~809 M | Multilingue | MIT | HF |
| openai/whisper-large-v3 | ~1.550 M | Multilingue | MIT | HF |

No se dispone de datos de benchmarks comparativos publicados en la informacion proporcionada para establecer diferencias cuantitativas frente a estos modelos.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en turco; no se garantiza un rendimiento adecuado en otros idiomas.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- Riesgo de alucinacion inherente a Whisper en segmentos con silencio, ruido o audio musical; conviene aplicar deteccion de actividad de voz (VAD) en produccion.
- Sesgos conocidos de Whisper en acentos, dialectos y audio telefonico de baja calidad; el WER en MediaSpeech (8,94 % std) es notablemente superior al de FLEURS.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Whisper de OpenAI se distribuye bajo MIT, por lo que conviene revisar ambas condiciones.
- No se documenta el dataset exacto de ajuste fino, lo que limita la reproducibilidad y la evaluacion de posibles sesgos de dominio.
- No se declaran capacidades de puntuacion, diarizacion ni marcas de tiempo avanzadas mas alla de las nativas de Whisper.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/darkem0/whisperturbo-fp
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Variante CTranslate2 FP16: https://huggingface.co/darkem0/whisperturbo-fp-ct2-fp16
- Variante CTranslate2 float32 CPU: https://huggingface.co/darkem0/whisperturbo-fp-ct2-float32-runtime
- Variante CTranslate2 INT8-FP16: https://huggingface.co/darkem0/whisperturbo-fp-ct2-int8-float16
- Variante CTranslate2 INT8 CPU: https://huggingface.co/darkem0/whisperturbo-fp-ct2-int8
- Variante whisper.cpp GGML: https://huggingface.co/darkem0/whisperturbo-fp-ggml
- Variante MLX 4-bit: https://huggingface.co/darkem0/whisperturbo-fp-mlx-4bit
- Variante Android ONNX Runtime: https://huggingface.co/darkem0/whisperturbo-fp-android
- Variante iOS ONNX Runtime: https://huggingface.co/darkem0/whisperturbo-fp-ios
