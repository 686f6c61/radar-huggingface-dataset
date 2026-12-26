# Graham141/AIVISION-E521

## Resumen

AIVISION E521 es un sistema de reconocimiento automático del habla (ASR) para vietnamita con soporte de incrustaciones de términos en inglés, publicado en Hugging Face por el usuario Graham141. No es un modelo con pesos descargables en el repositorio: la model card lo describe como el nombre comercial de una aplicación de transcripción que utiliza la API del servicio S2Speech, operado en servidores propios del autor. El repositorio actúa como documentación e informe de evaluación.

Su relevancia radica en el enfoque en un caso concreto y difícil: transcripción de vietnamita con terminología en inglés, evaluado sobre 100 fragmentos del corpus médico ViMedCSS (11 minutos y 51 segundos en total). En esa prueba interna reporta un WER del 13,97 % frente al 21,69 % de Qwen3-ASR-0.6B y el 45,72 % de Whisper-small, y acierta 54 de 105 términos clave frente a 27 y 16 respectivamente.

El sistema también aparece evaluado en el leaderboard VietAudio con 2.281 fragmentos de VIVOS y Common Voice, donde obtiene 10,32 % de O-WER en VIVOS (puesto 1 de 25) y 4,56 % de N-WER en Common Voice (puesto 2 de 16). No hay información pública sobre arquitectura, número de parámetros ni datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | vietnamita (vi), con transcripcion de terminos en ingles incrustados |
| Licencia | no disponible |
| Formato de pesos | no disponible (el acceso es mediante API del servicio S2Speech; el repositorio no publica pesos) |

| Parametro adicional | Valor |
|---|---|
| Tarea (pipeline) | automatic-speech-recognition |
| Inferencia directa en el repositorio | no disponible (etiqueta `inference: false`) |
| Entrada de audio | un canal, 16 kHz |
| Fecha de creacion | 2026-12-26 |
| Ultima actualizacion | 2026-12-26 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo (transformer, encoder-decoder, híbrido, etc.), el numero de parametros, el volumen o composicion de los datos de entrenamiento ni si se aplicaron tecnicas de ajuste como RLHF o DPO. La model card unicamente indica que AIVISION opera el modelo en servidores propios y que la transcripcion se ofrece a traves del servicio S2Speech.

En cuanto a la metodologia de evaluacion, si se detalla con precision: se seleccionaron 100 fragmentos aleatorios de los 1.614 del conjunto de test de ViMedCSS (tensorxt, CC BY 4.0) mediante `sorted(random.Random(521).sample(range(1614), 100))`. Las tres sistemas comparados recibieron el mismo audio mono a 16 kHz, con seleccion de vietnamita y sin listas de vocabulario sesgadas. Qwen se ejecuto con qwen-asr 0.0.6 (256 tokens nuevos maximo) y Whisper-small con Transformers 5.10.2, beam 3 y 220 tokens nuevos maximo, ambos en FP16. La normalizacion fue Unicode NFC, minusculas y division por secuencias de letras o digitos, con WER calculado sobre 2.734 unidades de referencia. El recuento de terminos clave se hizo por coincidencia exacta de la frase completa, con 13 etiquetas que difieren en escritura de la oracion de referencia; restringiendo a las 92 etiquetas presentes literalmente, AIVISION acierta 54, Qwen 26 y Whisper-small 15.

## Capacidades

- Transcripcion de voz a texto en vietnamita, con manejo de terminos tecnicos en ingles incrustados en el discurso (por ejemplo, glucose, Doppler, paracetamol).
- Dictado y transcripcion desde microfono o desde fichero de audio en la aplicacion S2Speech.
- Seleccion explicita del idioma vietnamita en el servicio.
- Separacion de nombres propios, cifras y signos de puntuacion en la salida, segun los ejemplos de la model card.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio distinto de ASR ni modo de razonamiento.
- No se documenta la disponibilidad de pesos, API local ni inferencia sin conexion.

