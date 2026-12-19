# Maxkuo/Qwen3-ASR-0.6B-zh-TW-mlx-q8

## Resumen

Qwen3-ASR-0.6B-zh-TW-mlx-q8 es la conversion a 8 bits en formato MLX del modelo de reconocimiento automatico del habla Maxkuo/Qwen3-ASR-0.6B-zh-TW, un fine-tuning de Qwen3-ASR-0.6B orientado a mandarin de Taiwan y a habla con alternancia de codigos mandarin-ingles. Lo publica el usuario Maxkuo y esta pensado para ejecutarse en Apple Silicon mediante la libreria mlx-qwen3-asr, con un peso de repositorio de 1,7 GB y un tamano de modelo de 0,84 GB.

El modelo parte de la familia Qwen3-ASR de 0,6B parametros y anade un ajuste especifico para transcripcion en caracteres tradicionales y para audio donde se mezclan frases en mandarin y en ingles. Segun la model card, la tasa de error media en mandarin de Taiwan y alternancia de codigos es 2,76 puntos inferior a la del modelo base en MLX 8 bits (IC 95 %: 2,15 a 3,45), con una mediana de 0,211 s por locucion.

Su relevancia actual radica en que ofrece una alternativa ligera y ejecutable localmente en portatiles Mac para transcripcion de reuniones, clases y dictado en contextos taiwaneses, con una revision de diciembre de 2026 que corrige la generacion de frases inventadas sobre silencio y ruido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (modelo de reconocimiento automatico del habla basado en la familia Qwen3); detalles internos no disponibles |
| Parametros totales | 0,6B (segun el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); existe version GGUF para transcribe.cpp |
| Idiomas soportados | zh (mandarin de Taiwan, caracteres tradicionales), en |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | MLX (8-bit); GGUF disponible en otro repositorio |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de identificar el modelo como Qwen3-ASR-0.6B y describir el proceso de conversion a MLX 8 bits para Apple Silicon. El modelo base Maxkuo/Qwen3-ASR-0.6B-zh-TW es un fine-tuning de Qwen3-ASR-0.6B para mandarin de Taiwan y alternancia de codigos mandarin-ingles; no se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica destacada en la revision del 15 de diciembre de 2026 es la correccion de alucinaciones sobre audio sin voz. El autor identifica dos causas: el audio de entrenamiento contiene aproximadamente un segundo de ruido de sala antes y despues de cada locucion mientras el objetivo es la frase completa, y ningun objetivo de entrenamiento estaba vacio tras la etiqueta de idioma chino. La revision anade clips sin habla con objetivos vacios, incluidos 1.107 silencios reales extraidos de los corpus de entrenamiento, aproximadamente la mitad etiquetados como chino y la mitad como idioma None. Segun la model card, ninguna de las dos correcciones por separado resultaba suficiente.

## Capacidades

- Reconocimiento automatico del habla en mandarin de Taiwan con salida en caracteres tradicionales (aunque puede producir caracteres simplificados en algunas entradas; se recomienda convertir con OpenCC `s2tw`).
- Transcripcion de habla con alternancia de codigos mandarin-ingles.
- Transcripcion de ingles, con una tasa de error de palabras inferior en 1,88 puntos a la del modelo base en MLX 8 bits.
- Manejo de audio sin voz: la revision de diciembre de 2026 devuelve cadenas vacias ante silencios y ruido de sala, con toses transcritas como «咳。».
- API de sesion mediante mlx-qwen3-asr con parametros `language` y `context`.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio mas alla de ASR ni modo de razonamiento.

## Casos de uso

