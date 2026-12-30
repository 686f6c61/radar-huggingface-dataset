# milliwattlabs/leokani-listen-15M-preview

## Resumen

Leokani Listen 15M (Preview) es un modelo de reconocimiento automático del habla (ASR) en streaming para inglés, desarrollado por Milliwatt Labs. Con 15,25 millones de parámetros almacenados como enteros de 8 bits en un único fichero de 15,9 MB, el modelo escribe texto mientras la persona sigue hablando, con actualizaciones en pasos de 160 o 320 ms. Incorpora un modelo de lenguaje opcional de 1,3 millones de parámetros (2,7 MB) que reduce los errores de transcripción.

Su relevancia radica en el perfil de despliegue: funciona en una CPU convencional, en un navegador web o en un microcontrolador ESP32-P4, sin GPU y sin conexión de red. Está implementado en C99 y su objetivo declarado es proporcionar texto durante el habla en dispositivos demasiado pequeños para modelos ASR mayores. La versión publicada es una vista previa: los pesos, el formato de fichero y la interfaz en C pueden cambiar sin aviso.

No dispone de pesos en PyTorch ni ONNX; la distribución se hace mediante ficheros binarios propios y código fuente en C.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (reconocedor ASR en streaming implementado en C99; arquitectura de red no detallada en la informacion disponible) |
| Parametros totales | 15,25 millones (reconocedor); modelo de lenguaje opcional de 1,3 millones |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | maximo 1.024 word pieces por flujo, aproximadamente 5 minutos de habla |
| Tipos de cuantizacion | int8 (enteros de 8 bits); no se mencionan otras precisiones |
| Idiomas soportados | ingles (en) |
| Licencia | milliwatt-labs-model-license (licencia propia, enlazada en el repositorio) |
| Formato de pesos | binario propio (`lsn.bin`, `lm.bin`), tokenizador SentencePiece (`tokenizer.model`), configuracion en `config.json`; sin pesos PyTorch ni ONNX |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna de la red neuronal: la model card describe el sistema como un reconocedor de habla en streaming escritos en C99, con pesos almacenados en int8 en un fichero de 15.912.944 bytes. El sistema se compone de dos piezas: el reconocedor principal de 15,25 millones de parámetros y un modelo de lenguaje opcional de 1,3 millones de parámetros (2.678.716 bytes) que puede desactivarse con la opción `--no-lm`.

El tokenizador utiliza 500 word pieces en formato SentencePiece (`tokenizer.model`, 7.422 bytes). La decodificacion admite busqueda por haz configurable de 1 a 4 candidatos (valor por defecto 4) y procesamiento en bloques de 160 o 320 ms; el bloque de 320 ms actualiza la mitad de veces y comete menos errores. No se han publicado en la informacion disponible datos sobre volumen de entrenamiento, composicion del dataset, ni uso de RLHF o DPO.

## Capacidades

- Reconocimiento de voz en streaming en ingles, emitiendo texto parcial mientras la persona habla, con actualizaciones cada 160 o 320 ms.
- Decodificacion por haz configurable (`--beam 1` a `--beam 4`, por defecto 4) para equilibrar latencia y precision.
- Modelo de lenguaje opcional integrado que reduce errores (`--no-lm` lo desactiva).
- Formateo de numeros como digitos o como palabras mediante la opcion `--spoken`.
- Ejecucion en CPU convencional, en navegador web y en microcontrolador ESP32-P4, sin GPU ni conexion de red.
- Interfaz en C documentada mediante `lsn.h`, con un programa de linea de comandos de ejemplo en `main.c`.
- Flujos de hasta 1.024 word pieces (aproximadamente 5 minutos de habla); se recomienda iniciar un flujo nuevo por cada intervencion.
- Soporte de audio de entrada en WAV mono de 16 kHz y 16 bits.
- No se mencionan capacidades de tool calling, agentes, vision, audio bidireccional ni otros idiomas distintos del ingles.

## Casos de uso

- Subtitulado en directo de bajo consumo: el modelo emite texto parcial mientras se habla, con pasos de 160 ms, lo que permite mostrar subtitulos con latencia reducida en aplicaciones de escritorio o web sin GPU.
- Asistentes de voz embebidos en microcontroladores: con aproximadamente 18 MB de PSRAM, puede ejecutarse en un ESP32-P4 (32 MB de PSRAM y 16 MB de flash) para transcribir ordenes o dictado local sin conexion.
- Transcripcion en el navegador con privacidad: la demo de Hugging Face Space ejecuta los mismos pesos en el navegador sin enviar audio ni texto a ningun servidor, adecuada para entornos con requisitos de privacidad.
- Dictado en tiempo real en aplicaciones de escritorio: el programa de linea de comandos y la libreria en C permiten integrar el reconocedor en herramientas nativas ligeras que procesan WAV de 16 kHz y muestran el texto a medida que cambia.
- Dispositivos IoT con procesamiento local: grabadoras o Terminales de voz que necesitan texto durante el habla en hardware con recursos muy limitados, donde modelos ASR mayores no caben.
- Transcripcion de segmentos cortos sin GPU: el limite de 1.024 word pieces por flujo (unos 5 minutos) encaja en tareas de dictado o notas de voz, reiniciando el flujo por intervencion.
- Evaluacion y prototipado de pipelines ASR on-device: el codigo C99 y el ejemplo ESP-IDF permiten reproducir el rendimiento y la precision en hardware objetivo antes de integrar el modelo en produccion.

## Benchmarks y rendimiento

