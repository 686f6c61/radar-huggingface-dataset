# inviolus/DictarisASR

## Resumen

DictarisASR es un proyecto de reconocimiento automático de voz (ASR) en turco desarrollado por el usuario independiente inviolus, orientado a ejecutarse de forma totalmente desconectada en microcontroladores de la familia ESP32. El repositorio alberga dos líneas de trabajo diferenciadas: un clasificador de comandos de voz de vocabulario cerrado (12 etiquetas) pensado como objetivo real de despliegue, y una línea de investigación paralela de transcripción abierta mediante CTC a nivel de carácter sobre Mozilla Common Voice, que el propio autor declara explícitamente como línea base de investigación y no como objetivo de producción.

La parte con resultados publicados es la familia DictarisASR v2.5, compuesta por cinco modelos convolucionales 1D con CTC que van desde 84,7 KB (Pico) hasta 272,6 KB (Large). Emplean un bloque de cuello de botella, activación ReLU6, una pérdida CTC intermedia que no añade bytes al archivo exportado y `stride=2`. El modelo v2 Flagship (176,9 KB) se ha ejecutado en un ESP32-P4 real a 630,46 ms por cada 4 segundos de audio, lo que supone 6,34 veces más rápido que tiempo real con un arena de 44,9 KB.

La relevancia del proyecto reside en su extremo ajuste de tamaño: modelos de decenas o cientos de kilobytes con cuantización completa a int8 y formato TFLite, capaces de inferir en hardware de microcontrolador sin conexión. No es un modelo de propósito general ni compite en calidad de transcripción con sistemas ASR convencionales; su interés es la viabilidad de ASR embebido en el extremo más restrictivo del espectro de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN 1D con CTC (familia v2.5); BiGRU en la línea base v11; clasificador de comandos en la ruta de despliegue |
| Parametros totales | No disponible en numero de parametros; tamanos de archivo: 84,7 KB (Pico), 176,9 KB (v2 Flagship), 221,9 KB (v2.5 Mid), 272,6 KB (v2.5 Large) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de audio de 4 s por inferencia en las pruebas del ESP32-P4, clips de 1 s a 16 kHz en el clasificador de comandos |
| Tipos de cuantizacion | Float y full-int8 (exportacion a `.tflite`) |
| Idiomas soportados | Turco (tr) |
| Licencia | MIT |
| Formato de pesos | TFLite (`.tflite`), exportado desde Keras/TensorFlow |

## Arquitectura y entrenamiento

La familia v2.5 son modelos convolucionales 1D con decodificacion CTC a nivel de caracter, con `stride=2` para reducir la resolucion temporal, un bloque de cuello de botella y activacion ReLU6, disenados para mantener el recuento de operaciones y el tamano del archivo dentro de los limites de un microcontrolador. Incluyen una perdida CTC intermedia que actua como regularizacion durante el entrenamiento pero no anade bytes al grafo exportado. La linea base anterior, v11, era una BiGRU con 45,6% CER. Los datos de entrenamiento provienen de Mozilla Common Voice 17.0 (division oficial train/dev preservada) y Google FLEURS en turco, ademas de pares audio-transcripcion personales exportados de Wispr Flow History. El autor no documenta el numero total de tokens ni horas de audio empleadas, ni si hubo RLHF o DPO (no aplicable en un modelo CTC de este tipo).

La ruta de despliegue real es distinta: un clasificador de comandos de 12 etiquetas (`unknown, silence, wake, menu_open, back, wifi_scan, wifi_monitor, bluetooth_scan, rfid_read, ir_send, errors_show, cancel`) sobre clips de 1 segundo a 16 kHz, con particion disjunta por hablante para que ninguna voz aparezca simultaneamente en entrenamiento y validacion. El autor indica que esta ruta esta definida y scriptada pero que la grabacion del dataset de comandos y la superacion del umbral de precision aun no se han producido en el momento de redactar la model card. La innovacion tecnica destacable es la ingenieria de despliegue: exportacion float a full-int8 y ejecucion con un arena de memoria de 44,9 KB en el ESP32-P4.

## Capacidades

- Reconocimiento de voz en turco con vocabulario abierto a nivel de caracter mediante CTC (linea base v2.5), con CER entre 24,52% y 33,85% segun conjunto de evaluacion.
- Clasificacion de comandos de voz de vocabulario cerrado (12 etiquetas) incluida la deteccion de susurros a volumen muy bajo, segun el objetivo declarado del autor.
- Clases negativas explicitas `unknown` y `silence` para distinguir entre "no es un comando" y "comando no reconocido".
- Inferencia totalmente offline en microcontrolador, sin dependencia de red ni de servidor.
- Cuantizacion completa a int8 con degradacion medida de aproximadamente 2 a 3 puntos de CER respecto al modelo en float.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio generativo; es exclusivamente un modelo ASR.
- Capacidad multilingue limitada al turco.

## Casos de uso

