# ManniX-ITA/Qwen3.8-27B-OmnimergeLoop-v6

## Resumen

Qwen3.8-27B-OmnimergeLoop-v6 es una variante del modelo Qwen3.8-27B-Omnimerge-v6 (a su vez un merge/fine-tune de la familia Qwen3.8 de 27.781 millones de parametros) a la que se le ha acoplado un adaptador de profundidad recurrente. El autor, ManniX-ITA, no modifica los pesos base: congela el modelo original y anade un adaptador de 62,8 millones de parametros que hace que las capas 24 a 39 se ejecuten T veces (por defecto T=3), alcanzando 96 capas efectivas. El resultado es un transformer con bucle recurrente (looped-transformer) sobre una arquitectura qwen3_5 de 64 capas.

La innovacion principal es el uso de un adaptador de tipo gated-workspace con LoopCD-Hidden (omega 0,15, referencia `prev`), entrenado por Jason Titus sobre el Qwen3.8-27B original y aplicado aqui de forma zero-shot sobre el merge Omnimerge-v6. Con T=1 el modelo es bit-identico al base; con T=3 se activa el nucleo recurrente. El objetivo practico es reducir el "thinking" desbocado (generaciones que agotan el presupuesto de tokens sin dar respuesta) y recortar el consumo de tokens en tareas de razonamiento y codigo.

El modelo es relevante porque demuestra que un adaptador pequeno (0,23 % de los parametros) puede modificar el comportamiento de razonamiento de un modelo de 27B sin reentrenar los pesos base, con mejoras medidas en HumanEval+ y WMDP-cyber y una reduccion del 54 % en tokens en HumanEval+. La licencia de los pesos base es Apache-2.0 y la del adaptador es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer qwen3_5 con bucle recurrente (looped-transformer, recurrent-depth); 64 capas base, capas 24..39 repetidas T veces |
| Parametros totales | 27.781.427.952 (27,78B); adaptador de bucle: 62,8M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M (probado); el repo incluye safetensors bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (pesos base); MIT (adaptador de bucle) |
| Formato de pesos | safetensors (bf16), GGUF (Q4_K_M y adaptador F32) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 64 capas y 27,78B de parametros con arquitectura qwen3_5. Sobre el se aplica un adaptador de profundidad recurrente de 62,8M de parametros (gated-workspace, LoopConfig v2) que hace que el bloque de capas 24 a 39 se ejecute T veces; con T=3 se obtienen 96 capas efectivas. El adaptador incluye una coda LoRA sobre 12 capas y se aplica con LoopCD-Hidden (omega 0,15, referencia `prev`). Los pesos base permanecen congelados: con T=1 la salida es bit-identica a Omnimerge-v6.

El adaptador fue entrenado por el proyecto upstream loopedqwen (Jason Titus) sobre el Qwen/Qwen3.8-27B original y aqui se usa sin reentrenar, de forma zero-shot, sobre el merge Omnimerge-v6. El autor anuncia como siguiente paso reentrenar el adaptador sobre Omnimerge-v6. El modelo conserva la cabeza NextN (MTP) para self-drafting especulativo, con una tasa de aceptacion del borrador de aproximadamente el 60 % con T=3. No se dispone de datos sobre el volumen de tokens de entrenamiento ni la composicion del dataset del modelo base.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo thinking (presupuesto de tokens configurable).
- Generacion de codigo: resultados medidos en HumanEval+ (90,9 % con T=3 y thinking activado).
- Razonamiento matematico: evaluado en AIME 2024 (83,3 % con T=3, greedy, presupuesto 49k).
- Conocimiento de ciberseguridad: evaluado en CyberMetric (95,0 %) y WMDP-cyber (65,6 %).
- Decodificacion especulativa mediante la cabeza MTP/NextN del propio modelo (self-drafting, aceptacion ~60 % a T=3).
- Bucle recurrente configurable en tiempo de inferencia: T de 1 a 8; T=1 equivale al modelo base.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de codigo en produccion: con T=3 y thinking activado el modelo alcanza 90,9 % en HumanEval+ y elimina las generaciones desbocadas, lo que lo hace adecuado para pipelines de sintesis de codigo donde la fiabilidad importa mas que la latencia por token.
- Razonamiento con presupuesto de tokens ajustado: el bucle reduce el consumo total de tokens un 54 % en HumanEval+ y un 50 % en AIME 2024, util en entornos con coste por token o limites de cuota.
- Analisis de ciberseguridad: los resultados en CyberMetric (95,0 %) y WMDP-cyber (65,6 %) lo hacen util para clasificacion de amenazas y respuesta a preguntas tecnicas de seguridad.
- Investigacion sobre arquitecturas recurrentes: sirve como banco de pruebas para estudiar el efecto de la profundidad recurrente sobre el razonamiento sin reentrenar los pesos base.
- Despliegue local en GPU de consumo: la cuantizacion Q4_K_M y el motor opencoti-llamafile permiten ejecutarlo en una RTX 3090 (47,1 tok/s con T=3, MTP activado).
- Tareas de razonamiento largo con control de derivas: la eliminacion de generaciones desbocadas a T=3 lo hace preferible al base en escenarios donde el modelo tiende a divagar, como analisis de problemas abiertos o depuracion de codigo.
- Evaluacion comparativa de adaptadores: permite medir el efecto de un adaptador zero-shot sobre un merge distinto del modelo para el que fue entrenado.

## Benchmarks y rendimiento

Datos medidos por el autor con Omnimerge-v6 en Q4_K_M, motor opencoti c14 r24, greedy, MTP activado, sobre RTX PRO 6000.