## Casos de uso

- Transcripcion de consultas y notas medicas en vietnamita con terminologia en ingles: la evaluacion sobre ViMedCSS (WER 13,97 % y 54/105 terminos clave correctos) respalda su uso en documentacion clinica dictada donde aparecen farmacos y tecnicas en ingles.
- Dictado de correos y mensajes de trabajo bilingues: la model card muestra ejemplos con nombres propios, direcciones en Ho Chi Minh y terminos como "file", "laptop Dell" o "email", utiles para asistencia de escritura en oficina.
- Atencion al cliente por voz en vietnamita: el servicio admite audio de microfono o fichero y transcripcion en vietnamita, adecuado para generar registros textuales de llamadas.
- Subtitulado y archivado de contenido en vietnamita: el rendimiento en VIVOS (O-WER 10,32 %, puesto 1 de 25) y Common Voice (N-WER 4,56 %, puesto 2 de 16) indica buen comportamiento en voz leida y de dominio general.
- Documentacion de reuniones con participantes que mezclan vietnamita e ingles: el sistema mantiene los terminos en ingles segun la evaluacion, aunque la model card advierte de que el ruido, el habla solapada y los nombres poco frecuentes degradan el resultado.
- Prototipado rapido de aplicaciones de voz: al exponerse como API (S2Speech), permite integrar ASR vietnamita sin gestionar infraestructura de GPU, a cambio de depender de un servicio externo con cuotas por cuenta.

## Benchmarks y rendimiento

Prueba interna del 26/12/2026 sobre 100 fragmentos aleatorios de ViMedCSS (1.614 fragmentos de test; la muestra tiene 11 minutos y 51 segundos y esta centrada en terminologia medica):

| Sistema | Tasa de error de palabra (WER) | Coincidencia de terminos | WER mediano por fragmento |
|---|---:|---:|---:|
| AIVISION E521 | 13,97 % | 54/105 | 12,25 % |
| Qwen3-ASR-0.6B | 21,69 % | 27/105 | 18,52 % |
| Whisper-small | 45,72 % | 16/105 | 28,35 % |

En el recuento de errores por fragmento, AIVISION tiene menos errores de palabra que Qwen en 65 de los 100 fragmentos y menos que Whisper-small en 88. En los fragmentos 161, 792 y 941 conserva correctamente "glucose", "Doppler" y "paracetamol", donde los dos sistemas de referencia se desvian de la etiqueta. Restringiendo el calculo a las 92 etiquetas que aparecen literalmente en la frase de referencia: AIVISION 54, Qwen 26, Whisper-small 15.

Evaluacion en VietAudio (2.281 fragmentos, 26/12/2026, con los ficheros del servicio sin modificar):

| Conjunto | Fragmentos | O-WER | Puesto O-WER | N-WER | Puesto N-WER |
|---|---:|---:|---:|---:|---:|
| VIVOS | 1.000 | 10,32 % | 1/25 | 4,56 % | 12/25 |
| Common Voice | 1.281 | 13,99 % | 9/16 | 4,56 % | 2/16 |

Segun la metodologia de VietAudio, O-WER incluye mayusculas y puntuacion y N-WER se calcula tras normalizacion. La propuesta cubre 2 de los 9 conjuntos del leaderboard.

## Requisitos de hardware

