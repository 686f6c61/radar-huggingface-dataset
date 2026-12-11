# lombalo/persian-lombalo

## Resumen

persian-lombalo es un modelo de reconocimiento automatico del habla (ASR) especializado en persa (farsi), publicado por el desarrollador lombalo. Se trata de un fine-tune de Shenava-Rizeh-v1.5, que a su vez deriva del modelo `en-fa` del proyecto tinyasr. El modelo conserva la arquitectura Zipformer2 con decodificador RNN-T (aproximadamente 60 millones de parametros) y el formato de pesos TZF3 compatible con el runtime tinyasr. Su proposito es ofrecer transcripcion de voz a texto en persa de forma totalmente local, sin conexion a la nube, pensada para inferencia en CPU.

La relevancia del modelo radica en su tamano reducido: el artefacto de pesos ASR ocupa 34,62 MB (MB decimales), lo que lo hace viable en dispositivos de gama baja y en integraciones como Telegram Desktop. Emplea una representacion mixta int4/int8 heredada del modelo upstream, lo que reduce aun mas el coste computacional y de memoria. El autor declara un WER del 4,99 % y un CER del 1,27 % sobre el split de test reservado de Neyshekar v6 (2.149 clips), si bien son resultados autodeclarados y no verificados por un tercero.

El checkpoint final se obtuvo tras cinco epocas de fine-tuning adicional sobre Neyshekar v6, entrenando con una unica NVIDIA RTX 4060 Ti de 8 GB. La seleccion del modelo se hizo sobre validacion y la evaluacion final sobre el split de test independiente. El modelo esta liberado bajo licencia GPL-3.0 y solo soporta el idioma persa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer2 con decodificador RNN-T (transducer) |
| Parametros totales | aproximadamente 60 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | mixta int4/int8 (heredada del modelo upstream) |
| Idiomas soportados | persa (farsi, `fa`) |
| Licencia | GPL-3.0 |
| Formato de pesos | TZF3 (tinyasr); tamano del artefacto 34,62 MB |
| Modelo base | Reza2kn/Shenava-Rizeh-v1.5 (fine-tune) |
| Dataset de entrenamiento | shekar-ai/Neyshekar (v6) |
| Runtime previsto | tinyasr + Silero VAD |
| Fecha de publicacion | 2026-12-04 |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Zipformer2, un encoder convolucional con atencion eficiente orientado a ASR, acoplado a un decodificador RNN-T (transducer). Esta combinacion permite decodificacion en streaming y por tramos, adecuada para inferencia incremental en CPU. El modelo base Shenava-Rizeh-v1.5 procede del modelo `en-fa` de tinyasr, y persian-lombalo conserva tanto la arquitectura como el layout de pesos TZF3 para mantener compatibilidad con ese runtime. Los pesos finales usan una representacion mixta int4/int8 heredada del upstream, lo que explica el reducido tamano de 34,62 MB.

El fine-tuning se realizo durante cinco epocas adicionales sobre el dataset Neyshekar v6, empleando una unica GPU NVIDIA RTX 4060 Ti de 8 GB. La seleccion del checkpoint se hizo exclusivamente sobre el conjunto de validacion, y el split de test independiente se reservo para la evaluacion final de tres vias. No se documenta en la informacion disponible el numero de tokens o horas de audio de entrenamiento, la composicion detallada del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras. Tampoco se detalla si se uso decodificacion especulativa o attention linear mas alla de lo implicito en Zipformer2.

## Capacidades

- Transcripcion de voz a texto en persa (farsi) con salida de texto plano.
- Inferencia totalmente offline y local, sin dependencia de servicios en la nube ni claves de API.
- Ejecucion en CPU, con requisitos de memoria muy bajos gracias a los pesos int4/int8.
- Integracion con deteccion de actividad de voz (Silero VAD) para segmentar audio antes de la transcripcion.
- Compatibilidad con el runtime tinyasr, incluido su build WebAssembly para navegador.
- Decodificacion RNN-T apta para procesamiento por tramos y streaming.
- Integracion documentada con Telegram Desktop en Windows.
- Capacidades multilingues: limitadas al persa; no se declara soporte de otros idiomas.
- No se documentan capacidades de tool calling, agentes, vision, audio mas alla de ASR, ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion local en Telegram Desktop (Windows): el modelo se integra como motor ASR local para transcribir mensajes de voz sin enviar audio a la nube, gracias a su tamano de 34,62 MB y su ejecucion en CPU.
- Subtitulado offline de reuniones y entrevistas en persa: se puede ejecutar en un portatil sin GPU, combinando Silero VAD para segmentar y tinyasr para decodificar cada tramo, preservando la privacidad del contenido.
- Aplicaciones de accesibilidad para hablantes de persa: dictado por voz en herramientas de escritorio o navegador mediante el runtime WebAssembly de tinyasr, sin instalacion de dependencias pesadas.
- Procesamiento por lotes de archivos de audio en servidores sin GPU: al requerir solo CPU y poca memoria, permite transcribir grandes volumenes de grabaciones en entornos con recursos limitados.
- Asistentes de voz embebidos en dispositivos de borde: el bajo consumo de memoria y la cuantizacion int4/int8 lo hacen apto para Raspberry Pi u otros dispositivos con CPU modesta.
- Investigacion en ASR de bajo recurso para persa: sirve como punto de partida para fine-tuning adicional sobre dominios especificos, dado su tamano manejable y su licencia GPL-3.0.
- Demo interactiva en navegador: el Space asociado usa el runtime WebAssembly para transcribir microfono o archivos de audio localmente en el dispositivo del usuario, sin backend.

