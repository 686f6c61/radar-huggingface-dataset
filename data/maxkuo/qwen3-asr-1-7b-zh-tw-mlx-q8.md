# Maxkuo/Qwen3-ASR-1.7B-zh-TW-mlx-q8

## Resumen

Qwen3-ASR-1.7B-zh-TW-mlx-q8 es la version cuantizada a 8 bits en formato MLX del modelo de reconocimiento automatico del habla Maxkuo/Qwen3-ASR-1.7B-zh-TW, un ajuste fino de Qwen3-ASR-1.7B orientado a mandarin de Taiwan y a habla con code-switching mandarin-ingles. Lo publica el usuario Maxkuo y esta pensado para ejecutarse en Apple Silicon mediante la libreria mlx-qwen3-asr, con un peso de repositorio de 4,3 GB y un tamano de modelo de 2,17 GB.

El modelo resuelve un problema concreto: la transcripcion de audio en mandarin de Taiwan con caracteres tradicionales y con mezcla frecuente de terminos en ingles, un escenario habitual en reuniones tecnicas, clases universitarias y dictado profesional en Taiwan. Frente al modelo base en el mismo formato MLX 8 bits, reduce la tasa de error en 1,94 puntos porcentuales de media entre mandarin de Taiwan y code-switching (IC 95 %: 1,40 a 2,49), con una velocidad practicamente identica (mediana de 0,493 s frente a 0,470 s por enunciado).

Es relevante ahora porque la revision del 15 de diciembre de 2026 corrige un fallo grave de la revision anterior: la generacion de frases inventadas ante silencio o ruido. Tras anadir clips sin habla con objetivos vacios, la tasa de invencion pasa del 59,5 % al 0 % en silencios reales extraidos de Common Voice, lo que hace al modelo apto para produccion en pipelines de transcripcion donde el audio contiene pausas y ruido de sala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_asr (modelo de reconocimiento automatico del habla basado en Qwen3-ASR) |
| Parametros totales | 1,7 mil millones (segun el nombre del modelo; no se detalla el desglose) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits MLX, group_size=64 |
| Idiomas soportados | zh (mandarin de Taiwan), en |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | MLX (8 bits), libreria mlx |

## Arquitectura y entrenamiento

El modelo es una conversion cuantizada del ajuste fino Maxkuo/Qwen3-ASR-1.7B-zh-TW, que a su vez parte de Qwen3-ASR-1.7B. La cuantizacion se realizo con `mlx_qwen3_asr.convert.quantize_model(model, bits=8, group_size=64)` sobre la version 0.4.4 de mlx-qwen3-asr, cargando el modelo fuente en precision completa. El resultado pesa 2,17 GB, identico al del modelo base en el mismo formato MLX 8 bits.

El ajuste fino del modelo fuente esta orientado a mandarin de Taiwan y a code-switching mandarin-ingles. La revision del 15 de diciembre de 2026 incorpora un cambio en los datos de entrenamiento: se anadieron clips sin habla con objetivos vacios, incluidos 1.107 silencios reales extraidos de los corpus de entrenamiento, aproximadamente la mitad etiquetados como idioma chino y la mitad como idioma ninguno. El autor indica que cualquiera de las dos correcciones por separado no era suficiente: el audio de entrenamiento contenia alrededor de un segundo de ruido de sala real antes y despues de cada enunciado mientras el objetivo era la frase completa, lo que ensenaba al modelo que ese ruido va seguido de habla, y ningun objetivo de entrenamiento estaba vacio tras la etiqueta de idioma chino. No se dispone de mas detalles sobre el dataset de entrenamiento, numero de tokens o uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Transcripcion de voz a texto en mandarin de Taiwan con caracteres tradicionales.
- Reconocimiento de habla con code-switching mandarin-ingles, con terminos tecnicos en ingles intercalados.
- Transcripcion de ingles (evaluada en 600 enunciados de tres conjuntos).
- Manejo de silencios y ruido sin generar texto inventado en la revision actual.
- Deteccion de sonidos no verbales como toses, que se transcriben como texto breve ("咳。").
- Dictado con terminos tecnicos: en 20 frases de dictado con 387 tokens, el modelo comete 11 errores frente a 18 del modelo base.
- Ejecucion local en Apple Silicon mediante mlx-qwen3-asr con `Session(dtype=mx.float16)`.
- Compatible como reemplazo directo de Maxkuo/Qwen3-ASR-1.7B-mlx-q8 (misma interfaz y tamano).

