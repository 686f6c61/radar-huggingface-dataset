# ManniX-ITA/Qwen3.8-27B-OmnimergeLoop-v6-MTP-GGUF

## Resumen

Qwen3.8-27B-OmnimergeLoop-v6-MTP-GGUF es una distribucion en formato GGUF del modelo Omnimerge-v6 (derivado de Qwen3.8-27B) a la que se le ha acoplado un adaptador de profundidad recurrente (looped transformer) de 62,8 millones de parametros. El adaptador hace que las capas 24 a 39 se ejecuten T veces (por defecto T=3, lo que da 96 capas efectivas) mediante un mecanismo de gated workspace denominado loopedqwen v3.1, con una innovacion de estabilizacion llamada LoopCD-Hidden. Los pesos base permanecen congelados: con T=1 el modelo es bit a bit identico a Omnimerge-v6.

El desarrollo corre a cargo del usuario ManniX-ITA, que empaqueta tanto los cuantizados del modelo base (con cabecera MTP o NextN para decodificacion especulativa) como el adaptador de bucle en un fichero GGUF independiente que se aplica en tiempo de carga. El objetivo es reducir el "thinking runaway" (generaciones que agotan el presupuesto de tokens sin dar respuesta) y bajar el consumo total de tokens en tareas de razonamiento y codigo, manteniendo o mejorando ligeramente la precision.

