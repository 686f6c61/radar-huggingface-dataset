# lombalo/persian-lombalo

## Resumen

persian-lombalo es un modelo de reconocimiento automatico del habla (ASR) especializado en persa (farsi), publicado por el usuario lombalo en Hugging Face. Se trata de un fine-tune de Shenava-Rizeh-v1.5, que a su vez deriva del modelo `en-fa` del proyecto tinyasr. El modelo conserva la arquitectura original Zipformer2 RNN-T (aproximadamente 60 millones de parametros) y el formato compatible TZF3, y esta pensado para inferencia local en CPU con tinyasr y Silero VAD.

El objetivo del modelo es ofrecer transcripcion de voz en persa de forma offline y ligera, sin depender de servicios en la nube. El release pesa 34,62 MB (solo pesos ASR) y usa una representacion mixta int4/int8 heredada del modelo upstream. El autor lo presenta como sustituto manual del modelo de voz persa de Telegram Desktop en Windows, aunque no se trata de una integracion oficial.

La relevancia actual del modelo radica en su perfil de despliegue: reconocimiento de voz en persa en dispositivos de consumo, sin GPU y sin conexion. El autor reporta un WER del 4,99 % y un CER del 1,27 % sobre el split de test de Neyshekar v6, con una reduccion relativa del 54,50 % frente al baseline de Telegram. Estos resultados son autodeclarados y no verificados por un tercero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer2 RNN-T (transducer) |
| Parametros totales | aproximadamente 60 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | mixta int4/int8 (heredada del upstream) |
| Idiomas soportados | persa (farsi, `fa`) |
| Licencia | GPL-3.0 |
| Formato de pesos | TZF3 (tinyasr), ONNX (tag), 34,62 MB |
| Modelo base | Reza2kn/Shenava-Rizeh-v1.5 |
| Dataset de entrenamiento | shekar-ai/Neyshekar (v6) |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Zipformer2 con decodificacion RNN-T (transducer), la misma del modelo `en-fa` de tinyasr, con aproximadamente 60 millones de parametros. El layout TZF3 se mantiene compatible con el runtime de tinyasr, y los pesos se distribuyen en la representacion mixta int4/int8 del modelo upstream. La inferencia esta pensada para ejecutarse en CPU con deteccion de actividad de voz mediante Silero VAD.

El checkpoint publicado se obtuvo tras cinco epocas de fine-tuning adicional sobre Neyshekar v6, usando una unica NVIDIA RTX 4060 Ti de 8 GB. La seleccion del modelo se hizo sobre validacion, y el split de test independiente se reservo para la evaluacion final de tres vias (baseline de Telegram, Shenava-Rizeh-v1.5 y persian-lombalo). No se documentan en la informacion disponible detalles sobre el volumen total de tokens de audio, la composicion exacta del dataset ni el uso de tecnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla en persa (farsi) a partir de audio.
- Transcripcion offline y en dispositivo, sin conexion a servicios en la nube.
- Inferencia en CPU, sin necesidad de GPU.
- Integracion con deteccion de actividad de voz (Silero VAD) para segmentar audio.
- Sustitucion manual del modelo de voz persa en Telegram Desktop (Windows) mediante el archivo `fa.tzf`.
- Formato compatible con el runtime tinyasr (TZF3).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo persa.
- Capacidades especiales (vision, audio de entrada multimodal, thinking mode): no disponibles.

## Casos de uso

- Transcripcion local de notas de voz en persa: el modelo convierte mensajes de audio en texto directamente en el dispositivo, sin enviar el audio a servidores externos, lo que resulta adecuado para usuarios preocupados por la privacidad.
- Sustitucion del modelo de voz en Telegram Desktop en Windows: reemplazando el archivo `fa.tzf` en `tdata\speech`, se obtiene transcripcion on-device en persa con el cliente de escritorio, segun el flujo documentado por el autor.
- Subtitulado de contenido audiovisual en persa: al ser ligero y ejecutable en CPU, puede integrarse en pipelines de generacion de subtitulos para videos o podcasts en farsi en maquinas sin GPU.
- Procesamiento por lotes de archivos de audio en servidores modestos: su tamano de 34,62 MB y su RTF de aproximadamente 0,011 permiten transcribir horas de audio en CPU con bajo consumo de recursos.
- Aplicaciones de accesibilidad para hablantes de persa: dictado por voz o conversion de voz a texto en herramientas de escritorio que necesiten funcionar sin conexion.
- Investigacion en ASR de bajos recursos: sirve como punto de partida para fine-tuning sobre otros dominios o acentos persas, dado que deriva de un modelo base publico y usa un dataset abierto (Neyshekar).
- Sistemas de atencion al cliente con transcripcion previa: como paso de ASR en local antes de enviar el texto a un modelo de lenguaje, reduciendo la exposicion de audio sin procesar.

