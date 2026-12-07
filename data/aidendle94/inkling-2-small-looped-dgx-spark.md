# aidendle94/Inkling-2-Small-Looped-DGX-Spark

## Resumen

Inkling-2-Small-Looped es un adaptador de profundidad recurrente (recurrent depth) que se aplica sobre el modelo base thinkingmachines/Inkling-2-Small, un transformer MoE de 594.000 millones de parametros. El adaptador, de solo 95,6 MB (23,90 millones de parametros entrenables en FP32, un 0,004% del backbone), se engancha a un bloque central de 12 capas fisicas (L30-L41) y lo ejecuta dos veces en tiempo de inferencia (T=2), de modo que el modelo efectivo pasa de 48 a 60 capas de computo sin modificar un solo peso congelado del modelo base. Lo publica el usuario aidendle94 como preview de investigacion experimental.

El problema que aborda es el coste de escalar profundidad en inferencia: en lugar de entrenar un modelo mas grande, se reutiliza computo sobre capas ya existentes con un adaptador minimo. La propuesta incluye un stack de servicio pre-fragmentado para 4 nodos NVIDIA DGX Spark (GB10, 4x128 GB de memoria unificada) con SGLang, decodificacion especulativa con un drafter MTP de 5 capas plegado en carga (0,00 ms) y una cabeza de confianza calibrada, con la promesa de cero crecimiento de la cache KV.

Es relevante ahora porque demuestra un flujo completo de entrenamiento e inferencia a coste muy bajo (unos 48,50 USD en total) sobre hardware de escritorio de gama alta, con una mejora medible de la NLL de validacion (-13,66%) y paridad exacta con el modelo base en T=1. Se trata, no obstante, de un artefacto experimental con evaluaciones downstream incompletas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con adaptador de profundidad recurrente (loop sobre bloque Core de 12 capas, T=2); base de 48 capas fisicas en 8 bloques AttnRes de 6 capas |
| Parametros totales | 594.000 millones (backbone base); adaptador de 23,90 millones entrenables (95,6 MB) |
| Parametros activos | no disponible |
| Longitud de contexto | 524.288 tokens (segun la model card) |
| Tipos de cuantizacion | NVFP4 (pesos y pool KV); adaptador en FP32; CoreLoRA empaquetado a 12 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (la model card menciona tambien MIT) |
| Formato de pesos | safetensors (repo de 788,8 GB), con shards pre-fragmentados rank0/-rank3/ y checkpoint completo en full/ |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Small organiza sus 48 capas fisicas MoE en 8 bloques AttnRes de 6 capas. El adaptador de profundidad recurrente divide el modelo en tres zonas sin tocar pesos base: una zona congelada inicial, un bloque Core de 12 capas fisicas (L30-L41) que se ejecuta dos veces, y una zona final. La segunda pasada sobre el Core reutiliza la cache KV escribiendo in-place en las posiciones fisicas [30..41] (estrategia "Last-Loop KV"), de modo que el crecimiento de KV es del 0% y se conserva un pool NVFP4 de 1.050.000 tokens sobre 524.288 de contexto. Los estados de convolucion corta por pasada se aislan en 60 capas.

El entrenamiento fue un SFT supervisado sobre la marcha (on-policy) en dos fases: 3.790 trazas verificadas (9,46 USD) y un SFT con bucle de 1.000 pasos denominado loop_r3 sobre 8x RTX 4090 (unos 39 USD), con un coste total de aproximadamente 48,50 USD. El checkpoint captura, segun el autor, entre el 60% y el 70% del techo del adaptador. La alineacion del drafter MTP v2 y la calibracion de la cabeza de confianza se hicieron en local sobre 4x DGX Spark sin coste adicional. En T=1 la salida es bit-exacta respecto al modelo base (deriva 0,000000 en las 48 capas), lo que garantiza compatibilidad con el checkpoint original.

## Capacidades

- Generacion de texto y razonamiento multimodal imagen-texto (pipeline image-text-to-text).
- Razonamiento matematico: GSM8K greedy al 96,0% (288/300), identico al modelo base.
- Generacion de codigo: capacidad heredada del modelo base, sin evaluacion propia publicada (LiveCodeBench pendiente).
- Vision: procesa entradas de imagen y texto combinadas.
- Tool calling y function calling: heredado del modelo base, no verificado de forma independiente en este adaptador.
- Razonamiento multi-paso y uso como agente: soportado por la ventana de contexto de 524.288 tokens, aunque las suites agenticas no se han evaluado.
- Decodificacion especulativa integrada mediante drafter MTP de 5 capas alineado y cabeza de confianza calibrada.
- Modo de profundidad recurrente conmutable: T=1 (stock, bit-exacto) o T=2 (looped).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre profundidad recurrente en inferencia: permite comparar T=1 y T=2 sobre el mismo checkpoint para medir el efecto de anadir computo sin parametros nuevos, con la NLL de validacion como metrica controlada.
- Despliegue en cluster de escritorio DGX Spark: el stack pre-fragmentado en 4 nodos GB10 con SGLang permite servir un modelo de 594.000 millones de parametros en memoria unificada de 4x128 GB, util para laboratorios sin acceso a centros de datos.
- Procesamiento de documentos largos: con 524.288 tokens de contexto y cero crecimiento de KV, encaja en tareas de resumen y extraccion sobre corpus extensos sin penalizacion de memoria por token adicional.
- Atencion al cliente automatizada multi-turno: la ventana de contexto larga y el soporte de vision permiten gestionar conversaciones con historial extenso e imagenes adjuntas (capturas, tickets) manteniendo coherencia.
- Generacion de codigo en pipelines internos: el rendimiento en matematicas y la herencia del modelo base lo hacen apto para asistencia de codigo, aunque conviene validar con evaluaciones propias antes de produccion.
- Experimentacion con decodificacion especulativa: el drafter MTP plegado en carga y la cabeza de confianza calibrada sirven como banco de pruebas para medir aceleracion (52,1-56,0 tok/s greedy, 80-100,9 tok/s en BS=4) en hardware GB10.
- Prototipado de agentes con tool calling: la ventana larga y la API compatible con OpenAI/Ollama (alias inkling-2-small) permiten integrar el modelo en frameworks de agentes existentes sin cambios de cliente.

