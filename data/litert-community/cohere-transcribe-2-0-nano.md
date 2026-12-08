# litert-community/cohere-transcribe-2.0-nano

## Resumen

Cohere Transcribe 2.0 nano es un modelo de reconocimiento automatico del habla (ASR) desarrollado originalmente por CohereLabs y convertido por la comunidad litert-community a un unico fichero `.litertlm` de 451 MB para su ejecucion en dispositivos mediante los runtimes LiteRT-LM y MediaPipe. El modelo transcribe voz en ingles con puntuacion en ventanas de 30 segundos y esta disenado para inferencia on-device en CPU, sin necesidad de GPU ni de conexion a servidores externos.

La relevancia de esta version concreta reside en su empaquetado: condensa el modelo base en un fichero optimizado con pesos int8 y activaciones float32, compatible con el tipo de modelo Whisper de LiteRT-LM y con la API `AudioTranscriber` de MediaPipe. Esto permite integrar transcripcion de voz en aplicaciones moviles Android o en servidores x86-64 con una dependencia minima de infraestructura.

El modelo fuente declara soporte para 14 idiomas, pero esta conversion concreta esta fijada al ingles en el momento de generar el fichero. Se trata de una cuantizacion del checkpoint original, no de un reentrenamiento, con licencia Apache 2.0 tanto en el modelo base como en la conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Whisper (encoder-decoder), exportado como grafo TFLite |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de audio de 30 segundos |
| Tipos de cuantizacion | int8 en pesos, float32 en activaciones |
| Idiomas soportados | ingles (fichero fijado a `en`; el modelo fuente declara 14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (TFLite embebido), 451.279.680 bytes |

## Arquitectura y entrenamiento

El modelo subyacente sigue la arquitectura encoder-decoder de la familia Whisper, con un front-end de audio que convierte la senal a features log-mel y un decoder autoregresivo que genera tokens de texto con puntuacion. LiteRT-LM lo trata internamente como tipo de modelo Whisper, y el fichero incluye el `tokenizer.json` del repositorio fuente junto con los metadatos Speech2Text (front-end, prompt y token de parada). El vocabulario del fichero es de 16.384 tokens.

La conversion se realizo con la herramienta `hf-to-litertlm` (script `asr/export_cohere_asr_v2.py`) a partir del checkpoint en la revision `5c711e69110b7a9759876fe2e1ad4d831ab7bdc8`. El conversor reconstruye el modelo en PyTorch puro sobre los pesos del checkpoint y verifica la equivalencia numerica: el encoder difiere como maximo 3,4e-7 y los logits del decoder 1,82e-5 respecto a la implementacion en transformers, con el mismo argmax en cada posicion. El grafo int8 decodifica los mismos 25 tokens que los modulos de referencia en la primera muestra. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Transcripcion de voz a texto en ingles con puntuacion automatica.
- Procesamiento en ventanas de audio de hasta 30 segundos por llamada.
- Ejecucion on-device en CPU, sin GPU ni servicios en la nube.
- Integracion mediante la API `AudioTranscriber` de MediaPipe (Python) y el runner `omni_runner` de LiteRT-LM.
- Soporte de audio de hasta 70 segundos concatenando clips con huecos de 0,3 s en una misma llamada (probado con exito).
- No incluye marcas de tiempo por palabra: las cabezas CTC y de fronteras del modelo fuente no se exportaron.
- No soporta tool calling, function calling ni razonamiento multi-paso; es un modelo puramente ASR.
- Capacidad multilingue limitada en este fichero: solo ingles (el modelo fuente soporta 14 idiomas previa regeneracion del fichero con `--language`).

## Casos de uso

- Transcripcion de notas de voz en aplicaciones moviles Android: el modelo cabe en 451 MB y se ejecuta en CPU del dispositivo, lo que permite transcribir mensajes de voz sin enviar audio a servidores externos y preservar la privacidad del usuario.
- Subtitulado en tiempo real de reuniones o clases grabadas: con ventanas de 30 segundos y una tasa de error del 2,78% en LibriSpeech dev-clean, es adecuado para generar actas o subtitulos de contenido en ingles.
- Asistentes de voz embebidos en dispositivos sin conectividad: al no requerir red, se puede integrar en aplicaciones de campo, automocion o electrodomesticos con CPU x86-64 o ARM.
- Procesamiento por lotes de archivos de audio en servidores: la ejecucion en CPU de un servidor Ubuntu con MediaPipe procesa 73 clips en 93,8 s, lo que permite pipelines de transcripcion masiva sin GPU.
- Accesibilidad para personas con discapacidad auditiva: transcripcion local de conversaciones presenciales en ingles con puntuacion, integrable en apps de asistencia.
- Preprocesado de audio para pipelines de NLP: convertir entrevistas, podcasts o llamadas en texto antes de pasarlas a un LLM o a un sistema de busqueda, con la ventaja de que todo el proceso puede residir en el mismo dispositivo.

## Benchmarks y rendimiento

| Dispositivo y runtime | Audio | Tasa de error de palabra (WER) |
|---|---|---|
| Servidor Ubuntu CPU (Intel Xeon Platinum 8488C, 16 vCPU), MediaPipe 1.2.0 | 73 clips LibriSpeech dev-clean (1,6-29,4 s, 481,0 s totales) | 2,78% (32 errores en 1.150 palabras) |
| Mismo servidor | 3 ficheros de 59,6-70,1 s concatenados de clips consecutivos | 2,01% (9 errores en 448 palabras) |
| Pixel 11 Pro CPU (Android 17), LiteRT-LM v0.19.0 | Primeros 3 clips de los 73 | 0% (3 transcripciones identicas a la referencia) |

En el servidor Ubuntu, las 73 llamadas de transcripcion tardaron 93,8 s en total. Frente al modelo fuente en transformers (greedy, float32, mismo prompt en ingles) sobre los primeros 8 clips, 7 transcripciones son identicas y el clip de 29,4 s difiere en 3 ediciones de palabra respecto a las 66 palabras del modelo fuente.

## Requisitos de hardware

- VRAM: no aplica en la configuracion probada; el modelo se ejecuta en CPU. El fichero ocupa 451 MB en disco y requiere memoria RAM proporcional al cargar el grafo TFLite.
- GPU: no probado. La model card indica explicitamente que no se ha testeado con GPU.
- CPU: probado en Intel Xeon Platinum 8488C (16 vCPU) y en el CPU de un Pixel 11 Pro. Cabe en cualquier dispositivo con suficiente RAM para el grafo int8.
- GPU de consumo: no disponible; no se ha validado en RTX 4090 ni similares.
- Despliegue: MediaPipe 1.2.0 (Python, Linux) y LiteRT-LM v0.19.0 con `omni_runner` (compilado desde fuente). Requiere `libegl1`, `libgles2` y `libgl1` en Debian/Ubuntu.
- Latencia: 93,8 s para 73 llamadas en el servidor Ubuntu, lo que equivale a aproximadamente 1,3 s por llamada de media. No hay cifra de velocidad en movil publicada.
- iOS y MediaPipe fuera de Linux: no probados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 nano (esta version) | no disponible | ventanas de 30 s | 2,78% (LibriSpeech dev-clean) | Apache 2.0 | `.litertlm` int8 |
| CohereLabs/cohere-transcribe-2.0-nano (fuente) | no disponible | ventanas de 30 s | no disponible en la informacion | Apache 2.0 | safetensors/transformers |
| Whisper small (referencia de la familia) | no disponible | 30 s | no disponible | MIT | multiples |
| Whisper base (referencia de la familia) | no disponible | 30 s | no disponible | MIT | multiples |

No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada, por lo que la comparacion cuantitativa de rendimiento no esta disponible. La ventaja principal de esta version frente al modelo fuente es el empaquetado on-device en un unico fichero int8 de 451 MB.

## Limitaciones y advertencias

- Solo transcribe ingles. Para otro de los 14 idiomas del modelo fuente hay que regenerar el fichero con la opcion `--language` del exportador.
- No genera marcas de tiempo por palabra: las cabezas CTC y de fronteras no se exportaron.
- Si una sesion de LiteRT-LM configura `language` (aunque sea `en`), la sesion Whisper reconstruye el prompt con tokens de control de Whisper que no existen en el tokenizer del fichero, y cae en la tabla de idiomas de Whisper con IDs fuera del vocabulario de 16.384 tokens. Hay que dejar el idioma de sesion sin definir.
- No probado en GPU, iOS ni MediaPipe fuera de Linux. No hay cifra de velocidad en movil.
- Riesgo de alucinacion inherente a los modelos ASR: en audio con ruido, acentos marcados o vocabulario tecnico puede generar texto plausible pero incorrecto.
- Sesgos de genero, acento o dialecto no documentados en la informacion disponible.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base antes de uso comercial en produccion.
- El fichero esta fijado a una revision concreta del modelo fuente; futuras actualizaciones del checkpoint requeriran reconversion.
- El modelo no soporta tool calling, agentes ni razonamiento multi-paso; su unico proposito es ASR.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/cohere-transcribe-2.0-nano
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Herramienta de conversion hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm
- Notas del conversor (ruta ASR): https://github.com/john-rocky/hf-to-litertlm/blob/3c4dc07bd240fc003ab346ead7dfa27185c8484c/docs/asr-route.md#cohere-transcribe-2-cohere_asr_v2-the-whisper-type
- Commit de verificacion: https://github.com/john-rocky/hf-to-litertlm/commit/3c4dc07bd240fc003ab346ead7dfa27185c8484c
- Dataset de evaluacion: https://huggingface.co/datasets/hf-internal-testing/librispeech_asr_dummy
