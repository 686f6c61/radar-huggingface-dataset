# Maxkuo/Qwen3-ASR-1.7B-zh-TW-EchoDraft-Full

## Resumen

EchoDraft-Full es una cabeza (head) auxiliar de 100,7 millones de parametros disenada para acelerar la transcripcion de Maxkuo/Qwen3-ASR-1.7B-zh-TW, un ajuste fino de Qwen3-ASR centrado en mandarin de Taiwan. No es un modelo de reconocimiento de voz autonomo: lee los estados de audio internos que Qwen3-ASR produce en la capa 21 de 28, genera una frase borrador completa en una sola pasada y Qwen3-ASR se encarga de validar hasta 63 tokens por iteracion, conservando unicamente lo que acepta. Es un mecanismo de decodificacion especulativa (speculative decoding) que mantiene intacta la calidad de salida final del modelo base.

El modelo lo publica el usuario Maxkuo (no esta asociado al equipo oficial de Qwen/Alibaba) como pieza del ecosistema de innovaciones abiertas alrededor de Qwen3-ASR. Su relevancia radica en que acelera la transcripcion entre 2,75 y 2,97 veces segun hardware, con un coste de memoria minimo (0,2 GB en el hub) y con pesos compatibles con PyTorch y MLX. Ademas, el propio autor indica que supera entre un 24 % y un 34 % a la variante anterior de EchoDraft optimizada para velocidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos bloques sobre estados internos (capa 21/28) + salida CTC; cabeza auxiliar de decodificacion especulativa |
| Parametros totales | 100.710.912 (~100,7 M) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible (ventana de verificacion: hasta 63 tokens de borrador por pasada) |
| Tipos de cuantizacion | Pesos en float16 (safetensors); el modelo base acompanante se ofetece ademas en 8 bits via mlx-q8 |
| Idiomas soportados | zh, en (el modelo base esta ajustado a mandarin de Taiwan y reconocimiento con cambio de codigo) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors (~201 MB), con ficheros auxiliares Python (`alignment.py`, `mlx_try.py`, `torch_try.py`) |

## Arquitectura y entrenamiento

La cabeza se engancha a los estados que la capa 21 de Qwen3-ASR-1.7B-zh-TW deja en las posiciones de audio, que el modelo base ya calcula. A partir de esos estados, dos bloques que observan el segmento completo y una salida CTC —puntuada con los propios embeddings de Qwen— producen un borrador de frase completa. Durante la generacion, Qwen verifica el borrador; si escribe algo distinto, se alinea el texto ya generado con las probabilidades de la cabeza para localizar el inicio del ultimo token en el audio y continuar desde el siguiente token. Los 32.768 tokens que la cabeza puntua estan almacenados en el propio fichero `model.safetensors`.

El entrenamiento se hizo con Qwen congelado: la cabeza aprendio a predecir lo que Qwen3-ASR-1.7B-zh-TW escribe por si mismo, sin usar transcripciones humanas. El corpus son 337 horas de datos publicos: 221 horas del conjunto previo de EchoDraft (`Maxkuo/Qwen3-ASR-zh-TW-draft-train`) y 116 horas adicionales de mandarin de Taiwan extraido de YouTube (YODAS) y de reuniones de AISHELL-4 (`Maxkuo/Qwen3-ASR-zh-TW-EchoDraft-Full-train`). Se entreno durante 10 epocas en una sola RTX 3060 Ti con 8 GB. Los mismos pesos funcionan en PyTorch y MLX.

## Capacidades

- Aceleracion de reconocimiento de voz: reduce el tiempo de audio a texto del modelo base entre 2,75x (RTX 3060 Ti) y 2,97x (Apple M5) de media en diez conjuntos de prueba.
- Decodificacion especulativa: emite borradores de hasta 63 tokens que Qwen valida en bloque, garantizando que la decision final de cada token es de Qwen.
- Compatibilidad con cambio de codigo: los datos de entrenamiento incluyen conversaciones mandarin-ingles (ASCEND) y el modelo base soporta ambos idiomas.
- Adaptacion al sistema de escritura: el modelo base escribe caracteres tradicionales en algunos segmentos y simplificados en otros; la cabeza sigue el sistema que Qwen haya usado hasta el momento.
- Ejecucion dual PyTorch y MLX: los mismos pesos corren en GPU NVIDIA (CUDA) y en Apple Silicon (MLX).
- No dispone de tool calling, function calling, razonamiento multi-paso generico ni capacidades de vision o audio autonomo mas alla de la aceleracion de ASR.

