# ElectroUndead/TinyASR-ru-kk

## Resumen

TinyASR-ru-kk es un modelo compacto de reconocimiento automático de voz (ASR) offline para ruso (`ru`) y kazajo (`kk`), desarrollado por el usuario ElectroUndead sobre el modelo base TelegramMessenger/TinyASR y destilado a partir del modelo docente ai-sage/GigaAM-Multilingual-v2 (776M parámetros, cabeza `e2e`). Su objetivo es ofrecer dictado offline en dispositivos móviles Android (Gboard-ASR, SwiftKey-GigaAM-Offline-Voice) con un único archivo de 36,01 MB en gzip (40,29 MB en formato TZF7 sin comprimir), sustituyendo la necesidad de dos paquetes separados (`en-ru-uk` y `kk-ky`, ~76 MB).

La arquitectura declarada es Zapformer v10 en formato INT4 (`TZF7`). El modelo emplea un único vocabulario cirílico de 3072 tokens que cubre alfabeto ruso, letras específicas del kazajo (Ә, Ғ, Қ, Ң, Ө, Ұ, Ү, Һ, І y sus minúsculas), dígitos y puntuación, con una máscara alfabética (`own.json`) que impide letras kazajas en modo ruso. Hereda del docente la capacidad de generar puntuación, mayúsculas y números en ambos idiomas, y funciona a 11,9–14,8 veces más rápido que tiempo real en CPU (2 núcleos).