## Benchmarks y rendimiento

| Metrica | Resultado | Referencia |
|---|---|---|
| NLL de validacion (held-out) | 0,20288 (-13,66%) | 0,23498 en stock (mejor -13,75% en el paso 900) |
| GSM8K greedy | 96,0% (288/300, p=1,000) | Identico a stock |
| Deriva en T=1 | 0,000000 | Bit-exacto en las 48 capas |
| Throughput greedy (4x DGX Spark) | 52,1-56,0 tok/s | 60,1-64,0 ms/paso; pico 57,2 tok/s con tau=0,50 |
| Throughput BS=4 | 80-100,9 tok/s | no disponible frente a stock |
| Throughput con contexto activo 394K | 35-67,2 tok/s | no disponible frente a stock |

No se han publicado resultados de benchmarks en la informacion disponible para LiveCodeBench ni para suites agenticas amplias; el autor lo atribuye a falta de computo.

## Requisitos de hardware

- VRAM/memoria: el stack de referencia usa 4x NVIDIA DGX Spark (GB10) con 4x128 GB de memoria unificada, es decir, 512 GB agregados; el repo completo ocupa 788,8 GB en disco.
- Pesos en NVFP4 con adaptador FP32 de 95,6 MB y CoreLoRA empaquetado a 12 bits.
- GPU recomendadas: 4x DGX Spark (GB10) para el despliegue de referencia; el entrenamiento del adaptador se hizo en 8x RTX 4090.
- No cabe en una GPU de consumo individual: el backbone de 594.000 millones de parametros requiere el pool agregado de los 4 nodos.
- Opciones de despliegue: SGLang con la imagen Docker experimental aidendle94/sparkrun-sglang-inkling2-gb10 (tag experimental-1.10); API compatible con OpenAI y Ollama mediante alias inkling-2-small.
- Latencia y throughput: 60,1-64,0 ms/paso en greedy, 52,1-56,0 tok/s; 80-100,9 tok/s en BS=4; 35-67,2 tok/s con 394K de contexto activo; kernels Triton fusionados en las costuras (2,96x mas rapidos) y drafter MTP con 0,00 ms de coste de carga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Small-Looped (este) | 594B base + 23,9M adaptador | 524.288 | MoE con profundidad recurrente T=2 y stack DGX Spark | Apache 2.0 | Hugging Face, preview experimental |
| thinkingmachines/Inkling-2-Small (stock, T=1) | 594B | no disponible | MoE base sin bucle | no disponible | Hugging Face |
| Alternativas de profundidad recurrente o bucle de capas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Preview de investigacion experimental: el autor declara que el checkpoint captura solo un 60-70% del techo del adaptador y que faltan iteraciones de SFT de mayor rango y RL sobre el bucle.
- Evaluacion downstream incompleta: no hay resultados de LiveCodeBench ni de suites agenticas; las conclusiones sobre codigo y agentes son extrapolaciones del modelo base.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al heredar el backbone, arrastra los sesgos del modelo base.
- Riesgo de alucinacion: no evaluado de forma especifica para el adaptador; el bucle adicional puede alterar el comportamiento en generacion abierta.
- Dependencia de hardware muy especifico: el stack de servicio esta disenado y probado para 4x DGX Spark (GB10) y una imagen Docker de desarrollo (experimental-1.10), no para GPU convencionales.
- Licencia: Apache 2.0 segun el campo license, aunque la model card menciona tambien MIT; conviene verificar los terminos del modelo base antes de uso comercial.
- Idiomas: sin informacion sobre cobertura linguistica del adaptador ni del base.
- Repo de 788,8 GB y pesos pre-fragmentados por nodo: el almacenamiento y la transferencia son un coste operativo relevante.
- El alias inkling-2-small se sirve por defecto, lo que puede enmascarar si se esta ejecutando la variante looped o la stock si no se revisa la configuracion SPARK_SERVED_ALIASES.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aidendle94/Inkling-2-Small-Looped-DGX-Spark
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Consola de investigacion y limites: https://aidenle.com/research
- Imagen Docker de servicio: https://hub.docker.com/r/aidendle94/sparkrun-sglang-inkling2-gb10
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