## Benchmarks y rendimiento

Resultados autodeclarados por el autor sobre el split de test de Neyshekar v6 (2.149 clips, aproximadamente 3,876 horas). No verificados por un tercero.

| Modelo | WER (%) | CER (%) | RTF |
|---|---:|---:|---:|
| Telegram baseline (tinyasr `en-fa`) | 10,963670 | 2,190751 | 0,011156 |
| Shenava-Rizeh-v1.5 | 9,361599 | 1,939809 | 0,011131 |
| persian-lombalo | 4,988268 | 1,266867 | 0,011102 |

| Reduccion relativa | vs. baseline de Telegram | vs. Shenava |
|---|---:|---:|
| WER | 54,50 % | 46,72 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo esta disenado para CPU y pesa 34,62 MB en pesos ASR.
- GPU recomendadas: no requiere GPU. El fine-tuning se realizo en una NVIDIA RTX 4060 Ti de 8 GB.
- Cabe en GPU de consumo: si, aunque su objetivo es la inferencia en CPU.
- Opciones de despliegue: runtime tinyasr (formato TZF3), con Silero VAD; integracion manual en Telegram Desktop (Windows); tag ONNX en el repositorio.
- Latencia y throughput: RTF reportado de 0,011102 sobre el conjunto de test, es decir, aproximadamente 90 veces mas rapido que tiempo real en el hardware de evaluacion (no especificado en detalle).

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | WER (Neyshekar v6) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| persian-lombalo | aprox. 60 M | persa | 4,99 % | GPL-3.0 | Hugging Face |
| Shenava-Rizeh-v1.5 | aprox. 60 M (Zipformer2 RNN-T, inferido del base) | persa | 9,36 % | no disponible | Hugging Face |
| tinyasr `en-fa` (baseline de Telegram) | aprox. 60 M | ingles-persa | 10,96 % | no disponible | GitHub / Telegram |

La comparativa se limita a los modelos evaluados por el autor en el mismo conjunto de test. No se dispone de datos de otros modelos ASR en persa en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de WER y CER son autodeclarados y no han sido verificados por un tercero ni por un leaderboard externo.
- El modelo solo soporta persa; no se documentan capacidades multilingues.
- La longitud de contexto de audio no esta especificada en la informacion disponible.
- Riesgo de alucinacion y errores en audio con ruido, acentos no representados en Neyshekar v6 o vocabulario tecnico fuera del dominio.
- La licencia GPL-3.0 impone obligaciones de copyleft para uso comercial y distribucion; conviene revisar su compatibilidad con el producto.
- La integracion en Telegram Desktop es un reemplazo manual no oficial y puede romperse con actualizaciones del cliente; el autor no probo todas las builds.
- El flujo de sustitucion en `tdata\speech` implica manipular un directorio con datos de sesion privados; no debe compartirse.
- No se documentan sesgos especificos del modelo en la informacion disponible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que limita la evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lombalo/persian-lombalo
- Pesos `en-fa.tzf`: https://huggingface.co/lombalo/persian-lombalo/resolve/main/en-fa.tzf?download=true
- Resultados de test (CSV): https://huggingface.co/lombalo/persian-lombalo/blob/main/results/test.csv
- Documentacion en persa: https://huggingface.co/lombalo/persian-lombalo/blob/main/README.fa.md
- Modelo base Shenava-Rizeh-v1.5: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.5
- Proyecto tinyasr: https://github.com/dkaraush/tinyasr
- Dataset Neyshekar: https://huggingface.co/datasets/shekar-ai/Neyshekar
- Releases de Telegram Desktop: https://github.com/telegramdesktop/tdesktop/releases
