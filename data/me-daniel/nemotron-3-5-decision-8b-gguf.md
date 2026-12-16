# Me-Daniel/Nemotron-3.5-Decision-8B-GGUF

## Resumen

Nemotron 3.5 Decision 8B es un modelo de decisión de NVIDIA (8.489.553.920 parámetros) diseñado para que agentes tomen decisiones acotadas: lee evidencia y una pregunta y devuelve probabilidades por opción (elección entre alternativas, sí/no o una valoración) en un único pase hacia delante, sin generar texto. Esta ficha cubre la cuantización GGUF comunitaria de Me-Daniel, publicada para llama.cpp y orientada a equipos con 16 GB de RAM en Mac o GPU de 12 GB.

El archivo principal, `Nemotron-3.5-Decision-8B-7.0G-DMix-Q6_K.gguf`, ocupa 7,0 GB y aplica una mezcla de precisión: capas a 6 bits, claves y valores de atención a 8 bits y embedding de tokens a 5 bits. Según el autor, sus probabilidades quedan más cerca del BF16 original que un Q6_K estándar del mismo tamaño (la mitad de KL media) y mucho más cerca que los pesos NVFP4 oficiales de NVIDIA (una decimocuarta parte), con 479 de 480 respuestas idénticas al BF16.

Es relevante porque los modelos de decisión se usan por sus probabilidades, no solo por la respuesta ganadora, y la cuantización puede desplazar sistemáticamente la confianza. Esta cuantización incluye comprobaciones explícitas de calibración de temperatura y Brier score, lo que la hace útil para enrutado de peticiones, validación de acciones propuestas y triaje en pipelines de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 34 capas con lectura bidireccional de la entrada (estado y pregunta) en un solo pase y token de lectura final (readout); detalles completos de atención no disponibles |
| Parametros totales | 8.489.553.920 |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF DMix: capas a Q6_K, claves y valores de atención a 8 bits, embedding de tokens a Q5_K; archivo de 7,0 GB. Otras cuantizaciones en preparación |
| Idiomas soportados | No disponibles |
| Licencia | openmdw-1.1 (etiqueta `license: other` en el Hub) |
| Formato de pesos | GGUF (llama.cpp); modelo base en BF16 |
| Pipeline | text-classification |
| Tamaño del repo | 14,0 GB |
| Modelo base | nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer de 34 capas que procesa la entrada (estado y pregunta) en ambas direcciones en un único pase y termina en un token de lectura (readout) que produce una probabilidad por opción. No genera texto: la salida es una distribución de probabilidad sobre las opciones, lo que permite obtener decisiones calibradas (elección, sí/no o valoración) con una sola pasada. Los detalles de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

La cuantización se construyó con herramientas estándar de llama.cpp (`llama-quantize`, sin parches) y un build que incluye el PR #33620. El proceso tuvo tres pasos: (1) matriz de importancia (imatrix) calculada con 790 peticiones de decisión de benchmarks no usados para la evaluación, renderizadas con la plantilla de decisión del propio modelo; (2) tabla de sensibilidad por clase de tensor, que mostró que bajar las claves y valores de atención desplazaba las salidas unas 10 veces más por byte ahorrado que bajar las capas feed-forward, por lo que se mantienen a 8 bits, el embedding de tokens a Q5_K y el resto (incluida la cabeza de salida) a Q6_K; (3) cuantización con las herramientas de serie.

## Capacidades

- Toma de decisiones acotadas: elección entre opciones (hasta 151 intenciones en CLINC150), probabilidad sí/no y valoración en 5 niveles.
- Salida de probabilidades calibradas por opción en un único forward pass, sin texto generado.
- Enrutado de peticiones a modelos o herramientas (benchmark When2Call de acciones de uso de herramientas).
- Verificación de acciones propuestas por un agente antes de ejecutarlas.
- Triaje y clasificación de intenciones.
- Evaluado en tareas de razonamiento de opción múltiple (ARC-Challenge), inferencia de lenguaje natural (ANLI), análisis de sentimiento (SST-2) y reseñas (Amazon reviews).
- Capacidad conversacional según las etiquetas del Hub; no se detallan capacidades multilingües.
- No dispone de generación de texto libre, tool calling generativo ni modo de razonamiento extendido (thinking).

## Casos de uso

- Enrutado de peticiones a modelos o herramientas: el modelo recibe el estado y la pregunta y devuelve la probabilidad de cada opción (por ejemplo, qué herramienta usar), lo que permite decidir el destino con un umbral de confianza en una sola pasada y sin coste de generación.
- Validación de acciones de agentes: antes de ejecutar una acción propuesta, se consulta al modelo con la evidencia disponible y se obtiene una probabilidad sí/no; si la confianza es baja se escala a revisión humana.
- Triaje de soporte: clasificación de intenciones entre un conjunto amplio de etiquetas (el benchmark CLINC150 cubre 151 intenciones) para asignar tickets al equipo adecuado.
- Moderación y filtrado binario: decisiones sí/no sobre contenido o solicitudes con probabilidades calibradas que permiten fijar umbrales ajustados al coste de falsos positivos y negativos.
- Puntuación de calidad o satisfacción: valoración en 5 niveles de reseñas o interacciones, útil para priorizar colas de revisión.
- Clasificación en pipelines de CI/CD o procesamiento por lotes: al no generar texto y caber en GPU de 12 GB o Mac de 16 GB, puede ejecutarse en hardware modesto para decidir sobre solicitudes en tiempo casi real.
- Evaluación de opciones en sistemas de recomendación o encuestas: comparación de alternativas con probabilidades por opción en lugar de una única etiqueta.

