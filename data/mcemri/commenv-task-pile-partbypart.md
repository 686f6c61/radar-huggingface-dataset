# mcemri/commenv-task-pile-partbypart

## Resumen

`mcemri/commenv-task-pile-partbypart` es un checkpoint de investigación derivado de `Qwen/Qwen3-4B` (4.000 millones de parámetros, licencia Apache-2.0) que ha sido ajustado mediante aprendizaje por refuerzo (GRPO) para resolver tareas de razonamiento multi-salto sobre un corpus de 108 párrafos de Wikipedia. El modelo actúa como un único agente que lee el montón de párrafos «por partes»: cada llamada muestra un tercio del montón (36 párrafos) junto con las notas acumuladas del propio agente (máximo 96 tokens), y en seis llamadas el agente cubre todo el material y emite la respuesta final. La tarea subyacente combina preguntas de HotpotQA y MuSiQue, donde solo 2-4 párrafos son relevantes y el resto son distractores.

El interés de este checkpoint es experimental: sirve como control frente a `mcemri/commenv-task-pile`, que entrena tres copias del mismo modelo como equipo sobre los mismos montones. La pregunta de investigación es si una tarea larga requiere varios agentes o basta un agente que haga varias llamadas. El modelo fue entrenado durante 30 pasos con 32 preguntas y 8 «plays» por paso, con recompensa únicamente sobre la respuesta final y propagada a las seis llamadas de cada play.

Los resultados publicados muestran una mejora de +3,1 puntos (intervalo de confianza del 95 %: 0,1 a 6,2) sobre el modelo base sin entrenar en el escenario de seis llamadas (44,5 % frente a 41,4 % de acierto sobre 800 preguntas reservadas), y supera al equipo de tres agentes entrenado en los mismos montones (34,1 %) en 10,4 puntos, usando 6 llamadas y 33.000 tokens frente a ~12 llamadas y 82.000 tokens del equipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B, modelo base `Qwen/Qwen3-4B`) |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens por llamada (límite indicado en la model card) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (la model card no declara idiomas; hereda los del modelo base Qwen3-4B) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (carpeta `export/global_step_30/policy`, 8,8 GB) y checkpoint del entrenador `ckpt/global_step_30` (22,5 GB, pesos + estado del optimizador) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-4B`, un transformer decoder-only de 4.000 millones de parámetros con ventana de contexto de 8.192 tokens en el escenario de entrenamiento. Sobre esa base se aplica un ajuste fino con aprendizaje por refuerzo usando GRPO (Group Relative Policy Optimization), durante 30 pasos, con 32 preguntas y 8 plays por paso. La recompensa es binaria y se asigna únicamente a la respuesta final, pero se propaga a las seis llamadas de cada play, de modo que las llamadas intermedias de lectura y toma de notas también reciben señal de entrenamiento.

La tarea de entrenamiento es un protocolo de lectura por partes: el montón completo contiene 108 párrafos de Wikipedia (procedentes de HotpotQA y MuSiQue) y supera los 8.192 tokens de una sola llamada. En cada una de las seis llamadas se muestran 36 párrafos (un tercio del montón) más las notas acumuladas del agente (hasta 96 tokens). Seis llamadas muestran cada tercio dos veces, y la última llamada debe emitir la respuesta. El autor señala que una primera ejecución (`mcemri/commenv-task-pile-partbypart-try1`) tuvo un fallo por el que la recompensa solo alcanzaba el 7 % de los tokens de las llamadas de escritura de notas; esta segunda ejecución corrige ese problema y obtiene 40,2 % → 44,5 % en seis llamadas (+4,2 puntos, IC 95 %: 1,5 a 7,1).

## Capacidades

- Generación de texto y razonamiento multi-salto sobre documentos largos divididos en fragmentos.
- Lectura iterativa por partes: mantiene notas propias (hasta 96 tokens) entre llamadas para no perder información entre fragmentos.
- Toma de notas y síntesis de evidencia a lo largo de seis llamadas consecutivas.
- Responder preguntas de HotpotQA y MuSiQue (preguntas multi-salto con párrafos distractores).
- Respuestas concisas: el modelo entrenado emite la respuesta final en aproximadamente 11 tokens, frente a 70-140 tokens del modelo sin entrenar.
- Soporte de tool calling / function calling: no disponible (no documentado en la model card).
- Soporte de agentes y razonamiento multi-paso: sí, es el núcleo del entrenamiento (protocolo de agente único con seis llamadas).
- Capacidades multilingües: no disponible (no documentado).
- Capacidades especiales: no se documentan modo thinking, visión ni audio; el checkpoint es específico para la tarea de lectura por partes.

## Casos de uso

- Evaluación de investigación sobre agentes únicos frente a equipos multi-agente: el checkpoint sirve como control reproducible para medir si un agente con varias llamadas iguala o supera a un equipo de tres agentes en tareas de lectura larga, con 800 preguntas reservadas y resultados publicados.
- Razonamiento sobre documentos que exceden la ventana de contexto: el protocolo de lectura por partes permite responder preguntas sobre un corpus de 108 párrafos aunque supere los 8.192 tokens por llamada, mostrando un tercio del material en cada paso.
- Preguntas multi-salto sobre Wikipedia: el modelo está entrenado específicamente con preguntas de HotpotQA y MuSiQue, donde 2-4 párrafos relevantes están mezclados con distractores de otras preguntas.
- Línea base para ablaciones de protocolo: el autor compara seis llamadas (44,5 %), tres llamadas (37,5 %), una llamada con el montón completo (32,0 %) y una llamada con la parte que cabe (25,0 %), lo que permite estudiar el efecto del número de llamadas y del reparto de contexto.
- Estudio de eficiencia en tokens: el modelo usa 6 llamadas y 33.000 tokens por pregunta frente a ~12 llamadas y 82.000 tokens del equipo de tres agentes, útil para analizar coste computacional de protocolos de agente.
- Reproducción de experimentos de RL con GRPO: el repositorio incluye el checkpoint del entrenador (`ckpt/global_step_30`, 22,5 GB con pesos y estado del optimizador) y el código en `https://github.com/mert-cemri/mas_research` (carpeta `marl`), lo que permite continuar el entrenamiento o repetir el experimento.
- Análisis de degradación fuera de distribución: el checkpoint documenta que en una sola llamada con el montón completo cae 11,0 puntos respecto al modelo sin entrenar, lo que lo hace útil para estudiar cómo el ajuste por refuerzo especializa al modelo en el protocolo de entrenamiento.

