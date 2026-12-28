# jdziat/Qwen4-35B-A3B-QTIP-FLUTE-GGUF

## Resumen

Qwen4-35B-A3B-QTIP-FLUTE-GGUF es un conjunto de cuantizaciones GGUF de múltiples precisiones del modelo Qwen4-35B-A3B (Qwen/Qwen4-35B-A3B), un modelo de mezcla de expertos (MoE) de aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos, publicado por el usuario jdziat. El paquete conserva los 256 expertos sin podar en todos los niveles de precisión, desde Q8_0 y Q6_K casi sin pérdida hasta variantes de 4 y 2 bits (FLUTE 4-bit, QTIP 2-bit, AllPQ4_2, AllPQ4_1) que reducen los pesos en GPU a entre 11,0 y 21,0 GiB.

La propuesta diferencial es el despliegue en un único nodo de gama consumidor o workstation (AMD Strix Halo con 128 GB, GPU de 16 o 24 GB) gracias al offload automático de la tabla de embeddings por capa (PLE) a RAM del sistema, que libera unos 11,6 GiB de VRAM. Además, el repositorio incluye artefactos emparejados para decodificación especulativa: un drafter de difusión de bloques DFlash2-B16 (315 MiB en Q4_K_M, 428 MiB en Q8_0), una cabeza de borrador EAGLE-4 de baja gradiente (21 MiB) y una cabeza MTP (1,18 GiB).

Es relevante ahora porque demuestra que un MoE de 35B con 256 expertos intactos puede ejecutarse a velocidades interactivas (hasta 3.437 tok/s en prefill pp2048 y más de 300 tok/s en generación de código con decodificación especulativa) en hardware que no es de centro de datos, un caso de uso muy demandado por desarrolladores que quieren inferencia local de alta calidad sin renunciar a los expertos de dominio poco frecuentes. La licencia subyacente es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 256 expertos, con MTP y PLE (tabla de embeddings por capa con offload a RAM) |
| Parametros totales | ~55,5 mil millones (55.518.065.792 según metadatos del Hub); el nombre comercial indica 35B-A3B |
| Parametros activos | ~3B (A3B, según la denominación del modelo) |
| Longitud de contexto | No indicada de forma explícita en la model card; las pruebas citan escenarios de hasta 40K y 96K (p. ej. `96K -np 8`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K, PQ4_1, PQ4_2, AllPQ4_1, AllPQ4_2, FLUTE 4-bit, QTIP 2-bit (variante SE4) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo de 362,4 GB con múltiples builds y drafters) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos de Qwen (Qwen4-35B-A3B) con 256 expertos, entrenado con post-entrenamiento que incluye RLVR (verifiable reward reinforcement learning, según las variantes nombradas). Esta ficha corresponde a builds GGUF post-entrenados y cuantizados, no a un entrenamiento desde cero: el autor conserva los 256 expertos sin podar en cada nivel de precisión y añade cabezas auxiliares emparejadas para aceleración (DFlash2, EAGLE-4, MTP).

La innovación técnica destacada es el soporte en el runtime Newt (fork propio, no compatible con llama.cpp upstream) de formatos propietarios FLUTE 4-bit, QTIP 2-bit, AllPQ4_1/AllPQ4_2, offload automático de la tabla PLE (unos 11,6 GiB), kernels para drafting de difusión de bloques DFlash2 y cabeza de baja gradiente EAGLE-4 SLRH. En cuanto a datos de entrenamiento (número de tokens, composición del dataset, proceso de RLHF/DPO), la model card no los detalla, por lo que se consideran no disponibles.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento matemático: se cita 98,0% en MATH-500 para la variante AllPQ4_2.
- Generación y edición de código: evaluado en HumanEval, HumanEval+, LiveCodeBench v6 (niveles Easy, Hard y `high`).
- Modos de esfuerzo de pensamiento configurables (`effort=low`, `xhigh`, `xhigh_40k`), presumiblemente mediante las etiquetas think que menciona la model card.
- Decodificación especulativa acelerada mediante DFlash2-B16 (difusión de bloques), EAGLE-4 SLRH y cabeza MTP.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Capacidad descrita como "greenfield code generation" y "code editing" con aceleración lossless.
- Capacidades multilingües limitadas a inglés y chino.
- No se mencionan tool calling, function calling ni soporte de visión o audio.

