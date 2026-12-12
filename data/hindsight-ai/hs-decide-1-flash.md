# hindsight-ai/hs-decide-1-flash

## Resumen

hs-decide-1-flash es un modelo de decisión de 0,8 mil millones de parámetros desarrollado por hindsight-ai, afinado a partir de Qwen/Qwen3.5-0.8B. No es un modelo generativo al uso: recibe un estado (texto e imágenes) y una o varias preguntas tipadas sobre ese estado, y devuelve en un único forward pass una distribución de probabilidad sobre cada opción de respuesta, sin generar texto. Está diseñado específicamente para el sistema Hindsight, un framework de memoria de agentes de código abierto.

La relevancia del modelo reside en su enfoque: en lugar de encadenar llamadas a un LLM generativo para tareas de clasificación, ranking o verificación, resuelve múltiples preguntas sobre un mismo estado simultáneamente con salida probabilística y una medida de confianza asociada. Soporta tres tipos de pregunta: `choice` (elegir entre 2 y 255 opciones), `score` (puntuar en 2 a 10 niveles ordenados) y `noul` (sí/no).

Con 852.985.920 parámetros en safetensors, contexto entrenado de 131.072 tokens y soporte para ocho idiomas (inglés, español, francés, alemán, portugués, japonés, coreano y chino), está pensado para desplegarse en GPU mediante vLLM, en Mac con Apple silicon vía MLX, o en CPU con Transformers. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5-0.8B), modelo de decisión con cabeza de clasificación por pregunta |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens por petición (entrenado) |
| Tipos de cuantizacion | bfloat16 (precisión nativa); fp8 en vLLM; 8 bits en MLX (`--bits 8`) |
| Idiomas soportados | en, es, fr, de, pt, ja, ko, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tipo de modelo | Decision model (pipeline: text-classification) |
| Entradas | Texto e imágenes |
| Tipos de pregunta | `choice`, `score`, `noul` |
| Precisión nativa | bfloat16 |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Versión de checkpoint descrita | hs-decide-1-flash-1127 (anterior: 1103, revisión `1103`) |
| Tamaño del repo | 3,2 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer de 0,8B parámetros, y se afina como modelo de decisión. En lugar de generar tokens, realiza un único forward pass que produce una distribución de probabilidad sobre las opciones de cada pregunta tipada. Las preguntas se agrupan por estado: todas las preguntas relativas a un mismo estado se responden en la misma pasada, lo que reduce coste y latencia frente a encadenar llamadas generativas.

La información disponible no detalla la composición exacta del dataset de entrenamiento (número de tokens, proporción de datos sintéticos, uso de RLHF o DPO). La model card sí especifica que el modelo fue entrenado con peticiones de hasta 131.072 tokens y que admite imágenes (fotos, capturas de pantalla e imágenes de páginas) tanto en el estado como en las instrucciones o en las opciones. No se documentan innovaciones arquitectónicas adicionales más allá del esquema de decisión multi-pregunta con salida probabilística.

## Capacidades

- Clasificación y decisión tipada: responde preguntas de tipo `choice` (2 a 255 opciones), `score` (2 a 10 niveles ordenados) y `noul` (sí/no).
- Salida probabilística: devuelve probabilidad por opción más una medida de confianza, lo que permite umbralizar y derivar a revisión humana.
- Multi-pregunta por petición: resuelve todas las preguntas sobre un mismo estado en un solo forward pass.
- Entrada multimodal: acepta texto e imágenes (fotos, capturas, páginas) en el estado, en las instrucciones o en las opciones.
- Multilingüe: inglés, español, francés, alemán, portugués, japonés, coreano y chino.
- Contexto largo: entrenado para peticiones de hasta 131.072 tokens.
- Orientado a memoria de agentes y reranking: pensado para tareas de selección de documentos, verificación de hechos y puntuación de relevancia dentro del framework Hindsight.
- No genera texto: la salida es siempre estructurada (probabilidades), no texto libre.
- Sin soporte documentado de tool calling ni function calling en el sentido de un LLM generativo; su integración es vía API HTTP propia (`POST /v1/systemone`).

## Casos de uso

- Reranking de documentos en pipelines RAG: dado un query y un conjunto de documentos, el modelo puntúa con `score` la relevancia de cada documento y permite reordenar los resultados antes de pasarlos a un LLM generativo, con menor coste que un reranker generativo.
- Memoria de agentes: dentro de Hindsight, decide qué recuerdos son relevantes para una consulta y con qué confianza, usando preguntas `noul` y `score` sobre el estado de memoria del agente.
- Triaje de tickets de soporte: clasifica tickets en categorías (facturación, técnico, cuenta) con `choice` y responde preguntas booleanas (`noul`) como "¿es una queja?" o "¿requiere escalado?", todo en una sola pasada.
- Verificación de consistencia documental: comprueba si dos documentos se contradicen o cuál es la versión más reciente, útil en gestión de conocimiento y control de versiones de políticas internas.
- Moderación y control de calidad: puntúa contenido en escalas ordenadas (`score`) para decidir si requiere revisión, aprovechando la confianza devuelta para umbralizar.
- Enrutamiento de consultas: selecciona entre múltiples herramientas, flujos o agentes cuál corresponde a una petición, con `choice` sobre las opciones disponibles.
- Análisis de capturas y páginas: al aceptar imágenes, permite clasificar pantallas o páginas escaneadas junto con preguntas textuales sobre ellas.