## Benchmarks y rendimiento

Datos publicados por el autor de la cuantización. KL media respecto al BF16 en las probabilidades por opción, 80 lecturas retenidas por benchmark (menor es más cercano):

| Benchmark | Tipo de tarea | Este DMix 7,0 GB | Q6_K (dbirks) 7,0 GB | NVFP4 oficial (NVIDIA) 7,1 GB |
|---|---|---|---|---|
| ARC-Challenge | elección, 4 opciones | 0,00002 | 0,00003 | 0,0014 |
| ANLI | elección, 3 opciones | 0,0009 | 0,0019 | 0,0095 |
| CLINC150 | elección, 151 intenciones | 0,0009 | 0,0019 | 0,0166 |
| When2Call | elección, acción de herramienta | 0,0002 | 0,0007 | 0,0033 |
| Amazon reviews | valoración, 5 niveles | 0,0005 | 0,0004 | 0,0040 |
| SST-2 | sí/no | 0,0001 | 0,0002 | 0,0018 |
| Global | | 0,0004 | 0,0009 | 0,0061 |
| Misma respuesta que BF16 | | 479 / 480 | 479 / 480 | 471 / 480 |
| Precisión (BF16: 79,8 %) | | 79,8 % | 80,0 % | 79,4 % |

Otros datos del autor: frente al Q6_K estándar, la KL media es 0,50 veces (intervalo del 95 %: 0,35-0,75) y la media geométrica por lectura 0,81 (0,73-0,91); frente al NVFP4 oficial, 0,071 veces (0,054-0,093) y 0,25 por lectura (0,22-0,29). Calibración de confianza: temperatura ajustada 1,008 (elección), 1,015 (sí/no) y 1,002 (valoración); la confianza en la respuesta elegida se mueve +0,04 puntos de media y como máximo 8 puntos en una lectura (NVFP4: hasta 27 puntos); Brier score 0,330 frente a 0,329 del BF16. La puntuación se hizo con el endpoint `/v1/systemone` de llama.cpp; el GGUF BF16 coincide con el código de Transformers de NVIDIA (KL media 0,0002, misma respuesta en 20 de 20 comprobaciones).

## Requisitos de hardware

- VRAM/RAM: archivo de 7,0 GB; pensado para Mac de 16 GB y GPU de 12 GB. En GPU ocupa unos 70 MB (1 %) más que el Q6_K estándar por las claves y valores a 8 bits, ya que llama.cpp mantiene el embedding de tokens en memoria de CPU.
- GPU recomendadas: no se especifican modelos concretos; el requisito indicado es una GPU de 12 GB o superior (por ejemplo, RTX 3060 12 GB, RTX 4070 12 GB o superiores).
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB o más; también en Apple Silicon con 16 GB de memoria unificada.
- Despliegue: llama.cpp (requiere un build con el PR #33620); compatible con endpoints según las etiquetas del Hub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (KL media vs BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este DMix 7,0 GB | 8,49 B | No disponible | 0,0004 | openmdw-1.1 | GGUF en el Hub |
| Q6_K (dbirks), 7,0 GB | 8,49 B | No disponible | 0,0009 | openmdw-1.1 (derivada) | GGUF en el Hub |
| NVFP4 oficial (NVIDIA), 7,1 GB | 8,49 B | No disponible | 0,0061 | openmdw-1.1 | GGUF convertido por parasite6 |
| Nemotron 3.5 Decision 8B BF16 | 8,49 B | No disponible | referencia (precisión 79,8 %) | openmdw-1.1 | Pesos BF16 de NVIDIA |

No se dispone de comparativas con modelos de decisión de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización comunitaria, no un lanzamiento de NVIDIA; el soporte y las garantías dependen del autor de la cuantización.
- El modelo no genera texto: solo produce probabilidades por opción, por lo que no sirve para tareas generativas.
- Licencia openmdw-1.1: deben revisarse sus términos antes de uso comercial; el Hub la etiqueta como `license: other`.
- Idiomas soportados no disponibles; no hay garantía de comportamiento multilingüe.
- Longitud de contexto no disponible; no se recomienda asumir ventanas largas sin verificación.
- Riesgo de alucinación no aplicable en el sentido generativo, pero las probabilidades pueden estar mal calibradas fuera de las distribuciones evaluadas; la confianza se validó en seis benchmarks concretos.
- La evaluación se hizo con el endpoint `/v1/systemone` de llama.cpp; otros runtimes (incluidos los de NVIDIA con cuantización de activaciones) no se midieron.
- Requiere un build de llama.cpp con el PR #33620; versiones anteriores pueden no cargar el archivo correctamente.
- Los archivos más pequeños están en preparación; solo hay un GGUF publicado.

## Enlaces

- Hugging Face: https://huggingface.co/Me-Daniel/Nemotron-3.5-Decision-8B-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- llama.cpp PR #33620: no disponible (referenciado en la model card sin URL completa)
