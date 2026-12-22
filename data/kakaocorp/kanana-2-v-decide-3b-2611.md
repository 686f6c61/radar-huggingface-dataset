# kakaocorp/kanana-2-v-decide-3b-2611

## Resumen

Kanana-2-v-decide-3b-2611 es un modelo de decisión por embeddings (Embedding Decision Model, EDM) desarrollado por Kakao para coreano e inglés. A diferencia de un LLM generativo, no produce texto: codifica conjuntamente un estado (texto, JSON o conversación, opcionalmente con imágenes) y una pregunta en un espacio de embeddings compartido, y calcula la probabilidad de cada respuesta candidata mediante un softmax sobre las similitudes coseno. Soporta tres tipos de pregunta: elección entre opciones (choice), sí/no (noul) y escala ordinal (score).

El modelo se construye sobre Kanana-2-v-3b, que combina el modelo de lenguaje Kanana-2-3b (3,18B parámetros) con el codificador de visión de Kanana (0,49B parámetros), para un total de 3,67B parámetros. Acepta hasta 10 imágenes y hasta 20.480 tokens de contexto por petición, y devuelve una distribución de probabilidad calibrada sobre las opciones en lugar de una generación, lo que reduce la variabilidad y el coste de decodificación en tareas de clasificación y enrutamiento.

Su relevancia actual radica en que cubre el patrón "system-one": decisiones rápidas y calibradas de un solo paso, con soporte multimodal y despliegue en vLLM desde la versión 0.36.0rc0 mediante el endpoint `/v1/systemone`. La licencia es la Kanana Open License, de tipo "other", por lo que conviene revisar sus términos antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de decisión por embeddings (EDM) sobre Kanana-2-v-3b: LM Kanana-2-3b + codificador de visión Kanana |
| Parametros totales | 3,67B (3.665.430.640 según metadatos del Hub; 3,18B LM + 0,49B visión) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 20.480 tokens de entrada; hasta 10 imágenes por petición |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Coreano (ko) e inglés (en) |
| Licencia | Kanana Open License (license: other) |
| Formato de pesos | safetensors (repo de 7,3 GB), requiere `trust_remote_code` |

Datos adicionales: dimensión del embedding de 2.560; pipeline en el Hub `zero-shot-classification`; biblioteca `transformers`; descargas 2.241 y 44 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo sigue un esquema de doble codificador: el estado (texto, JSON estructurado o mensajes de chat, con imágenes opcionales adjuntas) y la pregunta se codifican conjuntamente, mientras que cada respuesta candidata se codifica de forma independiente. Las probabilidades se obtienen aplicando un softmax a las similitudes coseno entre el embedding de la consulta y los embeddings de los candidatos. El resultado es una distribución completa de probabilidad sobre las opciones, con calibración explícita y sin paso de generación autoregresiva.

La base es Kanana-2-v-3b, que integra el LM Kanana-2-3b con el codificador de visión de Kanana. El modelo admite múltiples preguntas por petición y tres formatos de pregunta (choice, noul, score). No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Decisión por embeddings con distribución de probabilidad calibrada sobre las opciones, sin generación de texto.
- Tres tipos de pregunta: elección entre opciones (choice), sí/no (noul) y valoración en escala ordinal (score).
- Múltiples preguntas por petición, con cualquier número de preguntas por solicitud.
- Entrada multimodal: texto, JSON estructurado o mensajes de chat, con hasta 10 imágenes adjuntas (rutas locales, URL, data URI base64 o imágenes PIL).
- Contexto de hasta 20.480 tokens.
- Capacidades de visión y lenguaje (vision-language) orientadas a clasificación y decisión.
- Clasificación zero-shot mediante el pipeline `zero-shot-classification`.
- Soporte de calibración explícita de las probabilidades devueltas.
- Idiomas: coreano e inglés.
- Integración con vLLM (desde v0.36.0rc0) mediante el endpoint `/v1/systemone`.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Clasificación de consultas de atención al cliente: el modelo recibe el mensaje del usuario como estado y una pregunta `choice` con categorías (envío, cambio, pago); devuelve la categoría más probable con su distribución completa, lo que permite umbralizar y derivar a revisión humana los casos de baja confianza.
- Enrutamiento de tickets con imagen adjunta: al aceptar hasta 10 imágenes y 20.480 tokens, puede clasificar reclamaciones que incluyen fotos del producto dañado, usando una pregunta `noul` ("¿el artículo está dañado?") y una pregunta `choice` de categoría en la misma petición.
- Análisis de sentimiento ordinal: con una pregunta `score` sobre una escala (por ejemplo, Negativo/Neutral/Positivo), devuelve el nivel esperado (0-2) en lugar de una etiqueta discreta, útil para métricas agregadas de satisfacción.
- Moderación y filtrado de contenido: preguntas `noul` encadenadas sobre el mismo estado permiten evaluar varios criterios binarios en una sola llamada, con probabilidades calibradas para fijar umbrales de política.
- Evaluación de calidad de respuestas de un LLM: dado un par pregunta-respuesta como estado, preguntas `score` sobre corrección, relevancia o toxicidad permiten construir un juez automático sin coste de generación.
- Enrutamiento de modelos en un pipeline de inferencia: usar las probabilidades de una pregunta `choice` sobre "¿qué modelo o herramienta debe atender esta petición?" para decidir el siguiente paso del sistema con latencia baja.
- Extracción de decisiones estructuradas sobre JSON: al aceptar JSON como estado, puede clasificar registros de negocio (por ejemplo, prioridad de un caso) sin necesidad de prompts generativos.