Es relevante ahora porque propone una via poco habitual para mejorar modelos ya entrenados sin reentrenar los pesos: un adaptador pequeno y entrenado por un tercero (Jason Titus) que se aplica en cero-shot sobre un merge distinto. Los primeros resultados medidos en HumanEval+ (89,0 % a 90,9 %) y la reduccion del 54 % en tokens sugieren que la tecnica traslada parte de sus beneficios, aunque en AIME 2024 el comportamiento es mixto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptador de profundidad recurrente (looped transformer); capas 24..39 repetidas T veces via gated workspace |
| Parametros totales | 62.853.632 (adaptador de bucle); el modelo base Omnimerge-v6 no reporta cifra en la informacion disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el harness de evaluacion usa presupuestos de thinking de 16k y 49k tokens) |
| Tipos de cuantizacion | F16, Q8, Q6, Q5, Q4_K_M, Q3, Q2, IQ2_XXS (QAD on-policy); adaptador en F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (modelo); adaptador de bucle bajo MIT |
| Formato de pesos | GGUF (safetensors bf16 + adaptador disponibles en el repo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 64 capas (Omnimerge-v6, a su vez derivado de Qwen3.8-27B). Sobre el se aplica un adaptador de bucle de 62,8 M de parametros que reutiliza el bloque de capas 24 a 39: cada pasada adicional vuelve a ejecutar ese tramo con un estado de workspace con compuerta. Con T=3 se obtienen 96 capas efectivas. La estabilizacion LoopCD-Hidden usa un factor omega de 0,15 y una referencia a la pasada anterior (`prev`) para evitar divergencias entre iteraciones. El adaptador se entrena por separado (upstream, sobre el Qwen3.8-27B original) y aqui se usa sin modificar en cero-shot sobre Omnimerge-v6, que comparte arquitectura.

Los cuantizados GGUF se han regenerado (2026-12-07) sobre el propio trafico del modelo v6: corpus on-policy, factores K-FAC e imatrix calculados sobre esa distribucion, con redondeo K-FAC en atencion y MLP en todos los niveles. El fichero IQ2_XXS es un QAD on-policy. Los cuantizados son byte a byte identicos a los del repo Omnimerge-v6-MTP-GGUF (mismos ficheros `.sha256`). La cabecera MTP (NextN) permite autodrafting con una tasa de aceptacion de aproximadamente el 60 % a T=3.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo thinking activable y desactivable.
- Generacion de codigo: evaluado en HumanEval+ con 90,9 % a T=3.
- Razonamiento matematico: evaluado en AIME 2024 (83,3 % a T=3 en modo greedy).
- Ciberseguridad: evaluado en CyberMetric (95,0 %) y WMDP-cyber (65,6 %).
- Vision: incluye proyector multimodal (`mmproj-...-F16.gguf`).
- Decodificacion especulativa nativa via cabecera MTP (NextN).
- Reduccion de tokens de razonamiento: -54 % en total en HumanEval+ frente a T=1.
- Mitigacion de runaway thinking: ninguna generacion agoto el limite de 16k en HumanEval+ a T=3, frente a 10 a T=1.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Generacion de codigo en produccion: con 90,9 % en HumanEval+ y un consumo de tokens un 54 % menor, encaja en pipelines de CI/CD donde el coste por token y la latencia importan; el adaptador reduce las generaciones que se quedan colgadas sin respuesta.
- Asistentes de razonamiento con presupuesto acotado: el modelo evita agotar el limite de thinking, lo que lo hace adecuado para agentes que deben responder dentro de una ventana fija de tokens.
- Analisis de ciberseguridad: los resultados en CyberMetric (95,0 %) y WMDP-cyber (65,6 %) lo situan como candidato para clasificacion de amenazas y respuesta a preguntas tecnicas del dominio.
- Despliegue en GPU de consumo: con cuantizados Q4_K_M y MTP activo rinde a 47,1 tok/s en una RTX 3090, viable para prototipos y estaciones de trabajo individuales.
- Evaluacion de tecnicas de bucle recurrente: sirve como banco de pruebas para investigadores que quieran medir el efecto de T=1..8 y LoopCD sobre un merge concreto sin reentrenar.
- Procesamiento multimodal: el proyector de vision permite tareas de descripcion de imagenes o extraccion de informacion de documentos, aunque no se detallan benchmarks de vision.
- Servicio de inferencia con decodificacion especulativa: la cabecera NextN con ~60 % de aceptacion reduce el coste de decodificacion en despliegues con vLLM u opencoti.

## Benchmarks y rendimiento

Medidos con Q4_K_M, motor opencoti c14 r24, greedy, MTP activo, en RTX PRO 6000:

| Benchmark | T=1 (Omnimerge-v6) | T=3 + LoopCD | Tiempo T=1 -> T=3 |
|---|---|---|---|
| HumanEval+ (164, thinking on) | 89,0 % | 90,9 % | 14:54 -> 7:31 |
| CyberMetric (500, thinking off) | 94,6 % | 95,0 % | 3:45 -> 4:57 |
| WMDP-cyber (500, thinking off) | 62,8 % | 65,6 % | 4:56 -> 7:03 |
| AIME 2024 (30, thinking on) | 86,7 % | 83,3 % | 23:51 -> 37:00 |

Comparativa con resultados upstream sobre Qwen3.8-27B original (adaptador sin cambios):

| Benchmark | Upstream T=1 | Upstream T=3 | Aqui T=1 | Aqui T=3 |
|---|---|---|---|---|
| HumanEval+ (thinking) | 81,7 % | 82,9 % (-66 % tokens) | 89,0 % | 90,9 % (-54 % tokens) |
| AIME 2024 | 93,3 % | 96,7 % (-53 % tokens) | 86,7 % | 83,3 % (-50 % tokens) |

Nota: las cifras de AIME no son comparables directamente (muestreo con temperatura 1,0 y 80k de presupuesto upstream frente a greedy y 49k aqui).

## Requisitos de hardware

- El tamano del repo es de 777,3 GB, pero cada cuantizado individual es mucho menor; el adaptador de bucle ocupa 251 MB en F32.
- VRAM estimada: no disponible de forma explicita; el modelo base de 27B en Q4_K_M requiere del orden de 16-20 GB, mas el KV cache (a T=3 es aproximadamente 1,5x el base).
- GPU probadas: RTX PRO 6000 (evaluacion) y RTX 3090 (47,1 tok/s a T=3 frente a 70,9 tok/s a T=1, un 66 % del rendimiento base).
- Cabe en GPU de consumo: si, con cuantizados Q4_K_M o inferiores en tarjetas de 24 GB o mas.
- Motor de despliegue: opencoti llamafile (build c14 r23 o superior; probado con `components/engine/2612041620001/`, Linux `-bare.llamafile` y Windows `.exe`). Otros motores como vLLM, llama.cpp u Ollama no estan confirmados en la informacion disponible para el adaptador de bucle.
- Flags relevantes: `--loop-adapter`, `--loop-passes` (1..8, por defecto 3), `--loop-cd-omega` (0,15 por defecto a T>=3), `--loop-cd-ref prev|first`.
- Latencia: cada pasada adicional cuesta computo; con thinking desactivado el bucle es aproximadamente un 30 % mas lento. La decodificacion por stream es ~63 % de T=1 en la PRO 6000.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval+ | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-OmnimergeLoop-v6 (T=3) | 62,8 M adaptador + base 27B | no disponible | 90,9 % | Apache-2.0 + MIT | GGUF en HF |
| Qwen3.8-27B-Omnimerge-v6 (T=1) | base 27B | no disponible | 89,0 % | Apache-2.0 | GGUF en HF |
| Qwen3.8-27B (stock, adaptador upstream) | base 27B | no disponible | 82,9 % | Apache-2.0 | HF |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador se entreno sobre Qwen3.8-27B stock y se aplica en cero-shot sobre Omnimerge-v6; el autor planea reentrenarlo sobre el propio merge, lo que sugiere que el rendimiento actual no es el optimo.
- En AIME 2024 el bucle no mejora la precision (83,3 % frente a 86,7 %) y ademas es mas lento en tiempo de reloj; el beneficio se limita a la reduccion de tokens.
- Con thinking desactivado el modelo es aproximadamente un 30 % mas lento que T=1.
- El KV cache a T=3 es ~1,5x el del modelo base, lo que incrementa los requisitos de memoria.
- Solo esta validado en el motor opencoti llamafile; no hay confirmacion de compatibilidad con llama.cpp, vLLM u Ollama.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible.
- Licencia Apache-2.0 para el modelo y MIT para el adaptador; el uso comercial esta permitido, pero conviene verificar las condiciones del modelo base upstream (Qwen3.8-27B).
- El repositorio ocupa 777,3 GB; descargar solo los ficheros necesarios.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/ManniX-ITA/Qwen3.8-27B-OmnimergeLoop-v6-MTP-GGUF
- Pesos bf16 + adaptador: https://huggingface.co/ManniX-ITA/Qwen3.8-27B-OmnimergeLoop-v6
- Modelo base Omnimerge-v6: https://huggingface.co/ManniX-ITA/Qwen3.8-27B-Omnimerge-v6
- Cuantizados MTP del base: https://huggingface.co/ManniX-ITA/Qwen3.8-27B-Omnimerge-v6-MTP-GGUF
- Motor opencoti llamafile: https://huggingface.co/ManniX-ITA/opencoti-llamafile
- Repo loopedqwen: https://github.com/jasontitus/loopedqwen
- Herramientas de evaluacion omnimergekit: https://github.com/mann1x/omnimergekit
