# glim-oss/cogent-small

## Resumen

Cogent-Small es un modelo encoder de clasificación de texto desarrollado por glim-oss (el repositorio apunta a la organización eyed-labs), diseñado para responder decisiones tipadas con múltiples preguntas sobre un mismo estado. El modelo recibe un estado (texto libre o JSON) y una lista de preguntas tipadas (`choice`, `score`, `noul`) y devuelve una distribución de probabilidad sobre las opciones de cada pregunta. La arquitectura es un encoder ModernBERT de 19 capas y 512 dimensiones ocultas con una cabeza lectora propia, derivado del encoder público `cross-encoder/ettin-reranker-68m-v1`.

La innovación principal es la independencia de opciones por construcción: mediante una máscara de atención en árbol, cada opción solo atiende al estado, a su propia pregunta y a sí misma, de modo que el orden o la presencia de otras preguntas en la petición no altera el resultado. El modelo está optimizado para ejecutarse en CPU, lo que lo hace relevante para pipelines de decisión en producción con requisitos de coste y latencia bajos, como enrutamiento de agentes o moderación estructurada.

Se publica bajo licencia GPL-3.0, con pesos en bf16 (136,3 MB) y una copia en fp32 (272,6 MB). Requiere el paquete de inferencia `cogent`, ya que no funciona con `transformers` de forma aislada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (19 capas, tamaño oculto 512, 8 cabezas de atención) con máscara de atención en árbol y cabeza lectora |
| Parametros totales | 68,9 M (backbone 68,1 M; cabeza lectora <1 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Estado: 2.048 tokens (con `[CLS]` y `[SEP]`); pregunta: 512 tokens; opción: 128 tokens. Sin límite en número de preguntas u opciones |
| Tipos de cuantizacion | No disponible (se distribuye en bf16 y fp32 sin cuantización adicional documentada) |
| Idiomas soportados | Inglés (en) |
| Licencia | GPL-3.0 |
| Formato de pesos | safetensors (bf16 por defecto y copia fp32 en `fp32/`) |

## Arquitectura y entrenamiento

Cogent-Small es un encoder de estilo ModernBERT de 19 capas, tamaño oculto 512 y 8 cabezas de atención, ejecutado bajo una máscara de atención en árbol. Una petición completa es una única secuencia de tokens: primero el estado y después cada pregunta seguida de sus opciones. El estado se atiende solo a sí mismo, por lo que se codifica una vez y se comparte entre todas las preguntas de la petición; las peticiones de más de 1.024 tokens se dividen en varias secuencias, cada una con el estado completo. Una pregunta atiende al estado y a sí misma; una opción atiende al estado, a su propia pregunta y a sí misma, y nunca a otra opción u otra pregunta.

La cabeza lectora agrupa los tokens de cada opción en un vector, lo hace atender al estado agrupado mediante dos capas de cross-attention y genera un logit por opción; un softmax por pregunta produce las probabilidades. Gracias a esta estructura, la respuesta a una pregunta es idéntica tanto si se formula sola como si se formula acompañada de otras, independientemente del orden. La model card reporta una distancia de variación total máxima de 2,5e-6 en fp32 entre ambas condiciones. El backbone desciende del reranker público `cross-encoder/ettin-reranker-68m-v1`, de licencia Apache-2.0. Los detalles del método de entrenamiento se remiten al artículo «Cogent: CPU-First Typed Decision Models with Option Independence by Construction» (preprint, noviembre de 2026), que no está incluido en la información disponible.

## Capacidades

- Clasificación de texto estructurada mediante tres tipos de pregunta: `choice` (elegir entre opciones), `score` (valorar en una escala ordenada) y `noul` (afirmación sí/no con opciones `["false", "true"]`).
- Decisión con múltiples preguntas sobre un mismo estado, con las probabilidades de cada pregunta normalizadas a 1 y en el orden original de las opciones.
- Independencia exacta de opciones por construcción: el resultado de una pregunta no se ve afectado por otras preguntas de la misma petición ni por su orden.
- Procesamiento de estado en texto libre o en JSON (serializado a texto antes de la lectura).
- Ejecución orientada a CPU, con carga automática de la copia fp32 cuando la CPU no tiene soporte nativo de bfloat16.
- No incluye generación de texto libre, tool calling, razonamiento multi-paso libre, visión ni audio: es un codificador de clasificación, no un modelo generativo.

## Casos de uso

- Enrutamiento de trazas de agentes: a partir del estado JSON de una traza (tarea, última acción), el modelo devuelve la probabilidad de `continue`, `human_review` o `stop`, lo que permite decidir si se deriva a supervisión humana con un umbral calibrado sobre las probabilidades.
- Moderación estructurada de contenido: con el texto como estado, se formulan preguntas `noul` del tipo «este texto contiene información personal» y preguntas `score` de gravedad, obteniendo puntuaciones independientes por criterio en una sola pasada.
- Clasificación de tickets de soporte: el estado es el cuerpo del ticket y las preguntas son un `choice` de categoría y un `score` de urgencia; la independencia de opciones garantiza que añadir criterios nuevos no altere los existentes.
- Evaluación de calidad en pipelines de datos: puntuar respuestas generadas con escalas ordenadas (`score`) y comprobaciones booleanas (`noul`) sobre el par pregunta-respuesta, ejecutándose en CPU sobre lotes grandes sin coste de GPU.
- Detección de intención en asistentes de voz o chat en CPU: el coste de 68,9 M de parámetros y 136,3 MB en bf16 permite inferencia local con latencia baja en servidores sin acelerador.
- Triage documental: ante un documento en estado y varias preguntas tipadas sobre entidades o cumplimiento, cada opción se evalúa sin interferencia de las demás, lo que facilita auditar por qué se tomó una decisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para ejecución en CPU; en GPU, los pesos bf16 ocupan 136,3 MB (272,6 MB en fp32), más el overhead de activaciones de un encoder de 68,9 M de parámetros, muy inferior a 1 GB en cualquier configuración razonable.
- GPU recomendadas: no disponible; el modelo está diseñado y medido para CPU. Cualquier GPU con más de 1 GB de memoria puede cargarlo, pero no hay cifras publicadas de latencia en GPU.
- CPU: el formato bf16 requiere una CPU con `avx512_bf16` para mantener fidelidad y velocidad; en otras CPU la model card recomienda usar la carpeta `fp32/`, y `dtype="auto"` selecciona esa copia automáticamente.
- Cabe en consumer: sí, en cualquier equipo actual; en CPU no requiere GPU.
- Opciones de despliegue: paquete `cogent` (https://github.com/eyed-labs/cogent-infer), con Python 3.10 o superior, `torch`, `transformers>=5.22`, `safetensors` y `numpy`. No funciona solo con `transformers`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto del estado | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cogent-Small | 68,9 M | 2.048 tokens | Decisiones tipadas multi-pregunta | GPL-3.0 | Hugging Face y paquete `cogent` |
| Cogent-Nano / Base / Large | No disponibles en esta ficha | No disponible | Decisiones tipadas multi-pregunta | No disponible | Repositorios de eyed-labs |
| cross-encoder/ettin-reranker-68m-v1 | ~68,1 M (backbone) | No disponible | Reranking de pasajes | Apache-2.0 | Hugging Face |

La comparación con modelos de clasificación generales de la misma escala (por ejemplo, clasificadores ModernBERT o DeBERTa de ~70 M) no se puede detallar con datos de rendimiento, ya que no hay benchmarks publicados en la información disponible.

## Limitaciones y advertencias

- Modelo exclusivamente orientado a clasificación con preguntas tipadas: no genera texto ni resuelve tareas abiertas.
- Solo soporta inglés según la model card; el rendimiento en otros idiomas no está documentado.
- Truncamiento por la derecha: los estados de más de 2.048 tokens, las preguntas de más de 512 y las opciones de más de 128 se truncan silenciosamente.
- Dependencia de una librería de inferencia propia (`cogent`); no es ejecutable con `transformers` por sí solo.
- El formato bf16 requiere `avx512_bf16` en CPU; en CPU sin ese soporte la fidelidad y la velocidad se degradan, y se recomienda la copia fp32.
- El formato bf16 introduce un error de redondeo mayor que el fp32 en la propiedad de independencia de opciones; en fp32 la distancia de variación total medida es de hasta 2,5e-6, pero en bf16 no se documenta la cota.
- Licencia GPL-3.0: impone obligaciones de copyleft en el software que integre el modelo, lo que puede ser incompatible con productos propietarios; el backbone original era Apache-2.0.
- Riesgo de alucinación no evaluado: al ser un clasificador, el riesgo se traslada a una confianza mal calibrada en las probabilidades de salida.
- Sesgos conocidos: no disponible.
- En ejecución en fp32 frente a bf16, los resultados pueden diferir ligeramente; para comparaciones reproducibles conviene fijar el formato.

## Enlaces

- Hugging Face: https://huggingface.co/glim-oss/cogent-small
- Repositorio de inferencia: https://github.com/eyed-labs/cogent-infer
- Artículo: https://doi.org/10.17613/vq50q-4kz38
- Modelo base: https://huggingface.co/cross-encoder/ettin-reranker-68m-v1
