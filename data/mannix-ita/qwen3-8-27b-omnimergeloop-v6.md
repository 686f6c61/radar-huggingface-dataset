# ManniX-ITA/Qwen3.8-27B-OmnimergeLoop-v6

## Resumen

Qwen3.8-27B-OmnimergeLoop-v6 es un modelo derivado de ManniX-ITA/Qwen3.8-27B-Omnimerge-v6 (a su vez una variante de la familia Qwen3.8) al que se le acopla un adaptador de profundidad recurrente. El adaptador, denominado loop adapter, es un modulo de 62,8 millones de parametros entrenado por Jason Titus (proyecto loopedqwen v3.1) que hace que las capas 24 a 39 se ejecuten T veces, de modo que con T=3 el modelo opera con 96 capas efectivas. Los pesos base permanecen congelados e inalterados: con T=1 la salida es bit a bit identica a Omnimerge-v6.

El modelo resuelve un problema concreto de los transformers grandes en tareas de razonamiento: el "pensamiento desbocado" (generaciones que agotan el limite de tokens sin dar respuesta). Segun las primeras mediciones del autor en HumanEval+, el bucle elimina las 10 generaciones desbocadas observadas en T=1 y reduce el consumo total de tokens un 54 % (de 323,7k a 150,4k), a costa de un mayor coste por pasada (aproximadamente el 63 % del throughput de T=1 en una RTX PRO 6000).

La relevancia actual es doble: por un lado, demuestra que se puede aumentar la profundidad efectiva de un modelo sin reentrenar los pesos base, solo con un adaptador pequeno; por otro, incluye soporte de decodificacion especulativa MTP (Multi-Token Prediction) con una tasa de aceptacion de borradores de aproximadamente el 60 % en T=3. La licencia del modelo base es Apache-2.0 y la del adaptador es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptador de profundidad recurrente (looped-transformer, gated-workspace); 64 capas base, bucle en capas 24..39 |
| Parametros totales | 27.781.427.952 (27,78 mil millones) |
| Parametros activos | No aplica (no es MoE); el adaptador de bucle anade 62,8 M de parametros |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (usada en las evaluaciones); GGUF F32 para el adaptador de bucle |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (modelo base); MIT (adaptador de bucle) |
| Formato de pesos | safetensors (bf16) para el modelo base; GGUF para el adaptador y para el motor de inferencia |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 64 capas y 27,78 mil millones de parametros, derivado de la familia Qwen3.8. Sobre el se aplica un adaptador de profundidad recurrente de tipo gated-workspace con 62,8 millones de parametros: las capas 24 a 39 se ejecutan T veces (T configurable de 1 a 8, por defecto 3), con un mecanismo LoopCD-Hidden (omega 0,15, referencia `prev`) que combina las pasadas. El adaptador incluye ademas un LoRA coda sobre 12 capas. Los pesos base estan congelados y no se modifican; el adaptador se entreno originalmente sobre el modelo stock Qwen/Qwen3.8-27B y aqui se aplica sin cambios sobre Omnimerge-v6, que comparte arquitectura.

El entrenamiento del adaptador fue realizado por Jason Titus (upstream loopedqwen v3.1, checkpoint 200). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica principal es la profundidad recurrente aplicada en tiempo de inferencia: aumenta las capas efectivas sin reentrenar el modelo base, y con T=1 reproduce exactamente el comportamiento del modelo original. El modelo conserva la cabeza NextN de prediccion multi-token (MTP), que el motor de inferencia usa para autogenerar borradores especulativos.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de pensamiento (thinking) activable; las etiquetas think se usan en las evaluaciones con thinking on.
- Generacion de codigo: evaluado en HumanEval+ con un 90,9 % en T=3.
- Razonamiento matematico: evaluacion en AIME 2024 en curso en el momento de publicar la model card.
- Conocimiento de ciberseguridad: evaluado en CyberMetric (95,0 %) y WMDP-cyber (65,6 %) en T=3.
- Soporte de decodificacion especulativa MTP: el motor autogenera borradores desde la cabeza NextN del propio modelo, con una aceptacion de aproximadamente el 60 % en T=3.
- Ajuste del numero de pasadas del bucle en tiempo de inferencia (T de 1 a 8), lo que permite intercambiar coste computacional por calidad.
- Capacidades multilingues: no disponibles.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de codigo en produccion: con T=3 el modelo alcanza un 90,9 % en HumanEval+ y elimina las generaciones que agotan el limite de tokens, lo que reduce el coste de reintentos y la latencia en pipelines de generacion de codigo.
- Razonamiento con thinking acotado: en tareas donde el modelo base tiende a divagar, el bucle reduce el consumo de tokens entre un 7 % y un 28 % en los problemas que no se desbocan, lo que abarata la inferencia en produccion.
- Analisis de ciberseguridad: los resultados en CyberMetric (95,0 %) y WMDP-cyber (65,6 %) lo hacen adecuado para clasificacion de conocimiento tecnico de seguridad y respuesta a preguntas especializadas.
- Despliegue en GPU de consumo: con cuantizacion Q4_K_M y el motor opencoti llamafile, el modelo corre en una RTX 3090 a 47,1 tok/s en T=3 (frente a 70,9 tok/s en T=1), lo que permite prototipado local de asistentes de codigo.
- Evaluacion de arquitecturas de profundidad recurrente: sirve como banco de pruebas para investigar el equilibrio entre pasadas del bucle (T), calidad y coste, ya que T es configurable en tiempo de carga sin reentrenar.
- Servicio de inferencia con decodificacion especulativa: la cabeza MTP integrada permite acelerar la generacion en servidores con vLLM o motores compatibles, con una aceptacion de borradores de aproximadamente el 60 %.
- Atencion al cliente tecnica: no hay datos de contexto ni de idiomas que permitan confirmar su idoneidad para conversaciones multi-turno largas.

