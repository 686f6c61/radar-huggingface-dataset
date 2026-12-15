# harshb1/wordle-gemma-270m

## Resumen

Wordle Gemma 270M es un ajuste fino (supervised fine-tuning) del modelo google/gemma-3-270m-it, desarrollado por el usuario harshb1, especializado en jugar al Wordle siguiendo reglas estrictas. El modelo recibe como entrada el tablero de juego en forma de lista numerada de intentos con sus colores y el numero de intentos restantes, y produce primero unas notas (resumen de las pistas) y despues un intento de cinco letras. Funciona tanto en modo clasico (solo las 2.315 respuestas clasicas de NYT) como en modo NYT (cualquiera de las 12.972 palabras validas de cinco letras).

La arquitectura subyacente es la de Gemma 3 270M (transformer decoder-only de 270 millones de parametros con atencion agrupada por consultas y embeddings rotatorios), pero el repositorio publica un export slim a ONNX de 8 bits pensado para ejecutarse en el navegador mediante onnxruntime-web y WebGPU. La innovacion principal es la reduccion del vocabulario de 262.144 tokens a solo 2.441 tokens, lo que reduce el tamano del fichero a unos 120 MB y permite inferencia en cliente.

Es relevante ahora porque demuestra que un modelo de menos de 300 millones de parametros, con decodificacion restringida por trie y beam search, puede alcanzar un 99,0% de victorias en 300 partidas clasicas y un 96,7% en 300 palabras poco comunes, acercandose al solver optimo (100% y media de 3,42 intentos). Es un caso practico de como combinar SFT, decodificacion estructurada y poda de vocabulario para desplegar un modelo de lenguaje real en el navegador sin servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 270M), export ONNX con GroupQueryAttention, RotaryEmbedding y MatMulNBits |
| Parametros totales | 270 millones (modelo base); tras poda del vocabulario a 2.441 tokens, el export slim pesa 120 MB en 8 bits |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (`max_position_embeddings` = 512 en `web/config.json`) |
| Tipos de cuantizacion | 8 bits (q8) para pesos, activaciones fp32; el autor indica que q4 y fp32 tambien funcionan, pero fp16 no es viable |
| Idiomas soportados | no disponible (el modelo esta especializado en el juego Wordle en ingles; no se declaran idiomas) |
| Licencia | Gemma Terms of Use (ai.google.dev/gemma/terms) |
| Formato de pesos | ONNX (`web/onnx/model_q8.onnx` + fichero `_data`); el modelo PyTorch completo se publicara en la version final |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-3-270m-it, un transformer decoder-only de 270 millones de parametros con atencion agrupada por consultas (GQA), embeddings rotatorios (RoPE) y embeddings de entrada atados a la cabeza de salida. El export ONNX se construye con el builder de Gemma 3 de Xenova usando GroupQueryAttention, RotaryEmbedding y MatMulNBits, con entradas `input_ids`, `attention_mask`, `position_ids` y `past_key_values.{i}.key/value`, y salidas `logits` y `present.*`. El grafo tiene un vocabulario reducido a 2.441 tokens (frente a los 262.144 originales), lo que reduce el coste de la softmax y el tamano de la matriz de embeddings, que representa 168M de los 270M parametros del modelo base.

El entrenamiento fue supervised fine-tuning sobre las jugadas de un solver optimo (con apertura SALET) en ambos modos (clasico y NYT). El dataset combina tres fuentes: partidas jugadas por el solver sobre secretos de entrenamiento; tableros a los que el propio modelo llego cuando se desvio de la trayectoria optima, etiquetados con la mejor jugada del solver desde ahi; y un ejercicio de recall en el que, para cada palabra valida, se generan tableros cuyas pistas dejan solo esa palabra, etiquetados con ella. Ninguna palabra reservada para test fue secreto de una partida de entrenamiento. La decodificacion combina notas generadas de forma greedy y, tras la etiqueta `GUESS:`, un beam search de anchura 32 sobre un trie de las 12.972 palabras validas, puntuando cada haz con la log-probabilidad de las letras generadas. Ademas, se aplica una regla de notas: cuando las notas propias del modelo dejan como maximo dos palabras validas, la busqueda se restringe a esas dos.

