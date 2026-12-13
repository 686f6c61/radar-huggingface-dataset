# flitailabs/flitai-one-30b-a3b-fp8

## Resumen

Flitai One 30B-A3B (FP8) es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Flitai Labs, publicado bajo licencia Apache 2.0. Se presenta como un "motor de decisión System-1": en lugar de generar cadenas de razonamiento, calcula probabilidades calibradas en un único pase hacia delante sobre tokens de opción (A–Z, 0–9 o 是/否), lo que lo hace adecuado para tareas de clasificación, enrutamiento, guardarraíles y evaluación de reglas de negocio en gateways de IA y orquestadores de agentes.

El modelo parte de una arquitectura Qwen3-MoE con 30.532.122.624 parámetros totales y aproximadamente 3.300 millones de parámetros activos por token, distribuidos en 128 expertos dispersos. La adaptación se realizó mediante LoRA exclusivamente en las capas de atención (13,37 millones de parámetros entrenados en q_proj, k_proj, v_proj y o_proj), dejando los 128 expertos MoE intactos en FP8 nativo por bloques, lo que según el autor preserva el conocimiento del mundo y evita el olvido catastrófico.

Su relevancia práctica reside en la eficiencia: ocupa unos 29,9 GiB de VRAM en una única GPU de 48 GB, declara una ventana de contexto de 256K tokens y evita el coste de generar tokens de salida en cada comprobación (500 ms – 2 s por verificación en LLM generalistas). El repositorio tiene 75 descargas y 0 likes en el momento de la consulta, y los benchmarks publicados son subconjuntos reducidos de 200 muestras declarados por el autor, no verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe) con 128 expertos dispersos y adaptación LoRA solo en atención |
| Parametros totales | 30.532.122.624 (30,5B) |
| Parametros activos | ~3,3B por token |
| Longitud de contexto | 256K tokens (según model card) |
| Tipos de cuantizacion | FP8 E4M3 por bloques 128x128 (pesos publicados); existen variantes GGUF (Q8_0, Q4_K_M, Q3_K_M) y MLX (4-bit, 8-bit) en otros repos de la familia |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8), compatible con transformers, vLLM y SGLang |

## Arquitectura y entrenamiento

El modelo es un transformer MoE basado en la familia Qwen3-MoE, con 48 bloques de atención y 128 expertos dispersos de los que solo se activa una fracción por token (3,3B activos sobre 30,5B totales). La innovación central es la estrategia de ajuste: Attention-Only LoRA, que entrena únicamente 13,37 millones de parámetros en las proyecciones q_proj, k_proj, v_proj y o_proj, manteniendo todos los expertos MoE congelados en su precisión FP8 nativa por bloques de 128x128. El autor argumenta que esto evita el olvido catastrófico en dominios no vistos y conserva el conocimiento del mundo adquirido durante el preentrenamiento del modelo base.

El entrenamiento está orientado a la decisión en un solo pase: el modelo puntúa tokens de opción para producir distribuciones de probabilidad calibradas, sin generación autorregresiva de razonamiento. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. La model card menciona cuatro primitivas de decisión unificadas (clasificación multiclase y binaria, entre otras) y la preservación de los 128 expertos en FP8 nativo como principal elección de diseño técnico.

## Capacidades

- Clasificación zero-shot multiclase y binaria mediante puntuación de tokens de opción (A–Z, 0–9, 是/否) en un único pase hacia delante.
- Enrutamiento de intención e intención de sesión (intent routing, session attribution) para gateways y orquestadores de agentes.
- Análisis de sentimiento y clasificación temática con probabilidades calibradas (métricas ECE declaradas).
- Inferencia de lenguaje natural (NLI) y preguntas de respuesta booleana (BoolQ) en modo zero-shot.
- Funciones de guardarraíl (guardrail) y evaluación de reglas de negocio en pipelines de decisión.
- Motor de decisión "System-1" con overhead autoregresivo nulo (max_tokens=1).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso y razonamiento extendido: no disponibles por diseño (el modelo evita la cadena de pensamiento).
- Capacidades multilingües limitadas a chino e inglés.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Enrutamiento de intenciones en gateways de IA: el modelo puntúa tokens de opción para decidir a qué modelo o servicio derivar cada petición, con un solo pase y sin generar texto, lo que reduce la latencia frente a un LLM generalista que necesitaría 500 ms – 2 s por comprobación.
- Guardarraíles de seguridad y cumplimiento: clasificación binaria o multiclase de contenido sensible (toxicidad, PII, temas prohibidos) usando las probabilidades calibradas y el ECE bajo declarado (0,034 en SST-2) para fijar umbrales de bloqueo.
- Clasificación de tickets de soporte: asignación automática de categoría, tema y sentimiento en conversaciones multi-turno, aprovechando la ventana de 256K tokens para incluir historial largo en una sola pasada.
- Moderación de comentarios y reseñas: análisis de sentimiento zero-shot (95,5% de accuracy declarada en el subconjunto de SST-2) para priorizar revisiones humanas según la confianza del modelo.
- Detección de implicación textual en pipelines de verificación: NLI zero-shot (80,5% en MNLI) para comprobar si una respuesta se sigue de una premisa documental en sistemas RAG.
- Evaluación de reglas de negocio en orquestadores de agentes: decisión booleana sobre si una acción cumple una política (BoolQ, 90,5% declarado) antes de ejecutar herramientas o llamadas a API.
- Clasificación temática de noticias y contenidos: etiquetado zero-shot de artículos (86% en AG News) para alimentar sistemas de recomendación o indexación sin entrenamiento específico.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (subconjuntos de 200 muestras, no verificados de forma independiente):

