# Maxkuo/Qwen3-ASR-1.7B-zh-TW-eagle3

## Resumen

Maxkuo/Qwen3-ASR-1.7B-zh-TW-eagle3 es un modelo borrador (draft model) basado en EAGLE-3 disenado para acelerar la decodificacion del modelo de reconocimiento automatico del habla Maxkuo/Qwen3-ASR-1.7B-zh-TW mediante decodificacion especulativa. No es un modelo de ASR autonomo: propone los siguientes tokens, el modelo Qwen los verifica en una sola pasada y solo se conservan las propuestas aceptadas, de modo que el modelo base sigue decidiendo cada token final.

Lo desarrolla el usuario Maxkuo y se apoya en el articulo EAGLE-3 (arXiv:2503.01840). El checkpoint contiene 71,34 millones de parametros en float16 (142.885.952 bytes en `model.safetensors`) y proyecta sobre un vocabulario reducido de 32.768 tokens, los mas frecuentes que genera Qwen. La innovacion principal respecto al EAGLE-3 original es que las tres capas del modelo Qwen que lee (2, 14 y 25) se normalizan por su raiz cuadratica media antes de concatenarse, porque las capas profundas del modelo de 1,7B tienen valores mucho mayores que las del de 0,6B.

Es relevante ahora porque la decodificacion especulativa es una de las tecnicas mas eficaces para reducir la latencia en inferencia autoregresiva sin cambiar la distribucion de salida, y este modelo demuestra que un borrador EAGLE-3 puede entrenarse en una sola RTX 4090 con datos de transcripcion del propio modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EAGLE-3 draft model (una capa decoder con self-attention causal sobre estados ocultos de las capas 2, 14 y 25 del modelo base) |
| Parametros totales | 71.344.128 (71,31 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la atencion cubre toda la secuencia, incluidos los tramos de audio) |
| Tipos de cuantizacion | no disponible (pesos en float16) |
| Idiomas soportados | zh, en |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (float16) |

## Arquitectura y entrenamiento

La estructura sigue EAGLE-3: los estados ocultos de Qwen tras las capas 2, 14 y 25 en una posicion se concatenan y se proyectan de vuelta al ancho del modelo. Una unica capa decoder con self-attention causal lee, en cada posicion, el embedding del siguiente token junto con ese estado; su atencion cubre toda la secuencia, incluidos los tramos de audio, y el borrador mantiene su propia cache de clave/valor. Cada prediccion se puntua con los embeddings de tokens del propio Qwen, limitados a los 32.768 tokens mas frecuentes, aunque la verificacion usa el vocabulario completo.

El cambio respecto al EAGLE-3 original es que, antes de concatenar las tres capas, cada una se divide por su raiz cuadratica media en float32 sin pesos aprendidos. Con entradas sin normalizar, tras la primera epoca el borrador generaba 2,91 tokens por ronda en segmentos de validacion (5 conjeturas), frente a 3,25 con normalizacion; bajar el learning rate daba 2,98. Tras 10 epocas la diferencia en los cuatro conjuntos de prueba es de 0,10 a 0,23 tokens por ronda. El `fc_norm` de EAGLE-3 en vLLM ocupa el mismo lugar pero con pesos aprendidos.

El entrenamiento uso las transcripciones propias de Qwen sobre 98.245 segmentos (122,6 horas), AdamW con learning rate 3e-4, 10 epocas, inicializacion aleatoria y una RTX 4090. Se desenrolla 5 pasos con pesos 0,9^(j-1), donde el paso j usa la posicion t+j, y las conjeturas forman una cadena unica sin arbol de borrador.

## Capacidades

- Prediccion de tokens para decodificacion especulativa sobre el modelo base Qwen3-ASR-1.7B-zh-TW.
- Generacion de cadenas de hasta 5 conjeturas por ronda, verificadas en una sola pasada por Qwen.
- Atencion causal sobre toda la secuencia, incluidos los tramos de audio, con cache de clave/valor propia.
- Puntuacion de conjeturas restringida a los 32.768 tokens mas frecuentes de Qwen.
- No realiza transcripcion por si mismo: no es un modelo de ASR autonomo.
- No soporta tool calling, function calling ni modo agente.
- No es un `assistant_model` compatible de forma directa con transformers o vLLM.

## Casos de uso

- Transcripcion de reuniones en mandarin: el borrador acelera la decodificacion del modelo base en segmentos de reunion de campo lejano, donde se miden 3,41 tokens por ronda en AliMeeting.
- Reconocimiento de habla en ingles para reuniones: en AMI se alcanzan 3,50 tokens por ronda con 5 conjeturas, lo que reduce el numero de pasadas del modelo grande.
- Servicio de ASR en produccion con baja latencia: al verificar varias conjeturas por pasada, se reduce el coste por token generado manteniendo la salida decidida por Qwen.
- Procesado por lotes de audio largo: `example.py` trocea primero los ficheros de mas de 30 segundos en piezas de habla y decodifica cada una con y sin borrador para comparar tiempos y texto.
- Evaluacion comparativa de borradores: el script incluido sirve para medir tiempo, tokens por ronda y numero de fragmentos identicos frente a la decodificacion sin borrador.
- Investigacion en decodificacion especulativa: permite reproducir el experimento de normalizacion de capas (RMS por capa antes de concatenar) sobre un modelo ASR de 1,7B entrenado en una sola RTX 4090.
- Transcripcion de mandarin de Taiwan leido: en Common Voice 19 test se obtienen 3,90 tokens por ronda sobre 300 frases.

