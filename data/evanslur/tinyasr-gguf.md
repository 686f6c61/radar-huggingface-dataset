# evanslur/tinyasr-gguf

## Resumen

TinyASR GGUF es una coleccion de 38 conversiones a formato GGUF de los 38 paquetes de reconocimiento automatico del habla (ASR) publicados bajo el nombre TinyASR por el proyecto TelegramMessenger. El repositorio lo mantiene el usuario evanslur con el objetivo de ofrecer ficheros candidatos para probar la integracion de TinyASR en transcribe.cpp, un motor de transcripcion en C++ derivado del ecosistema llama.cpp. Cada paquete cubre uno o varios idiomas concretos (por ejemplo, en-ru-uk, zh, ja, ka-hy) y pesa entre 66 y 76 MB en cuantizacion Q8_0, con un total de 2,74 GB en el repositorio.

Los modelos base tienen 64.396.833 parametros segun los metadatos del Hub y se ejecutan exclusivamente en CPU. No son modelos generativos de texto general: son sistemas de transcripcion de fragmentos de audio a texto, orientados a idiomas de bajos recursos y a configuraciones donde el coste computacional y el peso en disco deben ser minimos. Su relevancia actual radica en que sirven de banco de pruebas para el soporte de TinyASR en transcribe.cpp (PR #351, aun sin fusionar), lo que permitira ejecutar transcripcion local sin GPU en un binario C++ ligero.

La licencia es Apache-2.0 y el formato de pesos es unicamente GGUF Q8_0. El autor advierte explicitamente de que no son versiones oficiales, sino candidatos para revision y pruebas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR TinyASR, pesos convertidos a GGUF) |
| Parametros totales | 64.396.833 |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 unicamente |
| Idiomas soportados | 38 paquetes por idioma o familia: am, ar, be, bg-sr-hr-bs-sl-mk, bn, el, en-es-it-pt, en-fa, en-km, en-ru-uk, fa, fr-de, gu-bn-pa-si-or-as, he, hi-mr-ur, hu-fi-et, id-ms, ja, ka-hy, kk-ky, ko, ku, lt-lv, mn, my, nl-sv-no-da-is-af, pl-cs-sk, ro-sq, ta-te-kn-ml, tg, th-lo, tk, tr-az, tt-ba, uz, vi, yue, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (Q8_0), 38 ficheros |

Datos adicionales del repositorio: tamano total 2,74 GB; libreria declarada `transcribe.cpp`; modelo base `TelegramMessenger/TinyASR` en la revision `0b8ad96c026b90e3d47e20fa2b3d7b0c87a68239`.

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna de TinyASR. Lo unico documentado es el proceso de conversion: los modelos de inferencia en runtime publicados originalmente en INT4 (`models/<pack>.tzf.gz`) se expandieron a F32 mediante `scripts/convert-tinyasr.py` y se cuantizaron a Q8_0 con la herramienta `transcribe-quantize`. En los paquetes `en-ru-uk` y `en-es-it-pt` se eliminaron las cabezas `eou_head` (end-of-utterance). No se publican datos sobre corpus de entrenamiento, numero de tokens de audio, composicion del dataset ni si hubo entrenamiento con RLHF o DPO.

La innovacion tecnica destacable es la propia conversion a GGUF y el soporte de Inferencia en CPU pura mediante transcribe.cpp, un motor C++ que no requiere GPU. El paquete multi-idioma obliga a seleccionar el idioma explicitamente con la bandera `--language`, ya que no hay deteccion automatica de idioma; si se omite, se usa el primer idioma del paquete.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en idiomas de los 38 paquetes, incluyendo muchos de bajos recursos (tamil, telugu, kannada, malayalam, georgiano, armenio, mongol, tailandes, lao, cantonés, etc.).
- Ejecucion en CPU exclusivamente: no necesita GPU ni CUDA.
- Paquetes multi-idioma para familias relacionadas (por ejemplo, `bg-sr-hr-bs-sl-mk` para eslavos meridionales; `nl-sv-no-da-is-af` para germánicas; `ta-te-kn-ml` para lenguas dravidicas).
- Salida en texto plano (transcripcion). No se documentan capacidades de traduccion, puntuacion automatica, marcas de tiempo ni diarizacion de hablantes.
- No dispone de tool calling, function calling, agentes, razonamiento multi-paso ni generacion de codigo: es un modelo puro de ASR.
- No se documenta soporte de deteccion de idioma ni de modo "thinking".

## Casos de uso

