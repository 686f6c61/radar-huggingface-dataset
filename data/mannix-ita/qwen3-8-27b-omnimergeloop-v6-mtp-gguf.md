# ManniX-ITA/Qwen3.8-27B-OmnimergeLoop-v6-MTP-GGUF

## Resumen

Qwen3.8-27B-OmnimergeLoop-v6-MTP-GGUF es una cuantización GGUF del modelo multimodal Qwen3.8-27B-Omnimerge-v6, publicada por ManniX-ITA, a la que se le acopla un adaptador de bucle recurrente en profundidad (recurrent-depth loop adapter) denominado loopedqwen v3.1. El modelo base consta de 27.320.697.856 parámetros (27,3B) y procesa tanto texto como imágenes (pipeline image-text-to-text). La innovación principal es que las capas 24 a 39 se ejecutan T veces a través de un adaptador gated-workspace de 62,8M de parámetros, de modo que con T=3 el modelo efectivo tiene 96 capas, mientras que con T=1 equivale exactamente al modelo base sin modificar.

El modelo resuelve el problema del "razonamiento desbocado" (runaway thinking) en tareas de código y razonamiento: en HumanEval+ con thinking activado, el bucle elimina las generaciones que agotaban el límite de 16k tokens y reduce el consumo total de tokens un 54 %, con una mejora de precisión de 89,0 % a 90,9 %. Sin embargo, el propio autor advierte que el adaptador es un zero-shot entrenado sobre Qwen3.8-27B estándar y aplicado sin reentrenar sobre Omnimerge-v6, lo que provoca degeneración y bucles en sesiones agénticas largas (tool calls, agentes de código multi-turno).

La relevancia actual del modelo radica en su enfoque híbrido: cuantizaciones GGUF con cabecera MTP (NextN) para decodificación especulativa, adaptador de bucle como fichero separado aplicado en tiempo de carga, y soporte de visión mediante proyector mmproj. La licencia del modelo base es Apache 2.0 y la del adaptador es MIT. El repositorio ocupa 415,7 GB e incluye cuantizaciones desde F16 hasta IQ2_XXS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptador de bucle recurrente en profundidad (looped-transformer, recurrent-depth) sobre Qwen3.8-27B; 64 capas base, capas 24-39 repetidas T veces |
| Parametros totales | 27.320.697.856 (27,3B) |
| Parametros activos | No aplica (no es MoE); adaptador de bucle: 62,8M |
| Longitud de contexto | No disponible en la informacion proporcionada (el harness de evaluacion usa presupuestos de thinking de 16k y 49k tokens) |
| Tipos de cuantizacion | F16, Q8, Q6, Q5, Q4_K_M, Q3, Q2, IQ2_XXS (QAD on-policy); adaptador en F32 GGUF (682 tensores, 251 MB) |
| Idiomas soportados | Ingles (segun model card); resto no disponible |
| Licencia | Apache 2.0 (modelo base); MIT (adaptador de bucle) |
| Formato de pesos | GGUF (modelo, adaptador y proyector de vision mmproj F16); safetensors bf16 en el repo del modelo base sin cuantizar |

## Arquitectura y entrenamiento

El modelo base Omnimerge-v6 es un transformer de 64 capas y 27,3B parámetros. Sobre él se aplica un adaptador de bucle de 62,8M parámetros (loopedqwen v3.1) que reutiliza las capas 24 a 39 un número configurable de veces (T). Con T=3 se ejecutan 96 capas efectivas mediante un mecanismo gated-workspace y LoopCD-Hidden (omega 0,15, referencia `prev`). Los pesos base permanecen congelados: con T=1 la salida de texto es bit-idéntica a Omnimerge-v6. El adaptador se distribuye como GGUF F32 independiente y se aplica en tiempo de carga, sin modificar el GGUF del modelo.

