# 17slever17/Nemotron-3.5-ForcedAligner-Ultra

## Resumen

Nemotron-3.5-ForcedAligner-Ultra es un sistema de alineamiento forzado a nivel de palabra (forced alignment) desarrollado por el usuario 17slever17 como fine-tuning sobre el modelo de reconocimiento de voz NVIDIA-Nemotron-3.5-Transcribe-30B-A4B de NVIDIA. Su funcion no es transcribir audio, sino tomar una transcripcion ya existente y calcular las fronteras temporales exactas de cada palabra dentro del audio, devolviendo marcas de tiempo de inicio y fin. Es la pieza que falta en muchos pipelines de subtitulado, anotacion de corpus y sincronizacion de datos de habla.

El modelo reutiliza el encoder acustico y los componentes de marcas de tiempo CTC del modelo base de NVIDIA, sobre los que se anaden cabezas locales (Local Heads) de inicio y fin que refinan las fronteras sobre una rejilla de 10 ms, frente a la rejilla de 40 ms del CTC original. El resultado es una mejora sustancial en el error de frontera de inicio: el MAE baja de 74,089 ms a 33,376 ms en la cohorte de evaluacion compartida de 47.995 palabras, y con la cabeza local opcional hasta 23,378 ms.

Con 784.514.789 parametros y un repositorio de 1,7 GB, es un modelo de tamano contenido, pensado para integrarse como componente especializado en pipelines de produccion multilingues. Cubre 9 idiomas con fine-tuning explicito y 31 adicionales heredados del modelo base, e incluye soporte para transcripciones diarizadas con solapamiento de hablantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder acustico + CTC de Nemotron-3.5-Transcribe con cabezas locales de inicio/fin (Local Heads) |
| Parametros totales | 784.514.789 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 40 idiomas: en, es, fr, de, it, ko, ja, zh, ru (fine-tuned); ar, bn, bg, hr, cs, da, nl, et, fi, el, he, hi, hu, id, lv, lt, mt, mr, pl, pt, ro, sk, sl, sv, tl, ta, te, th, tr, uk, vi (heredados del modelo base) |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors |
| Modelo base | nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B |
| Pipeline | automatic-speech-recognition |
| Tamano del repositorio | 1,7 GB |

## Arquitectura y entrenamiento

El sistema se construye sobre el encoder acustico y los componentes de marcas de tiempo CTC del modelo NVIDIA-Nemotron-3.5-Transcribe-30B-A4B. El CTC produce alineamientos sobre una rejilla temporal de 40 ms; sobre esa base, el runtime del modelo incorpora cabezas locales separadas de inicio (Start) y fin (End), activadas por defecto, que refinan cada frontera evaluando candidatos sobre una rejilla de 10 ms usando contexto acustico y de alineamiento local. Esta combinacion de CTC grueso mas refinamiento local es la innovacion tecnica central del modelo.

El entrenamiento de refinamiento incluye solapamiento sintetico de dos hablantes, lo que permite alinear transcripciones diarizadas con habla solapada, aunque el autor advierte que no se garantiza el rendimiento en todas las condiciones de solapamiento o acusticas. La evaluacion cubre nueve idiomas (ingles, espanol, frances, aleman, italiano, coreano, japones, chino mandarin y ruso) y los resultados muestran transferencia cross-lingual mas alla de los idiomas del fine-tuning. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Alineamiento forzado a nivel de palabra: dado un audio y su transcripcion, devuelve marcas de tiempo de inicio y fin de cada palabra.
- Refinamiento de fronteras con cabezas locales sobre rejilla de 10 ms, con mejora medible del error de inicio.
- Alineamiento de transcripciones diarizadas, incluido habla con solapamiento de dos hablantes.
- Soporte multilingue en 40 idiomas, con fine-tuning explicito en 9 y transferencia cross-lingual en el resto.
- Robustez ante condiciones acusticas variadas segun el autor, sin garantia universal.
- No realiza transcripcion autonoma: depende de que se le suministre la transcripcion.
- No se documentan capacidades de tool calling, agentes, vision ni audio generativo.

## Casos de uso

