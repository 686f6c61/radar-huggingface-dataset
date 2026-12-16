# cortex-ai-nova/NVIDIA-Nemotron-3.5-Decision-8B-BF16

## Resumen

NVIDIA-Nemotron-3.5-Decision-8B-BF16 es un modelo de decisión de 8.490 millones de parámetros desarrollado por NVIDIA Corporation, redistribuido en el Hub bajo el espacio de nombres `cortex-ai-nova` como un finetune del modelo base `nvidia/Nemotron-Labs-Diffusion-8B`. Su propósito no es generar texto libre, sino emitir decisiones estructuradas: elecciones entre opciones candidatas, probabilidades sí/no y puntuaciones de rúbrica, en formato JSON, a partir de la evidencia que se le suministra en la petición.

La arquitectura es un transformer denso Ministral 3 con atención bidireccional, en precisión BFloat16, con una longitud máxima de entrada de 131.072 tokens (128K) por lectura, que incluye estado, instrucciones, opciones candidatas y tokens de plantilla. El modelo está pensado para actuar como componente de enrutamiento y control dentro de sistemas de agentes: seleccionar modelos y herramientas, revisar acciones propuestas, clasificar tickets y alertas, y decidir cuándo escalar a un modelo mayor o a una persona.

Su relevancia actual radica en que permite delegar en un modelo de 8B las decisiones de bajo coste que de otro modo consumirían llamadas a modelos frontera, con pesos abiertos, receta de fine-tuning publicada (NeMo AutoModel Decision) y licencia OpenMDW 1.1 que autoriza uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Ministral 3 con atención bidireccional |
| Parametros totales | 8.489.553.920 (8,49B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens (128K) por lectura, incluyendo estado, instrucciones, opciones candidatas y tokens de plantilla |
| Tipos de cuantizacion | BF16 en este repositorio; existe variante NVFP4 publicada por NVIDIA |
| Idiomas soportados | Inglés y multilingüe (etiquetas `en`, `multilingual`) |
| Licencia | OpenMDW License Agreement, versión 1.1 |
| Formato de pesos | safetensors (precisión BFloat16), con `custom_code` y soporte de PyTorch |
| Entradas / salidas | Texto o peticiones JSON / decisiones JSON, probabilidades y puntuaciones |
| Inferencia | Un forward pass por lectura; por defecto, cada pregunta tiene su propia lectura |
| Librería | transformers (5.23.0 o posterior), pipeline `decision` con `trust_remote_code=True` |
| Tamaño del repositorio | 17,0 GB |
| Modelo base | nvidia/Nemotron-Labs-Diffusion-8B (relación: finetune) |
| Hardware de despliegue | GPUs NVIDIA Ampere o posteriores (compute capability 8.0+), con memoria para ~17 GB de pesos BF16 más el overhead de inferencia |
| Motores de servicio | transformers, vLLM, SGLang |

## Arquitectura y entrenamiento

El modelo emplea un backbone transformer denso de la familia Ministral 3 con atención bidireccional, lo que permite que las opciones candidatas y el estado compartan representación en una misma lectura. Con 8,49B de parámetros en BF16, el checkpoint ocupa aproximadamente 17 GB. El diseño de inferencia es de un solo forward pass por lectura: el modelo lee el estado, las instrucciones y las opciones candidatas, y devuelve la decisión en la misma pasada, sin generación autoregresiva de texto.

Un elemento técnico destacable es la existencia de dos modos de atención. El modo de precisión (por defecto) realiza una lectura independiente por cada pregunta, de modo que el estado atiende a las preguntas. El modo de rendimiento agrupa varias preguntas sobre el mismo estado en una única pasada: el estado se codifica una sola vez por lectura compartida, pero deja de atender a las preguntas, lo que puede alterar las predicciones y reducir la exactitud según la tarea. NVIDIA recomienda comparar ambos modos sobre la carga de trabajo real antes de elegir.

El modelo es un finetune del checkpoint `nvidia/Nemotron-Labs-Diffusion-8B` y está orientado a post-entrenamiento posterior: NVIDIA publica la receta abierta NeMo AutoModel Decision para ajustar los pesos BF16 con ejemplos propios del flujo de trabajo y evaluar después exactitud y latencia. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Emisión de decisiones estructuradas en JSON: elección entre opciones candidatas, probabilidades sí/no y puntuaciones de rúbrica.
- Clasificación y triaje de documentos, tickets y alertas.
- Selección de modelos y herramientas dentro de un sistema de agentes (enrutamiento y gating).
- Revisión de acciones propuestas antes de su ejecución.
- Decisión de escalado: determinar cuándo derivar a un modelo de mayor tamaño o a una persona.
- Lectura de contexto largo de hasta 128K tokens por lectura, incluyendo estado, instrucciones y opciones.
- Dos modos de atención: precisión (una lectura por pregunta) y rendimiento (varias preguntas por lectura compartida).
- Capacidades multilingües según las etiquetas del modelo (inglés y multilingüe).
- Integración con motores de servicio vLLM y SGLang, además de transformers.
- No es un modelo generativo de texto libre: su salida son decisiones, probabilidades y puntuaciones, no respuestas conversacionales.

## Casos de uso

- Enrutamiento de modelos en un agente: el modelo recibe el estado de la conversación y la lista de modelos disponibles, y devuelve qué modelo debe atender la siguiente petición. Es adecuado porque la decisión se resuelve en un único forward pass con hasta 128K tokens de contexto, evitando llamadas a modelos frontera para tareas de clasificación.
- Selección de herramientas (tool selection): dado el estado y el catálogo de herramientas, el modelo emite la herramienta candidata o la probabilidad de invocar cada una. Encaja en pipelines de function calling donde la latencia de la decisión es crítica.
- Triaje de tickets y alertas: clasificación de incidencias por categoría o prioridad con puntuaciones de rúbrica, lo que permite ordenar colas de soporte o alertas de monitorización y aplicar umbrales configurables.
- Revisión de acciones propuestas: antes de ejecutar una acción generada por otro modelo (una escritura en base de datos, un envío de correo), el modelo devuelve una probabilidad sí/no de que la acción sea correcta o segura, actuando como puerta de control.
- Escalado a humano o a modelo mayor: el modelo decide, con una probabilidad calibrada, cuándo la consulta excede su ámbito y debe derivarse. Es útil para contener costes y gestionar colas de atención humana.
- Clasificación de documentos en pipelines de ingesta: asignación de etiquetas o categorías a documentos largos aprovechando la ventana de 128K tokens, sin trocear el documento en fragmentos que perderían contexto.
- Fine-tuning sobre flujos propios: la receta abierta NeMo AutoModel Decision permite ajustar los pesos BF16 con ejemplos de la organización y comparar exactitud y latencia en el modo de atención de precisión frente al de rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 17 GB para los pesos BF16, más el overhead de inferencia (KV cache y buffers); el propio modelo indica "room for approximately 17 GB of BF16 weights plus inference overhead".
- GPUs recomendadas: NVIDIA Ampere o posteriores (compute capability 8.0 o superior), lo que incluye A100, H100 y tarjetas de la serie RTX 30/40 con suficiente VRAM.
- Cabe en GPU de consumo: sí, en tarjetas con al menos ~24 GB de VRAM (por ejemplo, RTX 3090 o RTX 4090), teniendo en cuenta el overhead adicional sobre los 17 GB de pesos. No se dispone de datos para GPUs con menos memoria en BF16; existe una variante NVFP4 publicada por NVIDIA que reduce el requisito, pero no se detallan sus cifras en la información disponible.
- Opciones de despliegue: transformers 5.23.0 o posterior con el pipeline `decision` y `trust_remote_code=True`; vLLM; SGLang (con instrucciones de servicio publicadas por NVIDIA); también aparece en el catálogo de API de NVIDIA.
- Latencia y throughput estimados: no disponibles. El modelo documenta dos modos de atención (precisión y rendimiento) que afectan al throughput, pero no se publican cifras concretas en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Decision-8B-BF16 | 8,49B | 128K | Modelo de decisión (clasificación, probabilidades, rúbricas) | OpenMDW 1.1 | Hugging Face, catálogo API NVIDIA, vLLM, SGLang |
| NVIDIA-Nemotron-3.5-Decision-8B-NVFP4 | 8,49B (variante cuantizada NVFP4) | No disponible | Mismo modelo de decisión en cuantización NVFP4 | OpenMDW 1.1 | Hugging Face (enlace en la model card) |
| nvidia/Nemotron-Labs-Diffusion-8B | No disponible | No disponible | Modelo base del que deriva este finetune | No disponible | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- El modo de rendimiento (varias preguntas por lectura compartida) puede degradar la exactitud respecto al modo de precisión, porque el estado deja de atender a las preguntas; NVIDIA recomienda evaluar ambos modos sobre la carga de trabajo concreta.
- El modelo no es un generador de texto libre: no debe esperarse de él una respuesta conversacional ni razonamiento en lenguaje natural, sino decisiones estructuradas.
- Riesgo de alucinación en el sentido de decisiones erróneas: al emitir probabilidades y puntuaciones, conviene aplicar umbrales y validación aguas abajo, especialmente en decisiones con efectos irreversibles.
- Sesgos conocidos: no se documentan en la información disponible; al ser un finetune de un modelo base de NVIDIA, los sesgos del modelo base y de los datos de ajuste no están caracterizados en la model card.
- Limitaciones de idioma: las etiquetas indican inglés y multilingüe, pero no se detalla la cobertura ni la calidad por idioma; conviene validar el rendimiento en el idioma de destino.
- Restricciones de licencia: el uso se rige por la OpenMDW License Agreement 1.1; la model card indica que el modelo está listo para uso comercial y no comercial, pero deben revisarse los términos completos de la licencia antes de desplegarlo.
- Requiere `trust_remote_code=True` y transformers 5.23.0 o posterior, lo que implica revisar el código personalizado incluido en el repositorio antes de ejecutarlo en producción.
- El repositorio analizado es una redistribución en el espacio `cortex-ai-nova` con 0 descargas y 0 likes en el momento de la consulta; para producción conviene contrastar con el repositorio oficial de NVIDIA.
- La referencia a Ministral-3-8B-Instruct-2512-BF16 aparece truncada en la model card, por lo que no se puede confirmar la relación exacta con ese modelo.

## Enlaces

- Repositorio en Hugging Face (redistribución): https://huggingface.co/cortex-ai-nova/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Repositorio oficial NVIDIA BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Repositorio oficial NVIDIA NVFP4: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-NVFP4
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Diffusion-8B
- Catálogo de API de NVIDIA: https://build.nvidia.com/nvidia/nemotron-3.5-decision-8b
- Página para desarrolladores de Nemotron: https://developer.nvidia.com/nemotron
- Receta de fine-tuning NeMo AutoModel Decision: https://docs.nvidia.com/nemo/automodel/recipes-e2e-examples/nemotron-3-5-decision
- Licencia OpenMDW 1.1: https://github.com/OpenMDW/OpenMDW/blob/main/1.1/LICENSE.OpenMDW-1.1
- Página de la licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Discord de NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
- Referencia a Ministral-3-8B-Instruct-2512-BF16 (enlace truncado en la model card): https://huggingface.co/mistralai/Ministr
