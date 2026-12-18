# Maxkuo/Qwen3-ASR-0.6B-zh-TW-draft

## Resumen

Qwen3-ASR-0.6B-zh-TW-draft es un modelo borrador (draft model) de 21 millones de parámetros diseñado para acelerar la decodificación del modelo de reconocimiento automático del habla Maxkuo/Qwen3-ASR-0.6B-zh-TW mediante decodificación especulativa. No es un modelo de ASR autónomo: no puede transcribir por sí solo y funciona únicamente emparejado con el modelo Qwen3-ASR-0.6B-zh-TW (en versión de precisión completa o en su variante MLX de 8 bits). Su función es proponer el siguiente token, que el modelo Qwen verifica en una sola pasada; solo se conservan las propuestas que Qwen acepta, de modo que Qwen sigue decidiendo cada token final.

El modelo está desarrollado por el usuario Maxkuo y se publica bajo licencia CC BY-SA 4.0. Su relevancia radica en que consigue aceleraciones de decodificación de 1,9 a 2,5 veces en GPU NVIDIA y de aproximadamente 1,6 a 1,9 veces en Apple Silicon sin degradar la tasa de error (WER/CER prácticamente idénticos). Los mismos pesos funcionan tanto en PyTorch como en MLX, lo que facilita su uso en entornos con GPU NVIDIA y en Macs con Apple Silicon.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Bloque único: atención a los estados de audio de Qwen con RoPE de Qwen, seguida de una capa feed-forward; sin self-attention y sin caché entre rondas |
| Parámetros totales | 21.008.640 (21,0 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | float16 (pesos publicados); compatible con Qwen3-ASR en bfloat16 y con la versión MLX 8-bit del modelo base |
| Idiomas soportados | zh, en |
| Licencia | cc-by-sa-4.0 (el modelo base Qwen3-ASR se distribuye bajo Apache 2.0) |
| Formato de pesos | safetensors (model.safetensors, 42.215.288 bytes, SHA-256 1828817f105d2b036ee325c2f506656fcc0decb345dd3199fbe327cc2fa2855b) |

## Arquitectura y entrenamiento

El modelo borrador consta de un único bloque que atiende a los estados ocultos de audio del modelo Qwen, utilizando el mismo embedding rotacional (RoPE) de Qwen, seguido de una capa feed-forward. No tiene self-attention, por lo que no mantiene caché entre rondas de decodificación. En cada paso recibe: el estado oculto final de Qwen en la posición aceptada (tras la normalización final), las salidas de las capas 7, 14 y 21, el token que Qwen acaba de elegir y los estados ocultos de Qwen en las posiciones de audio del prompt (tomados en `hidden_states[27]`, donde entran en la última capa). Predice un token cada vez y puntúa únicamente los 32.768 tokens más frecuentes de sus transcripciones de entrenamiento (que cubren el 99,94 % de las mismas), usando la matriz de embeddings de Qwen.

La innovación clave fue leer los estados de audio dentro de Qwen en lugar de la salida del encoder de audio que Qwen recibe como entrada: tras las mismas 3 épocas de entrenamiento, los tokens por ronda con 5 conjeturas subieron de 2,24 a 2,86 en un conjunto de prueba de reuniones. Los datos de entrenamiento provienen de transcripciones en mandarín e inglés; no se especifica el número total de tokens ni la composición completa del dataset, ni si se empleó RLHF o DPO (no disponible).

## Capacidades

- Predicción especulativa de tokens para acelerar la decodificación de Qwen3-ASR-0.6B-zh-TW.
- Funciona con el modelo base en precisión completa (bfloat16 en GPU) y con la versión MLX 8-bit en Apple Silicon.
- Los mismos pesos se ejecutan en PyTorch y en MLX.
- Soporta listas de términos en el system prompt sin degradación apreciable (variación menor de 0,1 tokens por ronda).
- Idiomas: mandarín (incluido mandarín de Taiwán) e inglés.
- No realiza reconocimiento de voz por sí solo; no es un `assistant_model` directo para transformers ni vLLM.
- No dispone de tool calling, capacidades de agente ni modo de razonamiento (no aplica a un modelo borrador de ASR).

## Casos de uso

- Transcripción de reuniones en tiempo casi real: el modelo acelera la decodificación de segmentos de audio de unos 3,5 segundos (cortados en fronteras de habla), logrando 2,15x en AliMeeting y 2,12x en AISHELL-4 test en una RTX 3060 Ti, lo que reduce la latencia en pipelines de transcripción de reuniones.
- Servicio de ASR en producción con GPU consumer: al caber el par completo (Qwen3-ASR-0.6B + borrador de 21 M) en una RTX 3060 Ti, permite desplegar transcripción en mandarín e inglés con menor coste de cómputo por segmento.
- Transcripción en Mac con Apple Silicon: con la versión MLX 8-bit de Qwen y el borrador se obtienen aceleraciones de 1,59x a 1,92x en un M5, adecuado para aplicaciones locales de dictado o subtitulado.
- Procesamiento por lotes de archivos de audio: la reducción del tiempo de decodificación (1,73x a 2,03x incluyendo encoder y prompt en GPU) disminuye el tiempo total de transcripción de grandes volúmenes de grabaciones.
- Evaluación y benchmarking de ASR: el repositorio incluye `qwen3-asr-draft try`, que decodifica un archivo con y sin borrador e imprime tiempo, tokens por ronda y número de fragmentos idénticos, útil para validar aceleraciones en datos propios.
- Integración en bucles de decodificación personalizados: el punto de entrada `decode_chunk` del repositorio permite incorporar la decodificación especulativa en pipelines propios de transcripción.
- Subtitulado de contenido en mandarín de Taiwán: el modelo muestra su mejor rendimiento en Common Voice 19 test (3,61 tokens por ronda con 5 conjeturas y 2,52x de aceleración en GPU), adecuado para contenido leído en mandarín taiwanés.

## Benchmarks y rendimiento

Tokens medios que Qwen avanza por ronda (incluido el que siempre genera él mismo; sin borrador el valor es 1):

| Audio | 1 conjetura | 2 conjeturas | 3 conjeturas | 5 conjeturas |
|---|---|---|---|---|
| Reuniones en mandarín, campo lejano (AliMeeting, 1.101 segmentos) | 1,74 | 2,29 | 2,68 | 3,10 |
| Reunión en mandarín (AISHELL-4 test, 211 segmentos) | 1,73 | 2,24 | 2,54 | 2,90 |
| Mandarín de Taiwán, leído (Common Voice 19 test, 300 frases) | 1,80 | 2,41 | 2,94 | 3,61 |
| Reuniones en inglés (AMI, 913 frases) | 1,72 | 2,29 | 2,64 | 3,11 |

Aceleración en tiempo de decodificación (50 segmentos por conjunto, un segmento cada vez):

| Conjunto | NVIDIA RTX 3060 Ti, bfloat16, 5 conjeturas | Apple M5, MLX 8-bit Qwen, 3 conjeturas |
|---|---|---|
| AliMeeting | 2,15x | 1,76x |
| AISHELL-4 test | 2,12x | 1,65x |
| Common Voice 19 test | 2,52x | 1,92x |
| AMI | 1,91x | 1,59x (2 conjeturas) |

Incluyendo encoder de audio y prompt: 1,73x a 2,03x en GPU. Tasa de error sin cambios: WER de 25,47 % sin borrador y 25,38 % con borrador (5 conjeturas) en las 913 frases de AMI; CER de 4,89 % y 4,85 % en las 300 frases de Common Voice. En un segmento de reunión de 13,8 segundos en MLX: 0,27 s de decodificación sin borrador y 0,12 s con borrador, 3,33 tokens por ronda y texto idéntico.

## Requisitos de hardware

- VRAM estimada: el borrador ocupa unos 42 MB en float16; el requisito dominante es el del modelo base Qwen3-ASR-0.6B (no disponible el desglose exacto de VRAM del par completo en la información proporcionada).
- GPU recomendadas: RTX 3060 Ti (mediciones publicadas en bfloat16); cualquier GPU NVIDIA con soporte de bfloat16 debería servir, aunque no hay datos para A100, H100 ni RTX 4090.
- Apple Silicon: probado en Apple M5 con la versión MLX 8-bit del modelo base.
- Cabe en GPU consumer: sí, el par completo se ha ejecutado en una RTX 3060 Ti.
- Opciones de despliegue: script propio del repositorio `maxkuo-gc/qwen3-asr-draft` (PyTorch en GPU NVIDIA y MLX en Apple Silicon). No es compatible como `assistant_model` directo con transformers ni con vLLM.
- Latencia y throughput: en un segmento de 13,8 s en M5, 0,12 s de decodificación con borrador frente a 0,27 s sin él; 3,33 tokens por ronda con 3 conjeturas.

## Comparativa con modelos similares

No se han identificado en la información proporcionada modelos borrador comparables para decodificación especulativa de ASR. Como referencia del modelo base al que acompaña:

| Modelo | Parámetros | Función | Licencia |
|---|---|---|---|
| Qwen3-ASR-0.6B-zh-TW-draft (este modelo) | 21,0 M | Borrador para decodificación especulativa | CC BY-SA 4.0 |
| Maxkuo/Qwen3-ASR-0.6B-zh-TW | No disponible | Modelo ASR completo (base) | Apache 2.0 (según LICENSE-APACHE-2.0 del repo) |
| Maxkuo/Qwen3-ASR-0.6B-zh-TW-mlx-q8 | No disponible | Versión MLX 8-bit del modelo base | No disponible |

## Limitaciones y advertencias

- No es un modelo de reconocimiento de voz: no puede transcribir por sí solo y solo funciona con Qwen3-ASR-0.6B-zh-TW (precisión completa o MLX 8-bit).
- No es un `assistant_model` directo para transformers ni vLLM; requiere el bucle de decodificación del repositorio del autor.
- El texto puede diferir ligeramente respecto a la decodificación sin borrador: leer varios tokens a la vez redondea de forma distinta en bfloat16/float16, por lo que opciones casi empatadas (por ejemplo, 呃 y 嗯, o una coma y un signo de interrogación) pueden intercambiarse. En GPU, entre el 72 % y el 100 % de los segmentos fueron idénticos; en Mac, el 94 % (el dato queda truncado en la model card).
- Los resultados de Common Voice 19 test son los más favorables porque el corpus de prueba comparte origen con parte de los datos de entrenamiento (aunque con hablantes distintos y sin frases solapadas).
- Las cifras de aceleración en Mac se midieron con carga adicional en el sistema, por lo que están infravaloradas.
- Idiomas limitados a zh y en; no hay datos de rendimiento en otros idiomas.
- Licencia CC BY-SA 4.0: obliga a compartir bajo la misma licencia las obras derivadas y exige atribución; revisar implicaciones para uso comercial en productos derivados.
- El modelo borrador no añade sesgos propios apreciables, pero hereda los del modelo base Qwen3-ASR (no documentados en la información disponible).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-draft
- Modelo base: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW
- Versión MLX 8-bit del modelo base: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-mlx-q8
- Repositorio de entrenamiento y pruebas: https://github.com/maxkuo-gc/qwen3-asr-draft
