# diffbot/Inkling-2-Mini-DFlash2-DGX-Spark

## Resumen

Inkling-2-Mini-DFlash2-DGX-Spark es una receta de servicio (serving recipe) publicada por Diffbot para ejecutar el modelo base thinkingmachines/Inkling-2-Mini en un unico NVIDIA DGX Spark (GB10, 128 GB de memoria unificada). No se trata de un modelo nuevo entrenado desde cero, sino de un paquete que combina el checkpoint original sin modificar, parches de kernel para SGLang montados en el arranque y un modelo borrador de decodificacion especulativa propio llamado t5a, afinado especificamente para coding agentico y prompts de codigo largos.

El objetivo es acelerar la inferencia del modelo base en hardware de escritorio con memoria unificada, un escenario relevante para desarrolladores que quieren servir agentes de codigo en local sin depender de GPUs de centro de datos. Segun la model card, la receta logra 1,83x de velocidad frente a SGLang estandar y 2,23x frente a vLLM estandar en una replay de 96 peticiones de coding agentico con un usuario, manteniendo una divergencia KL de 0,00639 nats respecto a la implementacion de referencia en transformers.

El modelo base Inkling-2-Mini pertenece a Thinking Machines y se distribuye con expertos cuantizados en NVFP4/MXFP8 (no existe release en BF16). El repositorio de esta receta ocupa 1,5 GB y se publica bajo licencia Apache 2.0. La informacion disponible no detalla la arquitectura interna del modelo base ni su numero de parametros, por lo que esos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible para el modelo base (checkpoint con expertos NVFP4/MXFP8; receta de servicio sobre SGLang con decodificacion especulativa DFlash2) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | Probada hasta 35K tokens en prefill y 32K en decodificacion de un solo flujo (limite maximo no disponible) |
| Tipos de cuantizacion | Checkpoint base en NVFP4 / MXFP8 (expertos); no existe release en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 1,5 GB; incluye el modelo borrador t5a) |

## Arquitectura y entrenamiento

La ficha corresponde a una receta de despliegue, no a un entrenamiento completo. El componente entrenado es t5a, un modelo borrador (draft model) de decodificacion especulativa basado en DFlash2, afinado por Diffbot sobre el modelo base para el dominio de coding agentico y codigo largo. El modelo objetivo (Inkling-2-Mini) se sirve sin modificar sus pesos; los parches afectan a los kernels de SGLang y a los lotes de verificacion. La decodificacion especulativa funciona proponiendo tokens con t5a y verificandolos contra el modelo objetivo, de modo que la salida final la determina el modelo grande.

El checkpoint base se distribuye con expertos cuantizados en NVFP4/MXFP8 y la referencia de calidad se obtiene ejecutandolo en transformers, que descomprime los expertos y calcula con activaciones BF16. La receta se midio sobre 18 arranques de servidor en un unico DGX Spark (GB10) el 2 de diciembre de 2026, con prompts de codigo de un corpus abierto y temperatura 0. No se detalla el volumen de datos de entrenamiento de t5a ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento orientado a codigo, con esfuerzo de razonamiento por defecto del modelo base.
- Coding agentico multi-turno: la replay eval1 reutiliza la cache de prefijo turno a turno, como en un bucle de agente real.
- Soporte de tool calling: la replay incluye definiciones de herramientas y deltas de llamada a herramientas.
- Contexto largo: prefill y decodificacion probados con prompts de 32K a 35K tokens.
- Decodificacion especulativa con el borrador t5a, verificada token a token por el modelo objetivo.
- Servicio sobre SGLang con imagen fijada por digest y parches de kernel propios.
- Capacidades multilingues, de vision o de audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes de codigo en local sobre un unico DGX Spark: la receta esta optimizada para sesiones multi-turno con tool definitions, reutilizando la cache de prefijo entre turnos como en un bucle de agente real.
- Revision y explicacion de codigo largo: con 5.827 tokens/s de prefill a 35K tokens, se pueden procesar ficheros o repositorios extensos y pedir explicaciones paso a paso con baja latencia de primer token.
- Asistentes de programacion interactivos para un solo desarrollador: 82,3 tokens/s de decodificacion mediana por flujo a un usuario permiten respuestas fluidas en un entorno de escritorio.
- Servicio compartido para un equipo pequeno: con cuatro usuarios concurrentes la receta mantiene 31,1 tokens/s por flujo y reduce el tiempo total de la replay a 449,0 s frente a 804,7 s de SGLang estandar.
- Pipelines de CI/CD con generacion de parches o tests: la velocidad de prefill en prompts largos y el soporte de tool calling facilitan integrar el modelo en automatizaciones que analizan diffs y ejecutan acciones.
- Evaluacion comparativa de motores de inferencia: la model card documenta metodologia de medicion (KL, top-1, replay, prefill) reutilizable para comparar SGLang, vLLM y variantes con decodificacion especulativa.
- Prototipado de agentes con contexto largo en hardware de sobremesa: 128 GB de memoria unificada permiten mantener el modelo y el borrador residentes sin GPUs de centro de datos.

## Benchmarks y rendimiento

Calidad frente a la referencia en transformers (menor KL es mejor):

| Metrica | vLLM estandar | SGLang estandar | Esta receta |
|---|---:|---:|---:|
| Divergencia KL a la referencia, nats | 0,00600 | 0,00626 | 0,00639 |
| Acuerdo top-1 con la referencia | 97,37% | 97,54% | 97,43% |

Velocidad en coding agentico (eval1, 96 peticiones, temperatura 0):