El adaptador fue entrenado por el proyecto upstream (loopedqwen) sobre Qwen3.8-27B estándar y se usa aquí sin cambios sobre Omnimerge-v6, lo que constituye un escenario zero-shot. Las cuantizaciones se regeneraron el 2026-12-07 con un corpus on-policy propio de v6, con redondeo K-FAC en atención y MLP en todos los niveles, e IQ2_XXS en formato QAD on-policy. El modelo incorpora cabecera MTP (NextN) para decodificación especulativa auto-drafting, y un proyector de visión mmproj en F16 para entrada de imágenes. No se detallan en la información disponible el número de tokens de entrenamiento del modelo base ni la composición del dataset.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo thinking (presupuestos configurables de tokens de razonamiento).
- Generación de código: evaluado en HumanEval+ con 90,9 % de precisión con el bucle activo.
- Razonamiento matemático: evaluado en AIME 2024 (83,3 % con T=3, greedy, presupuesto 49k).
- Ciberseguridad: evaluado en CyberMetric (95,0 %) y WMDP-cyber (65,6 %).
- Visión: entrada image-text-to-text mediante proyector mmproj F16.
- Tool calling y function calling: soportado por el modelo base, aunque el autor advierte que el adaptador de bucle degenera en sesiones agénticas largas.
- Decodificación especulativa mediante cabecera MTP (NextN) auto-drafting.
- Multilingüe: la model card declara únicamente inglés.
- Modo de bucle configurable (T=1 equivale al base; T=3 activa las 96 capas efectivas).

## Casos de uso

- Generación de código en producción con thinking acotado: el bucle elimina las generaciones que agotan el límite de tokens y reduce el consumo total un 54 % en HumanEval+, lo que lo hace adecuado para pipelines de CI/CD donde el coste por token importa.
- Evaluación de ciberseguridad y análisis de amenazas: con thinking desactivado obtiene 95,0 % en CyberMetric y 65,6 % en WMDP-cyber, útil para clasificación de incidentes y respuesta a preguntas técnicas del dominio.
- Asistencia matemática con presupuesto de tokens controlado: en AIME 2024 el bucle reduce el consumo de 457,6k a 226,7k tokens, adecuado para entornos donde la latencia y el coste dominan sobre la precisión máxima.
- Procesamiento de documentos con imágenes: el proyector mmproj permite extracción de información de capturas, diagramas y documentos escaneados en pipelines image-text-to-text.
- Despliegue en GPU de consumo: las cuantizaciones Q4_K_M y superiores caben en tarjetas consumer; en una RTX 3090 el modelo rinde 47,1 tok/s con MTP y bucle activo, adecuado para prototipado local.
- Servicio de inferencia con decodificación especulativa: la cabecera MTP permite self-drafting para acelerar la generación en servidores con llama.cpp/opencoti-llamafile.
- Investigación sobre arquitecturas recurrentes en profundidad: el adaptador separado y el conmutador T permiten comparar el comportamiento del mismo modelo con y sin bucle sin recargar pesos.

## Benchmarks y rendimiento

Resultados publicados en la model card (Omnimerge-v6 Q4_K_M, motor opencoti c14 r24, greedy, RTX PRO 6000, MTP self-drafting activo):

| Benchmark | T=1 (v6) | T=3 + LoopCD | Tiempo T=1 -> T=3 |
|---|---|---|---|
| HumanEval+ (164, thinking on) | 89,0 % | 90,9 % | 14:54 -> 7:31 |
| CyberMetric (500, thinking off) | 94,6 % | 95,0 % | 3:45 -> 4:57 |
| WMDP-cyber (500, thinking off) | 62,8 % | 65,6 % | 4:56 -> 7:03 |
| AIME 2024 (30, thinking on) | 86,7 % | 83,3 % | 23:51 -> 37:00 |

Comparación con resultados upstream sobre Qwen3.8-27B estándar (loopedqwen):

| Benchmark | Upstream T=1 | Upstream T=3 | Omnimerge T=1 | Omnimerge T=3 |
|---|---|---|---|---|
| HumanEval+ (thinking) | 81,7 % | 82,9 % (-66 % tokens) | 89,0 % | 90,9 % (-54 % tokens) |
| AIME 2024 | 93,3 % | 96,7 % (-53 % tokens) | 86,7 % | 83,3 % (-50 % tokens) |