## Casos de uso

- Transcripcion de mandarin de Taiwan en produccion: para servicios de subtitulado o actas, el modelo acelera el ASR aproximadamente 2,7x en RTX 3060 Ti y hasta 3,8x en segmentos de discurso legislativo, manteniendo los tokens decididos por Qwen.
- Sistemas de actas en tiempo real o casi real: la reduccion de latencia de audio a texto permite integrar transcripcion en lineas de atencion o reuniones con latencia menor, usando el modelo base y la cabeza en el mismo pipeline.
- Despliegue en portatiles Apple Silicon: los mismos pesos corren en MLX con Qwen en 8 bits y ofrecen entre 2,2x y 3,5x de aceleracion sobre distintos conjuntos, lo que permite transcripcion local en Mac sin GPU dedicada.
- Transcripcion de contenido de YouTube en mandarin de Taiwan: el corpus de entrenamiento incluye YODAS y transcripciones de conferencias, por lo que es un escenario cercano al dominio de entrenamiento.
- Reconocimiento con mezcla de mandarin e ingles (code-switching): el conjunto ASCEND (conversaciones bilingues) muestra un 2,23x en RTX 3060 Ti y un 2,75x en M5, util para reuniones mixtas hispano-parlantes o soporte tecnico con terminologia inglesa.
- Subtitulado de reuniones corporativas (AISHELL-4, AliMeeting): acelera entre 2,3x y 2,9x la transcripcion de reuniones de mandarin, donde los segmentos son mas largos y ruidosos.
- Benchmark interno de ASR: para equipos que quieran medir la calidad de Qwen3-ASR-1.7B-zh-TW sin penalizar el tiempo de evaluacion, la cabeza permite generar transcripciones de referencia mucho mas rapido.

## Benchmarks y rendimiento

El autor publica la aceleracion sobre diez conjuntos de prueba (2.171 segmentos, dos ejecuciones). La primera cifra es la velocidad relativa frente a decodificar sin borrador; la segunda es la ganancia frente a EchoDraft optimizada para velocidad (que elige entre 32.768 tokens y adivina 10 por ronda). Las pruebas en RTX 3060 Ti usan PyTorch con CUDA Graphs en bfloat16; las de Apple M5 usan MLX con Qwen en 8 bits.

| Conjunto de prueba | RTX 3060 Ti | Sobre EchoDraft | Apple M5 | Sobre EchoDraft |
|---|---|---|---|---|
| Common Voice 19 zh-TW (mandarin de Taiwan, leido) | 2,26x | +12 % | 2,70x | +23 % |
| ML2021 (clases en mandarin de Taiwan) | 2,36x | +15 % | 3,20x | +34 % |
| Legislative Yuan (mandarin de Taiwan) | 3,86x | +37 % | 3,45x | +36 % |
| ASCEND (conversaciones mandarin-ingles) | 2,23x | +16 % | 2,75x | +33 % |
| AISHELL-1 (mandarin continental, leido) | 1,96x | +15 % | 2,20x | +27 % |
| AliMeeting (reuniones en mandarin) | 2,30x | +23 % | 2,51x | +34 % |
| AISHELL-4 (reuniones en mandarin) | 2,87x | +39 % | 2,74x | +40 % |
| LibriSpeech test-clean (ingles, leido) | 3,90x | +37 % | 4,06x | +44 % |
| LibriSpeech test-other (ingles, leido) | 3,30x | +29 % | 3,50x | +37 % |
| AMI (reuniones en ingles) | 2,43x | +19 % | 2,62x | +28 % |
| Media primeros cuatro (mandarin de Taiwan y code-switching) | 2,68x | +20 % | 3,03x | +32 % |
| Media global de los diez conjuntos | 2,75x | +24 % | 2,97x | +34 % |

Ninguna de estas grabaciones esta en los datos de entrenamiento. El autor advierte de que el bucle con CUDA Graphs no forma parte del codigo publicado y que `torch_try.py` usa PyTorch simple, por lo que es mas lento que las cifras de la tabla. Con varios segmentos decodificados en paralelo la ganancia sera menor; no se ha medido.

## Requisitos de hardware

