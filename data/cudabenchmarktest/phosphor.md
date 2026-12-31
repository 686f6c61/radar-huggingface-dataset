# cudabenchmarktest/Phosphor

## Resumen

Phosphor es un modelo multimodal de audio a audio publicado por el usuario cudabenchmarktest en Hugging Face, con 8.953.803.264 parámetros (aproximadamente 9B) y un repositorio de 17,6 GB. Combina un decodificador de 9B con un proyector acústico entrenado sobre decisiones de turno (duplex), voz, llamadas a herramientas y tareas multimedia, e incluye pesos en safetensors y GGUF, así como un archivo de calibración imatrix. Su pipeline declarado es `audio-to-audio`, con etiquetas de visión, multimodal, tool-use, conversacional, speech-to-speech y despliegue en Jetson.

El modelo está orientado a asistentes de voz locales con control de dispositivos: el arnés Phosphor Harness expone un menú nativo de herramientas (Bash directo y un grupo reducido de interfaces de lectura) mediante la función `delegate`, de modo que el modelo emite un reconocimiento hablado y elige la familia de capacidades en una única decodificación. La arquitectura descrita en la model card lo presenta como un decodificador Ornith 9B (cuantizado Q4_K_M y congelado) que consume embeddings de audio de anchura 4.096 y responde a la pregunta de turno de Sophon con los mismos pesos usados para generar la respuesta.

Es relevante ahora porque propone una ruta de inferencia de voz de extremo a extremo en hardware embebido: la model card reporta mediciones en una Jetson AGX Orin (128.003 muestras en 8 segundos a 16 kHz; 4,223 segundos hasta el primer PCM y 15,659 segundos para la respuesta completa en un diagnóstico de entrada grabada) y describe el protocolo de turno duplex, la colocación híbrida en 23 capas y la gestión de memoria compartida. La fecha de actualización del repositorio es el 29 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador tipo transformer de 9B (Ornith 9B, congelado en Q4_K_M) con proyector acústico de dos capas; exportación GGUF que combina visión (target vision), audio Omni y el proyector |
| Parametros totales | 8.953.803.264 (metadatos del Hub); 6.886.656 parámetros del proyector seleccionados en el paso 90 de 120 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible; la model card menciona un límite de contexto medido y retenido entre reinicios, sin cifra publicada |
| Tipos de cuantizacion | Q4_K_M (decodificador) y GGUF con fichero imatrix |
| Idiomas soportados | no disponible |
| Licencia | `other` / `component-terms`, con enlace a LICENSE.md en el repositorio |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

La model card describe un decodificador Ornith 9B congelado que consume embeddings de audio de anchura 4.096 y responde a la pregunta de turno original de Sophon con los mismos pesos que usa para su flujo de respuesta. El export GGUF combina "target vision", audio Omni y el proyector de dos capas seleccionado; los tensores de entrenamiento incluidos reproducen ese export. No hay un checkpoint selector de herramientas independiente: las rutas de decisión y de llamada a herramientas usan el mismo modelo residente.

