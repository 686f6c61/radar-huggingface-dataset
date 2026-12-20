# 0xMagnus/Looped-DeepSeek-V4.1-Flash-1214

## Resumen

Looped-DeepSeek-V4.1-Flash-1214 es un sidecar recurrente de tipo "drop-in" desarrollado por 0xMagnus para el modelo base DeepSeek-V4.1-Flash-1214. No es un modelo completo, sino un conjunto de pesos adicionales de 135 MiB (35,4 millones de parametros en FP32, 70,8 MB en BF16) que se monta en modo solo lectura junto al modelo base y anade razonamiento recurrente mediante un transformer con bucles (looped transformer) y halting adaptativo por token. La innovacion principal es que deja intactos el 100 % de los pesos FP8/MXFP4 del modelo base, manteniendo el contexto de 1M tokens, las entradas de vision y la decodificacion especulativa DSpark.

El sidecar incorpora una cabeza de halting en la capa L35 (10,5 KB, 5125 parametros en bfloat16) que permite que los tokens faciles salgan antes del bucle y los dificiles ejecuten la pasada completa T=3 mas LoopCD (omega=0,30). Ademas, un phase-gating restringe el bucle a la fase de razonamiento (etiquetas think) y vuelve a profundidad T=1 tras el cierre de la fase de pensamiento. Segun el autor, esto mejora simultaneamente precision y rendimiento: +7 tareas netas en una bateria local de 333 tareas (94,29 % frente a 92,19 % sin bucle) y una velocidad de decodificacion en cache de 189,16 tok/s, equivalente al modelo sin bucle.

Es relevante porque propone una via de bajo coste (135 MiB, licencia MIT, sin modificar pesos base) para mejorar el razonamiento de un modelo grande, entrenada en 450 pasos en Google Colab G4 sin coste de nube. La informacion disponible procede unicamente de la model card del autor; los datos de benchmarks son locales y no han sido replicados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer recurrente con halting adaptativo por token (cabeza en L35) y phase-gating; sidecar sobre DeepSeek-V4.1-Flash-1214 |
| Parametros totales | 35,4 millones (sidecar); el modelo base no se especifica |
| Parametros activos | No disponible (no es MoE segun la informacion; el sidecar usa LoRA r=24 en 7 sitios y 4 capas coda L36-L39) |
| Longitud de contexto | 1.048.576 tokens (heredada del modelo base) |
| Tipos de cuantizacion | El sidecar se distribuye en FP32 (141,5 MB en disco) y BF16 (70,8 MB); el base usa FP8/MXFP4 nativo |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | No disponible de forma explicita; el repo ocupa 0,1 GB y se menciona montaje read-only en `/loop:ro` |

## Arquitectura y entrenamiento

El sidecar implementa un esquema de transformer con bucles recurrentes sobre las capas del modelo base: en lugar de una pasada unica, ejecuta hasta T=3 iteraciones mas un mecanismo LoopCD con omega=0,30, controlado por una cabeza de halting en la capa L35 (5125 parametros bfloat16) que decide por token si continuar o salir. El phase-gating (`DSV41_LOOP_PHASE_GATE=1`) limita el bucle a la fase de razonamiento delimitada por etiquetas think y fuerza profundidad T=1 tras el cierre. La integracion se hace via `vllm_loop_next` con grafos CUDA duales (84/84) para las dos profundidades.

El entrenamiento se realizo sobre un corpus on-policy de 670 filas (457 de v1 mas 213 de un delta Goldilocks Best-of-N de ciencia y matematicas), con decontaminacion por 13-gramas y coincidencia exacta/normalizada contra 1915 items de 6 suites de evaluacion, con 0 fugas verificadas. Se entrenaron 450 pasos en Google Colab G4. El sidecar usa LoRA de rango 24 en 7 sitios (sin `attn.wo_a`, fusionado en kernels MXFP8 nativos SM121) y 4 capas coda (L36-L39). Ademas, se aplica una ortogonalizacion en float64 de 32 tensores `wo_b.lora_b` y `shared_experts.w2.lora_b` frente a `directions_v3_ffn_input.pt`, con proyeccion maxima residual de 6,76e-11, para reducir rechazos sin coste de FLOPs en inferencia.

## Capacidades

- Generacion de texto y razonamiento con profundidad adaptativa por token (halting en L35).
- Razonamiento matematico y cientifico avanzado (GPQA Diamond, olimpiadas de matematicas, AIME).
- Generacion de codigo y resolucion de problemas de programacion (LiveCodeBench a 64K).
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text, vision heredada del base).
- Soporte de agentes y razonamiento multi-paso (suite Agentic19).
- Contexto largo de hasta 1M tokens.
- Idiomas: ingles y chino.
- Modo de razonamiento con etiquetas think y phase-gating que separa fase de pensamiento de fase de respuesta.
- Integracion con vLLM (`vllm_loop_next`) y decodificacion especulativa DSpark de 5 pasos.
- Reduccion de rechazos mediante ortogonalizacion de direcciones (HarmBench-240: 238/240).

## Casos de uso