La informacion disponible incluye una tabla de tasas de error de palabras (WER, en porcentaje, menor es mejor), evaluada con el normalizador ingles de Whisper sobre las mismas grabaciones. La tabla aparece truncada en el material proporcionado: solo se muestra la cabecera y la fila de Leokani Listen con modelo de lenguaje, sin los valores numericos.

| Modelo | Parametros | Texto durante el habla | Clean | Other | Noisy, 10 dB | Noisy, 5 dB | Conversation |
|---|---:|---|---:|---:|---:|---:|---:|
| Leokani Listen con modelo de lenguaje | 15,25 M (+1,3 M LM opcional) | si | no disponible | no disponible | no disponible | no disponible | no disponible |

Notas de la evaluacion: las filas de Leokani Listen se puntuaron el 7 de diciembre de 2026 con los ficheros exactos del repositorio (`lsn.bin` `89969af0`, `lm.bin` `41825d6d`) en una CPU Arm de servidor y beam 4; las filas de los modelos comparados se puntuaron el 29 y 30 de octubre de 2026. Los cuatro clips de muestra de la model card son voz sintetica sin ruido de fondo y se transcriben correctamente, pero el propio autor advierte de que son mas faciles que un microfono real.

Rendimiento medido en el ejemplo de linea de comandos: la transcripcion del clip de 4,300 segundos de audio requirio 0,0711 segundos de proceso en la maquina de pruebas del autor. En ESP32-P4, la model card remite a una velocidad medida con firmware de prueba propio y los mismos pesos, cuyo valor no aparece en el material disponible. El ejemplo ESP-IDF para ESP32-P4 ha sido compilado pero todavia no se ha ejecutado en una placa.

## Requisitos de hardware

- Memoria prevista en el ESP32-P4: aproximadamente 18 MB de PSRAM para el reconocedor; se requiere un modulo con 32 MB de PSRAM y 16 MB de flash. No funciona en ESP32-S3 por falta de PSRAM.
- Tamanos de fichero: `lsn.bin` ocupa 15.912.944 bytes y `lm.bin` 2.678.716 bytes, ambos en int8.
- CPU: funciona en una CPU convencional (el autor situa las pruebas en una CPU Arm de servidor); no requiere GPU.
- GPU recomendadas: no disponible; el modelo esta disenado para ejecucion sin GPU.
- Cabe en GPU de consumo: no aplica, al no necesitar GPU.
- Opciones de despliegue: programa de linea de comandos en C99 (compilable con `make`), libreria en C (`lsn.h`), ejemplo ESP-IDF para ESP32-P4 y demostracion en navegador web. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en la maquina de pruebas del autor, 0,0711 segundos de proceso para un clip de 4,300 segundos; el valor medido en ESP32-P4 no esta disponible en el material proporcionado.

## Comparativa con modelos similares

La model card menciona que existen modelos mayores mas precisos y un modelo mas pequeno que lee la grabacion completa antes de responder, pero los nombres y resultados de esos modelos no aparecen en el material disponible. La tabla de precision comparativa esta truncada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Leokani Listen 15M (Preview) | 15,25 M (+1,3 M LM) | 1.024 word pieces (~5 min) | WER no disponible (tabla truncada) | milliwatt-labs-model-license | Hugging Face, C99, ESP-IDF, demo web |
| Modelos comparados en la model card | no disponible | no disponible | no disponible (filas no incluidas) | no disponible | no disponible |

## Limitaciones y advertencias

- Es una version de vista previa: los pesos, el formato de fichero y la interfaz en C pueden cambiar sin aviso y ser reemplazados por una version posterior.
- Solo soporta ingles; no hay datos de otros idiomas.
- La evaluacion con los cuatro clips de muestra usa voz sintetica sin ruido, mas facil que audio real de microfono; el propio autor recomienda guiarse por la tabla de tasas de error.
- La arquitectura y los datos de entrenamiento no estan detallados en la informacion disponible, lo que dificulta evaluar sesgos y riesgos de alucinacion.
- Licencia propia (`milliwatt-labs-model-license`) en el fichero `LICENSE-MILLIWATT-LABS.md`: se deben revisar los terminos de uso comercial antes de adoptarlo en produccion.
- Cada flujo admite como maximo 1.024 word pieces (unos 5 minutos de habla); hay que iniciar un flujo nuevo por intervencion.
- El ejemplo para ESP32-P4 se ha compilado pero no se ha ejecutado en una placa; la velocidad en ese hardware procede de firmware de prueba propio.
- No es compatible con ESP32-S3 por el requisito de aproximadamente 18 MB de PSRAM.
- No se ofrecen pesos PyTorch ni ONNX, lo que limita la integracion con ecosistemas de inferencia habituales.
- La tabla de precision comparativa no esta completa en el material disponible, por lo que no se puede contrastar el WER frente a alternativas.

## Enlaces

- Repositorio del modelo: https://huggingface.co/milliwattlabs/leokani-listen-15M-preview
- Licencia: https://huggingface.co/milliwattlabs/leokani-listen-15M-preview/blob/main/LICENSE-MILLIWATT-LABS.md
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/milliwattlabs/leokani-listen-demo
- Web de Milliwatt Labs: https://milliwattlabs.com
- Modelo TTS relacionado (Leokani Nalu): https://huggingface.co/milliwattlabs/leokani-nalu-expressive-tts-8M
- Tabla de comunicacion del modelo: https://huggingface.co/milliwattlabs/leokani-listen-15M-preview/discussions
- Instrucciones del ejemplo ESP32-P4: `esp32-p4/README.md` dentro del repositorio
