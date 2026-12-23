# Kyriah/Hippo-Encoder-V1

## Resumen

Hippo-Encoder-V1 es un modelo de extracción de características desarrollado por Kyriah y publicado en Hugging Face bajo licencia Apache 2.0. Su particularidad es que no devuelve un único vector de embedding, sino un tensor estructurado de forma `[32 + C, 1024]` que codifica una frase o pasaje como un "nodo de memoria": dos vectores centinela que marcan los límites de la representación, treinta tokens especiales entrenados para capturar la estructura de eventos (participantes, acciones, referencias temporales) y un vector contextualizado por cada token de entrada, preservando las 1.024 dimensiones de cada fila.

El modelo se construye como un fine-tuning del encoder bidireccional Perplexity PPLX-Embed v1 0.6B (arquitectura Qwen3 de 28 capas), con 596.082.688 parámetros totales y un tamaño de repositorio de 2,4 GB. El contexto máximo de entrada es de 480 tokens de texto; las entradas más largas lanzan una excepción sin truncar. Está entrenado exclusivamente en inglés y su pipeline es `feature-extraction`.

Es relevante ahora porque propone un formato de representación intermedio entre el embedding clásico (un vector por documento) y la salida token a token de un encoder, orientado a aplicaciones de memoria estructurada, extracción de eventos y comparación de pasajes con ediciones factuales. No obstante, el propio autor advierte de que los resultados de desarrollo son limitados (ROC AUC de 0,523 en CondaQA) y no establecen generalización ni superioridad frente a otros encoders.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional de 28 capas (base Qwen3 / PPLX-Embed v1 0.6B) |
| Parametros totales | 596.082.688 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 480 tokens de texto (entradas mayores lanzan `ValueError` sin truncar) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch), 2,38 GB en FP32 |
| Dimension de salida | 1024 por fila; forma `[32 + C, 1024]` |
| Pipeline | feature-extraction |
| Modelo base | perplexity-ai/pplx-embed-v1-0.6b |
| Checkpoint | v2p2 etapa 2, paso 8.000, semilla 1701 |

## Arquitectura y entrenamiento

Hippo-Encoder-V1 reutiliza el encoder bidireccional de PPLX-Embed v1 0.6B (28 capas transformer). Antes de la capa 0, el módulo de inferencia antepone a los embeddings de los tokens fuente un prefijo aprendido compuesto por dos vectores centinela y treinta embeddings especiales. Todas las filas atraviesan las 28 capas con atención bidireccional y el encoder devuelve directamente los estados ocultos finales normalizados, sin pooling. La salida tiene la forma `[S + P + C, 1024]`, donde en V1 `S = 2` (centinelas), `P = 30` (tokens especiales) y `C` es el número de tokens de contexto. Las primeras 20 de las 28 capas transformer se mantuvieron congeladas durante el ajuste.

El entrenamiento combinó objetivos de reconstrucción de eventos, ediciones factuales y comparación entre distintas formulaciones de un mismo pasaje. Las fuentes sintéticas fueron Graph94, Role ECO y RealDomain; las fuentes en prosa, VitaminC, WikiSplit, UP English EWT y CondaQA. La cabeza `SentinelLocatorHead` se entrenó para predecir los desplazamientos de fila (inicio de especiales en la fila 2, inicio de contexto en la fila 32) a partir de los vectores centinela, y un decodificador de eventos atendía solo a los tokens especiales para generar consultas sobre participantes, acciones, destinos y tiempo, puntuándolas contra claves derivadas de vectores de contexto con gradiente detenido. Ninguna de las dos cabezas de entrenamiento se incluye en la publicación: el repositorio solo contiene el encoder congelado, el tokenizador y el módulo de inferencia.

## Capacidades