## Benchmarks y rendimiento

Resultados autodeclarados por el autor sobre el split de test reservado de Neyshekar v6.0 (2.149 clips). No verificados por un tercero.

| Metrica | Valor | Dataset | Fuente |
|---|---|---|---|
| WER (%) | 4,988268 | Neyshekar v6.0 (held-out test) | Evaluacion del proyecto (autodeclarada) |
| CER (%) | 1,266867 | Neyshekar v6.0 (held-out test) | Evaluacion del proyecto (autodeclarada) |

El autor indica una reduccion del WER del 54,50 % relativa a la linea base local de Telegram, no frente a la transcripcion en la nube de Telegram. No se han publicado en la informacion disponible resultados comparativos con otros modelos ASR en benchmarks estandar como Common Voice o FLEURS.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso previsto; el modelo esta disenado para CPU. El artefacto de pesos ocupa 34,62 MB, por lo que la memoria RAM necesaria es del orden de decenas de MB, no disponible con precision.
- GPU recomendadas: no se requiere GPU para inferencia. Para fine-tuning, el autor uso una unica NVIDIA RTX 4060 Ti de 8 GB.
- Cabe en GPU de consumo: si, aunque el caso de uso previsto es CPU; cualquier GPU consumer moderna puede alojarlo con holgura.
- Opciones de despliegue: runtime tinyasr (incluido WebAssembly para navegador), con Silero VAD para segmentacion; integracion con Telegram Desktop en Windows.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje sino un modelo ASR con formato TZF3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (Neyshekar v6 test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| persian-lombalo | aprox. 60 M | no disponible | 4,99 % (autodeclarado) | GPL-3.0 | Hugging Face, tinyasr, Space |
| Reza2kn/Shenava-Rizeh-v1.5 (base) | aprox. 60 M | no disponible | no disponible | no disponible | Hugging Face |
| tinyasr `en-fa` (upstream) | aprox. 60 M | no disponible | no disponible | no disponible | GitHub / Hugging Face |

La comparativa con alternativas de la misma categoria (Whisper, Vosk, etc.) no esta disponible en la informacion proporcionada, ya que no se aportan resultados de esos modelos sobre el mismo conjunto de evaluacion.

## Limitaciones y advertencias

- Solo soporta persa (farsi); no se declara ni se evalua el rendimiento en otros idiomas.
- Los resultados de WER y CER son autodeclarados y no verificados por un tercero; deben interpretarse con cautela.
- La reduccion del WER del 54,50 % es relativa a una linea base local de Telegram, no a la transcripcion en la nube, por lo que no debe compararse con servicios comerciales sin matices.
- No se documentan sesgos conocidos, pero al entrenarse sobre un unico dataset (Neyshekar v6) puede presentar sesgos de dominio, acento o registro no evaluados.
- Riesgo de alucinacion o de transcripciones erroneas en audio ruidoso, con solapamiento de hablantes o fuera del dominio de entrenamiento; no se aportan metricas en esas condiciones.
- La licencia GPL-3.0 impone obligaciones de copyleft para uso comercial y distribucion; conviene revisar la compatibilidad con el producto antes de integrarlo.
- El formato de pesos TZF3 limita el despliegue a runtimes compatibles (tinyasr); no es un modelo de lenguaje y no soporta tool calling ni agentes.
- No se dispone de informacion sobre longitud de contexto, latencia, throughput ni composicion detallada del dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lombalo/persian-lombalo
- Model card en persa: https://huggingface.co/lombalo/persian-lombalo/blob/main/README.fa.md
- Resultados de evaluacion (test.csv): https://huggingface.co/lombalo/persian-lombalo/blob/main/results/test.csv
- Pesos descargables (en-fa.tzf): https://huggingface.co/lombalo/persian-lombalo/resolve/main/en-fa.tzf?download=true
- Demo en vivo (Space): https://huggingface.co/spaces/lombalo/persian-lombalo-live
- Demo MAH Lombalo Live (AI Studio): https://huggingface.co/spaces/lombalo/Mah-lombalo-live
- Modelo base: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.5
- Repositorio tinyasr: https://github.com/dkaraush/tinyasr
- Dataset Neyshekar: https://huggingface.co/datasets/shekar-ai/Neyshekar
