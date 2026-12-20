# jakejb53/NVIDIA-Nemotron-3.5-Decision-8B-FP8

## Resumen

NVIDIA-Nemotron-3.5-Decision-8B-FP8 es la versión cuantizada a FP8 E4M3 del modelo NVIDIA Nemotron 3.5 Decision 8B, desarrollado por NVIDIA Corporation y publicado en el Hub por el usuario jakejb53. Se trata de un modelo especializado en toma de decisiones dentro de flujos de agentes de IA: recibe texto o JSON con evidencia, opciones candidatas e instrucciones, y devuelve decisiones estructuradas en JSON, probabilidades sí/no o puntuaciones de rúbrica.

El modelo emplea una arquitectura Ministral 3 de transformer denso con atención bidireccional y 8.489.553.920 parámetros totales, con una longitud máxima de entrada de 131.072 tokens (128K). Su propósito es actuar como componente rápido y especializado que selecciona modelos, herramientas, acciones o rutas de escalado, de modo que los modelos grandes solo procesen los pasos que realmente los requieren.

La versión FP8 se ha generado con `llmcompressor` a partir de los pesos BF16 originales de NVIDIA, reduciendo el peso del repositorio a 9,6 GB y habilitando despliegue en GPUs NVIDIA Ampere o superiores (compute capability 8.0+). Es relevante ahora porque permite integrar decisiones estructuradas de bajo coste en pipelines de agentes, con soporte para vLLM y SGLang y una licencia OpenMDW 1.1 que autoriza uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ministral 3 dense Transformer con atención bidireccional |
| Parametros totales | 8.489.553.920 (8,49B) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 131.072 tokens (128K) de entrada máxima |
| Tipos de cuantizacion | FP8 E4M3 (cuantizado con `llmcompressor` desde BF16); existe variante NVFP4 del modelo base |
| Idiomas soportados | inglés y multilingüe |
| Licencia | OpenMDW License Agreement, versión 1.1 |
| Formato de pesos | safetensors (compressed-tensors), repositorio de 9,6 GB |
| Pipeline | feature-extraction (pipeline `decision` con `trust_remote_code=True`) |
| Modelo base | nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16 |
| Entradas / salidas | Texto o JSON / decisiones JSON, probabilidades y puntuaciones |
| Requisitos de GPU | NVIDIA Ampere o superior (compute capability 8.0+) |
| Librería | transformers 5.23.0 o posterior, PyTorch, CUDA |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura Ministral 3 de transformer denso con atención bidireccional, orientada a lectura de evidencia y emisión de decisiones en una única pasada forward por lectura. Cada pregunta se procesa por defecto en su propia lectura (modo precisión), aunque existe un modo throughput que agrupa varias preguntas sobre el mismo estado en una sola pasada; en ese modo el estado se codifica una vez por lectura compartida y el estado deja de atender a las preguntas, lo que puede alterar las predicciones y reducir la precisión según la tarea.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card indica que el modelo es post-entrenable y que los pesos BF16 pueden ajustarse con la receta abierta NeMo AutoModel Decision fine-tuning sobre ejemplos propios del flujo de trabajo del usuario, tras lo cual se recomienda evaluar precisión y latencia en la carga real.

## Capacidades

- Toma de decisiones estructuradas: devuelve elecciones entre opciones candidatas, probabilidades sí/no y puntuaciones de rúbrica en JSON.
- Clasificación y triaje de documentos, tickets y alertas.
- Selección de modelos y herramientas dentro de un sistema de agentes.
- Revisión de acciones propuestas y gating de pasos en pipelines multi-paso.
- Decisión de escalado a un modelo mayor o a una persona.
- Procesamiento de entradas en texto plano o JSON con estado, instrucciones, opciones candidatas y tokens de plantilla.
- Ventana de entrada de hasta 131.072 tokens para evidencia extensa.
- Capacidad multilingüe declarada (inglés y multilingüe).
- Integración con vLLM y SGLang para servicio HTTP.
- No se documentan en la información disponible capacidades de visión, audio, tool calling nativo ni modo de razonamiento extendido.

## Casos de uso