- VRAM para inferencia: no disponible. El modelo no se distribuye con pesos y se consume como servicio en la nube, por lo que el requisito de VRAM recae en el operador del servicio, no en el usuario.
- GPU recomendadas para el usuario final: no aplica (acceso via API de S2Speech); no se documenta hardware de inferencia propio.
- Ejecucion en GPU de consumo: no disponible, ya que no hay pesos publicados.
- Opciones de despliegue: no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI. La unica via documentada es la aplicacion web de S2Speech (https://s2speech.com/app/stt) con seleccion del idioma vietnamita.
- Latencia y throughput: no disponibles. La model card no publica tiempos de respuesta ni capacidad por segundo.
- Limitaciones operativas del servicio: cuotas por cuenta y retencion de transcripciones de hasta 10 dias segun indica la model card.

## Comparativa con modelos similares

| Criterio | AIVISION E521 | Qwen3-ASR-0.6B | Whisper-small |
|---|---|---|---|
| Naturaleza | servicio ASR (API S2Speech) sin pesos publicados | modelo abierto con pesos (segun su model card en Hugging Face) | modelo abierto con pesos |
| Parametros | no disponible | 0,6 B (segun la referencia enlazada) | no indicado en la informacion disponible (small de la familia Whisper) |
| Idiomas | vietnamita con terminos en ingles incrustados | multilingue | multilingue |
| Contexto / ventana de audio | no disponible | no disponible | no disponible |
| WER en ViMedCSS (muestra de 100) | 13,97 % | 21,69 % | 45,72 % |
| Terminos clave correctos (de 105) | 54 | 27 | 16 |
| WER mediano por fragmento | 12,25 % | 18,52 % | 28,35 % |
| Licencia | no disponible | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada |
| Disponibilidad | solo API de S2Speech; `inference: false` en el repositorio | descarga de pesos desde Hugging Face | descarga de pesos desde Hugging Face |
| Configuracion evaluada | servicio S2Speech vigente, audio 16 kHz mono, sin sesgo de vocabulario | qwen-asr 0.0.6, 256 tokens nuevos, FP16 | Transformers 5.10.2, beam 3, 220 tokens nuevos, FP16 |

## Limitaciones y advertencias

- Ausencia de pesos: el repositorio no permite descargar ni ejecutar el modelo localmente; la model card lo describe como la aplicacion de transcripcion que usa el servicio S2Speech. Cualquier uso en produccion depende de un tercero y de sus cuotas.
- Licencia no disponible: no se especifica la licencia del modelo ni del servicio, por lo que el uso comercial no puede evaluarse desde la informacion publicada.
- Evaluacion interna del propio autor: los resultados de ViMedCSS provienen del operador del modelo y dependen de la configuracion de decodificacion; la muestra de 100 fragmentos (11 minutos y 51 segundos) esta centrada en terminologia medica y no representa toda conversacion vietnamita-ingles.
- Ruido y hablantes simultaneos: la model card advierte explicitamente de que el ruido, el habla solapada de varias personas y los nombres poco frecuentes pueden producir resultados incorrectos.
- Verificacion manual recomendada: el propio autor pide contrastar nombres propios, cifras y signos de puntuacion en la transcripcion.
- No hay datos sobre sesgos, tasa de alucinacion, longitud maxima de audio procesable, context manager ni comportamiento fuera del vietnamita.
- Restricciones de privacidad del servicio: hasta 10 dias de retencion de transcripciones y solo se debe enviar audio para el que se tenga derecho de uso.
- Repositorio sin actividad: 0 descargas y 0 likes en la fecha de consulta, sin senales externas de auditoria independiente.
- No se documenta soporte de agentes, tool calling, vision, audio fuera de ASR ni modo de razonamiento; la model card no menciona etiquetas think.

## Enlaces

- Hugging Face: https://huggingface.co/Graham141/AIVISION-E521
- Aplicacion S2Speech: https://s2speech.com/app/stt
- Leaderboard VietAudio (espacio de Hugging Face): https://huggingface.co/spaces/VietAudio-team/Vietnamese-ASR-Leaderboard
- Metodologia de VietAudio: https://huggingface.co/spaces/VietAudio-team/Vietnamese-ASR-Leaderboard/blob/main/README.md
- Dataset ViMedCSS: https://huggingface.co/datasets/tensorxt/ViMedCSS
- Licencia CC BY 4.0 de ViMedCSS: https://creativecommons.org/licenses/by/4.0/
- Qwen3-ASR-0.6B: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Whisper-small: https://huggingface.co/openai/whisper-small