## Casos de uso

- Transcripcion de reuniones tecnicas en Taiwan: el modelo gestiona code-switching mandarin-ingles, habitual en equipos de ingenieria, con una tasa de error de 8,53 % en el conjunto NTUML2021 de code-switching frente al 12,27 % del base.
- Dictado profesional en Mac: integrado en mlx-qwen3-asr, permite dictar correos o notas con terminos tecnicos en ingles; en 20 frases de dictado reduce los errores de 18 a 11 respecto al modelo base.
- Subtitulado de clases universitarias: el conjunto NTUML2021 de mandarin baja de 6,15 % a 4,60 % de tasa de error de caracteres, adecuado para transcripcion de lectures.
- Analisis de sesiones parlamentarias: el conjunto Legislative Yuan IVOD (sustituciones y eliminaciones) pasa de 5,66 % a 5,43 %, util para indexacion y busqueda de actas.
- Pipelines de transcripcion en produccion con audio real: la correccion de la revision actual elimina las frases inventadas en silencios (0 de 153 silencios reales frente a 91 en la revision anterior), por lo que es seguro procesar grabaciones con pausas y ruido de sala.
- Procesamiento de audio de campo o telefonia: evaluado en el conjunto ASCEND de code-switching (8,52 % frente a 10,31 % del base) y en grabaciones domesticas de 5 segundos con teclado, respiracion y movimiento, sin generacion espuria.
- Transcripcion de voz en ingles: 13,52 % de WER de media en tres conjuntos (600 enunciados), ligeramente mejor que el base (14,42 %).

## Benchmarks y rendimiento

Medidos en un MacBook Air (Apple M5, 16 GB) con mlx 0.32.4 y mlx-qwen3-asr 0.4.4, `Session(dtype=float16)`, `transcribe(audio, language=None, context="")`. Tasas de error en porcentaje: CER para chino, WER para ingles; puntuacion y mayusculas ignoradas, simplificado convertido a tradicional. Son subconjuntos muestreados de los conjuntos de prueba del modelo en precision completa, por lo que no son directamente comparables con el.

| Conjunto de prueba | Enunciados | Qwen3-ASR-1.7B (MLX 8-bit) | Este modelo | Diferencia |
|---|---|---|---|---|
| Common Voice 19 zh-TW test | 400 | 5,14 | 3,58 | −1,56 |
| Legislative Yuan IVOD, sustituciones + eliminaciones | 288 | 5,66 | 5,43 | −0,23 |
| NTUML2021 lectures, mandarin | 209 | 6,15 | 4,60 | −1,55 |
| NTUML2021 lectures, code-switching | 188 | 12,27 | 8,53 | −3,74 |
| ASCEND test (code-switching) | 439 | 10,31 | 8,52 | −1,79 |
| GigaSpeechBench Mandarin | 400 | 3,94 | 4,00 | +0,06 |
| Frases en ingles, media de 3 conjuntos | 600 | 14,42 | 13,52 | −0,90 |

Resumen agregado: media de mandarin de Taiwan (Common Voice, IVOD, NTUML mandarin) y code-switching (NTUML code-switching, ASCEND) 1,94 puntos por debajo del base (IC 95 %: 1,40 a 2,49; mandarin de Taiwan −1,11, code-switching −2,77), y −0,07 frente a la revision anterior de este modelo (IC 95 %: −0,34 a +0,16). Ingles 0,90 por debajo del base (IC 95 %: −2,00 a +0,02, practicamente igual). Sin bucles de repeticion.

Pruebas de silencio y ruido (ninguna contiene habla):

