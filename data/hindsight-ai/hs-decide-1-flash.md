# hindsight-ai/hs-decide-1-flash

## Resumen

hs-decide-1-flash es un modelo de decisión de 0,8B parámetros desarrollado por hindsight-ai (equipo detrás del proyecto Hindsight, de vectorize-io) y afinado a partir de Qwen/Qwen3.5-0.8B. A diferencia de un modelo generativo, no produce texto: recibe un estado (documentos, consultas, capturas o fotos) junto con una o varias preguntas tipadas y devuelve, en un único forward pass, una probabilidad para cada opción de respuesta. Las preguntas pueden ser de tres tipos: `choice` (elegir entre 2 y 255 opciones), `score` (valorar en 2 a 10 niveles ordenados) y `noul` (sí/no).

Su relevancia radica en que sustituye el bucle de generación autoregresiva por una clasificación directa sobre un contexto muy largo (hasta 131.072 tokens por petición), lo que reduce la latencia y permite evaluar decenas de preguntas sobre el mismo estado sin repetir el prefill. Está pensado para memoria de agentes y reranking dentro de Hindsight, aunque su interfaz HTTP (`POST /v1/systemone`) es reutilizable en cualquier pipeline de decisión. Soporta texto e imágenes (fotos, capturas, páginas) y ocho idiomas, y se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.5-0.8B; no disponible el detalle de capas y dimensiones |
| Parametros totales | 852.985.920 (0,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens por petición (longitud de entrenamiento) |
| Tipos de cuantizacion | bfloat16 nativo; fp8 en vLLM (indicado por el autor para ~20% más de peticiones por segundo); 8 bits en MLX |
| Idiomas soportados | en, es, fr, de, pt, ja, ko, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 3,2 GB, librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer multimodal de 0,8B parámetros con entrada de texto e imagen, y se afina como modelo de decisión en lugar de como generador. La interfaz de inferencia expone tres tipos de pregunta (`choice`, `score`, `noul`) y devuelve distribuciones de probabilidad sobre las opciones, junto con una medida de confianza por pregunta. Todas las preguntas asociadas a un mismo estado se resuelven en un solo forward pass, lo que evita repetir el coste de prefill del contexto largo.

El autor indica que el checkpoint descrito es hs-decide-1-flash-1127, con el checkpoint anterior hs-decide-1-flash-1103 disponible en la revisión `1103`. Se ha entrenado sobre peticiones de hasta 131.072 tokens. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones de decodificación especulativa ni mecanismos de atención lineal; la innovación principal es el propio paradigma de decisión con probabilidades por opción en lugar de generación de texto.

## Capacidades

- Clasificación y decisión con probabilidades: devuelve una probabilidad por opción y una confianza, sin generar texto.
- Preguntas tipadas: `choice` (2 a 255 opciones), `score` (2 a 10 niveles ordenados) y `noul` (sí/no).
- Múltiples preguntas por petición sobre un mismo estado, resueltas en un único forward pass.
- Entrada multimodal: texto e imágenes (fotos, capturas de pantalla y páginas) en el estado, en las instrucciones o en las opciones.
- Contexto largo: entrenado para peticiones de hasta 131.072 tokens.
- Multilingüe en ocho idiomas: inglés, español, francés, alemán, portugués, japonés, coreano y chino.
- Orientado a memoria de agentes y reranking de documentos (etiquetas `agent-memory` y `reranker`).
- No es un modelo de generación de texto, ni de tool calling, ni de razonamiento multi-paso conversacional: su función es puntuar opciones dadas.

## Casos de uso

- Reranking de documentos recuperados en RAG: dada una consulta y un conjunto de documentos, se formula una pregunta `score` por documento (por ejemplo, con niveles "sobre otro tema", "mismo tema sin ayuda", "ayuda", "responde") y se ordenan por la puntuación devuelta en un solo forward pass.
- Memoria de agentes en producción: el modelo decide si un recuerdo es relevante, si contradice a otro o cuál de varios recuerdos es el más reciente, usando `noul` y `choice` sobre el estado acumulado del agente.
- Triaje de tickets de soporte: con una pregunta `noul` del tipo "¿es un problema de facturación?" y una `choice` sobre categorías, se enruta el ticket sin generar texto y con latencia baja, aprovechando el contexto largo para incluir el historial completo.
- Enrutamiento y clasificación de intenciones en asistentes: `choice` entre hasta 255 opciones permite mapear una consulta a una skill o a un flujo de trabajo concreto, devolviendo además la confianza para activar fallback cuando es baja.
- Verificación de hechos y detección de contradicciones: preguntas `noul` sobre si un documento respalda o contradice una afirmación, útil en pipelines de control de calidad de contenido.
- Atención al cliente con capturas: al aceptar imágenes, puede responder preguntas sobre capturas de pantalla o páginas (por ejemplo, "¿qué importe aparece en la factura?") mediante opciones `choice` o `score` predefinidas.
- Evaluación automática de respuestas de otros modelos: `score` con niveles ordenados para puntuar calidad, relevancia o utilidad de una respuesta frente a una consulta, sin necesidad de un juez generativo.

## Benchmarks y rendimiento

La model card incluye dos gráficas de evaluación (contra el checkpoint 11/03 y contra otros modelos de decisión de 0,8B), pero los valores numéricos no están disponibles en la información proporcionada.

No se han publicado resultados de benchmarks numéricos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, los pesos de 0,8B ocupan aproximadamente 1,7 GB; con overhead de activaciones y caché KV para contextos muy largos, el consumo crece de forma proporcional a la longitud de la petición.
- GPU recomendadas: el autor documenta despliegue con vLLM sobre GPU NVIDIA con CUDA (contenedor Docker con NVIDIA Container Toolkit); no se especifican modelos concretos (A100, H100, RTX 4090).
- Cabe en GPU de consumo: sí, por tamaño de pesos (0,8B en bfloat16), aunque la memoria efectiva depende de la longitud de contexto solicitada; no se detallan modelos concretos.
- Opciones de despliegue:
  - vLLM (recomendado por el autor, con `--quantization fp8` para ~20% más de peticiones por segundo).
  - MLX en Mac con Apple silicon (macOS 14 o superior, Python arm64 3.12+), con opción `--bits 8`.
  - Transformers sobre CPU o cualquier GPU soportada por PyTorch (Python 3.12 o superior).
  - Imagen Docker `ghcr.io/vectorize-io/hs-decide-1-flash:1127` y ejemplo de Docker Compose junto a hs-embed-1 y hs-rerank-1.
- Latencia y throughput: no disponibles cifras concretas; el autor solo indica que fp8 aporta aproximadamente un 20% más de peticiones por segundo. Los servidores Transformers y MLX atienden una petición a la vez, y existe `--max-request-tokens` para rechazar peticiones demasiado largas con `max_tokens_exceeded`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| hs-decide-1-flash | 0,8B | 131.072 tokens | Texto e imagen | Apache 2.0 | Modelo de decisión con probabilidades por opción; checkpoint 1127 |
| hs-decide-1-flash (revision 1103) | 0,8B | 131.072 tokens | Texto e imagen | Apache 2.0 | Checkpoint anterior del mismo modelo |
| Qwen/Qwen3.5-0.8B | 0,8B | No disponible | Texto e imagen | No disponible | Modelo base generativo del que deriva |
| Otros modelos de decisión de 0,8B | 0,8B | No disponible | No disponible | No disponible | El autor los cita en una gráfica comparativa sin detallar nombres ni cifras |

No se dispone de datos numéricos de rendimiento de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- No genera texto: solo devuelve probabilidades o puntuaciones sobre opciones predefinidas; no sirve para tareas generativas abiertas.
- Riesgo de calibración: la confianza devuelta debe validarse en el dominio de uso; en el ejemplo de la model card, una probabilidad de 0,59 sobre D00 se acompaña de una confianza de 0,19, lo que sugiere que la confianza no equivale a la probabilidad de acierto.
- Contexto largo: aunque se entrena hasta 131.072 tokens, los servidores Transformers y MLX procesan una petición a la vez; en producción conviene ajustar `--max-request-tokens` para evitar timeouts.
- Idiomas: solo se declaran ocho idiomas; el rendimiento fuera de ellos no está documentado.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y el aviso de cambios.
- Dependencias de despliegue: vLLM requiere la versión indicada (0.34.0) y GPU NVIDIA; MLX requiere macOS 14 o superior y Python arm64 3.12+.
- El modelo está orientado a Hindsight; fuera de ese ecosistema, la integración con el endpoint `/v1/systemone` debe implementarse por cuenta del usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hindsight-ai/hs-decide-1-flash
- Repositorio Hindsight: https://github.com/vectorize-io/hindsight
- Ejemplo Docker Compose (hs-decide, hs-embed-1, hs-rerank-1): https://github.com/hindsightai/hindsight/tree/main/docker/docker-compose/hs-decide
- Imagen Docker: ghcr.io/vectorize-io/hs-decide-1-flash:1127
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- PyTorch (instalación): https://pytorch.org/get-started/locally/
