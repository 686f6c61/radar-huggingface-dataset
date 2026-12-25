# Multiqueue/choir-toroid-520m-surgical

## Resumen

Choir Toroid-520M Surgical es un checkpoint de continuacion del preentrenamiento de `Multiqueue/choir-toroid-520m` (paso 80.000), desarrollado por Multiqueue. Se trata de un modelo de 520,2 millones de parametros con arquitectura toroid-transformer de profundidad recurrente, entrenado sobre un unico idioma (ingles) y publicado bajo licencia Apache 2.0. No es un modelo instruido: es una base preentrenada orientada a generacion de texto.

Su relevancia no reside en el tamano, sino en el metodo de seleccion de datos. El checkpoint incorpora solo +22,94 millones de tokens adicionales (el 0,44% del presupuesto total de preentrenamiento) elegidos mediante Platonic Residual Cartography, una tecnica que proyecta 250.000 documentos no vistos de FineWeb-Edu a traves de la capa intermedia del propio modelo para localizar documentos naturales que caen dentro de las tres lagunas conceptuales mas profundas detectadas por un diagnostico de 7 familias denominado Xenobrane: Earth & Ecology, History & Geopolitics y Philosophy & Ethics.

El repositorio publica ambos brazos del experimento controlado (Surgical frente a Uniform Control) junto con las trazas JSON de resultados y evaluaciones nativas en `choir_cli`, lo que permite reproducir directamente cada cifra. En un contexto de debate sobre la eficiencia del entrenamiento y el muestreo activo de datos, este modelo aporta un caso de estudio cuantificado sobre si un presupuesto minimo de tokens bien dirigido puede superar a un presupuesto homogeneo equivalente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | toroid-transformer con profundidad recurrente (recurrent-depth) |
| Parametros totales | 520.212.992 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura toroid-transformer con profundidad recurrente, que el autor etiqueta como recurrent-depth. El comportamiento caracteristico de este diseno se observa en la extrapolacion de pases en tiempo de inferencia: el numero de capas efectivas crece con cada pase, pasando de 10 capas en N=1 a 76 capas en N=12, sin reentrenar. La evaluacion nativa con `choir_cli` muestra que el rendimiento en `val_general` satura alrededor de N=4 (paso de 19,76 en N=1 a 18,13 en N=4, estable hasta N=12), lo que sugiere que el modelo extrae practicamente todo su rendimiento efectivo entre cuatro y doce iteraciones de profundidad.

El entrenamiento parte del checkpoint de paso 80.000 del modelo base y aplica una continuacion de +22,94 millones de tokens por brazo (0,44% del preentrenamiento original) con un optimizador Moonlight Muon y una tasa de aprendizaje emparejada entre los dos brazos. El brazo Surgical combina un 50% de documentos FineWeb-Edu seleccionados por el mapeo espectral y un 50% de replay balanceado; el brazo Uniform Control sustituye la seleccion por un 50% de FineWeb-Edu muestreado de forma uniforme, con identico replay, presupuesto y calendario. La seleccion de datos se realizo proyectando 250.000 documentos no vistos a traves de la capa intermedia y de los tres pases del Choir-520M, sin inferencia de profesor, sin generacion sintetica y sin tokenizador compartido. No hay datos de RLHF ni de DPO en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva en ingles, en modo base (no instruido).
- Razonamiento multi-paso evaluado en la tarea nativa MultiHop (66,7% con N=4 y N=8).
- Razonamiento analogico y de mundo en la tarea nativa Analogy/World (90,0% con N=4).
- Matematicas basicas: la evaluacion `val_math` del `choir_cli` alcanza 3,97, que corresponde a 0,763 bits por byte (BPB).
- Cobertura conceptual reforzada por el entrenamiento quirurgico en tres dominios: Earth & Ecology, History & Geopolitics y Philosophy & Ethics.
- Extrapolacion de profundidad en tiempo de inferencia (test-time pass extrapolation), con saturacion en N=4 y comportamiento estable hasta N=12.
- No consta soporte de tool calling, function calling, agentes, vision, audio ni modo de pensamiento.
- No consta capacidad multilingue mas alla del ingles.