- Transcripcion de reuniones en mandarin de Taiwan: el modelo procesa audio de reunion con una mediana de 0,211 s por locucion en un MacBook Air con Apple M5, lo que permite transcribir sesiones completas localmente sin enviar audio a la nube.
- Apuntes de clases universitarias: en el conjunto NTUML2021 de clases en mandarin, el modelo reduce la tasa de error de caracteres de 6,45 a 4,85 respecto al base, lo que lo hace adecuado para generar apuntes automaticos de asignaturas impartidas en mandarin taiwanes.
- Transcripcion de clases con terminologia tecnica en ingles: en el subconjunto de alternancia de codigos de NTUML2021, la tasa de error baja de 13,96 a 7,48, lo que resulta util en asignaturas tecnicas donde se mezclan terminos en ingles con explicaciones en mandarin.
- Dictado de documentos con terminos tecnicos: en 20 frases de estilo dictado con terminos tecnicos mezclados con ingles (387 tokens), el modelo comete 26 errores frente a 31 del base, por lo que es adecuado para dictado profesional en entornos taiwaneses.
- Subtitulado de contenido audiovisual en mandarin taiwanes: en el conjunto Common Voice 19 zh-TW, la tasa de error de caracteres es de 4,98 frente a 6,96 del base, lo que permite generar subtitulos en caracteres tradicionales para videos y podcasts.
- Procesamiento de audio de campo con ruido: la revision de diciembre de 2026 elimina las frases inventadas sobre silencios y ruido de sala, lo que permite procesar grabaciones de telefono, reunion o campo lejano sin depender de un detector de actividad vocal previo.
- Transcripcion de sesiones parlamentarias: en el conjunto Legislative Yuan IVOD la tasa de error es de 6,66 frente a 6,80 del base, por lo que puede emplearse para indexar y buscar intervenciones en actas legislativas taiwanesas.

## Benchmarks y rendimiento

Resultados medidos en un MacBook Air (Apple M5, 16 GB) con mlx 0.32.4 y mlx-qwen3-asr 0.4.4, `Session(dtype=float16)` y `transcribe(audio, language=None, context="")`. Tasas de error en porcentaje: error de caracteres para chino, error de palabras para ingles; se ignoran puntuacion y mayusculas, y los caracteres simplificados se convierten a tradicionales.

| Conjunto de prueba | Locuciones | Qwen3-ASR-0.6B (MLX 8-bit) | Este modelo | Diferencia |
|---|---|---|---|---|
| Common Voice 19 zh-TW test | 400 | 6,96 | 4,98 | −1,98 |
| Legislative Yuan IVOD, sustituciones + eliminaciones | 288 | 6,80 | 6,66 | −0,14 |
| NTUML2021 lectures, mandarin | 209 | 6,45 | 4,85 | −1,60 |
| NTUML2021 lectures, alternancia de codigos | 188 | 13,96 | 7,48 | −6,48 |
| ASCEND test (alternancia de codigos) | 439 | 11,51 | 9,41 | −2,10 |
| GigaSpeechBench mandarin | 400 | 5,06 | 4,81 | −0,25 |
| Frases en ingles, media de 3 conjuntos | 600 | 18,08 | 16,20 | −1,88 |

Promediando mandarin de Taiwan (Common Voice, IVOD, NTUML mandarin) y alternancia de codigos (NTUML code-switching, ASCEND), la tasa de error es 2,76 puntos inferior a la del modelo base (IC 95 %: 2,15 a 3,45; mandarin de Taiwan −1,24, alternancia de codigos −4,29), y +0,04 frente a la revision anterior de este modelo (IC 95 %: −0,21 a +0,28). No se observaron bucles de repeticion.

Velocidad y frases de dictado medidas en la revision anterior (mismo tamano y arquitectura): mediana de 0,211 s por locucion para ambos modelos en 100 locuciones de ASCEND de 3 a 10 s. En 20 frases de dictado leidas por un mismo hablante, el modelo base cometio 31 errores y este modelo 26.

En las mismas locuciones, este formato queda a menos de 0,4 puntos del mismo modelo servido con vLLM fp8 en todos los conjuntos (la mayor diferencia es NTUML2021 mandarin, 0,40 inferior aqui; el resto dentro de 0,16).

Resultados de la revision del 15 de diciembre de 2026 sobre audio sin voz:

