# Me-Daniel/Nemotron-3.5-Decision-8B-GGUF

## Resumen

Nemotron 3.5 Decision 8B GGUF es una cuantización comunitaria, no oficial de NVIDIA, del modelo NVIDIA-Nemotron-3.5-Decision-8B-BF16, publicada por el usuario Me-Daniel en formato GGUF para su uso con llama.cpp. El modelo base es un "decision model" de 8.489.553.920 parámetros diseñado para realizar decisiones acotadas en agentes: lee evidencia y una pregunta, y devuelve probabilidades sobre opciones (elección entre alternativas, probabilidad sí/no o una valoración) en un único forward pass, sin generar texto.

La relevancia de esta cuantización radica en su esquema DMix: mantiene las claves y valores de atención a 8 bits en las 34 capas y el resto de cada capa entre 3 y 6 bits, lo que según el autor reduce el error KL frente al modelo BF16 en comparación con cuantizaciones estándar del mismo tamaño. Se ofrecen tres ficheros (4.2 GB, 5.0 GB y 7.0 GB) orientados a GPUs de 8, 10 y 12-16 GB respectivamente.

El pipeline declarado es text-classification y el modelo está pensado para enrutamiento de peticiones, validación de acciones propuestas y triaje, no para generación de texto libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 34 capas con lectura bidireccional de la entrada y token de lectura final (readout token) |
| Parametros totales | 8.489.553.920 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF DMix: Q3_K_M (4.2 GB), Q4_K_M (5.0 GB), Q6_K (7.0 GB); claves y valores de atención a 8 bits, resto de capas entre 3 y 6 bits; imatrix |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 34 capas que procesa la entrada (estado y pregunta) en ambas direcciones en una sola pasada y termina en un token de lectura (readout token) que produce una probabilidad por opción. Esta arquitectura bidireccional con readout es propia de modelos de decisión y clasificación, no de modelos generativos autoregresivos.

La cuantización DMix de esta ficha almacena las claves y valores de atención a 8 bits en las 34 capas y el resto de cada capa entre 3 y 6 bits, con importance matrix (imatrix). Según el autor, el fichero de 7.0 GB tiene la mitad del KL medio de un Q6_K estándar, el de 5.0 GB la mitad del KL medio de un Q4_K_M estándar siendo 0.2 GB más pequeño, y el de 4.2 GB aproximadamente un cuarto del KL de un Q3_K_M estándar. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Decisión acotada entre opciones: devuelve una probabilidad por opción en un único forward pass, sin generar texto.
- Clasificación sí/no mediante probabilidad.
- Valoración en niveles (por ejemplo, ratings de 5 niveles en Amazon reviews).
- Enrutamiento de peticiones a modelos o herramientas (tool routing).
- Verificación de acciones propuestas por agentes (action checking).
- Triaje de casos.
- Clasificación de intenciones en conjuntos amplios (hasta 151 intenciones en CLINC150).
- Lectura bidireccional de la entrada y token de lectura final (readout token).
- No se documenta soporte de tool calling generativo, agentes multi-paso, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Enrutamiento de peticiones a modelos o herramientas: el modelo recibe el estado y la pregunta y devuelve la probabilidad de cada opción de destino, lo que permite elegir el modelo o la herramienta más adecuada sin generar texto intermedio.
- Verificación de acciones propuestas por agentes: antes de ejecutar una acción, se consulta al modelo la probabilidad de que sea correcta o segura, usando la salida como señal de aprobación o rechazo.
- Triaje de tickets o incidencias: clasificación en categorías cerradas mediante probabilidades por opción, aprovechando la naturaleza de clasificación del modelo.
- Clasificación de intenciones en atención al cliente: con hasta 151 intenciones (CLINC150) el modelo puede asignar probabilidad a cada intent declarado en un catálogo cerrado.
- Filtrado binario sí/no: moderación o comprobación de condiciones mediante la probabilidad sí/no (por ejemplo, SST-2 en los benchmarks del autor).
- Valoración automática en escalas discretas: asignación de ratings de 5 niveles (como en Amazon reviews) para encuestas o revisiones.
- Despliegue en entornos con recursos limitados: los ficheros de 4.2 GB y 5.0 GB permiten ejecutar el modelo en GPUs de 8 y 10 GB con llama.cpp, integrándolo en pipelines de decisión locales.

## Benchmarks y rendimiento

El autor publica comparativas de KL medio frente al modelo BF16 sobre seis benchmarks de decisión (80 lecturas retenidas por benchmark). No se publican resultados de MMLU, HumanEval, GSM8K ni similares.

Fichero de 7.0 GB (DMix) frente a Q6_K (dbirks) y NVFP4 oficial (NVIDIA):

