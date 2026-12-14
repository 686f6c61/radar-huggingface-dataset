# Majipa/Nanbeige4.3-3B-GGUF

## Resumen

Nanbeige4.3-3B-GGUF es la colección de cuantizaciones en formato GGUF del modelo Nanbeige4.3-3B, publicada por el usuario Majipa para su ejecución local con llama.cpp. El modelo base lo desarrolla Nanbeige, y esta ficha describe específicamente el repositorio de cuantizaciones, que cubre desde 1 bit hasta 8 bits con distintos esquemas (K-quants, I-quants, TQ y Q). El repositorio acumula 8360 descargas y está publicado bajo licencia Apache 2.0.

El modelo base es un transformer de 4.169.800.704 parámetros según los metadatos del Hub (etiquetado comercialmente como 3B). El repositorio incluye 30 archivos GGUF más los datos de benchmarks y calidad, con un tamaño total de 66,7 GB. La model card del cuantizador documenta mediciones propias de velocidad (tokens por segundo) y de calidad (entropía cruzada y divergencia KL frente a BF16) sobre WikiText-2, lo que permite elegir el nivel de cuantización con criterio cuantitativo.

La relevancia de este repositorio es práctica: permite ejecutar un modelo de ~4,2B en hardware de consumo (la card reporta pruebas en una GTX 1650 de 4 GiB con offload Vulkan) y ofrece una tabla de compromiso entre tamaño en disco, velocidad de generación y degradación de calidad. La cuantización Q4_K_M (2,40 GiB) se presenta como punto de partida recomendado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalle de la arquitectura del modelo base no disponible) |
| Parametros totales | 4.169.800.704 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de la card usa `-c 2048`) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, Q1_0, TQ1_0, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_0, Q2_K, Q2_K_S, TQ2_0, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_0, Q5_1, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base Nanbeige4.3-3B (tipo de atención, composición del dataset, número de tokens de entrenamiento ni si hubo RLHF o DPO). Lo que sí está documentado es el proceso de cuantización: los archivos se generaron a partir de pesos BF16 y se emplearon dos variantes de construcción, cuantizaciones "plain" y cuantizaciones con matriz de importancia (imatrix) calculada sobre el conjunto de entrenamiento de WikiText-2. Las variantes IQ (IQ1, IQ2, IQ3) y algunas K-quants (Q2_K_S, Q4_K_M, Q5_K_M, etc.) usan esta imatrix, mientras que Q1_0, Q2_0, Q3_K_*, Q4_0, Q4_1 y Q5_0/1 se construyeron sin ella.

La innovación técnica relevante de este repositorio no está en el modelo sino en la documentación de calidad: la model card publica entropía cruzada y divergencia KL frente a BF16 para cada cuantización, medidas sobre 1020 tokens puntuados de WikiText-2 (cuatro fragmentos idénticos de 512 tokens). Esto permite distinguir, por ejemplo, que IQ3_M (3,3344 de entropía cruzada) supera ligeramente a Q4_K_M (3,5138) en calidad pese a ocupar menos espacio, y que las cuantizaciones de 1 y 2 bits "plain" (Q1_0, TQ1_0, Q2_0, TQ2_0) degradan gravemente la perplejidad (entropía cruzada entre 15,6 y 20,6).

## Capacidades