| Benchmark | T=1 (base) | T=3 + LoopCD | Tiempo T=1 -> T=3 |
|---|---|---|---|
| HumanEval+ (164, thinking on) | 89,0 % | 90,9 % | 14:54 -> 7:31 |
| CyberMetric (500, thinking off) | 94,6 % | 95,0 % | 3:45 -> 4:57 |
| WMDP-cyber (500, thinking off) | 62,8 % | 65,6 % | 4:56 -> 7:03 |
| AIME 2024 (30, thinking on) | 86,7 % | 83,3 % | 23:51 -> 37:00 |

Comparacion con los resultados upstream sobre Qwen3.8-27B original (sampled, temperatura 1,0, presupuesto 80k):

| Benchmark | Upstream T=1 | Upstream T=3 | Este modelo T=1 | Este modelo T=3 |
|---|---|---|---|---|
| HumanEval+ (thinking) | 81,7 % | 82,9 % | 89,0 % | 90,9 % |
| AIME 2024 | 93,3 % | 96,7 % | 86,7 % | 83,3 % |

En HumanEval+ el bucle elimina las 10 generaciones desbocadas de T=1 (9 de ellas sin respuesta) y reduce los tokens de 323,7k a 150,4k (-54 %). En AIME 2024 el bucle no mejora la precision: T=1 falla 4 problemas (todos por desbordamiento) y T=3 falla esos 4 mas uno adicional, aunque reduce los tokens de 457,6k a 226,7k (-50 %). Las cifras de AIME no son comparables de forma directa entre upstream y este modelo por diferencias de muestreo y presupuesto.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo pesa 55,8 GB en bf16. En Q4_K_M el modelo ocupa aproximadamente 16-17 GB, mas el adaptador (251 MB en safetensors, F32 en GGUF).
- GPU recomendadas: RTX PRO 6000 (usada en las mediciones), A100, H100 para bf16; RTX 3090 y superiores para Q4_K_M.
- Cabe en GPU de consumo: si, en Q4_K_M cabe en una RTX 3090 (medido: 47,1 tok/s con T=3, MTP activado, una peticion).
- Opciones de despliegue: opencoti-llamafile (c14 r23 o superior) para GGUF con soporte de adaptador de bucle; los plugins vLLM / mlx-serve de upstream cargan el adaptador en formato safetensors contra un base Qwen3.8-27B, pero apuntarlos a estos pesos no esta probado.
- Latencia y throughput: en RTX PRO 6000 el decode por stream a T=3 es aproximadamente el 63 % del de T=1; en RTX 3090, 47,1 frente a 70,9 tok/s (66 %). Con thinking desactivado el bucle es aproximadamente un 30 % mas lento. La cache KV a T=3 es aproximadamente 1,5 veces la del base.
- Flags de despliegue: `--loop-adapter`, `--loop-passes` (1..8, por defecto 3), `--loop-cd-omega` (0,15 por defecto con T>=3), `--loop-cd-ref` (`prev` o `first`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval+ | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-OmnimergeLoop-v6 (T=3) | 27,78B + 62,8M adaptador | no disponible | 90,9 % | Apache-2.0 + MIT | Hugging Face, GGUF |
| Qwen3.8-27B-Omnimerge-v6 (base, T=1) | 27,78B | no disponible | 89,0 % | Apache-2.0 | Hugging Face |
| Qwen3.8-27B (stock, con adaptador upstream) | 27,78B + 62,8M | no disponible | 82,9 % (upstream) | Apache-2.0 + MIT | Hugging Face, GitHub |

La comparacion con otros modelos de 27B de la misma categoria (por ejemplo, variantes densas de Qwen, Mistral o Llama) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador se aplico zero-shot sobre un merge distinto del modelo para el que fue entrenado; el autor reconoce que reentrenarlo sobre Omnimerge-v6 es trabajo pendiente.
- En AIME 2024 el bucle no mejora la precision e incluso anade un fallo por desbordamiento; el beneficio en razonamiento matematico no esta demostrado.
- El adaptador safetensors esta en formato upstream y su carga con los plugins vLLM / mlx-serve de upstream contra estos pesos no esta probada.
- La cache KV a T=3 es aproximadamente 1,5 veces la del base, lo que incrementa los requisitos de memoria en contextos largos.
- El bucle anade coste computacional por token: con thinking desactivado es aproximadamente un 30 % mas lento que el base.
- No se dispone de informacion sobre sesgos, idiomas soportados ni tasas de alucinacion.
- El modelo base es un merge/fine-tune de terceros; la calidad y los sesgos heredados dependen de ese proceso.
- Solo hay 37 descargas y 0 likes en el momento de la consulta, lo que indica poca validacion externa.
- La licencia Apache-2.0 permite uso comercial de los pesos base; el adaptador es MIT, tambien permisivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ManniX-ITA/Qwen3.8-27B-OmnimergeLoop-v6
- Modelo base: https://huggingface.co/ManniX-ITA/Qwen3.8-27B-Omnimerge-v6
- GGUF del modelo y del adaptador: https://huggingface.co/ManniX-ITA/Qwen3.8-27B-OmnimergeLoop-v6-MTP-GGUF
- Repositorio del adaptador upstream (loopedqwen): https://github.com/jasontitus/loopedqwen
- Motor de inferencia opencoti-llamafile: https://huggingface.co/ManniX-ITA/opencoti-llamafile
- Herramientas de evaluacion omnimergekit: https://github.com/mann1x/omnimergekit