Nota: las configuraciones de AIME difieren entre upstream (sampled, temperature 1.0, presupuesto 80k) y esta ficha (greedy, presupuesto 49k), por lo que no son comparables directamente.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; para 27,3B parámetros, Q4_K_M requiere aproximadamente 16-18 GB, Q8 en torno a 28-30 GB y F16 alrededor de 55 GB (estimación orientativa, no publicada en la model card).
- GPU validadas en la model card: RTX PRO 6000 (evaluación principal) y RTX 3090 (prueba de throughput: 47,1 tok/s con T=3 frente a 70,9 tok/s con T=1, Q4_K_M, una petición, MTP activo).
- Cabe en GPU de consumo: sí, con cuantizaciones Q4_K_M o inferiores; la RTX 3090 está validada.
- Despliegue: el adaptador de bucle GGUF requiere el motor opencoti llamafile (c14 r23 o superior, build probado `components/engine/2612041620001/`, Linux `-bare.llamafile` y Windows `.exe`). El modelo base sin bucle puede ejecutarse en otros motores GGUF, pero el bucle no está soportado por llama.cpp estándar según la información disponible.
- Latencia: con bucle activo, la decodificación por stream es ~63 % de T=1 en RTX PRO 6000 y ~66 % en RTX 3090; con thinking desactivado el bucle es ~30 % más lento.
- Throughput: 47,1 tok/s (T=3) frente a 70,9 tok/s (T=1) en RTX 3090, Q4_K_M, una petición, MTP activo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.8-27B-OmnimergeLoop-v6 (este) | 27,3B + 62,8M adaptador | No disponible | Apache 2.0 / MIT | Bucle recurrente, vision, MTP, GGUF; degenera en sesiones agénticas largas |
| Qwen3.8-27B-Omnimerge-v6 (base) | 27,3B | No disponible | Apache 2.0 | Sin bucle; recomendado por el autor para trabajo agéntico |
| Qwen3.8-27B estándar (upstream) | 27,3B | No disponible | Apache 2.0 | Base del adaptador loopedqwen; resultados upstream en HumanEval+ y AIME |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El adaptador de bucle es zero-shot: fue entrenado sobre Qwen3.8-27B estándar y aplicado sin reentrenar sobre Omnimerge-v6, lo que provoca degeneración y bucles en sesiones agénticas largas (tool calls, agentes de código multi-turno). El autor recomienda usar Omnimerge-v6 sin bucle para trabajo agéntico hasta que llegue el adaptador reentrenado.
- En AIME 2024 el bucle no mejora la precisión (86,7 % -> 83,3 %) y es más lento en tiempo de pared, aunque reduce tokens un 50 %.
- El bucle añade coste computacional por token: ~63 % de velocidad de decodificación en RTX PRO 6000 y ~66 % en RTX 3090; ~30 % más lento con thinking desactivado.
- Idiomas: la model card declara únicamente inglés; no hay datos sobre calidad en castellano u otros idiomas.
- Riesgo de alucinación: no cuantificado en la información disponible; el modelo base es un merge (Omnimerge) sin evaluación de sesgos publicada.
- Restricciones de licencia: Apache 2.0 en el modelo base y MIT en el adaptador permiten uso comercial, pero el autor no detalla condiciones adicionales sobre los datos de entrenamiento.
- Dependencia de motor: el bucle solo funciona en opencoti llamafile c14 r23 o superior; no es portable a llama.cpp estándar según la información disponible.
- El repositorio ocupa 415,7 GB, lo que requiere espacio de almacenamiento considerable para descargar múltiples cuantizaciones.
- Fecha de creación futura (2026-12-04) y estado "being rebuilt": el modelo está en evolución activa y los resultados pueden cambiar.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/ManniX-ITA/Qwen3.8-27B-OmnimergeLoop-v6-MTP-GGUF
- Modelo base sin cuantizar: https://huggingface.co/ManniX-ITA/Qwen3.8-27B-OmnimergeLoop-v6
- Omnimerge-v6: https://huggingface.co/ManniX-ITA/Qwen3.8-27B-Omnimerge-v6
- Omnimerge-v6 MTP GGUF: https://huggingface.co/ManniX-ITA/Qwen3.8-27B-Omnimerge-v6-MTP-GGUF
- Motor opencoti llamafile: https://huggingface.co/ManniX-ITA/opencoti-llamafile
- Repositorio loopedqwen (upstream del adaptador): https://github.com/jasontitus/loopedqwen
- Herramientas de evaluación omnimergekit: https://github.com/mann1x/omnimergekit
