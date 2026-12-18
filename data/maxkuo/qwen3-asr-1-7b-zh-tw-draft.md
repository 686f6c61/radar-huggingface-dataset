# Maxkuo/Qwen3-ASR-1.7B-zh-TW-draft

## Resumen
`Maxkuo/Qwen3-ASR-1.7B-zh-TW-draft` es un modelo borrador (*draft model*) de 71,3 millones de parametros disenado para acelerar la decodificacion de `Maxkuo/Qwen3-ASR-1.7B-zh-TW`, un modelo de reconocimiento automatico del habla (ASR) afinado para mandarin de Taiwan. No es un modelo de ASR por si mismo: no puede transcribir audio de forma autonoma y solo funciona emparejado con el modelo Qwen3-ASR-1.7B-zh-TW (en version de precision completa o en su variante MLX de 8 bits).

Su funcion es la decodificacion especulativa: el borrador propone el siguiente token y el modelo Qwen verifica las propuestas en una sola pasada, conservando unicamente aquellas con las que coincide. El modelo Qwen sigue decidiendo cada token final. Con esta tecnica se consiguen aceleraciones de 2,2 a 3,3 veces en GPU NVIDIA y de 1,6 a 1,9 veces en Apple Silicon, con diferencias en la tasa de error dentro del margen de redondeo numerico.

Es relevante porque permite reducir la latencia de transcripcion en produccion sin cambiar el modelo principal ni degradar la calidad del texto, y porque los mismos pesos funcionan tanto en PyTorch como en MLX. El proyecto lo publica el usuario Maxkuo bajo licencia CC BY-SA 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bloque unico: atencion a los estados de audio de Qwen con RoPE de Qwen, seguido de una capa feed-forward; sin self-attention ni cache entre rondas |
| Parametros totales | 71.344.384 (71,3 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el borrador no mantiene cache; depende del contexto del modelo Qwen base) |
| Tipos de cuantizacion | float16 en los pesos publicados; el modelo Qwen base tiene variante MLX 8-bit |
| Idiomas soportados | zh (mandarin, incluido mandarin de Taiwan), en |
| Licencia | CC BY-SA 4.0 (incluye LICENSE-APACHE-2.0 del Qwen3-ASR original) |
| Formato de pesos | safetensors (model.safetensors, float16, 142.886.784 bytes) |
| Modelo base | Maxkuo/Qwen3-ASR-1.7B-zh-TW |
| Libreria | pytorch (tambien ejecutable en MLX) |
| Pipeline | automatic-speech-recognition (como componente auxiliar) |

## Arquitectura y entrenamiento
El borrador es un modelo auxiliar de un solo bloque. Tras cada token aceptado por Qwen, recibe: el estado oculto final de Qwen en esa posicion (despues de la normalizacion final), las salidas de las capas 7, 14 y 21, el token que Qwen acaba de elegir y los estados ocultos de Qwen en las posiciones de audio del prompt, tomados donde entran en la ultima capa (`hidden_states[27]`). Con esa informacion aplica atencion a los estados de audio usando el RoPE de Qwen y una capa feed-forward. No tiene self-attention, por lo que no conserva cache entre rondas.

Predice un token cada vez y puntua solo los 32.768 tokens mas frecuentes de sus transcripciones de entrenamiento (que cubren el 99,94 % de las ocurrencias), reutilizando la matriz de embeddings de Qwen. La innovacion clave descrita por el autor es leer los estados de audio dentro de Qwen (en la entrada de la ultima capa) en lugar de la salida del codificador de audio: en el modelo de 0,6B, tras las mismas 3 epocas, los tokens por ronda con 5 conjeturas subieron de 2,24 a 2,86 en un conjunto de prueba de reuniones. No se detallan el numero total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades
- Prediccion especulativa de tokens para acelerar la decodificacion del modelo Qwen3-ASR-1.7B-zh-TW.
- Funciona con el modelo Qwen en precision completa (PyTorch) y con su variante MLX de 8 bits.
- Los mismos pesos se ejecutan en PyTorch (GPU NVIDIA) y en MLX (Apple Silicon).
- Soporta listas de terminos en el prompt de sistema (1-3 palabras presentes en la transcripcion y 2-6 ausentes) con un impacto inferior a 0,1 en los tokens por ronda.
- No realiza transcripcion autonoma, no tiene tool calling, no soporta agentes ni razonamiento multi-paso, y no ofrece capacidades de vision ni audio por si mismo.

## Casos de uso
- Transcripcion de reuniones en tiempo casi real: el borrador acelera la decodificacion entre 2,2 y 2,7 veces en GPU, lo que reduce la latencia por segmento (mediana de unos 3,5 s) en sistemas de transcripcion de reuniones en mandarin.
- Servicio de ASR en produccion con GPU NVIDIA: integrar el borrador en el bucle de decodificacion de Qwen3-ASR-1.7B-zh-TW para aumentar el throughput por tarjeta sin reentrenar el modelo principal.
- Transcripcion en Apple Silicon: usar la variante MLX 8-bit de Qwen junto con el borrador (3 conjeturas) para obtener aceleraciones de 1,6 a 1,9 veces en Mac con chip M5.
- Subtitulado y transcripcion de contenido en mandarin de Taiwan: el borrador mantiene la tasa de error dentro del margen de redondeo (CER de 3,17 % sin borrador frente a 3,31 % con borrador en Common Voice 19).
- Evaluacion comparativa de tecnicas de decodificacion especulativa: el repositorio incluye `decode_chunk` y un script `try` que decodifica un audio dos veces (con y sin borrador) e imprime tiempos, tokens por ronda y numero de fragmentos identicos.
- Integracion en pipelines propios de decodificacion: el autor indica que se puede partir de `decode_chunk` en el repositorio para incorporar el borrador a un bucle de decodificacion personalizado.

