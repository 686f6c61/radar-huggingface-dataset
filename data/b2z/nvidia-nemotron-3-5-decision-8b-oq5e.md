# b2z/NVIDIA-Nemotron-3.5-Decision-8B-oQ5e

## Resumen

NVIDIA-Nemotron-3.5-Decision-8B-oQ5e es una cuantización de 5 bits en formato oQ5e, realizada por el usuario b2z, del modelo NVIDIA-Nemotron-3.5-Decision-8B-BF16 de NVIDIA Corporation. El modelo original es un modelo de decisión compacto de 8.490 millones de parámetros, desarrollado por NVIDIA, pensado para que agentes de IA tomen decisiones rápidas y precisas: selección de modelos y herramientas, revisión de acciones propuestas, triaje de documentos, tickets y alertas, o escalado a modelos mayores o a personas. Se distribuye en formato MLX, lo que lo orienta a ejecución en hardware Apple Silicon.

La arquitectura declarada en la model card es un transformer denso estilo Ministral 3 con atención bidireccional, con una longitud máxima de entrada de 131.072 tokens (128K) por lectura, incluyendo estado, instrucciones, opciones candidatas y tokens de plantilla. La entrada es texto o JSON y la salida son decisiones JSON, probabilidades y puntuaciones. El modelo base admite post-entrenamiento con recetas abiertas (NeMo AutoModel Decision) y está declarado como apto para uso comercial y no comercial bajo licencia OpenMDW 1.1.

