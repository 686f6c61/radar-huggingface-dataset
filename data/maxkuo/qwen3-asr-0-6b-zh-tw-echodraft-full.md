# Maxkuo/Qwen3-ASR-0.6B-zh-TW-EchoDraft-Full

## Resumen

Qwen3-ASR-0.6B-zh-TW-EchoDraft-Full es una cabeza auxiliar de 31,5 millones de parametros disenada por Maxkuo para acelerar la transcripcion del modelo de reconocimiento de voz Maxkuo/Qwen3-ASR-0.6B-zh-TW, un fine-tune de Qwen3-ASR para mandarin de Taiwan. No es un modelo de ASR autonomo: lee los estados internos de audio que Qwen calcula en la capa 21 de 28 y escribe una frase borrador completa de una sola pasada, que Qwen valida hasta 63 tokens por pasada y conserva solo aquello con lo que esta de acuerdo. Qwen sigue decidiendo cada token.

La propuesta es una decodificacion especulativa ("EchoDraft") especializada en ASR: proporciona un borrador de varios tokens para reducir el numero de pasos autoregresivos del modelo base. Segun el autor, consigue 2,29 veces la velocidad sin borrador en una NVIDIA RTX 3060 Ti y 2,46 veces en un Apple M5, promediado sobre diez conjuntos de prueba, y supera en un 15 % y un 27 % a una version anterior de EchoDraft optimizada para velocidad.

