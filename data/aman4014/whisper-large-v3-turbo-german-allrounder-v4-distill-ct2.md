# aman4014/whisper-large-v3-turbo-german-allrounder-v4-distill-ct2

## Resumen

Whisper Large v3 Turbo German All-Rounder v4-distill (CTranslate2, int8_float16) es una conversion y ajuste fino del modelo OpenAI Whisper Large v3 Turbo realizada por el usuario aman4014. Resuelve un problema muy concreto: transcribir audio en aleman e ingles y traducir en ambas direcciones (aleman→ingles e ingles→aleman) con un unico modelo, algo que Whisper original no ofrecia para el par ingles→aleman. Para ello se ha realizado un fine-tuning en dos fases (15k + 80k) con destilacion de conocimiento y se ha entrenado un token personalizado `<|en_to_de|>` (id 51866) que actua como tarea de traduccion de ingles a aleman.

La version publicada esta convertida al formato CTranslate2 (`model.bin`, 814.1 MB) con cuantizacion mixta int8_float16, pensada para usarse con faster-whisper o ctranslate2 directamente. Mantiene la arquitectura encoder-decoder de Whisper Large v3 Turbo: 32 capas de encoder, 4 de decoder, `d_model=1280`, vocabulario de 51.867 tokens y contexto de ventana de 30 segundos.