## Capacidades

- Generacion de texto restringida al dominio de Wordle: el modelo escribe primero unas notas (letras en verde, amarillo y gris) y despues un intento de cinco letras.
- Juego de Wordle en modo clasico (2.315 respuestas) y modo NYT (12.972 palabras validas de cinco letras).
- Razonamiento multi-paso dentro de una partida: interpreta el historial de intentos con colores y el numero de intentos restantes para elegir la siguiente jugada.
- Decodificacion estructurada mediante trie y beam search (anchura 32), que garantiza que cada intento sea una palabra valida.
- Ejecucion en navegador con onnxruntime-web y WebGPU, sin servidor.
- No soporta tool calling, function calling, agentes generales, vision, audio ni capacidades multilingues mas alla del ingles del juego.
- No dispone de tokenizador publicado: `wordle.json` contiene las piezas de prompt ya tokenizadas y la pagina las concatena.

## Casos de uso

- Demo interactiva en navegador: el export ONNX de 120 MB se carga con onnxruntime-web y WebGPU y permite jugar partidas completas de Wordle en cliente, sin backend ni coste de inferencia en servidor.
- Evaluacion de decodificacion estructurada: sirve como banco de pruebas para medir el impacto de trie decoding, beam search y reglas heuristicas sobre un modelo pequeno, comparando generacion libre (85,3% de victorias en clasico) frente a decodificacion restringida (98,7%).
- Investigacion sobre poda de vocabulario: el caso muestra como reducir un vocabulario de 262.144 a 2.441 tokens mantiene el rendimiento en una tarea cerrada y reduce el modelo a 120 MB, util para estudiar tecnicas de compresion de embeddings.
- Ensenanza de tecnicas de SFT y RL-free: el dataset de entrenamiento (partidas del solver, tableros desviados y ejercicios de recall) es un ejemplo reproducible de como ensenar a un modelo pequeno a nombrar todas las palabras validas, incluidas las reservadas para test.
- Prototipado de agentes de juego con reglas estrictas: el modelo puede integrarse en un entorno que penalice intentos fuera de la lista de palabras validas, sirviendo como baseline para comparar con solvers clasicos o modelos mayores.
- Analisis de robustez en palabras poco comunes: el modo NYT y el conjunto de 300 palabras poco comunes permiten estudiar el comportamiento del modelo cuando la distribucion de secretos se aleja de las respuestas clasicas.

## Benchmarks y rendimiento

Resultados publicados por el autor bajo reglas estrictas (un intento fuera de la lista de palabras validas pierde la partida). Los conjuntos de evaluacion son 300 respuestas clasicas reservadas y 300 palabras validas poco comunes reservadas, seleccionadas segun la probabilidad de que NYT las elija. El autor advierte que estos conjuntos se usaron para elegir el modelo y que el ejercicio de recall hace que midan parcialmente palabras practicadas; los splits de test intactos se reservan para el modelo final.

| Jugador | Clasico: victorias [IC 95%] | Media de intentos (victorias) | Poco comun: victorias [IC 95%] | Media de intentos (victorias) |
|---|---|---|---|---|
| Solver optimo | 100% | 3,42 | no disponible | no disponible |
| Este modelo, solo (generacion libre) | 85,3% [81,3; 89,3] | 3,60 | 64,0% [58,7; 69,3] | 4,23 |
| Este modelo + trie, beam 32 | 98,7% [97,3; 99,7] | 3,61 | 96,3% [94,0; 98,3] | 4,31 |
| Fichero de navegador (slim, 8 bits) + trie, beam 32 + regla de notas | 99,0% [97,7; 100,0] | 3,56 | 96,7% [94,7; 98,7] | 4,21 |