Es relevante ahora porque permite acelerar transcripciones de mandarin de Taiwan y conversaciones con cambio de codigo en hardware de consumo (una RTX 3060 Ti de 8 GB o un chip Apple M5), manteniendo los pesos en float16 (63 MB) o en 8 bits con MLX. El modelo se publico el 30 de diciembre de 2026, con cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza auxiliar de decodificacion especulativa ("EchoDraft") con dos bloques sobre los estados de audio de la capa 21 de Qwen3-ASR y salida CTC puntuada con el embedding de Qwen; no es un transformer independiente ni un ASR completo |
| Parametros totales | 31.497.728 (31,5 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; valida borradores de hasta 63 tokens por pasada sobre un segmento de audio |
| Tipos de cuantizacion | float16 (safetensors); la variante MLX del modelo base soporta 8 bits; tipos de cuantizacion del propio borrador no disponibles |
| Idiomas soportados | zh (mandarin de Taiwan y mandarin continental) y en; evaluado tambien en conversaciones con cambio de codigo mandarin-ingles |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (float16) junto con los ids de los 32.768 tokens que puntua; compatible con PyTorch y MLX |

## Arquitectura y entrenamiento

La cabeza se situa sobre los estados que la capa 21 de las 28 de Qwen3-ASR deja en las posiciones de audio, que el modelo base calcula de todos modos. Dos bloques que ven el segmento completo y una salida CTC, puntuada con el embedding propio de Qwen, convierten esos estados en un borrador completo. Cuando Qwen escribe algo distinto, el texto generado hasta ese momento se alinea con las probabilidades de la cabeza para localizar donde empieza el ultimo token en el audio, y el borrador continua con el token siguiente. Como el fine-tune base escribe caracteres tradicionales en unos segmentos y simplificados en otros, el borrador sigue el sistema de escritura que Qwen haya usado hasta ese punto.

El entrenamiento se realizo con Qwen congelado: la cabeza aprendio a predecir lo que el propio Qwen escribe, sin usar transcripciones humanas. Los datos son 337 horas de corpus publicos: 221 horas del conjunto con el que se entreno EchoDraft y 116 horas de mandarin de Taiwan procedente de YouTube (YODAS) y de reuniones (AISHELL-4). Se entrenaron 10 epocas en una unica RTX 3060 Ti de 8 GB. Los mismos pesos funcionan en PyTorch y en MLX; no es un `assistant_model` sustituible en transformers ni en vLLM.

## Capacidades

- Generacion de borradores de transcripcion completos para el modelo base Qwen3-ASR-0.6B-zh-TW, con validacion por parte de Qwen de hasta 63 tokens por pasada.
- Decodificacion especulativa especializada en ASR, con alineacion automatizada entre texto y probabilidades de la cabeza cuando el modelo base discrepa.
- Reconocimiento de mandarin de Taiwan y de mandarin continental, ingles y conversaciones con cambio de codigo mandarin-ingles (siempre en conjunto con Qwen3-ASR-0.6B-zh-TW).
- Adaptacion al sistema de escritura (tradicional o simplificado) que el modelo base haya usado en el segmento.
- Ejecucion multiplataforma: PyTorch con CUDA en NVIDIA y MLX en Apple Silicon, con el modelo base en 8 bits en MLX.
- No soporta transcripcion autonoma, tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio directo: su unica funcion es acelerar la inferencia del modelo base.

## Casos de uso

- Transcripcion masiva de audio en mandarin de Taiwan en una sola GPU de consumo: con una RTX 3060 Ti de 8 GB se obtiene 2,29 veces la velocidad del decodificado sin borrador y 2,46 veces en Apple M5, lo que reduce el coste por hora de audio en despliegues de webinar, podcast o archivo periodistico.
- Subtitulado de videos de YouTube en mandarin de Taiwan: el modelo base es un fine-tune entrenado con datos de YODAS de YouTube y el borrador esta disenado para seguir su sistema de escritura, por lo que encaja en pipelines de subtitulado automatico en lote con OpenCC para la conversion de caracteres.
- Transcribir sesiones del Yuan Legislativo o reuniones politicas: el autor reporta 2,61 veces de aceleracion en el conjunto Legislative Yuan en RTX 3060 Ti, lo que hace viable procesar horas de audio parlamentario en equipos modestos.
- Actas de reuniones corporativas en mandarin: con los conjuntos AliMeeting y AISHELL-4 se obtienen 2,01 a 2,44 veces de aceleracion en RTX 3060 Ti, adecuado para pipelines que generan actas de reuniones moderadamente largas en servidores dedicados con pendiente de transcripcion.
- Reconocimiento de voz para atencion al cliente con mezcla de mandarin e ingles: el conjunto ASCEND (conversaciones con cambio de codigo) muestra 1,93 veces de aceleracion en RTX 3060 Ti y 2,36 veces en M5, escenario habitual en soporte tecnico asiatico con terminologia en ingles.
- Aplicaciones de escritorio y moviles en Apple Silicon: con MLX y el modelo base en 8 bits, un M5 acelera la transcripcion 2,46 veces, lo que permite desarrollar asistentes o dictado en local sin depender de la nube.
- Evaluacion e investigacion en decodificacion especulativa: la cabeza sirve de ejemplo reproducible de draft models orientados a ASR (dos bloques, CTC, alineacion), con codigo y datasets publicados, para estudiar tecnicas de aceleracion sobre Qwen3-ASR.

## Benchmarks y rendimiento

Los datos de rendimiento publicados miden velocidad de audio a texto, con el codificador de audio incluido y un segmento a la vez, relativos a la decodificacion sin borrador y frente a EchoDraft optimizado (que elige entre 32.768 tokens y adivina 10 por ronda). La RTX 3060 Ti usa PyTorch con CUDA Graphs en bfloat16; el Apple M5 usa MLX con Qwen en 8 bits; sobre 2.171 segmentos y dos ejecuciones.

| Conjunto de prueba | RTX 3060 Ti | frente a EchoDraft | Apple M5 | frente a EchoDraft |
|---|---|---|---|---|
| Common Voice 19 zh-TW (mandarin de Taiwan, lectura) | 1,97x | +10 % | 2,35x | +23 % |
| ML2021 (clases en mandarin de Taiwan) | 2,07x | +13 % | 2,69x | +33 % |
| Legislative Yuan (mandarin de Taiwan) | 2,61x | +11 % | 2,30x | +16 % |
| ASCEND (conversaciones mandarin-ingles) | 1,93x | +12 % | 2,36x | +28 % |
| AISHELL-1 (mandarin continental, lectura) | 1,80x | +10 % | 2,03x | +26 % |
| AliMeeting (reuniones en mandarin) | 2,01x | +15 % | 2,16x | +29 % |
| AISHELL-4 (reuniones en mandarin) | 2,44x | +24 % | 2,24x | +30 % |
| LibriSpeech test-clean (ingles, lectura) | 3,26x | +23 % | 3,33x | +34 % |
| LibriSpeech test-other (ingles, lectura) | 2,80x | +19 % | 2,91x | +32 % |
| AMI (reuniones en ingles) | 2,05x | +12 % | 2,18x | +25 % |
| **Media, primeros cuatro conjuntos (mandarin de Taiwan y cambio de codigo)** | 2,14x | +12 % | 2,43x | +25 % |
| **Media, los diez conjuntos** | 2,29x | +15 % | 2,46x | +27 % |

No se han publicado resultados de benchmarks de calidad de transcripcion (WER, CER) en la informacion disponible; los numeros anteriores son unicamente ganancias de velocidad. El autor senala que el bucle con CUDA Graphs no forma parte del codigo publicado (`torch_try.py` usa PyTorch sin graficas y es mas lento) y que las grabaciones de prueba no estan en los datos de entrenamiento.

## Requisitos de hardware

- El borrador ocupa 63.063.378 bytes (31,5 M de parametros en float16), es decir, unos 0,06 GB de VRAM; el consumo dominante es el del modelo base Qwen3-ASR-0.6B-zh-TW.
- GPU del modelo base en float16: un modelo de ~0,6B de parametros cabe en cualquier GPU consumer de 4-8 GB de VRAM; las pruebas del autor se hicieron en una RTX 3060 Ti de 8 GB con PyTorch y CUDA Graphs en bfloat16.
- Apple Silicon: probado en un Apple M5 con MLX y el modelo base en 8 bits (`Maxkuo/Qwen3-ASR-0.6B-zh-TW-mlx-q8`).
- Despliegue: dos rutas oficiales en el repositorio `github.com/maxkuo-gc/echodraft-full`: `mlx_try.py` (MLX, chips Apple) y `torch_try.py` (PyTorch, GPU NVIDIA). No es compatible como `assistant_model` en transformers ni en vLLM.
- Latencia y throughput: solo se publican factores de aceleracion relativos (2,29x en RTX 3060 Ti y 2,46x en M5 de media en diez conjuntos); no se publican latencias absolutas ni tokens por segundo.
- Con varios segmentos decodificados a la vez la ganancia sera menor; el autor indica que no lo ha medido.
- Entrenamiento: 10 epocas en una RTX 3060 Ti de 8 GB, lo que da idea del tamano de recursos necesarios para reproducirlo.

## Comparativa con modelos similares

| Modelo | Parametros | Funcion | Velocidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B-zh-TW-EchoDraft-Full (este) | 31,5 M | Borrador especulativo, 2 bloques + CTC, validacion hasta 63 tokens | 2,29x (RTX 3060 Ti) / 2,46x (M5) sobre ASR sin borrador | cc-by-sa-4.0 | Publicado en Hugging Face |
| EchoDraft (Maxkuo/Qwen3-ASR-0.6B-zh-TW-EchoDraft) | no disponible | Borrador especulativo, elige entre 32.768 tokens y adivina 10 por ronda | Referencia; este modelo es un 15 % (RTX 3060 Ti) y un 27 % (M5) mas rapido | no disponible en la informacion | Publicado en Hugging Face |
| Qwen3-ASR-0.6B-zh-TW | ~0,6 B (modelo base ASR) | Transcripcion completa | 1x (sin borrador); la variante `-mlx-q8` usa 8 bits | no disponible en la informacion | Publicado en Hugging Face |

No se dispone de datos en la informacion proporcionada sobre otras cabezas de decodificacion especulativa para ASR ni sobre sus parametros, licencias o calidad de transcripcion, por lo que no pueden compararse en esos ejes.

## Limitaciones y advertencias

- No es un modelo de ASR: no puede transcribir por si solo. Solo funciona con Maxkuo/Qwen3-ASR-0.6B-zh-TW (punto flotante completo) o su version MLX en 8 bits.
- No es un sustituto directo de `assistant_model` en transformers ni en vLLM; requiere el codigo de `github.com/maxkuo-gc/echodraft-full`.
- El texto puede diferir ligeramente del decodificado sin borrador, porque verificar varios tokens a la vez redondea los numeros de forma distinta.
- Las ventajas de velocidad publicadas son con un segmento a la vez; el rendimiento con varios segmentos simultaneos no se ha medido y sera menor.
- El bucle con CUDA Graphs usado para las cifras de RTX 3060 Ti no se ha publicado; el script `torch_try.py` usa PyTorch sin graficas y es mas lento.
- Solo se reportan velocidades; no se han publicado medidas de calidad (WER/CER) en la informacion disponible.
- Sesgos y riesgo de alucinacion: no se documentan en la informacion disponible, pero conviene tener presente que, al derivarse de predicciones del modelo base, puede heredar los sesgos del repartido de datos de YODAS y AISHELL-4 sobre mandarin de Taiwan y reuniones.
- Idiomas limitados por diseno: zh y en; su efecto en otros idiomas no esta documentado.
- Licencia cc-by-sa-4.0 con clausula ShareAlike: los trabajos derivados deben publicarse bajo la misma licencia, lo que puede condicionar el uso comercial de un producto derivado. La licencia del modelo base Qwen3-ASR-0.6B-zh-TW no consta en la informacion proporcionada y debe comprobarse.
- Modelo muy reciente (publicado el 30 de diciembre de 2026) con cero descargas y cero likes, por lo que su validacion por terceros es inexistente en la informacion disponible.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-EchoDraft-Full
- Modelo base: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW
- Modelo base en MLX 8 bits: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-mlx-q8
- EchoDraft (modelo anterior): https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-EchoDraft
- Informe y demo: https://huggingface.co/spaces/Maxkuo/echodraft-full
- Informe en chino: https://huggingface.co/spaces/Maxkuo/echodraft-full?lang=zh
- Repositorio de codigo: https://github.com/maxkuo-gc/echodraft-full
- Repositorio de la libreria de decodificacion especulativa: https://github.com/maxkuo-gc/echodraft
- Dataset de entrenamiento (116 h): https://huggingface.co/datasets/Maxkuo/Qwen3-ASR-zh-TW-EchoDraft-Full-train
- Dataset de EchoDraft original (221 h): https://huggingface.co/datasets/Maxkuo/Qwen3-ASR-zh-TW-draft-train