Es relevante ahora porque muestra un patron de especializacion asequible: partir de un modelo abierto multilingue (Whisper Large v3 Turbo), afinar en pares de idiomas concretos y encapsular el resultado en CTranslate2 para despliegue eficiente en GPU, reduciendo el peso a unos 0,8 GB y habilitandolo para pipelines de ASR y traduccion de habla en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper encoder-decoder (transformer); 32 capas encoder, 4 capas decoder, `d_model=1280` |
| Parametros totales | no disponible (base Whisper Large v3 Turbo, ~809 M segun arquitectura, no declarado en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por segmento; tokens de texto, `max_length=448` en decodificacion |
| Tipos de cuantizacion | CTranslate2 `int8_float16` (tambien esta disponible el modelo fuente en el repo `...v4-distill`) |
| Idiomas soportados | Aleman (`de`) e ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (`model.bin`, 814.1 MB) y tokenizer/processor compatibles con `transformers` |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3-turbo`, un encoder-decoder transformer con 32 capas de encoder y 4 de decoder, dimension `d_model=1280` y vocabulario de 51.867 tokens. El entrenamiento consistio en un fine-tuning en dos fases (15k + 80k pasos) con destilacion de conocimiento, segun indican los tags (`knowledge-distillation`) y la model card, usando el dataset `aman4014/translated-german-english-asr-distill`. El checkpoint publicado corresponde a `checkpoint-65000`. Se anadio un token especial `<|en_to_de|>` con id 51866 para cubrir la tarea de traduccion ingles→aleman, que no existe en Whisper original.

El prompt es multitarea y se basa en tokens especiales: `<|startoftranscript|>` + idioma + tarea (`transcribe`, `translate` o el token personalizado `en_to_de`) + `<|notimestamps|>`. La model card recomienda explicitamente decodificar con `without_timestamps=True` y `condition_on_previous_text=False`, y sugiere `beam_size=5` y `max_length=448`. La conversion a CTranslate2 `int8_float16` reduce el peso a 814.1 MB, lo que facilita el despliegue en GPU con faster-whisper.

## Capacidades

- Reconocimiento automatico del habla (ASR) en aleman e ingles.
- Traduccion de habla aleman→ingles mediante la tarea estandar `translate` de Whisper.
- Traduccion de habla ingles→aleman mediante el token personalizado `<|en_to_de|>` (id 51866).
- Transcripcion sin marcas de tiempo (`notimestamps`), con pertenencia de segmentos por `condition_on_previous_text=False`.
- Modelo multitarea: un unico checkpoint cubre cuatro tareas (ASR de aleman, ASR de ingles, DE→EN y EN→DE).
- Compatibilidad con `faster-whisper` (parcheando `_TASKS` para anadir `en_to_de`) y con la API de `ctranslate2.models.Whisper`.
- No soporta tool calling, agentes, ni capacidades multimodales mas alla del audio.

## Casos de uso

- Transcripcion de reuniones y llamadas en aleman: con la ventana de 30 segundos y `beam_size=5`, se puede segmentar audio largo y transcribir con beam search; el WER declarado de 8,13 % en FLEURS alemán es un punto de partida razonable para evaluar en dominio propio.
- Generacion de subtitulos bilingues para contenido aleman: transcribir en `de` y traducir con `translate` a ingles, y al contrario con el token `en_to_de`, para publicar versiones en ambos idiomas con un solo modelo.
- Atencion al cliente en centros de contacto alemanes e ingleses: ASR en tiempo casi real en GPU con `int8_float16` (peso de 814 MB permite alto throughput) y salida de texto normalizada para downstream.
- Traduccion de habla para soporte tecnico entre hablantes de ingles y aleman: el rollout `en_to_de` evita depender de Whisper original, que no traduce ingles→aleman de forma nativa.
- Sistemas de accesibilidad y actas automaticas: transcripcion de conferencias y grabaciones en aleman/ingles en entornos con presupuesto de VRAM limitado (cabe en GPUs consumer).
- Pipelines de analisis de audio masivo (p. ej. podcast, archivo historico): la cuantizacion int8_float16 y el formato CTranslate2 facilitan el despliegue en vLLM/ctranslate2/faster-whisper con alto throughput por GPU.
- Evaluacion comparativa de modelos ASR en aleman: usar como base contra Whisper Large v3 Turbo original o contra modelos especializados en `de` con el conjunto FLEURS `de_de`.

## Benchmarks y rendimiento

Datos declarados por el autor en la model-index (no verificados, `verified: false`). Evaluacion sobre `google/fleurs` test (`de_de` y `en_us`, 347 IDs de frase compartidos, 3.006 decodes, `beam_size=5`, `max_length=448`, `without_timestamps=True`). WER/CER con `BasicTextNormalizer` + `jiwer`; BLEU/chrF con `sacrebleu` (13a); COMET con `Unbabel/wmt22-comet-da` en escala 0-100.

| Tarea | Clips | WER ↓ | CER ↓ | BLEU ↑ | chrF ↑ | COMET ↑ |
|---|---:|---:|---:|---:|---:|---:|
| ASR aleman (`de` → `de`) | 862 | 8,13 % | 4,29 % | — | — | — |
| ASR ingles (`en` → `en`) | 641 | 9,25 % | 5,81 % | — | — | — |
| Traduccion DE→EN (`de` → `en`) | 862 | — | — | 30,99 | 59,91 | 83,39 |
| Traduccion EN→DE (`en` → `de`) | 641 | — | — | 27,01 | 58,18 | 78,26 |

No hay comparaciones con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~0,8 GB por los pesos `int8_float16` (814,1 MB) mas buffers de activacion y KV cache; con batch grande y audio de 30 s se recomienda entorno a 4-8 GB de VRAM.
- GPU recomendadas: NVIDIA A30 (referencia del autor, aunque la cifra de throughput queda truncada en la ficha), A100, H100, L40S, RTX 4090, RTX A6000.
- En consumer GPU: si, cabe en cualquier GPU con al menos ~4 GB de VRAM (GTX 1080 Ti, RTX 2070/3060/4060, etc.) gracias a `int8_float16`.
- Opciones de despliegue: `faster-whisper`, `ctranslate2` directo, integracion con `transformers` (`WhisperProcessor`), y pipelines basados en CTranslate2; vLLM/TGI no estan soportados para este formato.
- Latencia y throughput: no disponible numericamente (la model card menciona "1× NVIDIA A30" pero el dato queda cortado en la informacion proporcionada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`whisper-large-v3-turbo-german-allrounder-v4-distill-ct2`) | no declarado (~809 M base) | 30 s audio | FLEURS de WER 8,13 / en 9,25; DE→EN BLEU 30,99; EN→DE BLEU 27,01 | MIT | Hugging Face, CTranslate2 |
| `openai/whisper-large-v3-turbo` | ~809 M | 30 s audio | no disponible en la informacion proporcionada | MIT | Hugging Face |
| `openai/whisper-large-v3` | ~1,55 B | 30 s audio | no disponible en la informacion proporcionada | MIT | Hugging Face |

Nota: no se dispone de resultados comparativos en la informacion suministrada; la comparativa es estructural.

## Limitaciones y advertencias

- Benchmark declarado por el autor y marcado como no verificado (`verified: false`); conviene reproducirlo antes de tomarlo como referencia.
- Sin verificar el comportamiento fuera de aleman e ingles: no se declaran capacidades para otros idiomas (aunque el base los soporte).
- WER de 9,25 % en ingles y 8,13 % en aleman sobre FLEURS indican margen de error que puede ser insuficiente para dominios con jerga o acentos marcados; conviene evaluar en el dominio propio.
- El token personalizado `<|en_to_de|>` requiere parchear `_TASKS` en faster-whisper o construir el prompt manualmente con ctranslate2; no funciona fuera de esa convencion.
- Para evitar degeneracion hay que fijar `without_timestamps=True` y `condition_on_previous_text=False`; los timestamps estan deshabilitados y no se garantizan.
- No soporta diarizacion de hablantes ni identificacion de locutores.
- Licencia MIT: permitida para uso comercial, con atribucion del copyright.
- Dependencia de versiones de `faster-whisper`/`ctranslate2` y de la estructura interna `_TASKS`; pueden romperse en futuras actualizaciones.
- El modelo se publico hace pocas semanas (diciembre de 2026) y tiene muy pocas descargas (59) y 0 likes; el mantenimiento futuro es incierto.

## Enlaces

- Hugging Face (CTA2): https://huggingface.co/aman4014/whisper-large-v3-turbo-german-allrounder-v4-distill-ct2
- Modelo fuente (distill v4): https://huggingface.co/aman4014/whisper-large-v3-turbo-german-allrounder-v4-distill
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset de destilacion: https://huggingface.co/datasets/aman4014/translated-german-english-asr-distill
- Dataset de evaluacion: https://huggingface.co/datasets/google/fleurs