| Prueba (sin habla) | Revision anterior | Esta revision |
|---|---|---|
| 153 silencios reales extraidos de grabaciones de Common Voice | 103 frases inventadas (67 %) | 0 (152 vacios, 1 sonido corto) |
| 5 grabaciones de dictado sin habla mas 14 copias escaladas a −58…−37 dBFS | frases inventadas | 0 (toses como «咳。」) |
| 20 grabaciones domesticas de 5 s (sala silenciosa, teclado, movimiento, respiracion) | 3 frases inventadas | 0 |

## Requisitos de hardware

- VRAM/tamano de modelo: 0,84 GB en formato MLX 8 bits; el repositorio completo ocupa 1,7 GB.
- Hardware objetivo: Apple Silicon; las pruebas se realizaron en un MacBook Air con Apple M5 y 16 GB de memoria unificada.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon; no se documenta ejecucion en GPU NVIDIA o AMD con este formato.
- Opciones de despliegue: mlx-qwen3-asr para MLX; existe una version GGUF para transcribe.cpp; la model card menciona que el mismo modelo servido con vLLM fp8 obtiene resultados dentro de 0,4 puntos.
- Latencia y throughput: mediana de 0,211 s por locucion (100 locuciones de 3 a 10 s en ASCEND, medidas de una en una en un MacBook Air M5).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B-zh-TW-mlx-q8 (este modelo) | 0,6B | no disponible | CER 4,98 en Common Voice 19 zh-TW; 7,48 en NTUML2021 alternancia de codigos | cc-by-sa-4.0 | MLX 8-bit, GGUF |
| Maxkuo/Qwen3-ASR-0.6B-mlx-q8 (base en MLX 8-bit) | 0,6B | no disponible | CER 6,96 en Common Voice 19 zh-TW; 13,96 en NTUML2021 alternancia de codigos | no disponible en la informacion proporcionada | MLX 8-bit |
| Maxkuo/Qwen3-ASR-0.6B-zh-TW (precision completa) | 0,6B | no disponible | Resultados de referencia de la model card completa; no directamente comparables con los subconjuntos muestreados | cc-by-sa-4.0 | Pesos de precision completa |
| Maxkuo/Qwen3-ASR-0.6B-zh-TW-GGUF | 0,6B | no disponible | Mismo modelo en formato GGUF para transcribe.cpp | cc-by-sa-4.0 | GGUF |

## Limitaciones y advertencias

- Puede producir caracteres simplificados en algunas entradas; si se necesita chino tradicional, hay que convertir la salida con OpenCC (`s2tw`).
- Los resultados de benchmarks se midieron sobre subconjuntos muestreados de los conjuntos de prueba, por lo que no son directamente comparables con los de la model card de precision completa.
- La licencia cc-by-sa-4.0 exige atribucion y compartir igual; conviene revisar las implicaciones para uso comercial y para obras derivadas.
- El modelo esta orientado a mandarin de Taiwan y alternancia de codigos mandarin-ingles; no se documenta rendimiento en otros dialectos del chino ni en otros idiomas distintos de zh y en.
- La revision del 15 de diciembre de 2026 corrige las frases inventadas sobre silencio y ruido, pero la model card no detalla el comportamiento en condiciones de ruido extremo o audio muy degradado.
- La model card advierte de no publicar grabaciones de terceros sin su consentimiento al reportar errores en la pestana Community.
- No se documentan en la informacion disponible sesgos especificos, riesgos de alucinacion en audio con voz ni limitaciones de contexto.

## Enlaces

- Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-mlx-q8
- Modelo base en precision completa: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW
- Version base en MLX 8-bit: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-mlx-q8
- Version GGUF para transcribe.cpp: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-GGUF
- Todas las versiones: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW#which-version-to-use--選哪個版本
- Repositorio mlx-qwen3-asr: https://github.com/moona3k/mlx-qwen3-asr
- Discusiones y reporte de errores: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-mlx-q8/discussions