- Interfaz de voz para dispositivos portatiles de bolsillo: el clasificador de comandos permite activar funciones de menu mediante frases fijas en un dispositivo sin pantalla tactil ni conexion, con consumo de memoria compatible con un ESP32.
- Domotica y control de electrodomesticos por voz en local: la inferencia completamente offline evita enviar audio a la nube y funciona en entornos sin cobertura, con el modelo v2.5 Pico de 84,7 KB como opcion para MCU de gama baja.
- Transcripcion de notas de voz breves en turco en dispositivos embebidos: la linea base CTC v2.5 Large (272,6 KB) ofrece transcripcion de vocabulario abierto con 24,52% CER en float, adecuada para borradores y busqueda aproximada mas que para transcripcion literal.
- Investigacion en ASR de bajo consumo: los scripts `train_asr_smoke.py` y `train_asr_common_voice.py` permiten reproducir la linea base y comparar arquitecturas convolucionales 1D frente a BiGRU en un presupuesto de cientos de kilobytes.
- Evaluacion de viabilidad de hardware: el dato de 630,46 ms por 4 s de audio en ESP32-P4 con arena de 44,9 KB sirve para dimensionar presupuestos de latencia y memoria en disenos de producto con MCU.
- Prototipado de wake words personalizadas: la etiqueta `wake` ("hey flipper") y el contrato de datos por hablante y estilo permiten entrenar activadores especificos con grabaciones propias sin publicar datos personales.
- Filtrado y preprocesado en el borde: usar el clasificador para descartar silencio y ruido antes de enviar audio a un sistema ASR mayor, reduciendo ancho de banda y coste energetico.

## Benchmarks y rendimiento

| Modelo | Tamano | Conjunto | CER float | CER int8 |
|---|---|---|---|---|
| v2.5 Large | 272,6 KB | FLEURS TR test | 24,52% | 27,76% |
| v2.5 Large | 272,6 KB | Common Voice | 29,58% | 31,68% |
| v2.5 Large | 272,6 KB | MediaSpeech TR | 30,68% | 33,85% |
| v2.5 Mid | 221,9 KB | FLEURS TR test | No disponible | 29,69% |
| v11 (BiGRU) | No disponible | No disponible | 45,6% | No disponible |

Rendimiento en hardware: v2 Flagship (176,9 KB) en ESP32-P4, 630,46 ms por 4 s de audio (6,34 veces mas rapido que tiempo real), arena de 44,9 KB.

## Requisitos de hardware

- VRAM: no aplica en el objetivo de despliegue; los modelos ocupan entre 84,7 KB y 272,6 KB en almacenamiento y requieren un arena de 44,9 KB en el caso medido del ESP32-P4.
- Hardware objetivo: microcontroladores ESP32 y ESP32-P4; el autor menciona que el dispositivo objetivo definitivo aun no esta decidido.
- GPU: no se requiere GPU para inferencia; el entrenamiento se realiza en Python/TensorFlow y no se documentan requisitos de GPU.
- Cabe en cualquier MCU con suficiente flash y RAM para el arena indicado; tambien puede ejecutarse en CPU de escritorio mediante el interprete TFLite.
- Despliegue: TFLite (formato nativo del modelo), con entrenamiento y exportacion mediante Keras/TensorFlow. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia: 630,46 ms por 4 s de audio en ESP32-P4 (v2 Flagship); no se publican cifras de throughput para el resto de variantes.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DictarisASR v2.5 Large | 272,6 KB | Audio, inferencia por clips | 24,52% CER float en FLEURS TR | MIT | Hugging Face |
| Whisper (variantes pequenas) | Decenas a cientos de MB | 30 s de audio | No comparable en este presupuesto de tamano | MIT | Hugging Face, amplia adopcion |
| Wav2Vec2 / XLS-R ajustados a turco | Cientos de MB | Audio variable | No disponible en la informacion proporcionada | Mayoritariamente MIT/Apache | Hugging Face |

No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada; la comparacion relevante es de orden de magnitud en tamano, donde DictarisASR opera tres ordenes de magnitud por debajo de los modelos ASR convencionales a costa de un CER mucho mayor.

## Limitaciones y advertencias

- El CER de la linea base (24,52% a 33,85%) es alto para uso como transcripcion literal; el modelo no compite con sistemas ASR convencionales en calidad.
- La ruta de despliegue real (clasificador de comandos) no ha completado la grabacion del dataset ni superado el umbral de precision segun la model card; no debe considerarse lista para produccion.
- Solo soporta turco; no hay capacidades multilingues.
- El dispositivo objetivo definitivo no esta decidido y el hardware original (ESP32-C6) carece de microfono, por lo que la validacion en producto final esta pendiente.
- La licencia MIT permite uso comercial, pero el autor advierte que parte de los datos de entrenamiento son grabaciones de voz personales que no se publican y deben regenerarse localmente.
- La cuantizacion int8 degrada el CER entre 2 y 3 puntos porcentuales, lo que debe tenerse en cuenta al fijar umbrales de aceptacion.
- El orden de las etiquetas del clasificador es fijo y no debe alterarse una vez desplegado el modelo en un dispositivo.
- Riesgo de alucinacion en el sentido de transcripciones plausibles pero incorrectas, inherente a los modelos CTC con vocabulario abierto y acentuado por el bajo presupuesto de parametros.
- No se documentan sesgos demograficos ni de acento; la particion disjunta por hablante reduce el riesgo de sobreajuste a voces concretas pero no lo elimina.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inviolus/DictarisASR
- Repositorio del proyecto original (makeshift-flipper): https://github.com/ErdemWilkinson/makeshift-flipper
- Dataset Mozilla Common Voice 17.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0
- Dataset Google FLEURS: https://huggingface.co/datasets/google/fleurs
