# divg07/groundhog-1-W8A8

## Resumen

groundhog-1-W8A8 es una cuantización INT8 W8A8 del modelo de decisión groundhog-1, desarrollada por el usuario divg07 como checkpoint comunitario no oficial. El modelo base, baselabs/groundhog-1, es un modelo de mezcla de expertos (MoE) de 26.500 millones de parámetros (aproximadamente 4.000 millones activos por token), post-entrenado a partir de Gemma-4-26B-A4B. Su función no es la generación de texto libre, sino devolver una probabilidad para cada opción de cada pregunta sobre un estado dado, todo ello a partir de un único prefill compartido.

Esta cuantización reduce el peso en disco de 50 GB a 27 GB y, en una A100 de 80 GB, libera unos 21 GiB que vLLM reasigna a la caché KV, pasando de 89.666 a 198.186 tokens de caché. Según el autor, mantiene una precisión prácticamente idéntica al BF16 (índice público Jev Decision Index 0.3 de 73,67 frente a 73,76) y mejora el rendimiento a 11,77 decisiones por segundo y 0,92 s de latencia mediana, frente a 10,62 decisiones/s y 1,04 s del BF16.

Es relevante para quienes despliegan modelos de decisión en producción con vLLM y necesitan mayor concurrencia o contexto más largo sin cambiar de hardware. El checkpoint no está respaldado ni soportado por Baseten ni por Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, post-entrenada desde Gemma-4-26B-A4B |
| Parametros totales | 26.544.133.710 (26B) |
| Parametros activos | ~4B por token |
| Longitud de contexto | 24.576 tokens servidos en vLLM (entrenado hasta 131.072) |
| Tipos de cuantizacion | INT8 W8A8: pesos simetricos con una escala por canal de salida; activaciones INT8 simetricas dinamicas por token (formato compressed-tensors `int-quantized`) |
| Idiomas soportados | Ingles (en) |
| Licencia | other (mit-and-apache-2.0) |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 26B parámetros totales y aproximadamente 4B activos por token, derivado de Gemma-4-26B-A4B mediante post-entrenamiento para convertirlo en un modelo de decisión. En lugar de generar texto, el modelo responde preguntas de tipo elección múltiple, sí/no y puntuación sobre un estado, devolviendo una probabilidad por opción desde un único prefill compartido del estado. No se dispone de detalles sobre el volumen de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF o DPO.

La cuantización W8A8 aplica INT8 a todas las capas lineales del modelo de lenguaje, incluidos los 128 expertos, con cuantización simétrica de pesos (una escala por canal de salida) y de activaciones (dinámica por token). El checkpoint se generó con llm-compressor y el formato compressed-tensors, pensado para su uso con vLLM. El autor indica que el modelo base está entrenado hasta 131.072 tokens de contexto, aunque en A100 el límite práctico lo imponen las activaciones del prefill de un solo paso y la memoria disponible para la caché KV.

## Capacidades

- Modelo de decisión: devuelve una probabilidad por cada opción de cada pregunta sobre un estado, con preguntas de elección, sí/no y puntuación.
- Responde múltiples preguntas (11 en las pruebas del autor) desde un único prefill compartido del estado.
- Clasificación de texto (pipeline `text-classification`).
- Capacidad de contexto largo: entrenado hasta 131.072 tokens, servido a 24.576 tokens en vLLM.
- Compatible con endpoints (`endpoints_compatible`) y con el formato compressed-tensors para vLLM.
- Solo inglés; no se documentan capacidades de generación de texto libre, código, matemáticas, visión, tool calling ni agentes.

## Casos de uso

- Enrutamiento y toma de decisiones automatizada: dado un estado (documento, contexto de conversación o registro), el modelo puntúa cada opción candidata y permite elegir la de mayor probabilidad; el prefill compartido reduce el coste cuando se evalúan muchas opciones sobre el mismo estado.
- Evaluación de herramientas y llamadas a API: con prompts de tipo BFCL, ToolRet y API-Bank (en torno a 10k tokens), el modelo puede puntuar qué herramienta o llamada es la adecuada en cada caso.
- Clasificación de tickets y triaje: preguntas de elección múltiple sobre el texto de un ticket para asignar categoría, prioridad o equipo, aprovechando el contexto de hasta 24.576 tokens servidos.
- Puntuación de relevancia en recuperación: preguntas de sí/no o de puntuación sobre pares estado-candidato para ordenar resultados, con la caché KV ampliada que permite mantener más estados en el prefix cache.
- Verificación de cumplimiento y políticas: preguntas de sí/no sobre si un estado cumple una regla o política concreta, devolviendo probabilidad calibrada (Brier score en torno a 0,27 en BEV).
- Despliegue multiusuario en una sola A100: con 198.186 tokens de caché KV y 8,1 peticiones de longitud completa simultáneas, permite servir varios clientes concurrentes o compartir GPU con un embedder o reranker al bajar `--gpu-memory-utilization` a ~0,63.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, medidos en una NVIDIA A100 80GB con vLLM:

| Metrica | BF16 groundhog-1 | INT8 (este checkpoint) | elephant-1 (9B) |
|---|---:|---:|---:|
| Parametros | 26B MoE, ~4B activos | 26B MoE, ~4B activos | 9B |
| Tamano en disco | 50 GB | 27 GB | 18 GB |
| Jev Decision Index 0.3 (37 benchmarks) | 73,76 | 73,67 | 72,27 |
| Decision Index raw | 80,02 | 79,96 | 78,90 |
| Decisiones con opcion top distinta de BF16 (312k) | – | 2,02% | 10,04% |
| Precision BEV Decision Mix (4.015 preguntas) | 80,02–80,05% | 80,12–80,35% | – |
| Brier score BEV | 0,2730–0,2734 | 0,2727–0,2741 | – |
| Decisiones/s, 1 peticion a la vez | 10,62 | 11,77 | 6,61 |
| Decisiones/s pico | 11,32 | 12,85 | 6,93 |
| Latencia mediana, 1 a la vez | 1,04 s | 0,92 s | 1,65 s |
| Latencia p95, 1 a la vez | 1,09 s | 0,96 s | 1,86 s |
| Latencia mediana/p95 con 32 clientes | 0,64 s / 5,63 s | 0,45 s / 4,57 s | 1,24 s / 9,16 s |
| Cache KV a `--gpu-memory-utilization 0.90` | 89.666 tokens | 198.186 tokens | – |
| Peticiones de 24.576 tokens simultaneas en cache | 3,6 | 8,1 | – |

Las cifras de velocidad y memoria corresponden a una A100 80GB, un proceso vLLM por GPU. El autor señala que el rendimiento se satura a 2 peticiones concurrentes porque el prefill está limitado por cómputo; la ganancia de INT8 es de memoria, no de throughput bruto.

## Requisitos de hardware

- VRAM estimada: pesos INT8 de aproximadamente 25 GiB (frente a ~47 GiB en BF16); el checkpoint ocupa 27 GB en disco.
- GPU recomendada: NVIDIA A100 80GB, que es el hardware de referencia del autor.
- En una A100 80GB con `--gpu-memory-utilization 0.90` se obtienen 198.186 tokens de caché KV; bajando a ~0,63 se iguala la caché del BF16 y quedan unos 30 GiB libres para otro proceso.
- No se documenta su ajuste en GPU de consumo (RTX 4090, etc.); con 25 GiB de pesos INT8 no cabe en GPUs de 24 GB sin estrategias adicionales no descritas.
- Despliegue: vLLM con imágenes `decision-models-vllm` del autor; compatible con compressed-tensors y endpoints.
- Latencia y throughput en A100: 11,77 decisiones/s y 0,92 s de mediana con una petición; 0,45 s de mediana y 4,57 s de p95 con 32 clientes concurrentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Decision Index publico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| groundhog-1-W8A8 (este) | 26B MoE, ~4B activos | 24.576 servido (131.072 entrenado) | 73,67 | mit-and-apache-2.0 | Hugging Face (comunidad) |
| groundhog-1 BF16 | 26B MoE, ~4B activos | 24.576 servido | 73,76 | no disponible en la informacion | Hugging Face (baselabs) |
| elephant-1 | 9B | 16.384 | 72,27 | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Cuantización comunitaria no oficial: no está hecha, respaldada ni soportada por Baseten ni por Google.
- Alrededor del 2–3% de las decisiones individuales difieren del BF16, entre 3 y 5 veces el ruido entre ejecuciones del modelo BF16; conviene medir ese cambio sobre datos propios antes de sustituir un despliegue BF16.
- Modelo solo en inglés; no se documentan otros idiomas.
- Es un modelo de decisión y clasificación, no un generador de texto libre; no debe esperarse de él razonamiento generativo, código ni matemáticas.
- El contexto servido en la configuración de referencia es de 24.576 tokens, muy por debajo de los 131.072 de entrenamiento, por limitaciones de memoria y activaciones en A100.
- Licencia "other" con nombre mit-and-apache-2.0; es necesario revisar el archivo LICENSE del repositorio antes de un uso comercial.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos en la información disponible.
- El rendimiento se satura a 2 peticiones concurrentes por el coste de prefill; la concurrencia alta aumenta la latencia en cola (p95 de 4,57 s con 32 clientes).

## Enlaces

- Hugging Face: https://huggingface.co/divg07/groundhog-1-W8A8
- Modelo base: https://huggingface.co/baselabs/groundhog-1
- Repositorio de licencia: LICENSE (en el repositorio de Hugging Face)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