- Preparacion de subtitulos: el modelo recibe el audio y el guion o transcripcion y genera marcas de tiempo por palabra, que se agrupan en subtitulos sincronizados; la rejilla de 10 ms de las cabezas locales reduce el desfase perceptible en el cambio de subtitulo.
- Anotacion de corpus de habla: en proyectos de investigacion linguistica o entrenamiento de modelos ASR, permite anadir timestamps precisos a transcripciones existentes sin reanotar manualmente, con MAE de inicio de 33,376 ms (23,378 ms con cabeza local).
- Sincronizacion de datos multimodales: alinear transcripciones con audio para construir datasets de habla-texto con fronteras temporales exactas, utiles en entrenamiento de modelos de voz y evaluacion de ASR.
- Control de calidad de transcripciones: comparar la transcripcion suministrada con el audio mediante el alineamiento; desviaciones grandes o palabras no alineables pueden senalar errores de transcripcion o segmentos problematicos.
- Doblaje y localizacion: obtener la duracion exacta de cada palabra para ajustar la longitud de las locuciones dobladas y sincronizar pistas de audio alternativas.
- Analisis de habla solapada: alinear transcripciones diarizadas de conversaciones con dos hablantes simultaneos, aprovechando el entrenamiento con solapamiento sintetico, para estudios de turnos de palabra y solapamiento.
- Accesibilidad: generar subtitulos sincronizados a nivel de palabra para contenido audiovisual en cualquiera de los 40 idiomas soportados, con especial solidez en los 9 idiomas del fine-tuning.

## Benchmarks y rendimiento

Evaluacion compartida de 47.995 inicios de palabra (solo fronteras de inicio, no poblacion combinada de inicio y fin). Todas las cifras proceden de la model card.

| Metrica | Nemotron Original | Ultra (sin Local Head) | Ultra (con Local Head) |
|---|---|---|---|
| MAE de inicio | 74,089 ms | 33,376 ms | 23,378 ms |
| Error > 1000 ms | 0,390 % | 0,167 % | no disponible |
| Inicios dentro de 25 ms | no disponible | no disponible | 80,798 % |

La tabla de precision por umbral (t <= 10 ms, 25 ms, 50 ms, 100 ms) aparece en la model card pero los valores numericos no estan completos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 784.514.789 parametros en safetensors, una estimacion en fp16 rondaria 1,6 GB de pesos, pero no se confirma.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el tamano de pesos sugiere que podria caber en GPU de consumo, pero no hay datos oficiales.
- Opciones de despliegue: el modelo usa el runtime companion con cabezas locales; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3.5-ForcedAligner-Ultra | 784.514.789 | no disponible | Alineamiento forzado multilingue | openmdw-1.1 | Hugging Face |
| NVIDIA-Nemotron-3.5-Transcribe-30B-A4B | no disponible | no disponible | Transcripcion ASR | no disponible | Hugging Face (nvidia) |
| Alternativas de forced alignment | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos alternativos de alineamiento forzado en la informacion proporcionada para una comparativa cuantitativa.

## Limitaciones y advertencias

- Depende de la transcripcion suministrada y de la cobertura del tokenizer; una transcripcion incorrecta o incompleta degrada el alineamiento.
- El entrenamiento con solapamiento sintetico no garantiza buen rendimiento en todas las condiciones de solapamiento ni acusticas reales.
- Los resultados de evaluacion se centran en 9 idiomas; el rendimiento en los 31 idiomas heredados no esta cuantificado.
- Solo se evaluan fronteras de inicio en la cohorte compartida; el rendimiento de fronteras de fin no se detalla.
- Riesgo de alucinacion de fronteras en audio ruidoso, con musica o con habla no coincidente con la transcripcion.
- La licencia openmdw-1.1 debe revisarse antes de uso comercial; no se detallan restricciones especificas en la informacion disponible.
- El autor recomienda validar en los idiomas, condiciones acusticas y calidad de transcripcion del caso de uso antes de desplegar.
- No se documentan sesgos conocidos ni limitaciones de contexto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/17slever17/Nemotron-3.5-ForcedAligner-Ultra
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B
- Matriz de soporte de idiomas del modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B#language-support-matrix