## Benchmarks y rendimiento

Tokens escritos por ronda de Qwen con 5 conjeturas por ronda, en modo offline y sobre todos los segmentos de cada conjunto de prueba, comparados con el borrador EchoDraft en los mismos segmentos:

| Conjunto de prueba | Este modelo | EchoDraft |
|---|---|---|
| Reuniones en mandarin, campo lejano (AliMeeting, 1.101 segmentos) | 3,41 | 3,51 |
| Reunion en mandarin (AISHELL-4 test, 211 segmentos) | 3,18 | 3,39 |
| Mandarin de Taiwan, leido (Common Voice 19 test, 300 frases) | 3,90 | 3,91 |
| Reuniones en ingles (AMI, 913 frases) | 3,50 | 3,53 |

Con el modelo de 1,7B, el borrador EchoDraft predice ligeramente mejor en los cuatro conjuntos; con el modelo de 0,6B ocurre lo contrario. Un borrador EAGLE-3 entrenado igual pero con entradas sin normalizar obtuvo 3,25, 2,95, 3,80 y 3,39 tokens por ronda en estos mismos conjuntos.

## Requisitos de hardware

- VRAM estimada para el borrador: aproximadamente 0,14 GB en float16 (142.885.952 bytes de pesos), mas la cache de clave/valor que crece durante la decodificacion.
- El requisito dominante es el del modelo base Qwen3-ASR-1.7B-zh-TW, no el del borrador.
- GPU recomendadas: el entrenamiento se realizo en una RTX 4090; para inferencia el borrador cabe en cualquier GPU consumer, pero el modelo base de 1,7B condiciona la VRAM total.
- Cabe en GPU consumer: si, el borrador por si solo es muy pequeno; el conjunto borrador mas modelo base requiere capacidad para 1,7B en bfloat16 o float16.
- Opciones de despliegue: el paquete `qwen3-asr-draft` (instalable con `uv pip install --torch-backend=auto "qwen3-asr-draft[vad] @ git+https://github.com/maxkuo-gc/qwen3-asr-draft"`) y el script `example.py`. No es un `assistant_model` compatible con transformers o vLLM.
- Latencia y throughput: no se publican cifras absolutas de latencia o throughput; solo tokens por ronda (3,18 a 3,90 segun conjunto). En bfloat16 algunos fragmentos pueden diferir ligeramente de la decodificacion sin borrador; en float32 las salidas son identicas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (tokens/ronda) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B-zh-TW-eagle3 (este) | 71,34 M | no disponible | 3,18-3,90 | CC BY-SA 4.0 | Hugging Face |
| Qwen3-ASR-1.7B-zh-TW-draft (EchoDraft) | no disponible | no disponible | 3,39-3,91 | CC BY-SA 4.0 | Hugging Face |
| Qwen3-ASR-0.6B-zh-TW-eagle3 | no disponible | no disponible | no disponible | CC BY-SA 4.0 | Hugging Face |
| Qwen3-ASR-1.7B-zh-TW (modelo base) | 1,7B | no disponible | no aplica (es el modelo verificado) | Apache 2.0 (base Qwen) | Hugging Face |

## Limitaciones y advertencias

- No es un modelo de reconocimiento del habla: no puede transcribir por si solo y solo funciona con Qwen3-ASR-1.7B-zh-TW.
- No es un `assistant_model` directo para transformers ni vLLM; requiere el paquete `qwen3-asr-draft`.
- En bfloat16, algunos fragmentos pueden diferir ligeramente de la decodificacion sin borrador porque verificar varios tokens a la vez redondea de forma distinta; en float32 las salidas son identicas.
- Con el modelo de 1,7B, el borrador EchoDraft predice ligeramente mejor en los cuatro conjuntos evaluados.
- El borrador mantiene su propia cache de clave/valor que crece durante la decodificacion, lo que anade consumo de memoria.
- Las conjeturas forman una cadena unica, sin arbol de borrador.
- Licencia CC BY-SA 4.0 en los pesos, derivada de que tres de los corpus de entrenamiento son CC BY-SA 4.0; el codigo `example.py` y el paquete `qwen3-asr-draft` son Apache 2.0.
- Los idiomas cubiertos son zh y en; no hay soporte declarado para otros idiomas.
- No se publican datos de sesgos ni de tasas de alucinacion especificas del borrador; el riesgo de alucinacion recae sobre el modelo base, que decide cada token.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-eagle3
- Modelo base: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW
- Borrador EchoDraft: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-draft
- EAGLE-3 para el modelo de 0,6B: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-eagle3
- Articulo EAGLE-3: https://arxiv.org/abs/2503.01840
- Paquete qwen3-asr-draft: https://github.com/maxkuo-gc/qwen3-asr-draft
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
