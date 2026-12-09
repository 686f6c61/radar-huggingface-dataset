# aman4014/whisper-large-v3-turbo-german-allrounder-v3-ct2

## Resumen

Whisper large-v3-turbo German allrounder v3 CT2 es una conversión a CTranslate2 del modelo `aman4014/whisper-large-v3-turbo-german-allrounder-v3`, un ajuste fino de `openai/whisper-large-v3-turbo` orientado a reconocimiento automático de voz (ASR) y traducción de voz en el par alemán-inglés. Lo publica el usuario aman4014 y está pensado para despliegue en producción con `faster-whisper` o CTranslate2 directamente, gracias a su cuantización `int8_float16` y a un peso de 814,1 MB.

El modelo hereda la arquitectura Whisper large-v3-turbo (32 capas de encoder, 4 de decoder, `d_model=1280`) y añade un token personalizado `<|en_to_de|>` con id 51866 que habilita la traducción directa de inglés a alemán, tarea que el Whisper original no cubre de forma nativa. Con ello cubre las cuatro combinaciones: ASR en alemán, ASR en inglés, traducción alemán→inglés y traducción inglés→alemán.

Es relevante para quien necesite un motor de voz bilingüe alemán-inglés con huella de memoria reducida (unos 1,3 GB de VRAM en inferencia) y licencia MIT, sin depender de servicios en la nube. El ajuste se hizo en dos fases (15k + 80k pasos) sobre un dataset corregido con Voxtral, según la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Whisper large-v3-turbo (transformer encoder-decoder, 32 capas encoder / 4 capas decoder, `d_model=1280`) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento, propia de Whisper) |
| Tipos de cuantización | `int8_float16` (CTranslate2) |
| Idiomas soportados | alemán (de), inglés (en) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (`model.bin`), 814,1 MB |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de la familia Whisper, en la variante large-v3-turbo: 32 capas de encoder y 4 de decoder con dimensión oculta de 1280. El vocabulario es de 51.867 tokens, al que se añade el token personalizado `<|en_to_de|>` con id 51866 para habilitar la traducción inglés→alemán. La conversión a CTranslate2 con cuantización `int8_float16` reduce el peso a 814,1 MB y el consumo de VRAM en servicio a aproximadamente 1,3 GB.

El ajuste fino se realizó en dos fases (15k + 80k pasos, checkpoint final `checkpoint-80000`) sobre el dataset `aman4014/translated-german-english-asr`, descrito en la model card como corregido con Voxtral. No se detallan en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La decodificación recomendada por el autor usa `beam_size=5`, `max_length=448`, `without_timestamps=True` y `condition_on_previous_text=False`.

## Capacidades

- Reconocimiento automático de voz en alemán (tarea `transcribe` con idioma `de`).
- Reconocimiento automático de voz en inglés (tarea `transcribe` con idioma `en`).
- Traducción de voz alemán→inglés mediante la tarea `translate` estándar de Whisper.
- Traducción de voz inglés→alemán mediante el token personalizado `<|en_to_de|>` (id 51866), que requiere parchear `_TASKS` en `faster-whisper`.
- Soporte de peticiones multitarea mediante tokens de prompt explícitos (`<|startoftranscript|>`, idioma, tarea, `<|notimestamps|>`).
- Decodificación con beam search (`beam_size` configurable) y control de longitud máxima.
- No dispone de tool calling, function calling, capacidades de agente ni modo de razonamiento extendido.
- No soporta visión ni audio más allá de la entrada de voz estándar de Whisper.

## Casos de uso

- Subtitulado automático de contenido en alemán: el modelo transcribe audio alemán con un WER del 7,57 % en FLEURS y puede generar segmentos sin timestamps para postprocesado o con timestamps si se relaja la restricción recomendada.
- Generación de subtítulos bilingües para vídeo germano: combinando la tarea `transcribe` en alemán y `translate` a inglés se obtienen dos pistas alineadas a partir del mismo audio.
- Localización de contenido inglés a alemán: la tarea `en_to_de` permite generar directamente la transcripción alemana de un audio en inglés, útil para doblaje o publicación de pódcasts en el mercado germano.
- Transcripción de reuniones y llamadas de atención al cliente: con 1,3 GB de VRAM en `int8_float16` se puede desplegar en una GPU modesta y procesar conversaciones multi-turno por segmentos de 30 s.
- Integración en pipelines de accesibilidad: generación de transcripciones en tiempo casi real para aplicaciones de subtitulado en directo, con `faster-whisper` como backend y `beam_size` ajustable según latencia objetivo.
- Procesamiento por lotes de archivos de audio en servidores sin GPU de gama alta: la cuantización `int8_float16` y el formato CTranslate2 permiten ejecutar en CPU o en GPU consumer con un throughput razonable.
- Investigación en ASR bilingüe: el token `<|en_to_de|>` y el dataset de ajuste sirven como base para estudiar traducción de voz directa en pares de idiomas de bajos recursos relativos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card sobre `google/fleurs` test (`de_de` y `en_us`, 347 frases compartidas, 3.006 decodificaciones, `beam_size=5`, `max_length=448`, `without_timestamps=True`). WER/CER con `BasicTextNormalizer` + `jiwer`; BLEU/chrF con `sacrebleu` (13a); COMET con `Unbabel/wmt22-comet-da` en escala 0–100. Ningún resultado está verificado de forma independiente.