- VRAM para la cabeza: aproximadamente 0,2 GB en float16, independiente de la longitud de la frase (los 100,7 M de parametros ocupan ~201 MB en `model.safetensors`).
- GPU recomendadas para el sistema completo: el autor usa RTX 3060 Ti (8 GB) para entrenar y evaluar en PyTorch con CUDA Graphs; Apple M5 con MLX en 8 bits.
- Compatibilidad con GPU de consumo: si, la propia RTX 3060 Ti de 8 GB ejecuta el pipeline PyTorch completo; el modelo base en 8 bits de MLX permite ejecutarlo en Apple Silicon con memoria unificada.
- Opciones de despliegue: PyTorch (CUDA) y MLX (Apple Silicon). No es compatible como `assistant_model` directo de transformers ni de vLLM. El bucle con CUDA Graphs no esta publicado; el script `torch_try.py` usa PyTorch simple.
- Latencia y throughput: velocidad relativa de 2,75x en RTX 3060 Ti y 2,97x en M5 sobre diez conjuntos (1,96x a 3,90x en RTX 3060 Ti; 2,20x a 4,06x en M5). No se publica throughput absoluto (segundos por hora de audio ni tokens por segundo).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| EchoDraft-Full (este modelo) | Cabeza de decodificacion especulativa para Qwen3-ASR-1.7B-zh-TW | 100,7 M | No disponible; ventana de verificacion de 63 tokens | 2,75x RTX 3060 Ti / 2,97x M5 | CC-BY-SA-4.0 | Hugging Face, repo GitHub |
| EchoDraft (variante anterior) | Cabeza de decodificacion especulativa | No disponible | No disponible; selecciona entre 32.768 tokens y 10 por ronda | La version actual le supera entre +24 % y +34 % | No disponible | Hugging Face |
| Modelo base Qwen3-ASR-1.7B-zh-TW sin cabeza | Modelo ASR completo | 1,7 B | No disponible | Referencia (1x) | No disponible | Hugging Face, MLX q8 |
| Modelo base Qwen3-ASR-1.7B-zh-TW-mlx-q8 | Modelo ASR en 8 bits para Apple Silicon | 1,7 B | No disponible | Debe combinarse con esta cabeza | No disponible | Hugging Face |

No se dispone de otros modelos comparables publicados (cabezas de draft para ASR open source) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de ASR: no puede transcribir por si solo; solo funciona con Qwen3-ASR-1.7B-zh-TW en precision completa o con su variante mlx-q8.
- No es un `assistant_model` directo de transformers ni de vLLM: requiere el repositorio `maxkuo-gc/echodraft-full` y el paquete `qwen3-asr-draft`.
- La salida puede diferir ligeramente si se decodifica sin borrador, porque verificar varios tokens a la vez redondea de forma distinta los valores numericos.
- El bucle con CUDA Graphs (que genera las cifras de 2,75x en RTX 3060 Ti) no esta publicado; `torch_try.py` es mas lento.
- Las ganancias se han medido segmento a segmento; con varios segmentos en paralelo la aceleracion puede reducirse (no se ha medido).
- Licencia CC-BY-SA-4.0: exige atribucion y compartir bajo la misma licencia las obras derivadas; revisar antes de uso comercial propietario.
- Sesgos y riesgo de alucinacion: no se han documentado sesgos en la informacion disponible; al tratarse de un mecanismo de decodificacion especulativa, el modelo base sigue siendo quien decide cada token, por lo que la calidad final depende de Qwen3-ASR-1.7B-zh-TW.
- Idioma: el sistema esta orientado a mandarin (de Taiwan) e ingles; el uso con otros idiomas no esta validado.
- El modelo se publico el 2026-12-30 y no tiene descargas ni likes; el soporte de la comunidad es inexistente en el momento de redactar esta ficha.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-EchoDraft-Full
- Modelo base (Qwen3-ASR-1.7B-zh-TW): https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW
- Variante previa EchoDraft: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-EchoDraft
- Variante 8 bits MLX del modelo base: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-mlx-q8
- Dataset de entrenamiento principal: https://huggingface.co/datasets/Maxkuo/Qwen3-ASR-zh-TW-EchoDraft-Full-train
- Dataset previo de EchoDraft: https://huggingface.co/datasets/Maxkuo/Qwen3-ASR-zh-TW-draft-train
- Informe tecnico y resultados (Hugging Face Space): https://huggingface.co/spaces/Maxkuo/echodraft-full
- Informe tecnico en chino: https://huggingface.co/spaces/Maxkuo/echodraft-full?lang=zh
- Repositorio de codigo: https://github.com/maxkuo-gc/echodraft-full
- Paquete Python `qwen3-asr-draft`: https://github.com/maxkuo-gc/echodraft