## Benchmarks y rendimiento

| Modelo | Kanana Decision Bench (texto, 15.909 preguntas) | Decision Index 0.4.1 public | Decision Index Vision 0.4.1 public | Media (públicos 2) |
|---|---|---|---|---|
| Kanana-2-v-decide-3b-2611 (3B) | 72,50 | 61,34 | 61,12 | 61,23 |
| StartLux-Decision-v1.1-2B-Instant (2B) | 54,38 | 59,17 | 59,90 | 59,54 |
| Liquid AI d1-3B (3B) | 52,71 | 48,97 | 51,86 | 50,42 |
| Base Labs Joey-1 (2B) | 42,38 | 63,31 | 54,23 | 58,77 |

Kanana Decision Bench es un conjunto de evaluación interno de Kakao en coreano (texto). La media se calcula sobre las dos métricas públicas mostradas. El modelo obtiene la mejor media pública (61,23) y el mejor resultado en Decision Index Vision (61,12), mientras que Joey-1 lidera Decision Index (63,31).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 3,67B en bfloat16 requiere del orden de 7,3 GB solo para pesos, más memoria para el estado (hasta 20.480 tokens y 10 imágenes) y las cachés de activaciones.
- GPU recomendadas: no disponible. El ejemplo oficial usa `dtype=torch.bfloat16` en `cuda`, lo que implica GPU con soporte bfloat16.
- Cabe en GPU de consumo: no confirmado en la información disponible; el tamaño de pesos en bfloat16 (≈7,3 GB) es compatible con GPUs de 16 GB o más, pero no hay datos oficiales de cuantización ni de requisitos mínimos.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y, desde vLLM v0.36.0rc0, mediante el endpoint `/v1/systemone`. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Kanana Decision Bench | Decision Index | Decision Index Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Kanana-2-v-decide-3b-2611 | 3,67B | 20.480 tokens, 10 imágenes | 72,50 | 61,34 | 61,12 | Kanana Open License | Hugging Face, vLLM |
| StartLux-Decision-v1.1-2B-Instant | 2B | No disponible | 54,38 | 59,17 | 59,90 | No disponible | No disponible |
| Liquid AI d1-3B | 3B | No disponible | 52,71 | 48,97 | 51,86 | No disponible | No disponible |
| Base Labs Joey-1 | 2B | No disponible | 42,38 | 63,31 | 54,23 | No disponible | No disponible |

Los tres modelos comparados aparecen únicamente en la tabla de benchmarks de la model card; no se dispone de sus fichas técnicas, contextos ni licencias en la información proporcionada.

## Limitaciones y advertencias

- Modelo de decisión, no generativo: no produce texto libre; solo devuelve probabilidades sobre opciones, valores sí/no o niveles de una escala. No sirve para tareas de generación.
- Idiomas limitados a coreano e inglés; el rendimiento en otros idiomas no está documentado.
- El conjunto Kanana Decision Bench es interno de Kakao y está en coreano, por lo que la comparativa en esa métrica puede favorecer al modelo del propio autor.
- Riesgo de calibración deficiente fuera de la distribución de entrenamiento: las probabilidades son calibradas según la model card, pero no se documentan estudios de calibración por dominio ni por tipo de pregunta.
- Licencia Kanana Open License (license: other): es necesario revisar el texto completo en el repositorio antes de cualquier uso comercial; no se detallan restricciones en la información disponible.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio; conviene auditar el código antes de desplegarlo en producción.
- No se documentan sesgos conocidos, datos de entrenamiento ni evaluaciones de robustez frente a entradas adversarias.
- El límite de 10 imágenes y 20.480 tokens puede ser insuficiente para documentos largos o vídeo; no se documenta truncado ni comportamiento fuera de límite.
- La integración con vLLM es reciente (v0.36.0rc0) y mediante un endpoint específico (`/v1/systemone`), no el endpoint estándar de chat completions.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kakaocorp/kanana-2-v-decide-3b-2611
- Licencia: https://huggingface.co/kakaocorp/kanana-2-v-decide-3b-2611/blob/main/LICENSE
- Blog de Kakao (coreano): https://tech.kakao.com/posts/846
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/kakaocorp/kanana-2-v-decide-3b-2611
- Pull request de integración en vLLM: https://github.com/vllm-project/vllm/pull/68878
- Documentación de vLLM para modelos de decisión estructurada: https://docs.vllm.ai/en/latest/models/structured_decisions_models/#kanana-2-v-decide