| Tarea | Clips | WER ↓ | CER ↓ | BLEU ↑ | chrF ↑ | COMET ↑ |
|---|---:|---:|---:|---:|---:|---:|
| ASR alemán (`de` → `de`) | 862 | 7,57 % | 3,83 % | — | — | — |
| ASR inglés (`en` → `en`) | 641 | 9,41 % | 5,89 % | — | — | — |
| Traducción alemán → inglés | 862 | — | — | 31,17 | 60,49 | 83,63 |
| Traducción inglés → alemán | 641 | — | — | 26,86 | 57,67 | 77,56 |

El autor reporta además el throughput medido en 1× NVIDIA A30 con `int8_float16` sobre 35.318 s de audio; el dato numérico de velocidad no aparece completo en la información disponible.

## Requisitos de hardware

- VRAM estimada en inferencia: aproximadamente 1,3 GB con `int8_float16` según la model card.
- GPU recomendadas: NVIDIA A30 (medición reportada por el autor), A100, H100 para máximo throughput; RTX 4090, RTX 3090, RTX 4080 y similares para despliegue en consumer.
- Cabe en GPU consumer: sí, con holgura en cualquier GPU con 2 GB o más de VRAM; también puede ejecutarse en CPU con CTranslate2.
- Opciones de despliegue: `faster-whisper` (recomendado por el autor), CTranslate2 directamente, y contenedores basados en `faster-whisper` como backend de servidores de inferencia de voz.
- Latencia y throughput: no disponibles de forma completa; el autor midió throughput en 1× A30 sobre 35.318 s de audio, pero el valor final no figura en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| whisper-large-v3-turbo-german-allrounder-v3-ct2 | no disponible (base large-v3-turbo) | 30 s por segmento | de, en | MIT | CTranslate2 `int8_float16` |
| openai/whisper-large-v3-turbo | no disponible | 30 s por segmento | multilingüe (~99) | MIT | safetensors, CTranslate2 |
| openai/whisper-large-v3 | no disponible | 30 s por segmento | multilingüe (~99) | MIT | safetensors, CTranslate2 |
| Modelos ASR alemanes especializados (p. ej. primeline/whisper-large-v3-turbo-german) | no disponible | 30 s por segmento | de | MIT / variable | safetensors, CTranslate2 |

Frente a `openai/whisper-large-v3-turbo`, este modelo gana el token `<|en_to_de|>` y el ajuste específico en alemán e inglés, pero pierde cobertura del resto de idiomas. Frente a `whisper-large-v3`, la variante turbo reduce el número de capas de decoder y por tanto el coste de decodificación, a cambio de una ligera pérdida de precisión general. No se dispone de comparaciones numéricas directas con estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre alemán e inglés; no es un modelo multilingüe como el Whisper original.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- La tarea `en_to_de` requiere parchear `faster-whisper` (`fwt._TASKS`) para registrar el token personalizado; sin ese parche la traducción inglés→alemán no funciona.
- El autor recomienda explícitamente `without_timestamps=True` y `condition_on_previous_text=False`; ignorar esta recomendación puede degradar la calidad o provocar repeticiones.
- Riesgo de alucinación inherente a los modelos Whisper en segmentos con silencio, ruido o audio musical.
- Sesgos de dominio y acento: el ajuste se hizo sobre un dataset concreto y puede degradarse en variedades dialectales del alemán (suizo, austriaco) o en inglés no nativo.
- Ventana de audio de 30 s por segmento, propia de la arquitectura Whisper; audios más largos requieren segmentación externa.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del dataset de ajuste y del modelo base original.
- El repositorio tiene pocas descargas (43) y ningún like en el momento de la ficha, lo que sugiere escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aman4014/whisper-large-v3-turbo-german-allrounder-v3-ct2
- Modelo fuente (All-Rounder v3): https://huggingface.co/aman4014/whisper-large-v3-turbo-german-allrounder-v3
- Modelo base original: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset de ajuste: https://huggingface.co/datasets/aman4014/translated-german-english-asr
- Dataset de evaluación FLEURS: https://huggingface.co/datasets/google/fleurs
- Repositorio faster-whisper: https://github.com/SYSTRAN/faster-whisper
- Repositorio CTranslate2: https://github.com/OpenNMT/CTranslate2
