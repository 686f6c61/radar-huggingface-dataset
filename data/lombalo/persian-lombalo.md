# lombalo/persian-lombalo

## Resumen

persian-lombalo es un modelo de reconocimiento automatico del habla (ASR) especializado en persa (farsi), publicado por el usuario lombalo en Hugging Face. Se trata de un fine-tune de Shenava-Rizeh-v1.5, que a su vez deriva del modelo `en-fa` del proyecto tinyasr. Conserva la arquitectura original Zipformer2 con decodificador RNN-T (aproximadamente 60 millones de parametros) y el formato TZF3 compatible con el runtime tinyasr.

El modelo esta disenado explicitamente para inferencia local en CPU, sin conexion a la nube, con un peso de tan solo 34,62 MB (solo pesos ASR) en representacion mixta int4/int8. Esto lo hace adecuado para entornos con recursos limitados, aplicaciones de escritorio y escenarios de privacidad donde el audio no debe salir del dispositivo. Incluye integracion documentada con Silero VAD y un flujo de sustitucion manual del modelo en builds compatibles de Telegram Desktop para Windows.

Su relevancia actual radica en la combinacion de un WER declarado del 4,99 % y un CER del 1,27 % sobre el split de test de Neyshekar v6 (2.149 clips), con un tamano inferior a 35 MB. El autor indica una reduccion del 54,50 % del WER respecto a la linea base local de Telegram, si bien los resultados son autodeclarados y no verificados por un tercero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer2 con decodificador RNN-T (transducer) |
| Parametros totales | aproximadamente 60 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | mixta int4/int8 (representacion upstream) |
| Idiomas soportados | persa (farsi, `fa`) |
| Licencia | GPL-3.0 |
| Formato de pesos | TZF3 (runtime tinyasr); exportacion ONNX disponible en el repo |
| Tamano del release | 34,62 MB (MB decimales, solo pesos ASR) |
| Modelo base | Reza2kn/Shenava-Rizeh-v1.5 |
| Dataset de ajuste | shekar-ai/Neyshekar (v6) |
| Runtime objetivo | tinyasr + Silero VAD, CPU |

## Arquitectura y entrenamiento

La arquitectura es un Zipformer2 con cabecera RNN-T, la misma familia empleada por el modelo `en-fa` de tinyasr. Zipformer2 es un transformer convolucional jerarquico con atencion relativa y downsampling progresivo, optimizado para eficiencia computacional en audio. El decodificador RNN-T permite transcripcion en streaming sin necesidad de alinear previamente la entrada. El modelo conserva el layout TZF3 del proyecto tinyasr, lo que facilita su carga en ese runtime y en el espacio WebAssembly asociado.

El entrenamiento consistio en cinco epocas adicionales de fine-tuning sobre el dataset Neyshekar v6, partiendo de Shenava-Rizeh-v1.5. El ajuste se realizo en una unica NVIDIA RTX 4060 Ti de 8 GB. La seleccion del checkpoint se hizo sobre el split de validacion y la evaluacion final sobre el split de test independiente. La model card no detalla el numero de tokens de audio, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables habitualmente en ASR). Tampoco se especifican innovaciones como decodificacion especulativa; el enfasis esta en la cuantizacion mixta int4/int8 y la optimizacion para CPU.

## Capacidades

- Transcripcion de voz a texto en persa (farsi) con reconocimiento de caracteres y palabras.
- Inferencia totalmente offline y en CPU, sin dependencia de servicios en la nube.
- Integracion con Silero VAD para deteccion de actividad de voz y segmentacion de audio.
- Soporte de streaming mediante el decodificador RNN-T.
- Ejecucion en navegador a traves del runtime WebAssembly de tinyasr (demo estatica en Hugging Face Spaces).
- Compatibilidad con builds de Telegram Desktop en Windows mediante sustitucion manual del archivo de modelo.
- Formato de pesos TZF3 y exportacion ONNX incluida en el repositorio.
- No soporta tool calling, function calling, agentes, vision, audio generativo ni modo de razonamiento extendido; es exclusivamente un modelo ASR.

## Casos de uso