| Benchmark | Tipo de tarea | DMix 7.0 GB | Q6_K 7.0 GB | NVFP4 7.1 GB |
|---|---|---|---|---|
| ARC-Challenge | elección, 4 opciones | 0.00002 | 0.00003 | 0.0014 |
| ANLI | elección, 3 opciones | 0.0009 | 0.0019 | 0.0095 |
| CLINC150 | elección, 151 intenciones | 0.0009 | 0.0019 | 0.0166 |
| When2Call | elección, acción de tool use | 0.0002 | 0.0007 | 0.0033 |
| Amazon reviews | rating, 5 niveles | 0.0005 | 0.0004 | 0.0040 |
| SST-2 | sí/no | 0.0001 | 0.0002 | 0.0018 |
| Global | | 0.0004 | 0.0009 | 0.0061 |
| Misma respuesta que BF16 | | 479/480 | 479/480 | 471/480 |
| Accuracy (BF16: 79.8%) | | 79.8% | 80.0% | 79.4% |

Fichero de 5.0 GB (DMix) frente a Q4_K_M (dbirks) y NVFP4 oficial (NVIDIA):

| Benchmark | Tipo de tarea | DMix 5.0 GB | Q4_K_M 5.2 GB | NVFP4 7.1 GB |
|---|---|---|---|---|
| ARC-Challenge | elección, 4 opciones | 0.0010 | 0.0013 | 0.0014 |
| ANLI | elección, 3 opciones | 0.0066 | 0.0182 | 0.0095 |
| CLINC150 | elección, 151 intenciones | 0.0188 | 0.0337 | 0.0166 |
| When2Call | elección, acción de tool use | 0.0010 | 0.0026 | 0.0033 |
| Amazon reviews | rating, 5 niveles | 0.0027 | 0.0063 | 0.0040 |
| SST-2 | sí/no | 0.0004 | 0.0003 | 0.0018 |
| Global | | 0.0051 | 0.0104 | 0.0061 |
| Misma respuesta que BF16 | | 472/480 | 474/480 | 471/480 |
| Accuracy (BF16: 79.8%) | | 80.2% | 80.4% | 79.4% |

Para el fichero de 4.2 GB, la información proporcionada solo incluye el valor de ARC-Challenge (0.0010 frente a Q3_K_M de prithivMLmods), sin el resto de la tabla.

## Requisitos de hardware

- VRAM estimada: el fichero de 4.2 GB está orientado a GPUs de 8 GB; el de 5.0 GB a GPUs de 10 GB y Macs de 16 GB; el de 7.0 GB a GPUs de 12 GB y Macs de 16 GB.
- GPU recomendadas: el autor menciona GPUs de 8, 10 y 12 GB; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU consumer: sí, según los tamaños indicados por el autor (GPUs de 8 a 12 GB).
- Opciones de despliegue: llama.cpp (librería declarada); el fichero de 5.0 GB es el que carga un `-hf` sin argumentos adicionales.
- Nota de memoria: en GPU el fichero de 7.0 GB ocupa aproximadamente 70 MB (1%) más que un Q6_K estándar, por las claves y valores a 8 bits, ya que llama.cpp mantiene el token embedding en memoria de CPU.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (KL global frente a BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron 3.5 Decision 8B DMix 7.0 GB (esta ficha) | 8.489.553.920 | no disponible | 0.0004 | openmdw-1.1 | GGUF en Hugging Face |
| Nemotron 3.5 Decision 8B Q6_K (dbirks) | 8.489.553.920 | no disponible | 0.0009 | openmdw-1.1 | GGUF en Hugging Face |
| NVFP4 oficial (NVIDIA) | 8.489.553.920 | no disponible | 0.0061 | openmdw-1.1 | Pesos NVFP4, 7.1 GB |
| Nemotron 3.5 Decision 8B DMix 5.0 GB | 8.489.553.920 | no disponible | 0.0051 | openmdw-1.1 | GGUF en Hugging Face |
| Nemotron 3.5 Decision 8B Q4_K_M (dbirks) | 8.489.553.920 | no disponible | 0.0104 | openmdw-1.1 | GGUF en Hugging Face |

No se dispone de comparativas con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización comunitaria, no una publicación oficial de NVIDIA; la precisión y el soporte dependen del autor de la cuantización.
- El modelo no genera texto: solo devuelve probabilidades por opción, por lo que no sirve para tareas generativas.
- En preguntas con opciones muy próximas ("close calls"), el autor recomienda usar un fichero de mayor tamaño; el de 4.2 GB puede degradar decisiones ajustadas.
- El fichero de 5.0 GB cambia dos respuestas más que el Q4_K_M (8 frente a 6 de 480), principalmente en las preguntas de 151 intenciones de CLINC150.
- La licencia openmdw-1.1 se etiqueta como "other" en el Hub; deben revisarse sus términos para uso comercial.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto.
- El pipeline declarado es text-classification, no text-generation; integrarlo como generador sería un uso incorrecto.
- No se documentan requisitos de formato de prompt ni de token de lectura para obtener las probabilidades por opción.

## Enlaces

- Hugging Face: https://huggingface.co/Me-Daniel/Nemotron-3.5-Decision-8B-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Licencia: https://openmdw.ai/license/1-1/