## Benchmarks y rendimiento

Resultados publicados por el autor. Configuracion: Omnimerge-v6 Q4_K_M, motor opencoti c14 r24, decodificacion greedy, RTX PRO 6000, MTP activado.

| Benchmark | T=1 (v6) | T=3 + LoopCD | Tiempo T=1 -> T=3 |
|---|---|---|---|
| HumanEval+ (164, thinking on) | 89,0 % | 90,9 % | 14:54 -> 7:31 |
| CyberMetric (500, thinking off) | 94,6 % | 95,0 % | 3:45 -> 4:57 |
| WMDP-cyber (500, thinking off) | 62,8 % | 65,6 % | 4:56 -> 7:03 |
| AIME 2024 (30, thinking on) | en ejecucion | en ejecucion | no disponible |

Metricas adicionales en HumanEval+: en T=1 hubo 10 generaciones desbocadas (9 alcanzaron el limite de 16k tokens sin respuesta); en T=3 no hubo ninguna (la mas larga fue de 3,4k tokens). El consumo total de tokens paso de 323,7k a 150,4k (-54 %). La velocidad por flujo en T=3 es aproximadamente el 63 % de T=1 en RTX PRO 6000, y en RTX 3090 (Q4_K_M, una peticion, MTP activado) 47,1 frente a 70,9 tok/s (66 %). Con thinking desactivado, el bucle es aproximadamente un 30 % mas lento.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo safetensors en bf16 ocupa 55,8 GB. Con cuantizacion Q4_K_M el peso se reduce considerablemente, pero no se publica la cifra exacta.
- GPU recomendadas: RTX PRO 6000 (usada en las evaluaciones del autor) y RTX 3090 (probada en Q4_K_M con MTP). Para bf16 completo se requiere una GPU con al menos 56 GB de VRAM (A100 80 GB, H100).
- GPU de consumo: si, en RTX 3090 con Q4_K_M; se desconoce el comportamiento en GPUs con menos VRAM.
- Opciones de despliegue: motor opencoti llamafile (c14 r23 o superior; build probada `components/engine/2612041620001/`, Linux `-bare.llamafile` y Windows `.exe`); para el adaptador en safetensors, los plugins de vLLM y mlx-serve del proyecto upstream loopedqwen (sin probar con estos pesos).
- Cache KV: en T=3 es aproximadamente 1,5 veces la del modelo base.
- Latencia y throughput: 47,1 tok/s en RTX 3090 con Q4_K_M, una peticion y MTP activado (T=3); en RTX PRO 6000 la velocidad por flujo en T=3 es aproximadamente el 63 % de T=1. Con thinking desactivado, aproximadamente un 30 % mas lento que T=1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval+ | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-OmnimergeLoop-v6 (T=3) | 27,78 mil M + 62,8 M adaptador | no disponible | 90,9 % | Apache-2.0 + MIT | Hugging Face (safetensors y GGUF) |
| Qwen3.8-27B-Omnimerge-v6 (T=1) | 27,78 mil M | no disponible | 89,0 % | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.8-27B | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de otros modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a las variantes del propio modelo.

## Limitaciones y advertencias

- El adaptador de bucle se entreno sobre Qwen/Qwen3.8-27B stock y se aplica sin reentrenar sobre Omnimerge-v6; el autor indica que el siguiente paso es reentrenarlo sobre Omnimerge-v6, por lo que el rendimiento actual puede no ser el optimo.
- La carga del adaptador en safetensors mediante los plugins de vLLM y mlx-serve del proyecto upstream no ha sido probada con estos pesos.
- El bucle anade coste computacional: con thinking desactivado es aproximadamente un 30 % mas lento, y la cache KV en T=3 es aproximadamente 1,5 veces la del modelo base.
- El modelo solo se ha evaluado con cuantizacion Q4_K_M y en dos GPUs concretas; no hay datos de otras configuraciones.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto, por lo que no se pueden evaluar esos riesgos para produccion.
- No se han publicado resultados de AIME 2024 en el momento de la model card.
- La licencia Apache-2.0 del modelo base permite uso comercial; el adaptador tiene licencia MIT. Debe conservarse el aviso de licencia del adaptador (`LICENSE-loop-adapter`).
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ManniX-ITA/Qwen3.8-27B-OmnimergeLoop-v6
- Modelo base: https://huggingface.co/ManniX-ITA/Qwen3.8-27B-Omnimerge-v6
- GGUF del modelo: https://huggingface.co/ManniX-ITA/Qwen3.8-27B-OmnimergeLoop-v6-MTP-GGUF
- Motor de inferencia opencoti llamafile: https://huggingface.co/ManniX-ITA/opencoti-llamafile
- Proyecto upstream del adaptador (loopedqwen): https://github.com/jasontitus/loopedqwen
- Herramientas de evaluacion (omnimergekit): https://github.com/mann1x/omnimergekit
