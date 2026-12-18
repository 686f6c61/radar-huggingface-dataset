# litert-community/cohere-transcribe-2.0-nano

## Resumen

Cohere Transcribe 2.0 Nano (LiteRT-LM) es una conversión del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano al formato `.litertlm` de LiteRT-LM y MediaPipe, publicada por la comunidad litert-community. El objetivo es ejecutar transcripción de voz en inglés completamente en dispositivo (on-device), sin depender de la nube, en un único archivo de 451 MB cuantizado a int8.

El modelo transcribe voz en inglés con puntuación en ventanas de 30 segundos y está pensado para integrarse en aplicaciones Android y entornos de escritorio mediante los runtimes de LiteRT-LM o MediaPipe. Se distribuye junto a un archivo auxiliar `aligner-int8.tflite` de 151 MB que permite obtener marcas temporales por palabra mediante una ruta CTC.

Su relevancia actual radica en que demuestra que un modelo ASR de calidad puede empaquetarse en menos de medio gigabyte y ejecutarse en CPU de móviles modernos (Pixel 11 Pro, Galaxy S26, Pixel 8a), habilitando casos de uso de privacidad, accesibilidad y transcripción offline en dispositivos de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo ASR tipo Whisper (tipo de modelo Whisper en LiteRT-LM), derivado de CohereLabs/cohere-transcribe-2.0-nano |
| Parametros totales | No disponible (el repo ocupa 0,6 GB; el archivo `.litertlm` pesa 451 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de 30 segundos por inferencia |
| Tipos de cuantizacion | int8 (archivo `.litertlm`); el aligner usa pesos int8 dinámicos con activaciones float32 |
| Idiomas soportados | Inglés (el archivo está fijado a `en`; el modelo base soporta 14 idiomas según su model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (451 MB) y `.tflite` (aligner-int8.tflite, 151 MB) |

## Arquitectura y entrenamiento

La conversión utiliza el tipo de modelo Whisper de LiteRT-LM y se ejecuta mediante el runtime `omni_runner` o el `AudioTranscriber` de MediaPipe. El modelo base CohereLabs/cohere-transcribe-2.0-nano fue entrenado por CohereLabs; no se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica destacable de esta conversión es el empaquetado en un único archivo `.litertlm` de 451 MB con cuantización int8, más un archivo separado `aligner-int8.tflite` de 151 MB que reutiliza las capas de subsampling, los bloques 0-8 del encoder y la cabeza CTC de word-timing del modelo original. Este aligner devuelve logits CTC crudos de forma `[375, 14965]` a partir de features log-mel de `[1, 128, 3000]`, permitiendo marcas temporales por palabra en pasos de 80 ms. El archivo `.litertlm` no incluye las cabezas CTC ni de fronteras de 10 ms del modelo original.

## Capacidades

- Transcripción de voz en inglés con puntuación automática.
- Procesamiento en ventanas de 30 segundos de audio a 16 kHz mono.
- Ejecución on-device en CPU, sin conexión a red (verificado en modo avión en Pixel 8a).
- Marcas temporales por palabra mediante el archivo auxiliar `aligner-int8.tflite` y el código de `word-timing/`.
- Integración con MediaPipe `AudioTranscriber` (Python, versión 1.2.0) y con LiteRT-LM `omni_runner` (v0.19.0).
- No soporta tool calling, agentes, visión ni otras modalidades: es exclusivamente un modelo ASR.
- El idioma se fija al escribir el archivo; para otro de los 14 idiomas del modelo base se requiere regenerar el archivo con el exportador `asr/export_cohere_asr_v2.py` y la opción `--language`.

## Casos de uso

- Transcripción offline en aplicaciones Android: el archivo `.litertlm` se ejecuta en CPU de dispositivos como Pixel 11 Pro, Galaxy S26 o Pixel 8a, permitiendo dictado y notas de voz sin enviar audio a servidores, lo que protege la privacidad del usuario.
- Accesibilidad y subtitulado en tiempo real: con ventanas de 30 segundos y marcas temporales por palabra vía `aligner-int8.tflite`, se pueden generar subtítulos sincronizados en aplicaciones de vídeo o reuniones locales.
- Procesamiento de grabaciones largas por lotes: dividiendo el audio en fragmentos de hasta 30 segundos y encadenando las transcripciones con sus marcas temporales, se transcriben grabaciones de varios minutos (se probó con una grabación de 122 s en seis fragmentos).
- Búsqueda y indexación de audio local: las marcas temporales permiten saltar a la palabra buscada dentro de una grabación (verificado en Pixel 8a: tocar una palabra mueve la reproducción a ese punto).
- Integración en servidores Linux x86-64: MediaPipe 1.2.0 permite transcribir audio en un servidor Ubuntu 24.04 sin GPU, útil para pipelines de transcripción de bajo coste.
- Aplicaciones de dictado y asistentes de voz en inglés: el modelo transcribe con puntuación, lo que reduce el post-procesado necesario para insertar texto en campos de formulario o documentos.
- Prototipado de ASR en dispositivos de borde (edge computing): al caber en 451 MB, es adecuado para dispositivos con memoria limitada donde no es viable un modelo ASR más grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La única evaluación cuantitativa proporcionada es la del archivo `aligner-int8.tflite` frente al modelo base en los primeros 10 clips de `hf-internal-testing/librispeech_asr_dummy` (251 palabras): todas las marcas de inicio y fin quedaron dentro de 80 ms de las del modelo base, con una diferencia mediana de 0 ms en cada clip. Esta comparación es contra el modelo base, no contra marcas temporales etiquetadas por humanos.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo `.litertlm` ocupa 451 MB en disco; el aligner añade 151 MB. La inferencia se ejecuta en CPU, por lo que la memoria necesaria es del orden de la del archivo más el overhead del runtime.
- GPU recomendadas: no se ha probado GPU (la model card indica explícitamente que GPU, iOS y MediaPipe fuera de Linux no se han probado).
- Cabe en dispositivos de consumo: verificado en CPU de Pixel 11 Pro (Android 17), Galaxy S26 (Snapdragon) y Pixel 8a, además de un servidor x86-64 con Ubuntu 24.04.
- Opciones de despliegue: LiteRT-LM `omni_runner` (v0.19.0, con `--backend=cpu --model_name=whisper`), MediaPipe `AudioTranscriber` (Python, v1.2.0) y LiteRT 2.2.0 para el aligner en Android.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas con otros modelos ASR.

## Limitaciones y advertencias

- Solo inglés: el archivo está fijado a `en`; otro idioma requiere regenerar el archivo con el exportador y la opción `--language`. Solo se probó audio en inglés.
- Sin marcas temporales en el `.litertlm`: las cabezas CTC y de fronteras de 10 ms no se exportaron; las marcas por palabra requieren el aligner separado.
- El aligner no tiene decoder ni cabeza de fronteras de 10 ms, y palabras incorrectas en la transcripción pueden producir marcas temporales engañosas.
- Palabras que cruzan un corte de 30 segundos no se comprobaron.
- Si se configura `language` en `Speech2TextSessionConfig` de LiteRT-LM (incluso `en`), la sesión Whisper reconstruye el prompt con tokens de control de Whisper; el tokenizer del archivo no tiene `<|translate|>` y cae a la tabla de idiomas de Whisper (ids desde 50258), fuera del vocabulario de 16.384 tokens del archivo. Debe dejarse el idioma de sesión sin configurar.
- No probado en GPU, iOS ni MediaPipe fuera de Linux.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; al ser un modelo ASR, errores de transcripción en audio ruidoso o con acentos no ingleses son esperables.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base CohereLabs/cohere-transcribe-2.0-nano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/cohere-transcribe-2.0-nano
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Código de marcas temporales: https://huggingface.co/litert-community/cohere-transcribe-2.0-nano/tree/main/word-timing
- Notas del conversor hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm/blob/3c4dc07bd240fc003ab346ead7dfa27185c8484c/docs/asr-route.md#cohere-transcribe-2-cohere_asr_v2-the-whisper-type
- Dataset de evaluación: https://huggingface.co/datasets/hf-internal-testing/librispeech_asr_dummy