Versiones anteriores sobre las mismas 300 respuestas clasicas: version 2 (2026-11-24) gano 245 partidas (81,7%) como fichero de navegador con trie; version 1 (2026-11-23, sin notas) gano 213 (71%) con el modelo completo y trie. El solver optimo en modo NYT necesita 4,52 intentos de media en palabras poco comunes.

## Requisitos de hardware

- VRAM estimada para inferencia: el export slim de 8 bits ocupa 120 MB en disco; en memoria ronda los 120-150 MB con activaciones fp32. El modelo PyTorch completo de 270 millones de parametros en fp32 requiere aproximadamente 1,1 GB de VRAM (unos 540 MB en bf16/fp16, aunque el autor advierte que fp16 no es viable por desbordamiento de activaciones).
- GPU recomendadas: el modelo es lo bastante pequeno para ejecutarse en cualquier GPU consumer, incluida una RTX 3060 o superior, y tambien en iGPU con WebGPU. Para el export de navegador basta un navegador con WebGPU habilitado.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna; el caso de uso principal es ejecucion en navegador con WebGPU.
- Opciones de despliegue: onnxruntime-web (navegador, WebGPU), onnxruntime (escritorio/servidor), y el modelo PyTorch completo con transformers cuando se publique. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Advertencia de precision: Gemma alcanza estados ocultos de hasta ~104.000, por encima del maximo de fp16 (65.504); con activaciones fp16 en GPU el modelo repite una palabra. Usar activaciones fp32 (q8, q4 o fp32).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Wordle | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wordle Gemma 270M (este) | 270M (base) | 512 | 99,0% clasico / 96,7% poco comun con trie, beam 32 y regla de notas | Gemma Terms of Use | ONNX en HF; PyTorch pendiente |
| Solver optimo (referencia) | no aplica | no aplica | 100% clasico, 3,42 intentos de media | no disponible | no disponible |
| google/gemma-3-270m-it (base) | 270M | no disponible en esta ficha | no disponible | Gemma Terms of Use | Hugging Face |
| Version 2 de este modelo | 270M (base) | 512 | 81,7% clasico con trie | Gemma Terms of Use | no disponible |

No se dispone de comparativas con otros modelos ajustados para Wordle en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo en desarrollo (version 3, 2026-12-06); el modelo PyTorch completo aun no esta publicado en el repositorio.
- Los conjuntos de evaluacion (300 clasicas y 300 poco comunes) se usaron para seleccionar el modelo y contienen palabras practicadas durante el ejercicio de recall, por lo que los resultados son algo optimistas; los splits de test intactos se reservan para la version final.
- El modelo solo puede escribir tokens vistos en las respuestas de entrenamiento (2.441 tokens); fuera del dominio de Wordle su utilidad es nula.
- No hay tokenizador: el prompt debe construirse con las piezas pre-tokenizadas de `wordle.json`.
- fp16 no funciona en GPU por desbordamiento de activaciones; es obligatorio usar activaciones fp32.
- La generacion libre sin trie ni regla de notas cae al 85,3% en clasico y al 64,0% en poco comun; el rendimiento depende criticamente de la decodificacion estructurada.
- Licencia Gemma Terms of Use: revisar las restricciones de uso comercial y las clausulas de uso prohibido antes de desplegar en produccion.
- No se declaran idiomas soportados ni sesgos conocidos en la informacion disponible.
- Riesgo de alucinacion fuera del dominio del juego: el modelo no esta alineado para conversacion general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/harshb1/wordle-gemma-270m
- Demo en navegador (Space): https://huggingface.co/spaces/harshb1/wordle-lm
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Documentacion de onnxruntime-web: https://onnxruntime.ai/docs/tutorials/web/
- Builder de Gemma 3 de Xenova: https://gist.github.com/xenova/a219dbf3c7da7edd5dbb05f92410d7bd