## Benchmarks y rendimiento

Resultados sobre 800 preguntas reservadas (400 HotpotQA, 400 MuSiQue), porcentaje de respuestas correctas:

| Uso del modelo | Sin entrenar | Este modelo | Diferencia (IC 95 %) |
|---|---|---|---|
| Un agente, por partes, 6 llamadas (protocolo de entrenamiento) | 41,4 % | 44,5 % | +3,1 puntos (0,1 a 6,2) |
| Un agente, por partes, 3 llamadas | 35,5 % | 37,5 % | +2,0 puntos (-0,9 a 4,9) |
| Un agente, una llamada, montón completo (límite mayor que en entrenamiento) | 43,0 % | 32,0 % | -11,0 puntos (-14,2 a -7,8) |
| Un agente, una llamada, la parte que cabe | 30,1 % | 25,0 % | -5,1 puntos (-7,9 a -2,4) |
| Un equipo de tres agentes | 29,6 % | 31,4 % | +1,8 puntos (-0,7 a 4,3) |

Comparación adicional publicada por el autor:

| Comparación | Resultado |
|---|---|
| Equipo de tres agentes entrenado en estos montones (media de dos semillas) frente a este agente en 6 llamadas | 34,1 % frente a 44,5 %; diferencia de 10,4 puntos (IC 95 %: 7,8 a 13,0) |
| Coste del equipo de tres agentes | ~12 llamadas y 82.000 tokens por pregunta |
| Coste de este agente | 6 llamadas y 33.000 tokens por pregunta |
| Longitud de la respuesta final | ~11 tokens (el modelo sin entrenar: 70-140 tokens) |
| Primera ejecución (`commenv-task-pile-partbypart-try1`) frente a esta | 40,2 % frente a 44,5 % en 6 llamadas; +4,2 puntos (IC 95 %: 1,5 a 7,1) |

