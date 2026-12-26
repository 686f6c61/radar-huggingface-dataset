# abanzubair/whisper-large-v3-turbo-indicvoices-hi-lora

## Resumen

`whisper-large-v3-turbo-indicvoices-hi-lora` es un ajuste fino con LoRA del modelo `openai/whisper-large-v3-turbo` de OpenAI, desarrollado por el usuario `abanzubair`, especializado en reconocimiento automático de habla (ASR) en hindi, incluyendo préstamos léxicos de hinglish escritos en devanagari. El problema que aborda es la degradación del rendimiento de Whisper en hindi conversacional real, con transcripciones mixtas y ruido propio de audio de dominio abierto.

El modelo se entrena sobre una porción de 2,00 horas (1.179 clips) del split `hindi/train-00000-of-00082.parquet` del corpus `ai4bharat/IndicVoices` y se distribuye en dos formatos: un adaptador LoRA de 26 MB y un checkpoint fusionado de 3,1 GB en safetensors FP32, además de una exportación a CTranslate2 INT8 de 788 MB para servir en CPU con `faster-whisper` y VAD de Silero.

Su relevancia actual radica en que demuestra un ajuste eficiente en parámetros sobre hardware de consumo (Intel Meteor Lake-P con Arc iGPU y `torch 2.16.0+xpu`), con una mejora declarada de 11,51 puntos porcentuales de WER absoluto frente al modelo base en la validación retenida, manteniendo un factor de tiempo real de 1,37× en CPU sola con cuantización INT8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer), `d_model=1280`, 32 capas de encoder y 4 de decoder |
| Parametros totales | No disponible (derivados del base `openai/whisper-large-v3-turbo`; checkpoint fusionado de 3,1 GB en FP32) |
| Parametros activos | No aplica (no es MoE); 6.553.600 parametros entrenables de LoRA |
| Longitud de contexto | 30 s de audio por ventana (ventana estándar de Whisper) |
| Tipos de cuantizacion | BF16 (XPU), FP32 (safetensors fusionado), INT8 (CTranslate2) |
| Idiomas soportados | Hindi (`hi`), con prestamos de hinglish en devanagari |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA y checkpoint fusionado) y CTranslate2 INT8 |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3-turbo`, un transformer encoder-decoder con `d_model=1280`, 32 capas de encoder y 4 capas de decoder, orientado a transcripción de audio de 30 segundos por ventana. El ajuste se realiza mediante LoRA con rango `r=16`, `lora_alpha=32`, `lora_dropout=0.05` y `bias="none"`, aplicado a los módulos `q_proj`, `k_proj`, `v_proj` y `out_proj` en 160 capas, lo que suma 6.553.600 parámetros entrenables y produce un adaptador de 26 MB.

El entrenamiento emplea 1.179 clips válidos (2,00 horas) de `ai4bharat/IndicVoices` en hindi, con audio mono a 16 kHz entre 0,5 y 30,0 s, descartando 84 clips menores de 0,5 s y filtrando transcripciones vacías. Se ejecutó en una Intel Core Ultra / Meteor Lake-P con Arc iGPU y 15 GiB de RAM compartida, usando `torch 2.16.0+xpu`, `transformers 5.27.1` y `peft 0.22.0`, en `bfloat16` nativo. Los hiperparámetros son 2 épocas (148 pasos, 9.692,4 s de entrenamiento), tamaño de lote efectivo 16 (batch 2 con 8 pasos de acumulación), tasa de aprendizaje 1e-4 con schedule coseno, `warmup_steps` de 0,08 en proporción, `weight_decay` 0,01 y `gradient_checkpointing` con `use_reentrant=False`. El mejor checkpoint se seleccionó sobre 100 clips de validación con `eval_loss` de 0,2372 en `checkpoint-148`. No se documenta uso de RLHF ni DPO.

## Capacidades

- Transcripción de voz a texto en hindi, incluyendo hinglish en devanagari, en modo `transcribe`.
- Reconocimiento automático de habla sobre ventanas de audio de hasta 30 segundos.
- Funcionamiento tanto en PyTorch/Transformers (adaptador LoRA o checkpoint fusionado) como en CPU con CTranslate2 INT8 y `faster-whisper`.
- Detección de actividad de voz integrada mediante Silero VAD en el flujo de `faster-whisper`.
- Ejecución en aceleradores Intel XPU (Arc iGPU) en `bfloat16`, además de CPU.
- No se documentan capacidades de traducción, tool calling, agentes, visión ni audio-vision.

## Casos de uso

- Transcripción de llamadas de atención al cliente en hindi: el modelo puede procesar audio telefónico mono a 16 kHz en ventanas de 30 s y, combinado con `faster-whisper` y VAD, filtrar silencios para reducir coste de cómputo en servidores CPU.
- Subtitulado de vídeos y podcasts en hindi: la exportación CTranslate2 INT8 de 788 MB permite ejecutar el modelo en CPU a 1,37× tiempo real (`bs=1`), adecuado para procesado por lotes sin GPU.
- Procesamiento en el borde con hardware Intel: gracias al soporte XPU en `bfloat16` con 1.726,8 MB de memoria pico, puede desplegarse en equipos con Arc iGPU para transcripción local sin enviar audio a la nube.
- Generación de conjuntos de datos etiquetados en hindi para entrenamiento posterior: el modelo transcribe miles de clips de dominio abierto con una ventana estable de 30 s y un WER normalizado declarado de 30,23 % en INT8.
- Asistencia a la accesibilidad en aplicaciones de voz en hindi: integración vía `WhisperModel` de `faster-whisper` con `language="hi"` y `beam_size=1` para transcripción en tiempo casi real en CPU.
- Evaluación comparativa de modelos ASR en hindi: el repositorio incluye métricas WER y CER sobre un corte de validación de 284 clips (30,15 min) de `IndicVoices`, útil como referencia reproducible para comparar alternativas.
- Búsqueda y archivado de audio en bibliotecas en hindi: transcripción por lotes con `condition_on_previous_text=False` para evitar arrastre de errores entre segmentos en grabaciones largas.

## Benchmarks y rendimiento

Evaluación sobre el corte de validación de `ai4bharat/IndicVoices` (`hindi`, split `valid`, 284 clips, 30,15 min, 1.809,27 s), con normalización Unicode NFC, eliminación de caracteres de ancho cero, minúsculas en tokens latinos y eliminación de puntuación, incluido el danda devanagari. Los datos son los declarados por el autor y no están verificados (`verified: false`).

| Variante | Dispositivo / Precision | WER norm. (%) | CER norm. (%) | WER bruto (%) | RTF | Velocidad (×RT) | Latencia p50/p95 | Memoria pico | Tamano en disco |
|---|---|---:|---:|---:|---:|---:|---|---:|---:|
| Base `whisper-large-v3-turbo` | XPU `bfloat16` (`bs=4`, greedy) | 40,521 | 22,641 | 41,361 | 0,3318 | 3,01× | No disponible | 1.726,8 MB | ~1,6 GB |
| Ajuste LoRA (`r=16`) | XPU `bfloat16` (`bs=4`, greedy) | 29,009 | 13,547 | 29,009 | 0,3351 | 2,98× | No disponible | 1.726,8 MB | 3,1 GB (adaptador: 26 MB) |
| CTranslate2 + Silero VAD | CPU `int8` (`bs=1`, greedy) | 30,230 | 14,032 | 30,230 | 0,7311 | 1,37× | 3,89 s / 9,88 s | CPU | 788 MB |

Mejoras declaradas: el ajuste LoRA reduce el WER 11,51 puntos porcentuales (-28,4 % relativo) y el CER 9,09 puntos (-40,2 % relativo), con 181 enunciados mejorados, 33 empeorados y 70 sin cambios. La cuantización a INT8 con VAD añade +1,22 pp de WER y +0,48 pp de CER. Frente al modelo base en `bfloat16`, la variante CTranslate2 INT8 más VAD mejora 10,29 pp de WER (-25,4 % relativo), con 168 enunciados mejorados, 50 empeorados y 66 sin cambios.

## Requisitos de hardware

- VRAM o memoria pico: 1.726,8 MB en XPU con `bfloat16` y lote 4; ejecución en CPU con `int8` y `bs=1` sin GPU.
- GPU recomendadas: cualquier acelerador compatible con PyTorch que soporte Whisper; el autor entrenó e infirió en Intel Arc iGPU (Meteor Lake-P) con `torch 2.16.0+xpu`. No se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: el modelo cabe en GPUs de consumo con al menos 2 GB de memoria libre en `bfloat16` o menos en INT8; no se detallan modelos concretos.
- Despliegue: `faster-whisper` con CTranslate2 (`device="cpu"`, `compute_type="int8"`, `vad_filter=True`), o PyTorch con `transformers` cargando el adaptador LoRA o el checkpoint fusionado. No se documenta soporte de vLLM, Ollama, TGI ni llama.cpp.
- Latencia y throughput: en CPU `int8` con `bs=1`, RTF de 0,7311 (1,37× tiempo real), con latencias p50 de 3,89 s y p95 de 9,88 s. En XPU `bfloat16` con `bs=4`, RTF de 0,3351 (2,98× tiempo real).
- Nota de exportación: `preprocessor_config.json` debe incluir `"feature_size": 128` en la raíz del directorio CTranslate2; si no, `faster-whisper` usa 80 bins Mel por defecto.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto de audio | Licencia | Disponibilidad | Rendimiento declarado |
|---|---|---|---|---|---|
| `abanzubair/whisper-large-v3-turbo-indicvoices-hi-lora` | Checkpoint fusionado 3,1 GB; adaptador 26 MB; CTranslate2 788 MB | 30 s por ventana | Apache 2.0 | Hugging Face (0 descargas, 0 likes) | WER norm. 29,009 % (BF16) / 30,230 % (INT8 en CPU) en validación hindi de IndicVoices |
| `openai/whisper-large-v3-turbo` (base) | ~1,6 GB en disco | 30 s por ventana | Apache 2.0 | Hugging Face | WER norm. 40,521 % en el mismo corte de validación hindú |
| Alternativas relacionadas con IndicVoices en hindi | No disponible | No disponible | No disponible | No se han identificado en la información proporcionada | No disponible |

## Limitaciones y advertencias

- Métricas no verificadas: los resultados de WER y CER están marcados como `verified: false` y fueron declarados por el autor sobre un corte de validación de solo 284 clips (30,15 min), por lo que la varianza estadística es alta.
- Cobertura lingüística limitada: el modelo se ajusta únicamente a hindi con préstamos de hinglish en devanagari; otras lenguas indias o variantes latinas de hinglish no están cubiertas explícitamente.
- Riesgo de sobreajuste al dominio: el entrenamiento usa 2,00 horas de un único subconjunto de `IndicVoices`; el rendimiento puede degradarse en audio de otros dominios, canales o condiciones acústicas.
- Alucinaciones y errores en ASR: como cualquier modelo Whisper, puede generar transcripciones plausibles pero incorrectas en segmentos ruidosos o silenciosos; el autor recomienda usar `condition_on_previous_text=False` y `vad_filter=True`.
- Requisito técnico de exportación: si `preprocessor_config.json` no contiene `"feature_size": 128` en la raíz del directorio CTranslate2, `faster-whisper` carga 80 bins Mel y la calidad cae silenciosamente.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del dataset `ai4bharat/IndicVoices` para usos derivados de los datos de entrenamiento.
- Popularidad nula: 0 descargas y 0 likes en el momento de la consulta; no existe evidencia comunitaria de validación independiente.
- No se documentan sesgos demográficos ni dialectales concretos; conviene evaluar el modelo en corpus propios antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abanzubair/whisper-large-v3-turbo-indicvoices-hi-lora
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/ai4bharat/IndicVoices