## Casos de uso

- Investigacion en seleccion activa de datos: el repositorio publica los dos brazos del experimento y las trazas JSON, por lo que sirve como banco de pruebas reproducible para comparar muestreo dirigido frente a uniforme con presupuestos identicos.
- Estudio de modelos de escala reducida con profundidad recurrente: la tabla de extrapolacion de pases (N=1 a N=12) permite analizar el compromiso entre coste de inferencia y perplejidad en una base de 520 millones de parametros.
- Generacion de texto en dominios ambientales y de ecologia: el brazo Surgical reduce la perplejidad de Earth & Ecology de 13,74 a 13,54 en pasajes reservados, lo que favorece tareas de continuacion de texto tecnico en ese dominio.
- Completado y modelado de lenguaje en dominios de historia y geografia politica: la perplejidad en History & Geopolitics baja de 16,34 a 16,15, util para sistemas de sumarizacion o completado sobre corpus enciclopedicos.
- Ajuste fino posterior en etica y filosofia: el descenso en Philosophy & Ethics (de 16,32 a 16,12) es el mayor de los tres dominios, lo que lo convierte en punto de partida para modelos de analisis discursivo en este area.
- Evaluacion comparativa de tecnicas de diagnostico conceptual: el modelo permite reproducir el diagnostico 7-familias Xenobrane (Top-3 Gaps, External y Emerald) como referencia en estudios de cartografia de representaciones.

## Benchmarks y rendimiento

| Benchmark (Choir-520M, N=4) | Baseline 80k | Uniform Control | Xenobrane Surgical | Diferencia |
|---|---:|---:|---:|---|
| Held-Out Gap Passages PPL | 15,89 | 15,84 (-0,05) | 15,64 (-0,25) | caida 5,0x mayor |
| Earth & Ecology (PPL reservado) | 13,74 | 13,61 (-0,13) | 13,54 (-0,20) | caida 1,6x mayor |
| History & Geopolitics (PPL reservado) | 16,34 | 16,30 (-0,04) | 16,15 (-0,19) | caida 4,8x mayor |
| Philosophy & Ethics (PPL reservado) | 16,32 | 16,29 (-0,03) | 16,12 (-0,21) | caida 6,0x mayor |
| `choir_cli` val_general | 18,25 | 18,18 (-0,07) | 18,13 (-0,12) | ganancia 1,7x (0,900 BPB) |
| `choir_cli` val_math | 3,99 | 3,97 (-0,02) | 3,97 (-0,02) | 0,763 BPB (mejora a LFM3-1.7B: 0,767) |
| `choir_cli` val_easy | 2,61 | 2,60 | 2,60 | sin olvido |
| `choir_cli` val_reasoning | 1,51 | 1,51 | 1,51 | sin olvido |
| MultiHop (N=4) | 65,0% | 66,7% | 66,7% | +1,7 pp |
| MultiHop (N=8) | 63,3% | 66,7% | 66,7% | +3,4 pp |
| Analogy/World (N=4) | 90,0% (+3,45) | 90,0% (+3,59) | 90,0% (+3,57) | +15 pp frente a LFM3-1.7B |
| Xeno 7-Fam, Top-3 Gaps | 62,13% | 61,07% | 61,60% | +0,53 pp vs control |
| Xeno 7-Fam, External (100) | 70,04% | 69,56% | 70,28% | +0,72 pp (+0,24 neto) |
| Xeno 7-Fam, Emerald (20) | 78,40% | 78,80% | 80,00% | +1,20 pp (+1,60 neto) |

Extrapolacion de pases en tiempo de inferencia (checkpoint Surgical, `choir_cli`):