El entrenamiento del proyector acústico se realizó sobre decisiones nativas de turno, voz, llamadas a herramientas y tareas multimedia. El paso 90 de 120 seleccionó 6.886.656 parámetros del proyector. La reproducción en A100 usó dos slots de inferencia, preparación de voz privada y un prebuffer de reproducción de 200 ms; la mediana de retardo de última voz a monitor bajó de 10,275 s a 2,232 s, y 15 de 18 ensayos alcanzaron el monitor en menos de tres segundos. El protocolo de turno de Sophon pide a la etapa cero un token y puntúa cuatro estados de turno posibles, aplicando los umbrales del checkpoint a esa distribución; el habla privada puede comenzar durante la captura y la entrada reanudada invalida el borrador. Se mencionan también una colocación híbrida posterior de 23 capas (8,519 s hasta el primer PCM y 27,091 s para la petición completa) y una retirada temprana de turnos (23 liberaciones prematuras sobre 277 pausas anotadas, un caso atípico de 40 s y un turno prematuro). No se detallan el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Voz a voz (speech-to-speech) de extremo a extremo con pipeline `audio-to-audio`.
- Decisiones de turno duplex: detección de fin de turno y gestión de interlocución mediante el protocolo Sophon.
- Llamadas a herramientas (tool calling) con validación de argumentos contra un catálogo en vivo y exposición dinámica de esquemas por turno.
- Respuesta nativa con un campo de reconocimiento que se audita antes del despacho de la herramienta.
- Multimodalidad con etiqueta de visión; el export GGUF incluye visión objetivo y audio Omni.
- Conversación multiturno con transcripción independiente cuando está disponible.
- Reproducción directa por ALSA en Linux sobre un altavoz USB con referencia de eco privada, y captura/playback sobre un ReSpeaker de seis canales (cuatro micrófonos brutos y el sexto canal como referencia sincronizada, leído a intervalos de 20 ms).
- Reintento de apertura rechazada: si la transcripción independiente está vacía, el modelo reanaliza el audio en busca de habla inteligible y puede ejecutar una decodificación nativa adicional con el mismo menú.
- Ejecución local con gestión de memoria para colocación en CUDA y en Jetson, incluida la reubicación híbrida con dos slots de tamaño previo.

## Casos de uso

- Asistente de voz local en Jetson AGX Orin: el modelo y el arnés Phosphor Harness soportan streaming del Talker con backplane híbrido en dispositivos Jetson compatibles, lo que permite un asistente cifrado y sin nube con latencias documentadas de 4,223 s hasta el primer PCM en el diagnóstico de entrada grabada.
- Automatización del hogar o del taller con control de periféricos: el menú de herramientas solo expone los esquemas de la familia de capacidades presente en el inventario del dispositivo, y el arnés valida cada llamada contra el catálogo en vivo antes de ejecutarla.
- Revisión de audio con interacción conversacional: la combinación de transcripción independiente y reanálisis ante transcripciones vacías permite recuperar turnos con habla inteligible que un ASR externo habría descartado.
- Captura en sala con cancelación de eco: con reproducción USB directa y cancelación de eco sobre un ReSpeaker de seis canales, el modelo usa el canal de referencia sincronizado para separar su propia voz de la del usuario en un dispositivo de sobremesa.
- Automatización de tareas de sistema mediante Bash: la integración con Phosphor Harness ofrece Bash directo y un grupo pequeño de interfaces de lectura, con la respuesta final o un informe de progreso tras cada llamada devuelta.
- Despliegue de agentes conversacionales con presupuesto de memoria limitado: la colocación híbrida, el reintento de residencia completa en CUDA tras margen de inactividad sostenido y la conservación del límite de contexto medido entre reinicios facilitan operar el modelo en equipos con memoria compartida ajustada.
- Evaluación de inversión de turno en entornos con mucha pausa: el protocolo de cuatro estados turno/pertenencia permite medir y ajustar umbrales antes de pasar a producción con audio real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

No obstante, la model card aporta mediciones de sistema, no comparables a benchmarks académicos:

| Medicion | Resultado |
|---|---|
| Matriz en Jetson AGX Orin | 128.003 muestras en 8 s a 16 kHz |
| Prueba de altavoz independiente | 1,88 s de audio drenados en 1,99 s sin nuevo turno de micrófono |
| Diagnóstico con entrada grabada, 9B | 4,223 s hasta el primer PCM; 15,659 s para la respuesta completa |
| Diagnóstico con colocación híbrida de 23 capas | 8,519 s hasta el primer PCM; 27,091 s para la petición completa |
| Mediana de retardo de última voz a monitor (A100, paso 90/120) | 10,275 s antes; 2,232 s después |
| Ensayos bajo 3 s | 15 de 18 |
| Errores de turno | 1 turno prematuro, 1 atípico de 40 s y 23 liberaciones tempranas sobre 277 pausas anotadas |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repo ocupa 17,6 GB en safetensors y GGUF; el decodificador se describe como Ornith 9B Q4_K_M y el proyector tiene 6.886.656 parámetros, de modo que los pesos cuantizados de Q4_K_M serían compatibles con GPUs de 24 GB, aunque la model card no publica esa cifra.
- GPU recomendadas: A100 para la reproducción de entrenamiento (dos slots de inferencia); Jetson AGX Orin como plataforma de destino documentada con mediciones.
- GPU de consumo: no disponible; no se especifican modelos de tarjeta de consumo.
- Despliegue: soportado en Jetson (Talker con backplane híbrido), CUDA con medición de memoria para la colocación, y reproducción por ALSA directa en Linux con referencia de eco privada. El arnés Phosphor Harness 0.4.150 se distribuye en npm como cliente de piso nativo y se apoya en un gateway de tipo Sophon Live.
- Latencia y throughput estimados: ver tabla de benchmarks; la model card señala además que una colocación híbrida con memoria compartida limitada puede aumentar el tiempo de respuesta, y que un arranque en Jetson con margen ajustado vuelve a comprobar memoria durante doce segundos.
- Requisitos de memoria: se retiene un límite de contexto medido entre reinicios y se vuelve a medir memoria para la colocación en CUDA; el crecimiento por inactividad preserva la ruta acelerada del Talker.

## Comparativa con modelos similares

No se han publicado datos comparativos con modelos de la misma categoría en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phosphor | 8.953.803.264 | no disponible | mediciones de sistema Jetson/A100 (ver arriba), sin benchmarks | `other` (component-terms) | Hugging Face, safetensors, GGUF, imatrix |
| Alternativas de audio a audio | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no cuantificado; el campo de reconocimiento se elimina antes del despacho y cada llamada se valida contra el catálogo en vivo, pero no se informa de tasas de error del contenido hablado.
- Errores de turno documentados: un turno prematuro, un caso atípico de 40 s y 23 liberaciones tempranas sobre 277 pausas anotadas; la reanálisis solo se aplica a aperturas rechazadas con habla reconocida.
- Idiomas soportados: no disponibles; no se publica cobertura multilingüe.
- Contexto: la model card habla de un límite medido y retenido, sin publicar la cifra, lo que impide dimensionar conversaciones largas.
- Licencia: `other` con nombre `component-terms` y enlace a LICENSE.md; las condiciones de uso comercial no están resumidas en la información disponible y deben verificarse en el fichero de licencia antes de producción.
- Despliegue: la colocación híbrida degrada la latencia (8,519 s frente a 4,223 s hasta el primer PCM; 27,091 s frente a 15,659 s en la petición completa) y una memoria compartida limitada puede forzarla.
- Alineación con hardware: las mediciones de rendimiento corresponden a una Jetson AGX Orin y a los recorridos de prueba concretos; no son extrapolables a otras plataformas.
- Reproducción: cuando la tasa de producción medida cae por debajo del tiempo real, el reproductor espera un segmento completo o un búfer acotado, lo que puede introducir retardos añadidos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cudabenchmarktest/Phosphor
- Licencia: https://huggingface.co/cudabenchmarktest/Phosphor/blob/main/LICENSE.md
- Hashes de runtime y componentes: HARNESS.md (referenciado en la model card)
- Paquete Phosphor Harness 0.4.150: https://www.npmjs.com/package/phosphor-harness/v/0.4.150
- README del arnés (menú de herramientas nativo): https://github.com/robit-man/phosphor-harness/blob/f4731cb35fbc0dc025c2a1f8cecd2e64c5252fc1/README.md#spoken-tasks-and-system-message
- Gateway Sophon Live: https://github.com/adventists-ai/sophon-realtime/blob/2eddefbdee84fe32e4b27b8c1b67b5e3af0e68b6/live/sophon_live/gateway.py
- Protocolo de turno Sophon: https://github.com/adventists-ai/sophon-realtime/blob/2eddefbdee84fe32e4b27b8c1b67b5e3af0e68b6/e2e/plugin/sophon_realtime/duplex.py
- Implementación de piso Phosphor: https://github.com/robit-man/fine_tuning_suite/blob/25e7d5bffccad192c66ae7bec39034b3623ccdba/training_suite/sophon_model_floor.py