| Prueba | Revision anterior | Esta revision |
|---|---|---|
| 153 silencios reales extraidos de Common Voice | 91 inventaron una frase (59,5 %, medido con vLLM fp8) | 0 (152 vacios, 1 sonido breve) |
| 5 grabaciones de dictado sin habla mas 14 copias escaladas a −58…−37 dBFS | frases | 0 (las toses salen como "咳。") |
| 20 grabaciones domesticas de 5 s (sala silenciosa, teclado, movimiento, respiracion) | no medido | 0 |

Velocidad: mediana de 0,493 s frente a 0,470 s del base (1,05×) en 100 enunciados ASCEND de 3 a 10 s, medidos de uno en uno en dos rondas intercaladas con el modelo base. En el mismo formato, este modelo queda a menos de 0,25 puntos del mismo modelo servido con vLLM fp8 en todos los conjuntos anteriores (la mayor brecha es NTUML2021 mandarin, 0,25 menor aqui).

## Requisitos de hardware

- VRAM/tamano: el modelo pesa 2,17 GB en MLX 8 bits; el repositorio ocupa 4,3 GB.
- Ejecucion local en Apple Silicon: medido en un MacBook Air con Apple M5 y 16 GB de RAM unificada.
- GPU recomendadas: no disponible; el formato MLX esta disenado para Apple Silicon, no para GPU NVIDIA.
- Cabe en consumer: si, en equipos Mac con al menos 16 GB de memoria unificada segun la medicion del autor.
- Opciones de despliegue: mlx-qwen3-asr (libreria mlx) en Apple Silicon; el modelo fuente en precision completa y fp8 se sirve con vLLM, pero esta conversion MLX 8 bits no.
- Latencia y throughput: mediana de 0,493 s por enunciado de 3 a 10 s en un MacBook Air M5 (100 enunciados ASCEND, una ronda de dos, medicion de la revision anterior). Solo se midio un modelo de Mac.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Idioma principal | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (Qwen3-ASR-1.7B-zh-TW-mlx-q8) | 1,7 B | MLX 8 bits | zh-TW, en | cc-by-sa-4.0 | Ajuste fino para Taiwan y code-switching |
| Maxkuo/Qwen3-ASR-1.7B-mlx-q8 | 1,7 B | MLX 8 bits | zh, en | no disponible en la informacion | Modelo base en el mismo formato; 1,94 puntos peor de media en mandarin de Taiwan y code-switching |
| Maxkuo/Qwen3-ASR-1.7B-zh-TW | 1,7 B | no disponible (precision completa) | zh-TW, en | no disponible en la informacion | Modelo fuente sin cuantizar |
| Qwen3-ASR-1.7B | 1,7 B | no disponible | zh, en | no disponible en la informacion | Modelo original de Qwen |

## Limitaciones y advertencias

- Puede emitir caracteres simplificados en algunas entradas; el autor recomienda convertir con OpenCC (`s2tw`) si se necesita chino tradicional.
- Solo se midio un modelo de Mac (MacBook Air M5, 16 GB); no hay mediciones en otros equipos Apple Silicon.
- Las reuniones no se probaron en el Mac.
- Los numeros de benchmarks son subconjuntos muestreados de los conjuntos del modelo en precision completa y no son directamente comparables con los de la model card del modelo fuente.
- El rendimiento en ingles es aproximadamente el mismo que el del modelo base (IC 95 % cruza cero).
- El modelo puede transcribir toses como texto ("咳。").
- La licencia cc-by-sa-4.0 exige atribucion y compartir bajo la misma licencia las obras derivadas, lo que puede ser restrictivo para uso comercial propietario.
- El modelo fuente tiene limitaciones detalladas en su model card (datos de entrenamiento, conjuntos de prueba y limitaciones), que no se reproducen aqui.
- Riesgo de alucinacion: corregido en la revision del 15 de diciembre de 2026 para silencios y ruido, pero no se han publicado mediciones para otros tipos de audio sin habla.
- El autor pide no publicar grabaciones de otras personas sin consentimiento en el tab de Community al reportar errores.

## Enlaces

- Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-mlx-q8
- Modelo base en precision completa: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW
- Modelo base en MLX 8 bits: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-mlx-q8
- Libreria mlx-qwen3-asr: https://github.com/moona3k/mlx-qwen3-asr
- Discusiones / reporte de errores: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-mlx-q8/discussions
