# aman4014/whisper-large-v3-turbo-german-allrounder-v3-ct2

## Resumen

Whisper large-v3-turbo (German) All-Rounder v3 es una conversión a CTranslate2 en cuantización `int8_float16` de un ajuste fino multilingüe del modelo Whisper large-v3-turbo de OpenAI, publicado por el usuario aman4014. El modelo original se entrenó en dos fases (15.000 y 80.000 pasos, checkpoint-80000) sobre un conjunto de datos corregido con Voxtral, y esta versión empaqueta los pesos en formato `model.bin` de 814,1 MB listos para servir con faster-whisper o CTranslate2.

El modelo cubre cuatro tareas sobre audio en alemán e inglés: transcripción (ASR) en ambos idiomas y traducción de voz alemán→inglés e inglés→alemán. Para la dirección inglés→alemán introduce un token de tarea personalizado, `en_to_de` (id 51866), que amplía el vocabulario estándar de Whisper de 51.867 tokens. La relevancia práctica está en que ofrece un único checkpoint para ASR y traducción bidireccional de voz entre alemán e inglés con un peso reducido (~0,8 GB) y throughput de 63,37× tiempo real sobre una NVIDIA A30.

La arquitectura subyacente es el encoder-decoder transformer de Whisper large-v3-turbo (32 capas de encoder, 4 de decoder, `d_model=1280`), con licencia MIT y soporte para despliegue en GPU con `int8_float16` (unos 1,3 GB de VRAM en servicio).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3-turbo (encoder-decoder transformer, 32 capas de encoder y 4 de decoder, `d_model=1280`) |
| Parametros totales | no disponible (peso cuantizado `model.bin` de 814,1 MB en `int8_float16`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio estándar de Whisper de 30 s por segmento) |
| Tipos de cuantizacion | `int8_float16` (CTranslate2) |
| Idiomas soportados | alemán (`de`) e inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (`model.bin`), compatible con faster-whisper |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3-turbo`, un encoder-decoder transformer con 32 capas de encoder y 4 de decoder y dimensión de modelo 1280. El ajuste fino del checkpoint fuente (`aman4014/whisper-large-v3-turbo-german-allrounder-v3`) se realizó en dos fases de 15.000 y 80.000 pasos sobre un dataset corregido con Voxtral; el checkpoint publicado corresponde al paso 80.000. Esta versión concreta es la conversión a CTranslate2 en cuantización `int8_float16`, pensada para inferencia de producción con faster-whisper.

La innovación destacable es la ampliación de la tarea de traducción: además de las tareas estándar `transcribe` y `translate` de Whisper (alemán→inglés), el modelo incorpora un token de tarea personalizado `en_to_de` (id 51866) que habilita la traducción directa inglés→alemán de voz a texto dentro de la misma arquitectura. El formato multitarea se controla mediante prompts de tokens especiales, por ejemplo `<|startoftranscript|><|en|><|en_to_de|><|notimestamps|>` para inglés→alemán.

## Capacidades

- Transcripción de voz (ASR) en alemán y en inglés con puntuación y normalización estándar de Whisper.
- Traducción de voz alemán→inglés mediante la tarea `translate` nativa de Whisper.
- Traducción de voz inglés→alemán mediante el token personalizado `en_to_de` (requiere parchear `_TASKS` en faster-whisper).
- Enrutado de tareas mediante prompts de tokens especiales (`startoftranscript`, idioma, tarea y `notimestamps`).
- Decodificación con beam search (`beam_size=5`), `max_length=448` y control de timestamps (`without_timestamps=True`).
- Compatibilidad con faster-whisper y con la API directa de CTranslate2 (`ctranslate2.models.Whisper`).
- No dispone de tool calling, modo de razonamiento ni capacidades de visión o audio más allá del pipeline de speech-to-text y speech-translation.

## Casos de uso

- Transcripción de reuniones y llamadas en alemán: el modelo transcribe audio con WER del 7,57% en FLEURS alemán y CER del 3,83%, adecuado para generación de actas y subtítulos en entornos corporativos germanoparlantes.
- Subtitulado automático bilingüe alemán-inglés: usando la tarea `translate` se obtienen subtítulos en inglés a partir de audio alemán con BLEU 31,17 y COMET 83,63 sobre FLEURS.
- Localización de contenido en inglés a alemán: con el token `en_to_de` se traduce voz inglesa a texto alemán (BLEU 26,86, COMET 77,56), útil para doblaje y adaptación de vídeo.
- Atención al cliente por voz en alemán: integrado en un pipeline de telefonía, transcribe consultas en tiempo real gracias al throughput de 63,37× tiempo real sobre A30.
- Archivado y búsqueda de grabaciones: transcripción masiva de audios históricos en alemán e inglés con un modelo de 0,8 GB desplegable en una única GPU.
- Evaluación de calidad de audio y datasets: uso como referencia de ASR para validar corpus germanoparlantes frente a métricas WER/CER con `jiwer` y `BasicTextNormalizer`.
- Pipelines de investigación en traducción de voz: evaluación reproducible con `sacrebleu` y COMET (`Unbabel/wmt22-comet-da`) sobre FLEURS para comparar sistemas de speech translation.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre `google/fleurs` test (`de_de` y `en_us`, 347 IDs de frase compartidos, 3.006 decodificaciones; `beam_size=5`, `max_length=448`, `without_timestamps=True`; WER/CER con normalizador de Whisper y `jiwer`; BLEU/chrF con `sacrebleu` 13a; COMET con `Unbabel/wmt22-comet-da` en escala 0-100).

| Tarea | Clips | WER ↓ | CER ↓ | BLEU ↑ | chrF ↑ | COMET ↑ |
|---|---:|---:|---:|---:|---:|---:|
| ASR alemán (`de` → `de`) | 862 | 7,57% | 3,83% | — | — | — |
| ASR inglés (`en` → `en`) | 641 | 9,41% | 5,89% | — | — | — |
| Alemán → inglés (`de` → `en`) | 862 | — | — | 31,17 | 60,49 | 83,63 |
| Inglés → alemán (`en` → `de`) | 641 | — | — | 26,86 | 57,67 | 77,56 |

Throughput medido en 1× NVIDIA A30 con `int8_float16` sobre 35.318 s de audio: 557,29 s de tiempo de pared (63,37× tiempo real).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB en servicio con `int8_float16` (peso `model.bin` de 814,1 MB).
- GPU recomendadas: NVIDIA A30 (referencia de throughput del autor), así como A100, H100 o L4 para mayor concurrencia.
- Cabe en GPU de consumo: sí, con unas 1,3 GB de VRAM entra en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090), aunque el autor no publica mediciones en estas tarjetas.
- Opciones de despliegue: faster-whisper (recomendado, con `device="cuda"`, `compute_type="int8_float16"`) y CTranslate2 directamente (`ctranslate2.models.Whisper`).
- Latencia y throughput: 63,37× tiempo real sobre A30; la latencia por segmento no está publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (whisper-large-v3-turbo-german-allrounder-v3-ct2) | no disponible (peso 814,1 MB `int8_float16`) | 30 s por segmento (Whisper) | WER DE 7,57%, WER EN 9,41%, BLEU DE→EN 31,17, BLEU EN→DE 26,86 | MIT | Hugging Face, faster-whisper |
| `aman4014/whisper-large-v3-turbo-german-allrounder-v3` (checkpoint fuente, sin cuantizar) | no disponible | 30 s por segmento | no disponible en la información proporcionada | MIT (heredada del base, según el repo) | Hugging Face |
| `openai/whisper-large-v3-turbo` (base) | no disponible | 30 s por segmento | no disponible en la información proporcionada | MIT | Hugging Face |

## Limitaciones y advertencias

- Riesgo de alucinación típico de Whisper en segmentos silenciosos o con ruido; el autor recomienda `without_timestamps=True` y `condition_on_previous_text=False`.
- Para usar la tarea inglés→alemán es obligatorio parchear `faster_whisper.tokenizer._TASKS` añadiendo `en_to_de`; sin ese parche el token personalizado (id 51866) no se enruta correctamente.
- Soporte limitado a alemán e inglés; no hay evaluación en otros idiomas.
- Los resultados de benchmarks declarados en la model card no están verificados (`verified: false`), por lo que deben tomarse como cifras del autor.
- La ventana de audio por segmento es la estándar de Whisper (30 s); audios más largos requieren segmentación en el pipeline.
- No se especifican datos de entrenamiento (composición del dataset, número de tokens, técnicas de alineación) aparte de la corrección con Voxtral y las dos fases de ajuste.
- Licencia MIT: permite uso comercial, pero conviene revisar las obligaciones de atribución heredadas del modelo base de OpenAI.
- Uso de `int8_float16` puede introducir pequeñas degradaciones frente al checkpoint sin cuantizar; el autor no publica la comparativa numérica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aman4014/whisper-large-v3-turbo-german-allrounder-v3-ct2
- Checkpoint fuente (sin cuantizar): https://huggingface.co/aman4014/whisper-large-v3-turbo-german-allrounder-v3
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset de evaluación: https://huggingface.co/datasets/google/fleurs
- Repositorio faster-whisper: https://github.com/SYSTRAN/faster-whisper
- Repositorio CTranslate2: https://github.com/OpenNMT/CTranslate2