Su relevancia actual radica en que propone un patrón de arquitectura de agentes en el que un modelo pequeño especializado resuelve las decisiones de enrutamiento y control (gating) en una sola pasada hacia adelante, reservando los modelos grandes para los pasos que realmente los requieren. Esta ficha documenta específicamente la conversión MLX oQ5e de b2z, publicada el 31 de diciembre de 2026, con 0 descargas y 0 "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ministral 3 dense Transformer con atención bidireccional (modelo base) |
| Parametros totales | 8,49B (8.49B según la model card del modelo base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens (128K) por lectura, en todos los esquemas de atención |
| Tipos de cuantizacion | oQ5e, 5 bits (esta ficha); el modelo base se publica en BF16 y existe evaluación en NVFP4 |
| Idiomas soportados | Inglés y multilingüe (etiquetas del repositorio: en, multilingual) |
| Licencia | OpenMDW License Agreement, versión 1.1 |
| Formato de pesos | MLX (safetensors) para esta cuantización; BF16 para el modelo base |

Datos adicionales del repositorio: ID `b2z/NVIDIA-Nemotron-3.5-Decision-8B-oQ5e`, tamaño del repo 6,1 GB, librería `mlx`, etiquetas `custom_code` y `region:us`, modelo base `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16` con relación `quantized`. El pipeline no está disponible. El recuento de parámetros no está verificado por la plataforma y no debe usarse para inferir el tamaño de los pesos ni la VRAM.

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de transformer denso basada en Ministral 3 con atención bidireccional. El diseño está optimizado para el modo de decisión: cada consulta se procesa en una única pasada hacia adelante ("one forward pass per read"), con una lectura independiente para cada pregunta por defecto. La ventana de 131.072 tokens cubre conjuntamente el estado, las instrucciones, las opciones candidatas y los tokens de plantilla.

La model card describe dos esquemas de atención: el modo de precisión (por defecto), en el que cada pregunta se lee por separado, y el modo de rendimiento (*throughput mode*, también llamado *packed mode* o `state_sees_no_questions`), en el que varias preguntas sobre el mismo estado se responden en una sola pasada y el estado se codifica una sola vez. En este segundo modo, el estado deja de atender a las preguntas, por lo que las predicciones pueden cambiar y la precisión puede degradarse según la tarea; se recomienda comparar ambos esquemas sobre la carga de trabajo propia.

El checkpoint deriva de Nemotron-Labs-Diffusion-8B (licencia NVIDIA Nemotron Open Model License) y su linaje incluye Ministral-3-8B-Instruct-2512-BF16 (Apache 2.0). NVIDIA ofrece recetas abiertas de post-entrenamiento (NeMo AutoModel Decision fine-tuning recipe) para ajustar los pesos BF16 a flujos de trabajo propios y evaluar precisión y latencia. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Decisión estructurada: devuelve decisiones en JSON, probabilidades sí/no y puntuaciones de rúbrica a partir de texto o JSON de entrada.
- Clasificación y triaje: clasificación de documentos, tickets y alertas, y agregación de puntuaciones por rúbrica.
- Enrutamiento de modelos y herramientas: selección de qué modelo o herramienta usar en cada paso de un flujo de agente.
- Revisión de acciones propuestas: evaluación de acciones generadas por agentes antes de ejecutarlas (aprobación o rechazo con probabilidad).
- Escalado (gating): decidir cuándo derivar a un modelo mayor o a una persona.
- Capacidad multilingüe, según las etiquetas del repositorio (inglés y multilingüe).
- Modo de precisión y modo de rendimiento (almacenamiento empaquetado de varias preguntas sobre un mismo estado).
- Post-entrenamiento con recetas abiertas de NVIDIA sobre los pesos BF16.

## Casos de uso

- Enrutamiento de herramientas en agentes: un orquestador llama al modelo de decisión con la descripción de la tarea y el catálogo de herramientas; el modelo devuelve la herramienta elegida con su probabilidad, en una sola pasada, y el agente solo invoca al modelo grande cuando el escalado lo requiere.
- Triaje de tickets de soporte: el modelo clasifica cada ticket por categoría y urgencia a partir de 128K tokens de contexto, lo que permite enviar varios tickets o hilos completos junto con la rúbrica de clasificación.
- Moderación y revisión de acciones de agentes: antes de ejecutar una acción propuesta (envío de correo, llamada a API con efectos), el modelo emite una probabilidad de aprobación que el sistema usa como compuerta.
- Selección de modelo en entornos de inferencia: un proxy consulta al modelo para decidir si la consulta la resuelve un modelo pequeño o hay que escalar a uno mayor, reduciendo coste y latencia medios.
- Evaluación con rúbricas: puntuación de respuestas generadas según criterios dados (exactitud, seguridad, formato), aprovechando la salida de puntuaciones y su Brier score.
- Alertación en operaciones: clasificación de alertas de monitorización y decisión de escalado a guardia humana, con la probabilidad como criterio de umbral.
- Inferencia local en Apple Silicon: al distribuirse en MLX con cuantización oQ5e (6,1 GB de repositorio), puede ejecutarse en Mac para pruebas y desarrollo de flujos de decisión sin GPU NVIDIA.

## Benchmarks y rendimiento

Las puntuaciones publicadas corresponden al checkpoint NVFP4 en modo de rendimiento (*throughput mode*), no a esta cuantización MLX oQ5e ni al BF16. Se incluyen como referencia del modelo base; la model card advierte que no miden el rendimiento en BF16 y que los resultados varían con la precisión y el esquema de atención.

| Evaluación | Configuración evaluada | Puntuación |
|---|---|---:|
| Artificial Analysis Decision Index v2.1 | NVFP4, throughput mode, endpoint alojado en DeepInfra | 66 |
| Decision Index 0.4.1 (puntuación completa) | NVFP4, throughput mode, 1 × NVIDIA RTX PRO 6000 | 56,53 |

Desglose del Artificial Analysis Decision Index v2.1:

| Evaluación | Puntos del índice | Exactitud o tasa de aprobación | Tasa de no alucinación | Brier score |
|---|---:|---|---:|---:|
| AA-Paperclip | 58 | 40% all-pass rate | — | 0,23 |
| EvalSafe-O*NET-AA | 83 | 76% accuracy | — | 0,14 |
| When2Call | 95 | 95% accuracy | — | 0,04 |
| AA-Omniscience-Decision v1.1 | 57 | 11% accuracy | 95% | 0,27 |
| HLE-MultiChoice v1.1 | 48 | 0% accuracy | 90% | 0,18 |
| AA-Symmetry v1.1 | 75 | 48% all-pass permutation rate | — | — |

No se han publicado resultados de benchmarks para la cuantización oQ5e MLX en la información disponible. Tampoco hay comparaciones directas con otros modelos en la información proporcionada.

## Requisitos de hardware

- VRAM del modelo base BF16: aproximadamente 17 GB de pesos más el overhead de inferencia, según la model card. La GPU debe ser NVIDIA Ampere o posterior (compute capability 8.0+). La VRAM de la cuantización oQ5e MLX no está documentada; el tamaño del repositorio es de 6,1 GB, dato que no debe usarse para inferir requisitos exactos.
- GPU recomendadas (modelo base): NVIDIA Ampere o superiores; la evaluación de Decision Index 0.4.1 se realizó en una NVIDIA RTX PRO 6000.
- GPU de consumo: la model card del base no indica que quepa en GPUs de consumo; con el formato MLX oQ5e el uso previsto es Apple Silicon, aunque no se especifican los modelos de chip soportados.
- Despliegue: el modelo base usa Transformers 5.23.0 o posterior con PyTorch y CUDA, el pipeline `decision` y `trust_remote_code=True`; también hay instrucciones para servir con SGLang. Esta cuantización usa la librería MLX, por lo que no aplican directamente las vías CUDA (vLLM, TGI) ni llama.cpp/Ollama, para los que no hay datos en la información disponible.
- Latencia y throughput: no se publican cifras concretas. El diseño de una sola pasada por lectura y el modo de rendimiento (varias preguntas empaquetadas en un mismo estado) están orientados a maximizar el throughput, a costa de posible pérdida de precisión.

## Comparativa con modelos similares

No se dispone de datos comparativos de otros modelos en la información proporcionada. La única referencia interna es el modelo del que deriva y sus componentes:

| Modelo | Relación | Parámetros | Contexto | Licencia |
|---|---|---|---|---|
| nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16 | Modelo base (cuantizado) | 8,49B | 131.072 tokens | OpenMDW 1.1 |
| b2z/NVIDIA-Nemotron-3.5-Decision-8B-oQ5e | Esta ficha (oQ5e, MLX, 5 bits) | No verificado en plataforma; base 8,49B | 131.072 tokens | OpenMDW 1.1 |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 | Linaje de la arquitectura (Apache 2.0) | No disponible en esta ficha | No disponible en esta ficha | Apache 2.0 |
| nvidia/Nemotron-Labs-Diffusion-8B | Linaje del checkpoint | No disponible en esta ficha | No disponible en esta ficha | NVIDIA Nemotron Open Model License |

La comparativa con alternativas de la misma categoría (modelos de decisión de ~8B) es "no disponible" en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos conocidos en la información disponible; el modelo hereda el comportamiento de su linaje (Ministral-3 y Nemotron-Labs-Diffusion), cuyas evaluaciones de sesgo no se incluyen.
- Alucinación: la tasa de no alucinación reportada en AA-Omniscience-Decision v1.1 (95%) y HLE-MultiChoice v1.1 (90%) indica que entre un 5% y un 10% de respuestas pueden ser no fieles; en AA-Omniscience la exactitud fue solo del 11%, por lo que no debe usarse como fuente de conocimiento.
- Modo de rendimiento: el modo empaquetado cambia las predicciones respecto al modo de precisión y puede reducirla; hay que validar ambos esquemas en la carga de trabajo propia.
- Contexto e idioma: la ventana de 128K se comparte entre estado, instrucciones, opciones y tokens de plantilla; el soporte multilingüe está declarado por etiquetas, sin evaluación publicada en la información disponible.
- Riesgo de cuantización: los benchmarks publicados corresponden a NVFP4, no a oQ5e MLX; el comportamiento de esta cuantización de 5 bits no está medido en la documentación.
- Licencia: OpenMDW 1.1 permite uso comercial y no comercial según la model card, pero el linaje incluye componentes bajo Apache 2.0 (Ministral-3-8B-Instruct-2512-BF16) y NVIDIA Nemotron Open Model License (Nemotron-Labs-Diffusion-8B), que deben cumplirse en cascada.
- Repositorio de terceros: la cuantización la publica el usuario b2z, no NVIDIA; la versión de bibliotecas (MLX, Transformers 5.23.0+), el código remoto requerido (`trust_remote_code=True`) y la reproducibilidad de la conversión no están garantizados por NVIDIA.
- Estado del repositorio: 0 descargas y 0 "likes" en la fecha de consulta; sin replicación ni evaluación independiente conocida.
- Uso en producción: al ser un modelo de decisión y no un generador de texto libre, no debe emplearse para tareas generativas; su salida está pensada para consumirse como JSON probabilístico con umbrales definidos por el sistema.

## Enlaces

- Repositorio de esta cuantización: https://huggingface.co/b2z/NVIDIA-Nemotron-3.5-Decision-8B-oQ5e
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Licencia OpenMDW 1.1: https://github.com/OpenMDW/OpenMDW/blob/main/1.1/LICENSE.OpenMDW-1.1
- Receta de fine-tuning NeMo AutoModel Decision: https://docs.nvidia.com/nemo/automodel/recipes-e2e-examples/nemotron-3-5-decision
- Artificial Analysis Decision Index: https://artificialanalysis.ai/evaluations/artificial-analysis-decision-index
- Decision Index 0.4.1: https://multimodalart-jev-decision-index.static.hf.space/index.html
- Ministral-3-8B-Instruct-2512-BF16: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Nemotron-Labs-Diffusion-8B: https://huggingface.co/nvidia/Nemotron-Labs-Diffusion-8B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0.txt
- NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
