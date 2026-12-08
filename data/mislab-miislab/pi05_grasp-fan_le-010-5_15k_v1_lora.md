# MISLab-MiiSLab/pi05_grasp-fan_Le-010-5_15k_v1_Lora

## Resumen

Este repositorio contiene un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base `lerobot/pi05_base`, un modelo de política visomotora (vision-language-action, VLA) desarrollado en el ecosistema LeRobot de Hugging Face. El adaptador ha sido publicado por el grupo MISLab-MiiSLab y su nombre sugiere un ajuste fino orientado a una tarea concreta de manipulación robótica: agarre de un ventilador (grasp-fan) con un número de episodios o pasos indicado en el identificador (Le-010-5, 15k). No es un modelo de lenguaje generalista, sino un artefacto de aprendizaje por imitación para control robótico.

El repositorio es extremadamente ligero (0,2 GB) y contiene únicamente los pesos del adaptador en formato safetensors junto con la configuración de PEFT. No incluye el modelo base, que debe descargarse por separado desde `lerobot/pi05_base`. La model card es la plantilla por defecto de Hugging Face sin cumplimentar, por lo que la práctica totalidad de los metadatos técnicos (arquitectura, datos de entrenamiento, licencia, idiomas, benchmarks) no están documentados por el autor.

La relevancia de este artefacto es acotada: sirve como ejemplo de ajuste fino paramétricamente eficiente sobre un modelo VLA y como punto de partida para reproducir o adaptar políticas de agarre en entornos de investigación robótica. Para cualquier uso en producción o evaluación comparativa seria, la ausencia de documentación y de métricas lo convierte en un objeto de interés únicamente para inspección técnica o experimentación controlada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo base `lerobot/pi05_base` (política visomotora VLA; arquitectura interna del base no disponible en la información proporcionada) |
| Parametros totales | No disponible (el adaptador LoRA ocupa 0,2 GB en safetensors; el modelo base no se incluye) |
| Parametros activos | No aplica (no es un modelo MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, técnica descrita en el paper arXiv:1910.09700 (Hu et al., 2021), que congela los pesos del modelo base e inyecta matrices de bajo rango en determinadas capas para reducir el coste de ajuste fino. El modelo base es `lerobot/pi05_base`, una política visomotora del ecosistema LeRobot que combina percepción visual y generación de acciones motoras; la arquitectura interna concreta del base (número de capas, dimensión oculta, mecanismo de atención) no está documentada en la información proporcionada.

No se dispone de información sobre el conjunto de datos de entrenamiento, el número de tokens o episodios, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF, DPO o aprendizaje por imitación supervisado. El identificador del repositorio (`grasp-fan_Le-010-5_15k_v1`) sugiere un entrenamiento sobre aproximadamente 15 000 pasos o episodios para una tarea de agarre de ventilador, pero esta interpretación no está confirmada por el autor. La versión de PEFT utilizada es 0.21.0.

## Capacidades

- Control robótico visomotor: el adaptador está diseñado para generar acciones de manipulación (agarre) a partir de observaciones visuales, presumiblemente en un entorno simulado o real de laboratorio.
- Ajuste fino eficiente: al ser un LoRA, permite adaptar el modelo base `pi05_base` a una tarea concreta sin reentrenar todos los parámetros.
- Compatibilidad con el ecosistema LeRobot: se integra con las utilidades de carga y despliegue de políticas de LeRobot.
- No se documentan capacidades de generación de texto, razonamiento lingüístico, código, matemáticas, tool calling, agentes multi-paso, multilingüismo, visión general, audio ni modo de razonamiento explícito (etiquetas think). Cualquier capacidad de este tipo dependería del modelo base, sobre el que no hay información en la documentación proporcionada.

## Casos de uso

- Investigación en aprendizaje por imitación: el adaptador sirve como ejemplo reproducible de ajuste fino LoRA sobre una política VLA para una tarea de agarre, útil en laboratorios que estudien transferencia de políticas robóticas.
- Prototipado de manipulación en simulación: cargando el adaptador sobre `pi05_base` en un entorno LeRobot, se puede evaluar el comportamiento de agarre de un ventilador en simulador antes de trasladarlo a un robot físico.
- Benchmark interno de eficiencia de adaptación: comparar el rendimiento de este LoRA con otros adaptadores sobre el mismo base permite medir cuánto rendimiento se obtiene con un presupuesto de parámetros reducido (0,2 GB).
- Docencia y formación en robótica: sirve como material didáctico para explicar el flujo completo de entrenamiento LoRA en políticas visomotoras, desde la carga del base hasta la evaluación en tarea.
- Reutilización como inicialización: el adaptador puede servir de punto de partida para ajustes posteriores en tareas de agarre relacionadas (otros objetos, otras pinzas), reduciendo el coste de entrenamiento.
- Auditoría de artefactos públicos: útil para estudiar qué se publica en la práctica en repositorios de adaptadores robóticos y qué metadatos faltan, como ejercicio de reproducibilidad.
- No se recomienda su uso en producción real sin una evaluación previa exhaustiva, dado que no hay métricas ni documentación de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para el adaptador: inferior a 1 GB en precisión nativa (el repositorio pesa 0,2 GB en safetensors).
- VRAM para el modelo base: no disponible, al no documentarse el tamaño de `pi05_base`. Si el base es una política VLA de tamaño medio (varios miles de millones de parámetros), la inferencia requeriría GPUs de 16-80 GB según precisión y cuantización.
- GPU recomendadas: no disponible para el conjunto completo; para el adaptador en sí, cualquier GPU con al menos 1 GB libre es suficiente, pero el base condiciona el requisito real.
- Cabe en GPU de consumo: el adaptador sí; el modelo base depende de su tamaño, que no se especifica.
- Opciones de despliegue: carga mediante la librería `peft` (versión 0.21.0 documentada) y las utilidades de LeRobot. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje y no a políticas robóticas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_grasp-fan_Le-010-5_15k_v1_Lora (este) | No disponible (adaptador de 0,2 GB) | No disponible | No disponible | No disponible | Hugging Face, 0 descargas |
| lerobot/pi05_base | No disponible | No disponible | No disponible | No disponible | Hugging Face (modelo base) |
| Otros adaptadores LoRA sobre pi05_base | No disponible | No disponible | No disponible | No disponible | No identificados en la información proporcionada |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Model card sin cumplimentar: todos los campos de la plantilla están vacíos, lo que impide conocer el propósito exacto, los datos de entrenamiento y las condiciones de uso previstas.
- Licencia no declarada: no se puede determinar si el uso comercial está permitido; en ausencia de licencia explícita, debe asumirse que no hay autorización clara para uso comercial.
- Sin métricas de evaluación: no hay benchmarks ni resultados de tarea que permitan estimar la tasa de éxito del agarre ni compararlo con alternativas.
- Riesgo de sobreajuste a la tarea: el identificador sugiere un entrenamiento específico para un objeto (ventilador) y una configuración concretos; la generalización a otros objetos o entornos es incierta.
- Dependencia del modelo base: el comportamiento final depende enteramente de `pi05_base`, cuyas características y limitaciones no se documentan aquí.
- Sin información sobre sesgos: al ser un modelo de control robótico, los sesgos relevantes serían de distribución (objetos, iluminación, posiciones de cámara) y no lingüísticos, pero no hay datos para evaluarlos.
- Riesgo de alucinación: en el sentido de generar acciones no válidas o inseguras en entornos físicos; sin evaluación, no se puede descartar.
- Fecha de creación futura (2026-12-08): el metadato de fecha es anómalo y sugiere que el repositorio puede haber sido creado con una configuración incorrecta o que los metadatos no son fiables.
- Cero descargas y cero likes: no hay evidencia de uso o validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MISLab-MiiSLab/pi05_grasp-fan_Le-010-5_15k_v1_Lora
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Paper de LoRA (arXiv:1910.09700): https://arxiv.org/abs/1910.09700
- Calculadora de impacto medioambiental (ML CO2 Impact): https://mlco2.github.io/impact
- Referencia Lacoste et al. (2019): https://arxiv.org/abs/1910.09700 (citada en la model card)
