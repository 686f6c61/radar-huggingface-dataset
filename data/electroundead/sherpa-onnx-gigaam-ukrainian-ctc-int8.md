# ElectroUndead/sherpa-onnx-gigaam-ukrainian-ctc-int8

## Resumen

`sherpa-onnx-gigaam-ukrainian-ctc-int8` es una exportación a ONNX con cuantización dinámica int8 de `asfberlin/fast-ukrainian-asr`, un modelo de reconocimiento automático de voz (ASR) offline de 220 millones de parámetros especializado en ucraniano. Lo publica el usuario ElectroUndead y está empaquetado específicamente para el motor sherpa-onnx, lo que permite ejecutarlo en Android, escritorio y CPUs sin conexión a red.

El modelo parte de un codificador GigaAM SSL multilingüe (arquitectura Conformer) al que se añade una cabeza CTC para ucraniano, con un vocabulario de 38 caracteres más el token blank de CTC. El resultado es un paquete de 0,2 GB (`model.int8.onnx` de 224,7 MB más `tokens.txt` de 262 B) que funciona en tiempo real incluso en CPUs de smartphone.

Su relevancia actual radica en que cubre ASR offline en ucraniano con una calidad competitiva frente a Whisper large-v3-turbo en el conjunto Common Voice 10 (9,64 % de WER frente a 10,91 %), pero con un tamaño y unos requisitos de cómputo drásticamente menores, lo que lo hace apto para dictado móvil, aplicaciones sin conectividad y despliegues en dispositivos de borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer CTC (codificador GigaAM SSL multilingüe con cabeza CTC para ucraniano) |
| Parametros totales | 220M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Int8 dinámica (export ONNX); el checkpoint original es fp32 |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.int8.onnx`, 224,7 MB) + `tokens.txt` (262 B) |
| Entrada de audio | 16 kHz, mono, PCM de 16 bits (WAV) |
| Libreria | sherpa-onnx (`model_type="nemo_ctc"` / `OfflineNemoEncDecCtcModelConfig`) |

## Arquitectura y entrenamiento

El modelo es un reconocedor CTC puro (sin decodificador autorregresivo) construido sobre un codificador Conformer derivado del modelo self-supervised `salute-developers/GigaAM` en su variante `multilingual_ssl`. Sobre ese codificador se entrena una cabeza CTC con un vocabulario de 38 caracteres ucranianos más el token blank, lo que produce transcripciones en minúsculas y sin signos de puntuación.

El entrenamiento del modelo original `fast-ukrainian-asr` utilizó los conjuntos de datos `Yehor/broadcast-speech-uk` (discurso de radiodifusión ucraniano) y `fsicoli/common_voice_22_0` (Common Voice 22 en ucraniano). La información disponible no detalla el número total de tokens de audio ni si se aplicaron etapas de ajuste fino con RLHF o DPO, algo esperable en un modelo ASR. Esta publicación concreta no reentrena nada: aplica una cuantización dinámica int8 al checkpoint `fast-ukrainian-asr.ckpt` y lo exporta a ONNX para sherpa-onnx.

Como innovación de despliegue, la exportación int8 está diseñada para ejecutar decodificación CTC en tiempo real sobre CPU y dispositivos Android sin GPU, reduciendo el peso del modelo a unos 225 MB, frente a varios gigabytes de Whisper large-v3-turbo.

## Capacidades

- Reconocimiento automático de voz offline en ucraniano.
- Transcripción a nivel de carácter (salida en minúsculas, sin puntuación).
- Ejecución en tiempo real sobre CPU y smartphones mediante sherpa-onnx.
- Funcionamiento completamente sin conexión (no requiere descargar nada en tiempo de inferencia).
- Integración con Android a través de la aplicación SwiftKey-GigaAM-Offline-Voice (desde v0.7.2).
- API Python mediante `sherpa_onnx.OfflineRecognizer.from_nemo_ctc`.
- No dispone de soporte de tool calling, agentes, visión, audio de entrada distinto a voz ni razonamiento multi-paso: es un modelo especializado exclusivamente en ASR.
- No es multilingüe: está entrenado solo para ucraniano.

## Casos de uso

- Dictado por voz en aplicaciones móviles Android: el modelo se integra en SwiftKey-GigaAM-Offline-Voice y permite dictado en tiempo real sobre CPU del teléfono sin red, con un paquete de 225 MB descargable desde Hugging Face.
- Transcripción de emisiones de radiodifusión ucranianas: al haberse entrenado con `Yehor/broadcast-speech-uk`, es adecuado para convertir archivos de audio de programas informativos, entrevistas o boletines a texto sin depender de servicios en la nube.
- Subtitulado y archivado offline de contenido en ucraniano: se puede procesar por lotes un corpus de audios de 16 kHz en un servidor CPU con sherpa-onnx o llama.cpp-style pipelines, manteniendo los datos dentro de la organización.
- Asistentes de voz para dispositivos de borde: con 220M de parámetros e inferencia int8 sobre CPU, encaja en dispositivos IoT o Raspberry Pi que necesiten entender órdenes en ucraniano sin conectividad.
- Investigación en ASR de bajos recursos: sirve como línea base reproducible (MIT) para comparar técnicas de cuantización o estrategias de ajuste con Common Voice 22 en ucraniano.
- Transcripción en entornos con requisitos de privacidad: aplicaciones sanitarias, legales o de atención al ciudadano en Ucrania donde el audio no puede salir del dispositivo.
- Prototipado rápido de pipelines ASR en Python: la API `from_nemo_ctc` permite integrar el modelo en unos pocos líneas de código para validar ideas o preprocesar datos de entrenamiento de modelos de lenguaje.

## Benchmarks y rendimiento

Los resultados publicados corresponden al checkpoint fp32 original `asfberlin/fast-ukrainian-asr` (WER normalizado, menor es mejor). Los datos de la versión int8 no están disponibles en la información proporcionada.

| Modelo | cv10 clean / tel | rs-test clean / tel | test-y clean / tel |
|---|---|---|---|
| fast-ukrainian-asr (220M) | 9,64 / 10,59 | 28,03 / 28,65 | 26,28 / 28,67 |
| whisper-large-v3-turbo-uk | 10,91 / 13,59 | 22,96 / 23,56 | 23,47 / 28,24 |
| whisper-large-v3 | 13,85 / 17,42 | 16,96 / 19,27 | 20,90 / 28,06 |

No se han publicado resultados de benchmarks para la versión int8 exportada a ONNX en la información disponible. La cuantización int8 introduce una degradación esperable frente a los valores fp32, pero no se ha cuantificado en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente nula; el paquete int8 ocupa 224,7 MB y puede ejecutarse en CPU con unos cientos de MB de RAM.
- GPU recomendadas: no son necesarias. El modelo funciona en CPU; GPU opcional si se quiere mayor throughput (A100, H100, RTX 4090, RTX 3060, etc.).
- Compatibilidad con GPU de consumo: cabe en cualquier GPU de consumo e incluso en CPUs móviles, ya que el modelo es menor que 1 GB.
- Opciones de despliegue: sherpa-onnx (motor principal), integración Android vía SwiftKey-GigaAM-Offline-Voice, Python con `sherpa_onnx.OfflineRecognizer.from_nemo_ctc`, y exportación a formatos compatibles con sherpa-onnx en general.
- Latencia y throughput: la model card indica ejecución en tiempo real sobre CPUs de smartphone con sherpa-onnx, pero no se proporcionan cifras concretas de latencia (RTF) ni de throughput (horas de audio por hora).
- Requisito de audio: entrada de 16 kHz, mono y PCM de 16 bits; se recomienda reventanear el audio fuera del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ASR ucraniano (WER cv10 clean) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sherpa-onnx-gigaam-ukrainian-ctc-int8 | 220M (int8) | No disponible | 9,64 (fp32 fuente) | MIT | Hugging Face (0,2 GB ONNX) |
| asfberlin/fast-ukrainian-asr (fp32) | 220M | No disponible | 9,64 | No disponible en la información proporcionada | Hugging Face |
| whisper-large-v3-turbo-uk | No disponible (fine-tune de Whisper large-v3-turbo) | No disponible | 10,91 | No disponible en la información proporcionada | Hugging Face |
| whisper-large-v3 | No disponible (modelo de OpenAI, ~1,5B) | No disponible | 13,85 | No disponible en la información proporcionada | Hugging Face / OpenAI |

Comparativa parcialmente limitada a los datos publicados en la model card. La gran ventaja diferencial de esta versión int8 no es la precisión máxima, sino el tamaño (225 MB frente a varios GB de Whisper) y la ejecución offline en CPU móvil.

## Limitaciones y advertencias

- Ucraniano exclusivamente: no está entrenado para ruso ni para habla mezclada ruso/ucraniano; la model card reporta un WER de entorno al 89 % sobre ruso.
- Salida sin mayúsculas, sin puntuación y sin segmentación por frases; si se necesita formato natural, hay que post-procesar el texto.
- Alucinaciones y errores típicos de ASR CTC en audio con ruido, solapamiento de hablantes o acento no ucraniano.
- La cuantización int8 puede degradar ligeramente el WER respecto al checkpoint fp32 original; no se han publicado métricas de esa degradación.
- No soporta tool calling, agentes ni razonamiento: es un ASR puro y no debe confundirse con un modelo multimodal o de chat.
- Licencia MIT permite uso comercial sin restricciones, pero se recomienda revisar la licencia del modelo base `asfberlin/fast-ukrainian-asr` y de GigaAM antes de producción.
- La model card indica que la integración en SwiftKey funciona a partir de la v0.7.2; versiones anteriores pueden no cargar el modelo correctamente.
- Requiere audio de 16 kHz, mono y PCM de 16 bits; entradas con otras frecuencias de muestreo deben remuestrearse previamente.
- Repositorio creado el 2026-12-17 con 0 descargas y 0 likes en el momento de la consulta: la validación comunitaria es nula.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ElectroUndead/sherpa-onnx-gigaam-ukrainian-ctc-int8
- Modelo base: https://huggingface.co/asfberlin/fast-ukrainian-asr
- Codificador original GigaAM: https://github.com/salute-developers/GigaAM
- Motor sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Aplicación Android SwiftKey-GigaAM-Offline-Voice: https://github.com/ElectroUndead/SwiftKey-GigaAM-Offline-Voice
- Dataset `Yehor/broadcast-speech-uk`: https://huggingface.co/datasets/Yehor/broadcast-speech-uk
- Dataset `fsicoli/common_voice_22_0`: https://huggingface.co/datasets/fsicoli/common_voice_22_0
- Licencia MIT: https://opensource.org/licenses/MIT