| Metrica | vLLM estandar | SGLang estandar | Esta receta | vs vLLM | vs SGLang |
|---|---:|---:|---:|---:|---:|
| Tiempo total, 1 usuario (s) | 1161,8 | 952,5 | 521,5 | 2,23x | 1,83x |
| Tiempo total, 4 usuarios (s) | 963,3 | 804,7 | 449,0 | 2,15x | 1,79x |
| Decodificacion por flujo, mediana, 1 usuario (tokens/s) | 54,7 | 59,1 | 82,3 | 1,50x | 1,39x |
| Decodificacion por flujo, mediana, 4 usuarios (tokens/s) | 14,3 | 21,3 | 31,1 | 2,17x | 1,46x |
| Tiempo al primer token, mediana, 1 usuario (s) | 2,36 | 1,95 | 1,31 | 1,80x | 1,49x |
| Tiempo al primer token, mediana, 4 usuarios (s) | 4,13 | 2,91 | 2,55 | 1,62x | 1,14x |

Contexto largo:

| Metrica | vLLM estandar | SGLang estandar | Esta receta | vs vLLM | vs SGLang |
|---|---:|---:|---:|---:|---:|
| Prefill nuevo, prompt de 2K (tokens/s) | 862 | 2128 | 3391 | 3,93x | 1,59x |
| Prefill nuevo, prompt de 35K (tokens/s) | 2381 | 3205 | 5827 | 2,45x | 1,82x |
| Decodificacion, 1 flujo, contexto 2K (tokens/s) | 57,3 | 54,4 | 101,0 | 1,76x | 1,86x |
| Decodificacion, 1 flujo, contexto 32K, mediana (tokens/s) | 53,8 | 53,4 | 70,9 | 1,32x | 1,33x |
| Decodificacion, 4 flujos a 16K, agregado (tokens/s) | 113,7 | 109,4 | 164,3 | 1,45x | 1,50x |

Nota: los motores no emiten el mismo numero de tokens (17.536/17.144 en vLLM, 16.537/16.656 en SGLang, 16.873/18.125 en la receta), por lo que los ratios no estan normalizados por longitud de salida. La tabla de contexto largo se midio en la release 1.0 y no se repitio para la 1.1.

## Requisitos de hardware

- Hardware de referencia: un unico NVIDIA DGX Spark (GB10) con 128 GB de memoria unificada; el modelo y el borrador residen en esa memoria.
- VRAM estimada: no disponible de forma desagregada; el checkpoint base usa expertos NVFP4/MXFP8 y el repo de la receta ocupa 1,5 GB.
- GPUs recomendadas: DGX Spark (GB10) es el objetivo validado. No se documenta compatibilidad con A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no confirmado; el perfil de memoria unificada de 128 GB es especifico del GB10.
- Despliegue: SGLang con imagen fijada por digest y parches de kernel montados al arrancar; se compara contra SGLang y vLLM estandar. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 1,31 s de tiempo al primer token (mediana, 1 usuario), 82,3 tokens/s de decodificacion por flujo a 1 usuario, 3.391 tokens/s de prefill a 2K y 5.827 tokens/s a 35K.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la informacion proporcionada. La comparacion disponible es entre motores de servicio del mismo modelo base:

| Aspecto | vLLM estandar | SGLang estandar | Esta receta |
|---|---|---|---|
| Modelo servido | Inkling-2-Mini | Inkling-2-Mini | Inkling-2-Mini + borrador t5a |
| Decodificacion especulativa | No | No | Si (DFlash2) |
| Tiempo total eval1, 1 usuario (s) | 1161,8 | 952,5 | 521,5 |
| Prefill a 35K (tokens/s) | 2381 | 3205 | 5827 |
| KL a la referencia (nats) | 0,00600 | 0,00626 | 0,00639 |
| Licencia | No disponible | No disponible | Apache 2.0 |

## Limitaciones y advertencias

- Las salidas no son identicas bit a bit a las de SGLang estandar: los kernels y los lotes de verificacion difieren en detalle de coma flotante, por lo que el texto greedy puede divergir entre motores.
- La KL de la receta (0,00639 nats) es ligeramente superior a la de ambos motores estandar; el acuerdo top-1 (97,43%) queda por debajo de SGLang (97,54%).
- Los ratios de velocidad no estan normalizados por numero de tokens de salida, ya que cada motor emite una cantidad distinta.
- La tabla de contexto largo corresponde a la release 1.0 y no se repitio para la 1.1; ademas, una de las cuatro ejecuciones con 4 usuarios de la 1.1 se excluyo por desviacion (543,6 s frente a 453,0-460,2 s).
- Las filas de mediana de tiempo al primer token mezclan generacion y primer token cuando la llamada a herramienta llega en un solo bloque; deben leerse como indicativas.
- El checkpoint base no tiene release en BF16, de modo que la calidad de referencia implica descompresion de expertos y calculo en BF16 en transformers.
- No se detallan sesgos, idiomas soportados ni limite maximo de contexto del modelo base.
- La validacion se limita a un DGX Spark; el rendimiento en otras GPUs no esta documentado.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones de la imagen SGLang y de los parches de kernel deben verificarse por separado.

## Enlaces

- Repositorio Hugging Face de la receta: https://huggingface.co/diffbot/Inkling-2-Mini-DFlash2-DGX-Spark
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Referencia del checkpoint: thinkingmachines/Inkling-2-Mini @1fb4134b (mencionada en la model card)
- SGLang: no se proporciona enlace en la informacion disponible
- vLLM: no se proporciona enlace en la informacion disponible
- Paper o blog de DFlash2: no disponible
- Demo: no disponible