- Triaje de tickets de soporte: el modelo recibe el texto del ticket, las categorías candidatas y las instrucciones de clasificación, y devuelve una decisión JSON con la categoría y una probabilidad, aprovechando la ventana de 128K para incluir historial previo del cliente.
- Enrutado de modelos en un sistema de agentes: ante una consulta entrante, el modelo decide si debe responder un modelo pequeño o escalar a uno mayor, reduciendo el coste de inferencia al reservar los modelos grandes para los casos complejos.
- Selección de herramientas (tool routing): dado un catálogo de herramientas descrito en JSON y el estado de la conversación, el modelo elige qué herramienta invocar o si debe pedir aclaración al usuario.
- Gating de acciones propuestas: antes de ejecutar una acción generada por otro modelo, el Decision 8B revisa la acción junto con el contexto y emite una probabilidad de aprobación o rechazo que el orquestador puede usar como salvaguarda.
- Evaluación con rúbricas: puntuación automática de respuestas o documentos según criterios definidos en la instrucción, devolviendo puntuaciones numéricas por criterio en JSON.
- Clasificación de alertas de seguridad o monitorización: procesamiento de alertas con evidencia adjunta (logs, fragmentos de código, descripciones) para asignar severidad y decidir si se escala a un analista humano.
- Filtrado previo en pipelines de datos: clasificación masiva de documentos o muestras para decidir qué subconjunto pasa a etapas más costosas de procesamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 9,6 GB de pesos FP8 más el overhead de inferencia (activaciones, KV cache y buffers), por lo que se recomienda disponer de al menos 12-16 GB de VRAM según la longitud de contexto utilizada.
- GPUs recomendadas: NVIDIA Ampere o superiores (compute capability 8.0+), como A100, H100, L40S o RTX 4090; el modelo no es compatible con GPUs anteriores a Ampere según la model card.
- Cabe en GPU de consumo: sí, en tarjetas Ampere o posteriores con suficiente VRAM, como RTX 3090, RTX 4090 o RTX 5090, siempre que se reserve margen para el contexto.
- Opciones de despliegue: Transformers 5.23.0 o posterior con `trust_remote_code=True` y el pipeline `decision`; servicio HTTP con SGLang (instrucciones incluidas en la model card); vLLM aparece entre las etiquetas del modelo; también existe variante NVFP4 del modelo base para GPUs con soporte FP4.
- Latencia y throughput: no disponibles en la información proporcionada; la model card menciona dos modos (precisión y throughput) cuya diferencia de rendimiento debe medirse en la carga concreta del usuario.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA Nemotron 3.5 Decision 8B FP8 (este) | 8,49B | 128K | Decisiones estructuradas, clasificación, routing | OpenMDW 1.1 | Hugging Face, NVIDIA API Catalog |
| NVIDIA Nemotron 3.5 Decision 8B BF16 | 8,49B | 128K | Igual, en precisión BF16 | OpenMDW 1.1 | Hugging Face |
| NVIDIA Nemotron 3.5 Decision 8B NVFP4 | 8,49B | 128K | Igual, cuantizado a NVFP4 | OpenMDW 1.1 | Hugging Face |

No se dispone en la información proporcionada de datos de benchmarks ni de comparaciones con modelos de otras familias orientados a clasificación o routing, por lo que la comparativa se limita a las variantes de precisión del mismo modelo.

## Limitaciones y advertencias

- El modo throughput puede reducir la precisión respecto al modo precisión, ya que el estado deja de atender a las preguntas; es necesario comparar ambos modos en la carga real antes de elegir uno.
- El modelo está diseñado para emitir decisiones y puntuaciones, no para generación de texto abierta; usarlo fuera de ese patrón puede dar resultados pobres.
- Requiere `trust_remote_code=True` y transformers 5.23.0 o posterior, lo que implica ejecutar código personalizado del repositorio.
- La cuantización FP8 puede introducir degradación de precisión frente a los pesos BF16 originales; se recomienda evaluar la tarea concreta antes de sustituir la versión BF16.
- Requiere GPU NVIDIA Ampere o superior (compute capability 8.0+); no funciona en GPUs más antiguas ni en CPU de forma práctica.
- No se documentan en la información disponible sesgos específicos, tasas de alucinación ni limitaciones idiomáticas concretas más allá de la declaración de inglés y multilingüe.
- La licencia OpenMDW 1.1 permite uso comercial y no comercial según la model card, pero conviene revisar el texto completo del acuerdo antes de desplegar en producción.
- El repositorio tiene 4 descargas y 1 like en el momento de la consulta, y está publicado por un usuario tercero (jakejb53) a partir del modelo base de NVIDIA; para producción conviene verificar la procedencia y considerar el repositorio oficial de NVIDIA.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jakejb53/NVIDIA-Nemotron-3.5-Decision-8B-FP8
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Variante NVFP4: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-NVFP4
- NVIDIA API Catalog: https://build.nvidia.com/nvidia/nemotron-3.5-decision-8b
- Página de desarrollador Nemotron: https://developer.nvidia.com/nemotron
- Receta de fine-tuning NeMo AutoModel Decision: https://docs.nvidia.com/nemo/automodel/recipes-e2e-examples/nemotron-3-5-decision
- Licencia OpenMDW 1.1: https://github.com/OpenMDW/OpenMDW/blob/main/1.1/LICENSE.OpenMDW-1.1
- Información de la licencia: https://openmdw.ai/license/1-1/
- Discord de NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