## Benchmarks y rendimiento
Tokens medios que Qwen avanza por ronda (incluido el token que siempre genera el mismo); sin borrador el valor es 1.

| Audio | 1 conjetura | 2 conjeturas | 3 conjeturas | 5 conjeturas |
|---|---|---|---|---|
| Reuniones en mandarin, campo lejano (AliMeeting, 1.101 segmentos) | 1,77 | 2,38 | 2,81 | 3,33 |
| Reunion en mandarin (AISHELL-4 test, 211 segmentos) | 1,75 | 2,33 | 2,71 | 3,20 |
| Mandarin de Taiwan, leido (Common Voice 19 test, 300 frases) | 1,82 | 2,51 | 3,09 | 3,89 |
| Reuniones en ingles (AMI, 913 frases) | 1,77 | 2,40 | 2,83 | 3,42 |

Aceleracion en tiempo de decodificacion (50 segmentos por conjunto, un segmento cada vez):

| Conjunto | NVIDIA RTX 3060 Ti, bfloat16, 5 conjeturas | Apple M5, MLX 8-bit Qwen, 3 conjeturas |
|---|---|---|
| AliMeeting | 2,37x (7 conjeturas: 2,48x) | 1,73x (2 conjeturas) |
| AISHELL-4 test | 2,67x (7 conjeturas: 2,71x) | 1,79x |
| Common Voice 19 test | 2,81x (7 conjeturas: 3,28x) | 1,90x |
| AMI | 2,22x (7 conjeturas: 2,25x) | 1,60x (2 conjeturas) |

Incluyendo el codificador de audio y el prompt: 1,93-2,45x en GPU con 5 conjeturas y 1,35-1,51x en Mac. Tasa de error: WER de 23,68 % sin borrador y 23,75 % con borrador en las 913 frases de AMI; CER de 3,17 % y 3,31 % en las 300 frases de Common Voice. Los segmentos identicos fueron del 86-98 % en GPU y del 96-100 % en Mac.

## Requisitos de hardware
- VRAM del borrador: 71,3 M de parametros en float16 ocupan aproximadamente 143 MB, mas la matriz de embeddings de Qwen reutilizada (32.768 tokens) y los estados ocultos que se le pasan.
- GPU recomendadas: el autor reporta pruebas en NVIDIA RTX 3060 Ti (bfloat16) y Apple M5 (MLX 8-bit). No se publican datos para A100, H100 ni otras GPU.
- Cabe en GPU de consumo: si, el borrador es muy pequeno; el requisito dominante es la memoria del modelo Qwen3-ASR-1.7B-zh-TW.
- Opciones de despliegue: el autor indica explicitamente que no es un `assistant_model` directo para transformers ni vLLM; se usa mediante el repositorio `maxkuo-gc/qwen3-asr-draft` (PyTorch en NVIDIA, MLX en Apple Silicon).
- Latencia y throughput: aceleracion de 2,2-3,3x en GPU y 1,6-1,9x en Apple Silicon en tiempo de decodificacion; 1,93-2,45x y 1,35-1,51x respectivamente incluyendo codificador y prompt.

## Comparativa con modelos similares
No se dispone de modelos comparables publicados en la informacion proporcionada. El borrador es especifico de Qwen3-ASR-1.7B-zh-TW y no es intercambiable con otros modelos draft genericos de decodificacion especulativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Maxkuo/Qwen3-ASR-1.7B-zh-TW-draft | 71,3 M | no disponible | 2,2-3,3x en GPU; 1,6-1,9x en Apple Silicon | CC BY-SA 4.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- No es un modelo de ASR: no puede transcribir por si solo y solo funciona con Qwen3-ASR-1.7B-zh-TW (precision completa o MLX 8-bit).
- No es un `assistant_model` directo para transformers ni vLLM; requiere el repositorio del autor.
- El texto puede diferir ligeramente: leer varios tokens a la vez redondea bfloat16 o float16 de forma distinta, por lo que opciones casi empatadas (como 呃 y 嗯, o una coma y un signo de interrogacion) pueden intercambiarse; entre el 2 % y el 14 % de los segmentos no fueron identicos en GPU.
- La ganancia depende de la configuracion: los numeros son para un segmento cada vez con un decodificador simple.
- La fila de Common Voice 19 es la mas favorable porque parte de su corpus se uso en entrenamiento (otros hablantes; ninguna de las 300 frases de prueba aparece en los datos de entrenamiento).
- Licencia CC BY-SA 4.0: impone atribucion y compartir igual, lo que condiciona el uso comercial y la distribucion de derivados.
- Sesgos conocidos y riesgos de alucinacion del modelo Qwen subyacente: no disponible en la informacion proporcionada.
- Cobertura limitada a zh y en; no se documentan otros idiomas.

## Enlaces
- Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-draft
- Modelo base: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW
- Version MLX 8-bit: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-mlx-q8
- Repositorio de entrenamiento y pruebas: https://github.com/maxkuo-gc/qwen3-asr-draft