- Transcripcion de reuniones y notas de voz en persa: el modelo procesa audio localmente en CPU, lo que permite integrarlo en aplicaciones de escritorio que transcriben grabaciones sin enviar datos a servidores externos, cumpliendo requisitos de privacidad.
- Subtitulado de contenido audiovisual en farsi: con un CER del 1,27 % y un WER del 4,99 %, es adecuado para generar subtitulos automaticos de videos, podcasts o clases, con revision humana posterior.
- Integracion en Telegram Desktop para Windows: el flujo documentado permite sustituir el modelo de voz local por persian-lombalo, habilitando transcripcion de mensajes de voz en el cliente de escritorio sin conexion.
- Asistentes de voz para aplicaciones de productividad: al ejecutarse en CPU y ocupar menos de 35 MB, puede embeberse en herramientas de dictado, toma de notas o busqueda por voz en entornos con hardware modesto.
- Sistemas de atencion al cliente con transcripcion local: permite registrar y analizar llamadas en persa dentro de infraestructura propia, evitando el coste y las implicaciones de privacidad de las APIs de ASR en la nube.
- Investigacion en ASR de bajos recursos: sirve como punto de partida para fine-tuning sobre otros dominios o acentos persas, dado su tamano reducido y su licencia GPL-3.0, que facilita la inspeccion y modificacion del modelo.
- Aplicaciones web sin backend de inferencia: la demo estatica con WebAssembly permite transcribir audio directamente en el navegador del usuario, util para herramientas educativas o de accesibilidad que no quieren depender de servidores.

## Benchmarks y rendimiento

Resultados autodeclarados por el autor sobre el split de test de Neyshekar v6.0 (2.149 clips). No verificados por un tercero.

| Metrica | Valor | Dataset | Fuente |
|---|---|---|---|
| WER (%) | 4,988268 | Neyshekar v6.0 (held-out test) | Evaluacion del proyecto (autodeclarada) |
| CER (%) | 1,266867 | Neyshekar v6.0 (held-out test) | Evaluacion del proyecto (autodeclarada) |
| Reduccion de WER | 54,50 % | relativa a la linea base local de Telegram | Model card |

No se han publicado en la informacion disponible resultados comparativos con otros modelos ASR persas en benchmarks estandar como Common Voice o FLEURS.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso principal, ya que el modelo esta pensado para CPU; el peso es de 34,62 MB en int4/int8.
- GPU recomendadas: no se especifican; el entrenamiento se realizo en una RTX 4060 Ti de 8 GB, pero la inferencia esta orientada a CPU.
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU dedicada; el requisito principal es CPU y memoria RAM minima (no cuantificada en la model card).
- Opciones de despliegue: runtime tinyasr, exportacion ONNX, runtime WebAssembly para navegador y sustitucion manual en Telegram Desktop (Windows).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (Neyshekar v6) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| persian-lombalo | aproximadamente 60 M | no disponible | 4,99 % (autodeclarado) | GPL-3.0 | Hugging Face, 111 descargas |
| Shenava-Rizeh-v1.5 (modelo base) | aproximadamente 60 M | no disponible | no disponible | no disponible | Hugging Face |
| tinyasr `en-fa` (modelo origen) | aproximadamente 60 M | no disponible | no disponible | no disponible | GitHub / Hugging Face |

No se dispone de resultados de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa de rendimiento no es posible.

## Limitaciones y advertencias

- Los resultados de WER y CER son autodeclarados por el autor y no han sido verificados de forma independiente; deben interpretarse con cautela.
- El modelo solo soporta persa (farsi); no cubre otros idiomas ni variantes dialectales no representadas en Neyshekar.
- No se detalla la composicion del dataset de entrenamiento, lo que dificulta evaluar sesgos de dominio, acento o genero.
- Riesgo de alucinacion y errores en audio con ruido, solapamiento de hablantes o vocabulario tecnico fuera del dominio de entrenamiento.
- La licencia GPL-3.0 impone obligaciones de copyleft: el uso comercial es posible, pero la distribucion de obras derivadas debe mantenerse bajo la misma licencia, lo que puede ser restrictivo para productos propietarios.
- La integracion con Telegram Desktop es una sustitucion manual no oficial y puede romperse con actualizaciones del cliente.
- No se especifican requisitos minimos de RAM ni latencia en CPU, por lo que el rendimiento en produccion debe medirse en el hardware objetivo.
- El repositorio figura con un tamano de 0,0 GB en la ficha de Hugging Face, lo que puede indicar que los pesos no estan alojados directamente en el repo o que la informacion esta incompleta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lombalo/persian-lombalo
- Modelo base Shenava-Rizeh-v1.5: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.5
- Proyecto tinyasr: https://github.com/dkaraush/tinyasr
- Demo en vivo (Hugging Face Spaces): https://huggingface.co/spaces/lombalo/persian-lombalo-live
- Descarga directa del modelo (TZF3): https://huggingface.co/lombalo/persian-lombalo/resolve/main/en-fa.tzf?download=true
- Resultados de test (CSV): https://huggingface.co/lombalo/persian-lombalo/blob/main/results/test.csv
- README en persa: https://huggingface.co/lombalo/persian-lombalo/blob/main/README.fa.md
- Dataset Neyshekar: https://huggingface.co/datasets/shekar-ai/Neyshekar