- Transcripcion de reuniones y notas de voz en local: al ejecutarse solo en CPU y ocupar 66-76 MB en disco, puede empaquetarse en aplicaciones de escritorio sin GPU y transcribir audio de forma offline con la bandera `--language`.
- Subtitulado de contenido audiovisual en idiomas de bajos recursos: los paquetes dedicados a tamil, telugu, georgiano, mongol o tailandes permiten generar transcripciones que no suelen estar cubiertas por modelos comerciales.
- Atencion al cliente con audio en paises multilingues: usando el paquete correspondiente (por ejemplo `hi-mr-ur` o `ar`) se pueden transcribir llamadas y mensajes de voz antes de derivarlos a un sistema de texto.
- Pipeline de accesibilidad para personas con discapacidad auditiva: transcripcion en tiempo casi real de audio en streaming mediante transcribe.cpp CLI, con el beneficio de no depender de servicios en la nube.
- Procesamiento de archivos historicos o documentos de campo: transcripcion de entrevistas etnograficas o periodisticas en lenguas minoritarias con un binario que se ejecuta en portatiles sin GPU.
- Evaluacion de modelos ASR en investigación: comparar el WER de los paquetes cuantizados Q8_0 frente a los originales F32 en FLEURS para analizar el impacto de la cuantizacion.
- Automatizacion de soporte en entornos air-gapped: industrias con datos sensibles (salud, justicia) pueden transcribir entrevistas sin salida a internet, al no requerir servicios externos.

## Benchmarks y rendimiento

Resultados publicados por el autor en splits de test completos de FLEURS, decodificacion greedy. La columna F32 es solo referencia (no se publican los ficheros F32).

| Idioma | Metrica | F32 | Q8_0 |
|---|---|---|---|
| en | WER | 7,88 % | 7,89 % |
| uk | WER | 6,87 % | 6,99 % |
| ru | WER | 6,75 % | 6,77 % |
| ka | WER | 14,45 % | 14,47 % |
| zh | CER | 9,78 % | 9,75 % |
| ja | CER | 7,94 % | 8,06 % |

Los paquetes evaluados son `en-ru-uk`, `ka-hy`, `zh` y `ja`. La cuantizacion Q8_0 introduce una degradacion negligible (menos de 0,15 puntos porcentuales en casi todos los casos). No hay resultados completos para los demas paquetes.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo funciona en CPU.
- GPU recomendadas: no aplica; el autor indica que TinyASR se ejecuta solo en CPU.
- Cabe en cualquier ordenador consumer y en Raspberry Pi o dispositivos similares, dado que cada paquete pesa entre 66 y 76 MB en Q8_0 y los parametros son 64,4 millones.
- Opciones de despliegue: unicamente transcribe.cpp con el PR #351 (no fusionado) aplicado sobre el repositorio `handy-computer/transcribe.cpp`. No hay soporte documentado para llama.cpp, Ollama, vLLM, TGI ni WhisperX.
- Latencia y throughput estimados: no disponibles. El modelo no usa GPU y el tiempo dependera del hardware CPU y de la duracion del audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyASR GGUF (este) | 64,4 M | no disponible | WER en 6,75-14,47 % y CER 7,94-9,78 % en FLEURS segun idioma | Apache-2.0 | Hugging Face, 38 ficheros GGUF |
| Whisper tiny | 39 M | 30 s de audio fijo | no disponible en la informacion proporcionada | MIT | OpenAI, amplia disponibilidad |
| Whisper small | 244 M | 30 s de audio fijo | no disponible en la informacion proporcionada | MIT | OpenAI, amplia disponibilidad |
| TelegramMessenger/TinyASR (originales) | 64,4 M | no disponible | identico al cuantizado (F32 de referencia) | Apache-2.0 | Hugging Face, formato `.tzf.gz` INT4 |

No se dispone de datos de benchmarks cruzados con Whisper en la informacion proporcionada, por lo que la comparativa de rendimiento no puede cerrarse numericamente.

## Limitaciones y advertencias

- Los ficheros son versiones candidatas para revision y pruebas, no versiones oficiales; no estan avaladas por los autores de TinyASR.
- Requieren el PR #351 de transcribe.cpp, que no esta fusionado; sin ese PR los ficheros no cargaran en los motores actuales.
- Solo se ejecuta en CPU: no hay aceleracion por GPU.
- No hay deteccion automatica de idioma: es obligatorio pasar `--language` en paquetes multi-idioma o se asume el primero del paquete.
- Solo se publica Q8_0; no hay variantes Q4, Q5, Q6 ni F16 que permitan reducir aun mas el tamano.
- La cobertura de resultados FLEURS es parcial (solo en, uk, ru, ka, zh, ja); el resto de idiomas no tiene cifras publicadas.
- Los paquetes borran las cabezas `eou_head` en `en-ru-uk` y `en-es-it-pt`, lo que puede afectar a la segmentacion por turnos/fin de frase; conviene validarlo en produccion.
- No hay informacion sobre sesgos, corpus de entrenamiento ni comportamiento en audio muy ruidoso o con acentos; al ser modelos ASR no generan texto libre, por lo que el riesgo de alucinacion se limita a transcripciones erroneas o alucinadas en silencio o ruido.
- La licencia Apache-2.0 permite uso comercial, pero al ser una conversion no oficial conviene auditar los ficheros (los SHA-256 estan publicados) antes de desplegarlos.
- Número de descargas y likes actuales: 0, lo que sugiere un repositorio recien creado (31/12/2026) sin validacion comunitaria extensa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/evanslur/tinyasr-gguf
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- PR de soporte en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/pull/351
- Proyecto transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Proyecto TinyASR: https://github.com/ (el enlace completo del proyecto de origen no esta disponible en la informacion proporcionada)