## Casos de uso

- Desarrollo local asistido en un PC de sobremesa con GPU de 16 o 24 GB: el offload automático de la tabla PLE permite cargar la variante QTIP 2-bit (11,0 GiB de pesos GPU) o AllPQ4_1 (16,0 GiB) manteniendo los 256 expertos, útil para quien quiere un modelo MoE de 35B sin depender de la nube.
- Estaciones de trabajo AMD Strix Halo de 128 GB como servidor de inferencia en un solo nodo: con la variante AllPQ4_1 más DFlash2-B16 y la cabeza EAGLE-4 se alcanzan velocidades de prefill de hasta 3.437 tok/s y de generación de código de hasta 300,8 tok/s, suficiente para edición interactiva y generación de código en bucle.
- Generación y edición de código en pipelines de desarrollo: la model card reporta 520,6 tok/s lossless en edición de código y 63,33% en LiveCodeBench v6 `high` con AllPQ4_2, lo que permite usar el modelo como asistente dentro de herramientas de edición con retroalimentación casi instantánea.
- Razonamiento matemático de referencia: 98,0% en MATH-500 con AllPQ4_2 y 91,0% con QTIP 2-bit (en `effort=low`) lo hacen apto para resolver problemas numéricos y simbólicos en contextos donde no se puede usar la nube.
- Evaluación y ajuste de cuantizaciones: el repositorio incluye todos los niveles de precisión (Q8_0, Q6_K, Q4_K, PQ4_1, AllPQ4_2, FLUTE4, QTIP2) en un solo paquete, así que sirve para investigar el compromiso entre tamaño y calidad (por ejemplo, WikiText-2 PPL de 6,77 en AllPQ4_2 frente a 6,69 en Q8_0) con un mismo modelo base.
- Servidor de chat multiusuario con contexto largo: la model card cita configuraciones con contexto de 96K y 8 hilos (`96K -np 8`) dentro de 22,01 GiB de VRAM en AllPQ4_2, viable para atención al cliente o procesamiento de documentos largos en una única GPU.
- Investigación sobre decodificación especulativa: los drafter DFlash2-B16, EAGLE-4 y MTP están publicados por separado (315 MiB, 21 MiB, 1,18 GiB respectivamente), lo que permite reproducir benchmarks de aceleración de 3,4× a 6,7× frente a decodificación autoregresiva pura.

## Benchmarks y rendimiento

| Benchmark | AllPQ4_2 | FLUTE4 | Q6_K | QTIP2-SE4 | Referencia Q4_K_S (ISTA-DASLab) | Stock UD-Q4_K_XL |
|---|---|---|---|---|---|---|
| WikiText-2 PPL | 6,77 | 6,66 | no disponible | no disponible | 7,19 | no disponible |
| MATH-500 | 98,0% | no disponible | no disponible | 91,0% | no disponible | no disponible |
| LiveCodeBench v6 (high, % Hard) | 63,33% (25% Hard) | 54,0% (effort=low) | 39,1% (xhigh_40k Hard) | 46,0% (effort=low) | 58,33% aprox. (implícito) | 52,0% (effort=low) |
| HumanEval | no disponible | 98,2% (pico) | no disponible | no disponible | no disponible | 96,3% FLUTE4 vs 95,7% stock |
| HumanEval+ | no disponible | 96,3% | no disponible | no disponible | no disponible | 95,7% |
| LCB Easy | no disponible | 100,0% | no disponible | no disponible | no disponible | no disponible |

Además, la model card reporta para AllPQ4_2: 173,0 tok/s tg128 en H100, 2.409,8 tok/s pp2048 y 67,6 tok/s en decodificación autoregresiva en Strix Halo; con DFlash2-B16 se alcanzan 101–107 tok/s en código. Para AllPQ4_1 con DFlash2-B16 v3 y EAGLE-4: 3.191,1 tok/s exactos en pp2048 (pico 3.437, 2.956,6 en pp512), 88,8 tok/s AR tg128 (pico 91,1), 146,2 tok/s de media lossless (300,8 en generación de código, 170,2–182,3 en JSON, 135,6–163,0 en matemáticas), 186,7 tok/s de media mixta y 520,6 tok/s en edición de código.