- Generación de representaciones estructuradas por pasaje: un tensor `[32 + C, 1024]` con centinelas, tokens especiales y vectores contextualizados por token.
- Extracción de características bidireccional en las 28 capas, con atención completa sobre la entrada.
- Codificación de estructura de eventos mediante los 30 tokens especiales (participantes, acciones, destinos y referencias temporales), sin asignación predefinida de cada token a un hecho concreto.
- Mapeo de filas de contexto a spans de texto original mediante los offsets del tokenizador (sin BOS/EOS añadidos).
- Comparación de pasajes mediante distancia coseno sobre los 30 tokens especiales, que permanecen alineados entre pasajes de distinta longitud.
- Soporte multilingüe: no disponible; solo inglés.
- Tool calling / function calling: no disponible.
- Modo de razonamiento o thinking: no disponible.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Memoria estructurada para agentes: almacenar cada pasaje como un nodo `[32 + C, 1024]` y recuperar después los vectores de contexto para reconstruir el pasaje o localizar spans concretos mediante los offsets del tokenizador.
- Extracción de eventos y roles: usar los 30 tokens especiales como representación compacta de participantes, acciones y referencias temporales en pipelines de extracción de información sobre texto en inglés.
- Detección de ediciones factuales: comparar con distancia coseno los tokens especiales antes y después de una edición (por ejemplo, un cambio de fecha) para medir cuánto cambia la representación de la estructura del evento.
- Búsqueda y reordenación de pasajes: puntuar pasajes candidatos frente a una consulta comparando representaciones especiales o de contexto, aunque con las reservas de rendimiento indicadas en la sección de benchmarks.
- Indexación con trazabilidad: al conservar un vector por token y los offsets de carácter, permite auditar qué fragmento exacto del texto contribuyó a cada fila de la representación.
- Análisis de variaciones de redacción: comparar representaciones de pasajes equivalentes escritos de forma distinta (por ejemplo, pares de WikiSplit) para estudiar invariancia a la paráfrasis.
- Prototipado de investigación en representaciones de memoria: servir como checkpoint base para experimentar con cabezas de predicción de límites o decodificadores de eventos, ya que el encoder publicado está congelado y listo para extraer características.

## Benchmarks y rendimiento

| Dataset | Medicion | Resultado |
|---|---|---|
| VitaminC | Emparejamiento direccional de tokens sobre 512 triples | El pasaje de apoyo puntuó más alto 403 veces y más bajo 109 veces, sin empates |
| CondaQA | ROC AUC de secuencia completa sobre 138 pares | 0,523 (cercano al azar) |

Ambas fuentes aparecieron en el entrenamiento y estos resultados de desarrollo se usaron para seleccionar el checkpoint. El autor indica explícitamente que no establecen generalización, superioridad frente a otros encoders ni aislamiento temporal. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MTEB) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,4 GB en FP32 para los pesos; el consumo adicional depende de la longitud de la secuencia (hasta 480 tokens de contexto más 32 filas de prefijo).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP32; no se han publicado requisitos específicos para A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM (por ejemplo, RTX 3050, RTX 4060, RTX 4090); también funciona en CPU por defecto.
- Opciones de despliegue: el repositorio incluye un módulo de inferencia propio (`hippo.py`, clase `HippoEncoder`) que se ejecuta desde el directorio descargado; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salida | Licencia | Notas |
|---|---|---|---|---|---|
| Hippo-Encoder-V1 | 596 M | 480 tokens | Tensor `[32 + C, 1024]` | Apache 2.0 | Fine-tuning de PPLX-Embed v1 0.6B; 20 de 28 capas congeladas |
| perplexity-ai/pplx-embed-v1-0.6b | ~0,6 B | No disponible | Embedding de pasaje (pooling) | No disponible en la informacion | Modelo base del que deriva Hippo |
| Encoders de embedding tipo BERT-base / E5-base | ~110 M | 512 tokens | Vector único por pasaje | MIT / Apache 2.0 (segun variante) | Representación agregada, sin tokens especiales ni centinelas |

No se dispone de comparativas de rendimiento publicadas frente a estos modelos; la única evidencia numérica son los resultados de desarrollo de VitaminC y CondaQA recogidos arriba.

## Limitaciones y advertencias

- Solo inglés: el modelo no está entrenado ni evaluado para otros idiomas.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la representación puede no capturar correctamente eventos o entidades fuera de la distribución de entrenamiento.
- Los resultados de desarrollo (ROC AUC de 0,523 en CondaQA) están cerca del azar y provienen de datos vistos en entrenamiento; no hay evidencia de generalización.
- Las fronteras de los centinelas son fijas en V1 (`S = 2`, `P = 30`), por lo que los ejemplos de predicción de desplazamientos no demuestran generalización a desplazamientos no vistos.
- Los tokens especiales no tienen una asignación predefinida a hechos individuales; su interpretación requiere análisis posterior.
- La atención bidireccional hace que una edición afecte a todas las filas; la sensibilidad a una edición de fecha no implica especialización temporal.
- El repositorio excluye los ejemplos de entrenamiento, el decodificador de eventos y las cabezas de entrenamiento; solo se publica el encoder congelado.
- Entradas de más de 480 tokens lanzan `ValueError` sin truncar, lo que obliga a trocear manualmente en producción.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el modelo base PPLX-Embed v1 0.6B tiene su propia licencia que conviene verificar antes de desplegar.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/Kyriah/Hippo-Encoder-V1
- Modelo base: https://huggingface.co/perplexity-ai/pplx-embed-v1-0.6b
- Módulo de inferencia: https://huggingface.co/Kyriah/Hippo-Encoder-V1/blob/main/hippo.py