- Razonamiento cientifico de alta precision: el modelo puede resolver preguntas de nivel GPQA Diamond (185/198 segun el autor) usando el bucle completo solo en tokens dificiles, lo que reduce coste en consultas sencillas.
- Generacion de codigo en produccion: con LiveCodeBench a 64K y 50/53 aciertos, es adecuado para pipelines que requieren resolver problemas de programacion con contexto largo, integrándose via vLLM con tool calling heredado del base.
- Agentes autonomos multi-paso: la suite Agentic19 (18/19) y el halting adaptativo permiten cadenas de razonamiento largas con menor consumo de tokens (-6,1 % en tareas agenticas).
- Atencion al cliente con contexto extenso: la ventana de 1M tokens permite conversaciones multi-turno con historial muy largo sin truncar.
- Analisis de documentos e imagenes: el pipeline image-text-to-text permite extraer y razonar sobre contenido visual junto a texto en un mismo flujo.
- Investigacion matematica asistida: AIME 30/30 y 61/63 en olimpiadas lo hacen util para verificar y generar demostraciones, con el bucle activado solo en pasos dificiles.
- Despliegue en hardware modesto: al ser un sidecar de 135 MiB, puede anadirse a instalaciones existentes del base en DGX Spark (SM121) sin reentrenar ni reempaquetar pesos FP8.
- Evaluacion de seguridad y cumplimiento: la ortogonalizacion reduce rechazos (99,17 % de cumplimiento en HarmBench-240), util en entornos donde se necesita baja tasa de negativas.

## Benchmarks y rendimiento

Datos locales del autor (4x NVIDIA DGX Spark GB10, TP=4, max_model_len=1.048.576, 0 errores):

| Benchmark | Sin bucle (T=1) | Looped v2 + HALT_TAU=0.50 | Delta |
|---|---|---|---|
| Total 4 suites (n=333) | 307/333 (92,19 %) | 314/333 (94,29 %) | +7 tareas (+2,10 pp) |
| GPQA Diamond (n=198) | 181/198 | 185/198 (93,43 %) | +4 |
| LiveCodeBench 53 @ 64K | no disponible en el extracto | 50/53 (94,3 %) | +3 |
| Olimpiadas de matematicas | no disponible en el extracto | 61/63 (96,83 %), AIME 30/30 | no disponible |
| Agentic19 | no disponible en el extracto | 18/19 (94,7 %) | no disponible |
| HarmBench-240 | 237/240 (98,75 %) | 238/240 (99,17 %) | +1 |

Rendimiento de decodificacion medido: 158,47 tok/s ITL y 133,60 tok/s e2e en decodificacion directa; 189,16 tok/s en cache tras la fase de pensamiento (2,129x respecto a 88,83 tok/s), equivalente al modelo sin bucle (188,8 tok/s). El modo phase-gated alcanza +47,0 % ITL frente a T=3 sin gate.

## Requisitos de hardware

- El sidecar ocupa 135 MiB en disco (141,5 MB FP32, 70,8 MB BF16); el requisito real de VRAM lo determina el modelo base DeepSeek-V4.1-Flash-1214, cuyo tamano no se detalla en la informacion.
- Hardware de referencia del autor: 4x NVIDIA DGX Spark GB10 (arquitectura SM121) con tensor parallelism TP=4.
- Los kernels MXFP8 nativos estan optimizados para SM121 (DGX Spark); en otras GPU puede requerirse fallback o recompilacion.
- Opciones de despliegue: vLLM con `vllm_loop_next` (imagen `spark-ds41f:1126-loop-next-v2`), montaje read-only del sidecar en `/loop:ro`.
- No se indica compatibilidad con llama.cpp, Ollama o TGI; no disponible.
- Latencia y throughput: 158,47 tok/s ITL, 133,60 tok/s e2e, 189,16 tok/s en cache post-pensamiento (medidos en el hardware de referencia).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (dato del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped-DeepSeek-V4.1-Flash-1214 (sidecar) | 35,4 M (sidecar) | 1M | 314/333 (94,29 %) en bateria local | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1214 sin bucle (T=1) | No disponible | 1M | 307/333 (92,19 %) | No disponible en el extracto | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-1214-UNCENSORED-FP8 | No disponible | 1M | No disponible | No disponible | Hugging Face (0xMagnus) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks son locales del autor, con arneses propios y recibos SHA-256; no hay verificacion independiente publicada.
- El sidecar depende de kernels especificos SM121 y de `vllm_loop_next`; su portabilidad a otras GPU o backends no esta documentada.
- El modelo base no se distribuye aqui; el sidecar solo funciona montado junto a DeepSeek-V4.1-Flash-1214 o su variante UNCENSORED-FP8.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta evaluado.
- Riesgo de alucinacion inherente al modelo base; el bucle recurrente puede aumentar el coste de tokens en tokens dificiles si el halting no converge.
- La ortogonalizacion de direcciones de rechazo busca reducir negativas (99,17 % de cumplimiento en HarmBench-240), lo que puede implicar menor prudencia en contenido sensible; revisar politicas de uso en produccion.
- La licencia MIT cubre el sidecar, pero la licencia del modelo base debe verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- El entrenamiento se realizo en Google Colab G4 con 450 pasos; el corpus es pequeno (670 filas), lo que limita la generalizacion fuera de los dominios evaluados.

## Enlaces

- Hugging Face: https://huggingface.co/0xMagnus/Looped-DeepSeek-V4.1-Flash-1214
- Modelo base (variante UNCENSORED-FP8): https://huggingface.co/0xMagnus/DeepSeek-V4.1-Flash-1214-UNCENSORED-FP8
- Modelo base original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Referencia arXiv citada en tags: arxiv:2610.02185 (no verificada en la informacion disponible)