Su relevancia radica en la combinación de tamaño reducido, latencia baja en CPU y soporte multilingüe ruso-kazajo con formato de salida listo para producción, aunque los benchmarks declarados muestran un compromiso en precisión en kazajo frente a los paquetes oficiales más específicos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Zapformer v10 (INT4, formato TZF7) |
| Parámetros totales | no disponible (repo indicado como 0.0 GB; tamaño de archivo 36,01 MB gzip / 40,29 MB TZF7) |
| Parámetros activos | no disponible (no se declara modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT4 (formato propietario TZF7) |
| Idiomas soportados | Ruso (`ru`), kazajo (`kk`) |
| Licencia | MIT |
| Formato de pesos | TZF7 (archivo `models/ru-kk.tzf.gz`, gzip) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Zapformer v10 con cuantización INT4 y empaquetado en archivo TZF7 (37.763.694 bytes en gzip, SHA-256 `7fe2818b3028255e833f17f583aa67f4011b3c63c9072cb5eda91645d5ccf0dd`). Se inicializa mediante transferencia completa de los 574/574 pesos del checkpoint oficial `TelegramMessenger/TinyASR` (`kk-ky`) en float32, manteniendo el kazajo en su ranura nativa 0 (`kk,ru`) con protección contra olvido catastrófico (`v5-distill=1` sobre `kk`).

El entrenamiento emplea destilación por pseudo-etiquetado con el docente `ai-sage/GigaAM-Multilingual-v2` (revisión `rnnt`, cabeza `e2e`), filtrando las muestras por acuerdo con la referencia (`CER <= 0,25`). El conjunto de datos de entrenamiento consta de 39.065 clips filtrados, con 19.xxx clips en ruso según la información disponible (el desglose exacto por idioma queda truncado en la model card), procedentes de `bond005/sberdevices_golos_10h_crowd`, `bond005/rulibrispeech`, `Shirali/ISSAI_KSC_335RS_v_1_1` y `voice-biomarkers/openslr-140-hq-Kazakh`. La innovación técnica destacable es la unificación de dos idiomas en un solo archivo mediante un vocabulario cirílico compartido con máscara alfabética y la herencia del formateo (puntuación, mayúsculas y dígitos) del docente `e2e`.

## Capacidades

- Reconocimiento automático de voz offline en ruso y kazajo con transcripción continua.
- Generación directa de puntuación, mayúsculas y números en ambos idiomas (heredado de GigaAM Multilingual v2 `e2e`).
- Vocabulario compartido de 3072 tokens con separación de alfabetos mediante máscara `own.json`: evita caracteres kazajos en transcripciones rusas.
- Ejecución rápida en CPU: 11,9–14,8 veces tiempo real con 2 núcleos.
- Integración orientada a dictado móvil: preparado para Gboard-ASR y SwiftKey-GigaAM-Offline-Voice.
- Biblioteca Python `tinyasr` para inferencia offline.
- No dispone de soporte declarado de tool calling, agentes, visión ni audio más allá de la propia ASR.

## Casos de uso

- Dictado offline en Android: integración en Gboard-ASR para transcribir voz sin conexión usando un único archivo de 36 MB, con latencia baja en CPU de móvil.
- Integración como herramienta de accesibilidad para usuarios rusoparlantes o kazajoparlantes que necesiten dictado en tiempo real en dispositivos sin acceso a red.
- Transcripción de reuniones y notas de voz en kazajo y ruso en entornos con restricciones de privacidad, donde los datos no pueden salir del dispositivo.
- Subtitulado offline de contenido hablado en ruso o kazajo en dispositivos de bajo rendimiento, aprovechando la velocidad de 11,9–14,8× RT.
- Procesamiento por lotes de audios históricos en archivos de catálogo bilingüe ruso-kazajo mediante Python (`tinyasr`), priorizando el formato correcto con puntuación.
- Aplicaciones de grabación de notas en entornos industriales o de campo sin conectividad, con ejecución en CPU y despliegue embebido.
- Filtrado previo de audios para pipelines de ASR más grandes: el modelo puede servir como transcripción rápida de primer paso en clientes móviles antes de enviar a un servidor.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (sin verificación externa):

| Benchmark | WER normalizado | CER normalizado | WER RAW | CER RAW | Comparativa oficial (`en-ru-uk`/`kk-ky`) NORM | Velocidad (2 CPU) |
|---|---:|---:|---:|---:|---:|---:|
| RU · Golos Crowd (`validation`, 50 clips) | 23,83 % | 12,25 % | 28,09 % | 13,18 % | 26,81 % / 15,88 % | 11,9× RT |
| KK · ISSAI KSC (`dev`, 50 clips) | 23,11 % | 8,55 % | 29,18 % | 9,45 % | 16,23 % / 8,46 % | 13,3× RT |
| KK · FLEURS Kazakh (`test`, 100 clips) | 15,01 % | 4,38 % | 25,93 % | 6,14 % | 9,09 % / 2,76 % | 14,8× RT |

Notas declaradas: la métrica NORM elimina puntuación y mayúsculas antes del cálculo; el paquete oficial `kk-ky` (~38 MB) mantiene mayor precisión en kazajo al entrenarse con un corpus YODAS más grande, mientras que `ru-kk` combina ruso de calidad superior al paquete `en-ru-uk` y kazajo compacto en un único archivo de 36 MB.

## Requisitos de hardware

- Modelo cuantizado a INT4 en archivo TZF7 de 36,01 MB comprimido (40,29 MB sin comprimir): memoria de inferencia muy reducida, apta para dispositivos móviles.
- No se especifican VRAM estimadas concretas en la información disponible; el despliegue declarado es en CPU (2 núcleos) y en Android.
- Velocidad declarada: 11,9× en ruso (Golos) y 13,3–14,8× en kazajo con 2 CPU; puede superar el tiempo real incluso en hardware de gama baja.
- Opciones de despliegue: biblioteca Python `tinyasr`, integración en Gboard-ASR y SwiftKey-GigaAM-Offline-Voice.
- No se declara soporte para vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Idioma(s) | Tamaño | Formato | WER RU (Golos) | WER KK (ISSAI/FLEURS) | Licencia | Disponibilidad |
|---|---|---:|---|---:|---:|---|---|
| TinyASR-ru-kk | ru, kk | 36,01 MB (gz) | TZF7 INT4 | 23,83 % (NORM) | 23,11 % / 15,01 % (NORM) | MIT | Hugging Face |
| TinyASR oficial `en-ru-uk` | ru (más en, uk) | incluido en ~76 MB con `kk-ky` | TZF7 | 26,81 % (NORM) | n/a | no disponible en la información | HF |
| TinyASR oficial `kk-ky` | kk (más ky) | ~38 MB | TZF7 | n/a | 16,23 % / 9,09 % (NORM) | no disponible en la información | HF |
| GigaAM-Multilingual-v2 (docente) | multilingüe | 776M parámetros | no disponible | no disponible | no disponible | no disponible en la información | HF |

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y figuran con `verified: false`; conviene validar con evaluación propia.
- Precisión en kazajo inferior a los paquetes oficiales específicos (`kk-ky`): 23,11 % frente a 16,23 % en ISSAI KSC y 15,01 % frente a 9,09 % en FLEURS.
- El WER ruso de 23,83 % en Golos con solo 50 clips de validación es una muestra pequeña; la varianza puede ser significativa.
- Modelo destinado a dictado móvil y offline; no se documentan capacidades de alineación, diarización ni separación de hablantes.
- Vocabulario de 3072 tokens limitado a cirílico ruso-kazajo: no soporta otros alfabetos ni idiomas.
- Licencia MIT; se permite uso comercial con atribución, pero el cumplimiento de licencias de los datasets de entrenamiento y del docente puede requerir revisión adicional.
- Los cambios de formato (puntuación/mayúsculas) se heredan del docente `e2e`; pueden aparecer diferencias entre entradas con y sin puntuación real.
- No se dispone de datos sobre sesgos específicos, tasas de alucinación ni degradación en audio con ruido, dialectos o acentos marcados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ElectroUndead/TinyASR-ru-kk
- Archivo de modelo: https://huggingface.co/ElectroUndead/TinyASR-ru-kk/resolve/main/models/ru-kk.tzf.gz
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Modelo docente: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Repositorio Gboard-ASR: https://github.com/ElectroUndead/Gboard-ASR
- Repositorio SwiftKey-GigaAM-Offline-Voice: https://github.com/ElectroUndead/SwiftKey-GigaAM-Offline-Voice
- Dataset Golos Crowd: https://huggingface.co/datasets/bond005/sberdevices_golos_10h_crowd
- Dataset RuLibriSpeech: https://huggingface.co/datasets/bond005/rulibrispeech
- Dataset ISSAI KSC: https://huggingface.co/datasets/Shirali/ISSAI_KSC_335RS_v_1_1
- Dataset OpenSLR-140 Kazakh: https://huggingface.co/datasets/voice-biomarkers/openslr-140-hq-Kazakh
- Dataset de evaluación kazajo: https://huggingface.co/datasets/meetkai/kazakh-asr-eval