## Requisitos de hardware

- VRAM estimada para pesos en GPU: 11,0 GiB con QTIP 2-bit (necesita 16 GB GPU), 16,0–21,0 GiB con AllPQ4_1/AllPQ4_2/FLUTE4 (24 GB GPU); AllPQ4_2 cabe en 22,01 GiB incluso con contexto 96K y 8 hilos.
- RAM del sistema adicional: al menos 12 GiB libres para la tabla PLE offloaded (unos 11,6 GiB), más el tamaño del drafter y la cabeza MTP.
- GPU recomendadas: AMD Strix Halo (128 GB) es el objetivo principal del autor; NVIDIA H100 (usado en telemetría de 173 tok/s tg128); cualquier GPU de 16 o 24 GB compatible con kernels de Newt.
- Cabe en GPU de consumo: sí, en GPUs de 16 GB si se usa QTIP 2-bit (11,0 GiB) y en GPUs de 24 GB con cuantizaciones de 4 bits (16–21 GiB).
- Opciones de despliegue: exclusivamente Newt (última release de https://github.com/jdziat/newt); llama.cpp upstream no soporta FLUTE 4-bit, QTIP 2-bit, AllPQ4_1/AllPQ4_2, offload PLE, DFlash2, EAGLE-4 SLRH ni MTP.
- Latencia y throughput estimados: los citados en la sección de benchmarks, medidos en H100 y Strix Halo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad | Nota |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (stock UD-Q4_K_XL) | 35B, ~3B activos | no indicado | Apache-2.0 (base) | GGUF | Hugging Face (Qwen) | Referencia oficial; LiveCodeBench v6 52,0% y HumanEval 95,7% a effort=low |
| ISTA-DASLab Q4_K_S | 35B (del mismo base) | no indicado | Apache-2.0 | GGUF | Hugging Face | WikiText-2 PPL 7,19; LiveCodeBench v6 58,33% aprox. |
| Este repositorio (AllPQ4_2) | ~55,5B totales, ~3B activos | hasta 96K en pruebas | Apache-2.0 | GGUF | Hugging Face (jdziat) | WikiText-2 PPL 6,77; MATH-500 98,0%; LCB v6 high 63,33% |

Nota: los datos de comparación proceden de la propia model card del autor; no son mediciones independientes.

## Limitaciones y advertencias

- Dependencia estricta del runtime Newt: las cuantizaciones FLUTE, QTIP, AllPQ4_1/AllPQ4_2, DFlash2, EAGLE-4 SLRH y MTP no cargan en llama.cpp upstream, lo que restringe la portabilidad y el soporte de la comunidad.
- Requisito de 12+ GiB de RAM libre para el offload de PLE; el archivo en disco es unos 11,6 GiB mayor que los pesos en GPU.
- Degradación de calidad en 2 bits fuera de `effort=low`: la model card indica explícitamente que QTIP2-SE4 rinde bien a esfuerzo bajo pero se degrada en otros niveles de esfuerzo.
- Evaluaciones realizadas por el propio autor y en gran parte con el stack Newt; los números de benchmarks no son verificación independiente.
- Idiomas limitados a inglés y chino; no se ha validado el rendimiento multilingüe en castellano ni en otros idiomas.
- La model card no documenta sesgos, tasas de alucinación ni comportamiento frente a tool calling; si el caso de uso requiere function calling, debe validarse empíricamente.
- Tamaño total del repositorio de 362,4 GB con múltiples builds; descargar solo la variante necesaria.
- Licencia Apache-2.0: uso comercial permitido, pero se debe revisar igualmente la licencia del modelo base Qwen/Qwen4-35B-A3B y las condiciones de redistribución.
- No se indica longitud máxima de contexto oficial; los 40K y 96K citados son escenarios de prueba, no un límite documentado.

## Enlaces

- Hugging Face: https://huggingface.co/jdziat/Qwen4-35B-A3B-QTIP-FLUTE-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime Newt: https://github.com/jdziat/newt
- Releases de Newt: https://github.com/jdziat/newt/releases
- Páginas de assets en el repositorio: `assets/strix_throughput.png`, `assets/benchmarks.png`, `assets/hardware_fit.png`
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