## Benchmarks y rendimiento

La model card incluye dos gráficas de evaluación: una comparación contra el checkpoint anterior (11/03) y otra contra otros modelos de decisión de 0,8B. Sin embargo, los valores numéricos no están disponibles en el texto proporcionado (solo se referencian como imágenes en `assets/results.png` y `assets/other-decision-models.png`).

No se han publicado resultados de benchmarks numéricos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: en bfloat16, los pesos ocupan aproximadamente 1,7 GB (0,85B parámetros × 2 bytes); con overhead de activaciones y contexto largo, se recomienda al menos 8 GB de VRAM para uso cómodo. Con cuantización fp8 en vLLM, el uso de memoria se reduce aproximadamente a la mitad de los pesos.
- GPU recomendadas: cualquier GPU CUDA compatible con vLLM 0.34.0 (A100, H100, L40S, RTX 4090, RTX 3090, etc.). Para fp8 se recomienda Ada Lovelace o posterior (L40S, RTX 4090, H100).
- Consumer GPU: sí, cabe en GPUs de consumo con 8 GB o más (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090). También corre en CPU vía Transformers, aunque con mayor latencia.
- Apple silicon: soporte nativo vía MLX (macOS 14 o posterior, Python arm64 3.12+), con opción `--bits 8` para capas lineales a 8 bits.
- Opciones de despliegue: vLLM (recomendado en GPU CUDA), MLX (Mac), Transformers (CPU o cualquier GPU soportada por PyTorch). El paquete `serving/` expone el comando `hindsight-decision serve` con endpoint `POST /v1/systemone`.
- Latencia y throughput: no disponibles cifras concretas. La model card indica que añadir `--quantization fp8` en vLLM proporciona aproximadamente un 20% más de peticiones por segundo. Los servidores Transformers y MLX atienden una petición a la vez; si hay timeouts, se recomienda bajar `--max-request-tokens`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hs-decide-1-flash | 0,85B | 131.072 | Modelo de decisión (choice/score/noul) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | LLM generativo | no disponible en la información | Hugging Face |
| Otros modelos de decisión de 0,8B | ~0,8B | no disponible | Modelo de decisión | no disponible | referenciados en gráfica de la model card, sin nombres |

La model card menciona una comparación contra "otros modelos de decisión de 0,8B", pero no identifica sus nombres ni ofrece cifras en el texto proporcionado. No se dispone de datos suficientes para una comparativa numérica fiable con alternativas concretas.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre; solo devuelve probabilidades sobre opciones predefinidas. No sirve para generación, resumen ni diálogo abierto.
- Riesgo de calibración: la confianza devuelta debe validarse en el dominio de despliegue; en el ejemplo de la model card, una pregunta `choice` con probabilidades 0,59/0,41 devuelve confianza 0,19, lo que sugiere que la confianza no es directamente la probabilidad máxima y requiere interpretación cuidadosa.
- Límite de contexto: peticiones de más de 131.072 tokens devuelven error 400 con `error_type: max_tokens_exceeded`; el cliente debe trocear la petición.
- Idiomas: aunque soporta ocho idiomas, no se documenta el rendimiento relativo por idioma; el español está soportado pero sin métricas específicas publicadas.
- Sesgos: no se documentan análisis de sesgo en la información disponible; al derivar de Qwen3.5-0.8B, puede heredar sesgos del modelo base y de los datos de ajuste.
- Alucinación: al no generar texto, el riesgo de alucinación textual es bajo, pero puede asignar alta probabilidad a opciones incorrectas si el estado es ambiguo o el formato de la pregunta no coincide con el de entrenamiento.
- Dependencia del formato: el rendimiento depende de que las preguntas sigan el esquema tipado (`choice`, `score`, `noul`) y de que las instrucciones sean claras; preguntas mal formuladas degradan la calidad de las probabilidades.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las obligaciones de atribución y las condiciones del modelo base Qwen3.5-0.8B, cuya licencia no se detalla en la información proporcionada.
- Servidores Transformers y MLX: atienden una petición a la vez, lo que limita el throughput en producción; para cargas concurrentes se recomienda vLLM.
- Versión de checkpoint: la model card describe hs-decide-1-flash-1127; el checkpoint anterior (1103) está en la revisión `1103` y puede diferir en comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hindsight-ai/hs-decide-1-flash
- Repositorio de Hindsight: https://github.com/vectorize-io/hindsight
- PyTorch (instalación): https://pytorch.org/get-started/locally/
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- vLLM: https://github.com/vllm-project/vllm
- MLX: https://github.com/ml-explore/mlx