| Pases N | 1 (10L) | 2 (16L) | 3 (22L) | 4 (28L) | 6 (40L) | 12 (76L) |
|---|---:|---:|---:|---:|---:|---:|
| val_general | 19,76 | 18,42 | 18,20 | 18,13 | 18,13 | 18,14 |
| val_math | 4,29 | 4,02 | 3,98 | 3,97 | 3,97 | 3,98 |
| val_easy | 2,69 | 2,61 | 2,60 | 2,60 | 2,60 | 2,60 |
| val_reasoning | 1,51 | 1,51 | 1,51 | 1,51 | 1,51 | 1,51 |

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32, ~2,1 GB de pesos): aproximadamente 3 a 4 GB incluyendo activaciones y cache de contexto.
- En fp16/bf16, el peso ronda 1,0 GB, por lo que cabe con holgura en cualquier GPU consumer con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060, RTX 4090).
- En cuantizacion de 8 bits el peso se reduce a unos 520 MB y en 4 bits a unos 260 MB; no obstante, el autor no publica ficheros cuantizados ni instrucciones de cuantizacion, asi que el procedimiento seria manual a partir de los safetensors.
- Opciones de despliegue: el autor utiliza un runtime propio denominado `choir_cli` (C++ nativo), disponible en el repositorio de referencia. No consta soporte en la informacion disponible para vLLM, TGI, Ollama ni llama.cpp; la naturaleza recurrente en profundidad puede complicar la integracion en runtimes estandar.
- Latencia y throughput: no disponibles. La extrapolacion de pases implica un coste de calculo proporcional al producto de pases por capas efectivas (de 10 capas en N=1 a 76 capas en N=12), por lo que N=4 (28 capas efectivas) es el punto de operacion razonable.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Architecture | Licencia | Notas de rendimiento |
|---|---:|---|---|---|---|
| Choir Toroid-520M Surgical | 520M | no disponible | toroid-transformer recurrente | Apache 2.0 | val_math 0,763 BPB; MultiHop 66,7% |
| Choir Toroid-520M (base, paso 80k) | 520M | no disponible | toroid-transformer recurrente | Apache 2.0 | PPL gap 15,89; val_general 18,25 |
| LFM3-1.7B | 1,7B aprox. | no disponible | no disponible | no disponible | val_math 0,767 BPB; Analogy/World 15 pp por debajo |
| Uniform Control (brazo del mismo experimento) | 520M | no disponible | toroid-transformer recurrente | Apache 2.0 | PPL gap 15,84; val_general 18,18 |

El dato comparativo relevante es que el modelo supera ligeramente a LFM3-1.7B en la metrica val_math (0,763 frente a 0,767 BPB, donde menor es mejor) pese a contar con aproximadamente un tercio de los parametros. Frente a su propio control uniforme, la mejora se concentra en los dominios objetivo (hasta 6,0 veces mayor caida de perplejidad en Philosophy & Ethics) y no acompana en general.

## Limitaciones y advertencias

- Es un checkpoint base preentrenado, no instruido: no responde de forma fiable a instrucciones en formato chat sin ajuste posterior.
- Solo ingles: no consta soporte de otros idiomas.
- La longitud de contexto no esta documentada en la informacion disponible, por lo que no debe asumirse una ventana superior a la de un modelo estandar de su categoria sin verificacion empirica.
- Riesgo de alucinacion: al ser un modelo base de 520 millones de parametros, la generacion de hechos debe tratarse con cautela; no hay evaluaciones de fidelidad factual publicadas.
- Sesgos: el entrenamiento se realiza sobre FineWeb-Edu con seleccion y replay, pero el autor no publica analisis de sesgos. El sesgo propio de las fuentes web puede persistir.
- Las mejoras del brazo Surgical son modestas en terminos absolutos (entre 0,05 y 0,25 puntos de perplejidad) y se obtienen con un presupuesto muy limitado; no hay garantia de que se transfieran a otros corpus, idiomas o tareas.
- Licencia Apache 2.0, permisiva para uso comercial, sin restricciones adicionales declaradas por el autor.
- La reproducibilidad en produccion depende de `choir_cli`, un runtime propio no estandar que no figura en los ecosistemas habituales de despliegue.
- Las tablas de benchmarks se basan en evaluaciones nativas del autor con N=4 pases, y no deben compararse directamente con resultados publicados de MMLU, HumanEval o GSM8K, que no aparecen en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Multiqueue/choir-toroid-520m-surgical
- Modelo base: https://huggingface.co/Multiqueue/choir-toroid-520m
- Articulo del autor: https://azoa.online/writing/an-fmri-for-llms.html