- Generación de texto conversacional: la card etiqueta el repositorio como "conversational" y `text-generation`.
- Ejecución local con llama.cpp: todos los archivos son GGUF y se cargan con `llama-cli`, `llama-server` o interfaces compatibles.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que puede servirse mediante API compatible con el ecosistema de endpoints.
- Razonamiento, código y uso de herramientas: la model card del publicador incluye una figura de benchmark comparando "coding, tool use, and reasoning", lo que sugiere que el modelo base está orientado a esas tareas (resultados no disponibles en detalle).
- Capacidades multilingües: no disponible.
- Capacidades especiales (visión, audio, thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado local en portátiles modestos: con Q4_K_M (2,40 GiB) el modelo cabe en una GTX 1650 de 4 GiB con offload Vulkan, como demuestra la propia card, lo que permite desarrollar y probar prompts sin depender de la nube.
- Asistentes conversacionales de escritorio: el formato GGUF y la etiqueta "conversational" facilitan integrar el modelo en aplicaciones de chat locales mediante `llama-server`.
- Evaluación de compromiso calidad/tamaño: las tablas de entropía cruzada y KL permiten seleccionar la cuantización adecuada para un presupuesto de disco y RAM concreto (por ejemplo, IQ3_M frente a Q4_K_M).
- Servicio de inferencia ligero en CPU: la card reporta 24,33 tok/s de generación con Q4_K_M en un i5-9300H, suficiente para tareas de baja concurrencia.
- Generación de código y uso de herramientas en pipelines locales: si se confirman las capacidades del modelo base, puede emplearse para autocompletado y llamadas a funciones en entornos sin conectividad.
- Pruebas de regresión de cuantizaciones: los CSV de benchmarks y calidad permiten reproducir y comparar el efecto de cada esquema sobre un mismo modelo.

## Benchmarks y rendimiento

Rendimiento de inferencia medido por el autor del repositorio (i5-9300H, 4 hilos, GTX 1650 4 GiB con offload Vulkan, contexto de 2048, 32 tokens de prompt y 16 generados):

| Formato | Tamano (GiB) | Prompt (tok/s) | Generacion (tok/s) | Generacion vs Q8_0 |
|---|---:|---:|---:|---:|
| Q1_0 | 0,87 | 182,11 | 34,27 | 9,81× |
| IQ1_S | 1,13 | 155,51 | 35,26 | 10,09× |
| IQ1_M | 1,18 | 138,56 | 28,83 | 8,25× |
| Q2_0 | 1,49 | 160,99 | 43,39 | 12,41× |
| Q2_K_S | 1,56 | 144,49 | 35,10 | 10,04× |
| IQ3_M | 1,94 | 104,62 | 17,60 | 5,03× |
| Q3_K_M | 2,02 | 120,59 | 19,72 | 5,64× |
| IQ4_XS | 2,21 | 130,24 | 18,67 | 5,34× |
| Q4_K_M | 2,40 | 126,74 | 24,33 | 6,96× |
| Q5_K_M | 2,78 | 100,02 | 20,98 | 6,00× |
| Q6_K | 3,19 | 75,54 | 15,43 | 4,42× |
| Q8_0 (referencia) | 4,13 | 32,43 | 3,50 | 1,00× |

Calidad medida sobre WikiText-2 (nats/token, menor es mejor):

| Formato | Entropia cruzada | KL vs BF16 |
|---|---:|---:|
| BF16 (referencia) | 3,3805 | 0,0000 |
| IQ3_M | 3,3344 | 0,3107 |
| IQ4_XS | 3,3785 | 0,1134 |
| Q4_K_M | 3,5138 | 0,1593 |
| Q5_K_M | 3,4055 | 0,0665 |
| Q6_K | 3,4704 | 0,0339 |
| Q8_0 | 3,4049 | 0,0064 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible; la card enlaza una figura del publicador con comparativas de coding, tool use y reasoning, pero sin cifras extraíbles.

## Requisitos de hardware

- VRAM estimada: desde ~1,2 GiB (IQ1_M) hasta ~4,2 GiB (Q8_0); Q4_K_M requiere unos 2,5 GiB en disco y espacio equivalente en memoria.
- GPU recomendadas: cualquier GPU con 4 GiB o más (la card valida GTX 1650 4 GiB); para Q8_0 conviene 6 GiB o más. En GPU de gama alta (RTX 4090, A100) el modelo es trivial en memoria y el cuello de botella pasa a ser el ancho de banda.
- Cabe en GPU de consumo: sí, desde GTX 1650/RTX 3050 hasta RTX 4090, usando offload parcial o total.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama y cualquier frontend compatible con GGUF; la etiqueta `endpoints_compatible` sugiere compatibilidad con APIs de endpoints.
- Latencia y throughput: medidos por el autor en CPU+GPU mixta, entre 3,50 tok/s (Q8_0) y 43,39 tok/s (Q2_0) de generación; en GPU dedicada con todos los layers en VRAM se esperan cifras superiores, aunque no se publican mediciones de ese escenario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-GGUF (este) | 4,17B | no disponible | Apache 2.0 | GGUF | 30 cuantizaciones, benchmarks de calidad publicados |
| Modelo base Nanbeige4.3-3B | 4,17B | no disponible | Apache 2.0 | safetensors (presumible) | Pesos originales en BF16 |
| Alternativas de ~3-4B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de información suficiente para comparar con modelos alternativos concretos de la misma categoría.

## Limitaciones y advertencias

- Las cuantizaciones de 1 y 2 bits "plain" (Q1_0, TQ1_0, Q2_0, TQ2_0) presentan una degradación severa: entropía cruzada entre 15,6 y 20,6 frente a 3,38 de BF16. No son aptas para producción.
- Las cuantizaciones IQ de 1 bit (IQ1_S, IQ1_M) también degradan notablemente la calidad (entropía cruzada 4,16-4,42; KL 1,51-1,84).
- Los benchmarks de velocidad se midieron en un único equipo (i5-9300H + GTX 1650) y no son extrapolables a otras configuraciones.
- La calidad se evaluó únicamente sobre WikiText-2; no hay evaluación en tareas downstream (código, matemáticas, razonamiento).
- Sesgos, riesgo de alucinación y limitaciones idiomáticas del modelo base: no disponible en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datasets empleados en su entrenamiento.
- El repositorio tiene 0 likes y fue creado y actualizado en diciembre de 2026; es un artefacto de cuantización de terceros, no oficial de Nanbeige.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Majipa/Nanbeige4.3-3B-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Sección de rendimiento del modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B#Model-Performance
- Figura de benchmarks del publicador: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/resolve/963be8dceaa1c122bf76d50bbc56c5eaff3c0e23/figures/nanbeige43_3b_home_figure_2x4.png
- CSV de benchmarks de velocidad: https://huggingface.co/Majipa/Nanbeige4.3-3B-GGUF/blob/main/benchmarks.csv
- CSV de calidad: https://huggingface.co/Majipa/Nanbeige4.3-3B-GGUF/blob/main/quality.csv