| Tarea | Dataset | Accuracy (%) | ECE |
|---|---|---|---|
| Clasificación de sentimiento zero-shot | SST-2 (validation, 200 muestras) | 95,5 | 0,034 |
| Clasificación temática zero-shot | AG News (test, 200 muestras) | 86,0 | 0,0819 |
| Inferencia de lenguaje natural zero-shot | MNLI (validation_matched, 200 muestras) | 80,5 | 0,1399 |
| QA booleana zero-shot | BoolQ (validation, 200 muestras) | 90,5 | 0,0801 |

El autor declara además un 88,12% de accuracy zero-shot agregada (ECE 0,0840) en el conjunto interno "universal4", superior a la variante MLX del mismo modelo. No se han publicado resultados en MMLU, HumanEval, GSM8K ni otros benchmarks estándar de razonamiento o código en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~29,9 GiB para los pesos FP8, lo que deja ~12,17 GiB para caché KV en una GPU de 48 GB según el autor.
- GPU recomendadas: una única RTX 4090 de 48 GB (configuración citada por el autor), A100 80 GB, H100, L40S; en general cualquier GPU con al menos 30 GB de VRAM para FP8.
- GPU de consumo: no cabe en GPUs de 24 GB en FP8; para esos casos el autor ofrece la variante GGUF mixta (15,5–19,0 GiB) que puede ejecutarse en 24 GB o en 4–16 GB de VRAM combinados con 32 GB de RAM del sistema.
- Opciones de despliegue: vLLM y SGLang (motores CUDA recomendados por el autor), transformers; las variantes de la familia cubren llama.cpp, Ollama y MLX en Apple Silicon.
- Latencia y throughput: no se han publicado cifras concretas de latencia o tokens por segundo en la información disponible; el diseño de un solo pase (max_tokens=1) elimina la generación autoregresiva en las tareas de decisión.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| Flitai One 30B-A3B (FP8) | 30,5B | ~3,3B | 256K | Apache 2.0 | Motor de decisión System-1, clasificación zero-shot |
| Qwen3-30B-A3B | 30,5B | ~3,3B | 256K (según familia base) | Apache 2.0 | LLM generativo MoE generalista |
| Flitai One 1.7B Turbo (FP8) | 1,7B | no disponible | 40K | Apache 2.0 | Router primario ultrarrápido de la misma familia |
| Flitai One 30B-A3B (MLX) | 30,5B | ~3,3B | 256K | Apache 2.0 | Variante Apple Silicon en precisión mixta |

La comparación con modelos de clasificación dedicados (por ejemplo, encoders tipo DeBERTa) no está disponible en la información proporcionada. El modelo base Qwen3-30B-A3B se infiere de la arquitectura declarada (qwen3_moe), pero sus especificaciones exactas no se detallan en la documentación consultada.

## Limitaciones y advertencias

- Los benchmarks publicados proceden de subconjuntos de solo 200 muestras y están declarados por el autor sin verificación independiente; pueden no ser representativos del rendimiento en producción.
- Idiomas limitados a chino e inglés; no se declara soporte para castellano ni otras lenguas.
- El modelo está diseñado para decisión de un solo token, no para generación de texto libre, razonamiento multi-paso ni agentes autónomos; su uso fuera de ese ámbito puede degradar la calidad.
- Riesgo de alucinación y de calibración deficiente fuera de las distribuciones de entrenamiento; el ECE en MNLI (0,1399) es notablemente superior al de otras tareas declaradas.
- Sesgos conocidos: no se documentan en la información disponible; al derivar de un modelo base preentrenado, es probable que herede sesgos de su corpus, no auditados aquí.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni auditorías de seguridad para despliegues críticos.
- El repositorio tiene muy poca tracción (75 descargas, 0 likes) y fue creado en diciembre de 2026; la madurez y el soporte de la comunidad son limitados.
- La cuantización FP8 por bloques requiere hardware con soporte FP8 (Ada Lovelace o superior); en GPUs anteriores el rendimiento puede degradarse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/flitailabs/flitai-one-30b-a3b-fp8
- Demo en vivo (ZeroGPU Space): https://huggingface.co/spaces/flitailabs/flitai-one-demo
- Variante MLX: https://huggingface.co/flitailabs/flitai-one-30b-a3b-mlx
- Variante GGUF: https://huggingface.co/flitailabs/flitai-one-30b-a3b-gguf
- Router 1.7B Turbo FP8: https://huggingface.co/flitailabs/flitai-one-1.7b-turbo-fp8
- Router 1.7B Turbo MLX: https://huggingface.co/flitailabs/flitai-one-1.7b-turbo-mlx
- Router 1.7B Turbo GGUF: https://huggingface.co/flitailabs/flitai-one-1.7b-turbo-gguf
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