Los intervalos de confianza se obtuvieron remuestreando las 800 preguntas 10.000 veces. El autor advierte de que se trata de una única ejecución con una única semilla.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en safetensors ocupa 8,8 GB, por lo que en precisión nativa (bf16/fp16) se necesita aproximadamente 9-10 GB de VRAM para los pesos, más el espacio de la caché KV para 8.192 tokens de contexto.
- GPU recomendadas: no hay recomendaciones publicadas por el autor. Por tamaño, caben en GPUs de 16-24 GB (por ejemplo, RTX 4090, RTX A5000, L4) en bf16; en GPUs de 8 GB sería necesario cuantizar.
- ¿Cabe en GPU de consumo? Sí, en bf16 cabe en GPUs de consumo de 16 GB o más; en GPUs de 8 GB haría falta cuantización (no documentada por el autor).
- Opciones de despliegue: el autor solo documenta carga con `transformers` (`AutoModelForCausalLM` y `AutoTokenizer` con `subfolder="export/global_step_30/policy"`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El único dato de coste publicado es el número de llamadas y tokens por pregunta (6 llamadas y 33.000 tokens).
- Checkpoint de entrenamiento: `ckpt/global_step_30` ocupa 22,5 GB (pesos y estado del optimizador) y solo es necesario para continuar el entrenamiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mcemri/commenv-task-pile-partbypart` (este) | 4.000 M | 8.192 tokens por llamada; protocolo de 6 llamadas | 44,5 % en 6 llamadas (800 preguntas) | Apache-2.0 | Hugging Face, safetensors |
| `mcemri/commenv-task-pile` (equipo de tres agentes) | 3 × 4.000 M | mismo protocolo | 34,1 % (media de dos semillas) | no disponible en la información proporcionada | Hugging Face |
| `mcemri/commenv-task-pile-partbypart-try1` (primera ejecución) | 4.000 M | mismo protocolo | 40,2 % en 6 llamadas | Apache-2.0 (según la model card de este modelo) | Hugging Face |
| `Qwen/Qwen3-4B` (base sin entrenar) | 4.000 M | 8.192 tokens por llamada en este protocolo | 41,4 % en 6 llamadas; 43,0 % en una llamada con el montón completo | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Es un checkpoint de investigación, no un producto: el autor lo describe explícitamente como «research checkpoints, not a product».
- Entrenado con una sola semilla y una sola ejecución; el propio autor advierte de que las diferencias entre ejecuciones pueden ser del mismo orden que las mejoras medidas.
- Degradación fuera del protocolo de entrenamiento: en una sola llamada con el montón completo cae 11,0 puntos respecto al modelo sin entrenar (32,0 % frente a 43,0 %), y en una sola llamada con la parte que cabe cae 5,1 puntos (25,0 % frente a 30,1 %). El modelo está especializado en el esquema de seis llamadas.
- El protocolo de lectura por partes requiere orquestación externa: el sistema debe mostrar un tercio del montón en cada llamada y mantener las notas del agente (máximo 96 tokens).
- La recompensa se basa únicamente en la exactitud de la respuesta final; no hay datos publicados sobre calibración, sesgos ni tasas de alucinación.
- Idiomas soportados no documentados; el entrenamiento se realizó sobre preguntas de HotpotQA y MuSiQue, que son en inglés.
- No se documentan cuantizaciones ni soporte de tool calling, agentes genéricos, visión o audio.
- El repositorio ocupa 33,0 GB en total, de los cuales 22,5 GB corresponden al checkpoint del entrenador, innecesario para inferencia.
- El archivo `trainer_state.pt` no está incluido en el checkpoint del entrenador.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base Qwen3-4B también es Apache-2.0, por lo que no hay restricciones adicionales conocidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mcemri/commenv-task-pile-partbypart
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Control multi-agente: https://huggingface.co/mcemri/commenv-task-pile
- Primera ejecución del entrenamiento: https://huggingface.co/mcemri/commenv-task-pile-partbypart-try1
- Código, archivos de resultados y conversaciones puntuadas: https://github.com/mert-cemri/mas_research (carpeta `marl`)
