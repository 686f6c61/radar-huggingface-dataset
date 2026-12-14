# AlisherAmirbek/Qwen3.6-35B-A3B-heretic-lora

## Resumen

Qwen3.6-35B-A3B-heretic-lora es un adaptador LoRA de tipo SFT (supervised fine-tuning) publicado por el usuario AlisherAmirbek sobre el modelo base llmfan46/Qwen3.6-35B-A3B-uncensored-heretic, que a su vez deriva de la familia Qwen3.6 con arquitectura MoE (mixture of experts) de 35B parámetros totales y aproximadamente 3B activos por token, segun la nomenclatura "35B-A3B" del identificador. No se trata de un modelo completo, sino de un adaptador PEFT que se carga sobre los pesos del modelo base; el repositorio ocupa 102,6 GB, lo que refleja la presencia de pesos en formato safetensors asociados al adaptador exportado para vLLM.

El adaptador está especializado en una tarea muy concreta: la selección de herramientas (tool selection) y la extracción de parámetros dentro de un pipeline de aplicación denominado "hot-llm". Cubre cuatro bloques funcionales: enrutamiento ante preguntas sobre sitios competidores, resolución de fechas y días de calendario hacia la herramienta `schedule_date`, seguimiento de fuentes ("¿de dónde sale eso?") hacia `web_search`, y envío de nombres de producto sueltos hacia `shopping` o `porn_search`. Es, por tanto, un componente de orquestación más que un modelo conversacional general.

Su relevancia es acotada pero ilustrativa: muestra cómo un adaptador LoRA de rango 16 entrenado con QLoRA sobre un MoE de 35B puede especializarse en enrutamiento determinista de herramientas con un conjunto de 23.952 muestras y obtener una coincidencia estricta del 89,47% en 5.395 muestras de evaluación, ligeramente por encima de la release anterior (89,23%). No hay información pública sobre licencia, idiomas soportados ni benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base MoE Qwen3.6-35B-A3B |
| Parametros totales | 35B en el modelo base (no disponible el desglose exacto del adaptador) |
| Parametros activos | Aproximadamente 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | 20.480 tokens (longitud máxima de secuencia usada en entrenamiento) |
| Tipos de cuantizacion | Base cargado en 4-bit durante el entrenamiento (QLoRA); no se detallan otras cuantizaciones publicadas |
| Idiomas soportados | No disponible (el entrenamiento incluye ejemplos multilingües para resolución de fechas, pero no se declara cobertura) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT), export convertido para vLLM |
| Rango LoRA | 16 (alpha 32, dropout 0) |
| Libreria | peft, unsloth, vllm |
| Tamano del repositorio | 102,6 GB |

## Arquitectura y entrenamiento

El adaptador se entrena sobre un modelo base con arquitectura transformer de tipo mixture of experts, con 256 expertos y 80 tensores LoRA-B de experto en la exportación para vLLM, según se detalla en la model card. El entrenamiento se realizó con QLoRA (base cargada en 4 bits), rango 16, alpha 32 y dropout 0, con una longitud máxima de secuencia de 20.480 tokens. Se ejecutaron dos épocas, 1.498 pasos de optimizador y un batch efectivo de 32 (8 × 4), alcanzando una pérdida de entrenamiento de 0,0624.

Los datos provienen de la rama `HCPT-2648-roleplay-minor-head` (commit `ccbca5e5`) del proyecto hot-llm, con el dataset `AlisherAmirbek/hot-llm-specialized@b9d7c21e`: 23.952 muestras de entrenamiento y 5.395 de evaluación reservada. El adaptador se entrenó desde cero sobre el modelo base, sin inicializar desde un adaptador de diálogo previo. La exportación a vLLM ya está convertida mediante el script `convert_unsloth_moe_lora_for_vllm.py` y debe cargarse como LoRA MoE 3D (`is_3d_lora_weight=true`); la model card advierte explícitamente de no reconvertirla. La evaluación offline se realizó con vLLM 0.26.0 usando el tokenizer y la plantilla de chat suministrados.

## Capacidades

- Enrutamiento de herramientas (tool selection) hacia un conjunto predefinido de herramientas: `internal_memory`, `web_search`, `site_recommendation`, `schedule_date`, `shopping`, `porn_search`.
- Extracción de filtros de búsqueda y parámetros de consulta a partir del lenguaje natural.
- Extracción de geolocalización.
- Extracción de señales de perfil de usuario.
- Resolución de fechas de calendario: festivos, días relativos, fechas y fecha más hora, con manejo de cambio de año y en varios idiomas.
- Detección de seguimientos de fuente ("¿de dónde sale eso?") y reformulación de la consulta con el tema previo y la palabra "source".
- Clasificación de nombres de producto sueltos hacia `shopping` (con consulta en inglés) o hacia `porn_search` cuando el término es explícito.
- No se declaran capacidades de generación abierta, razonamiento general, código, matemáticas, visión ni audio; el adaptador está orientado a enrutamiento y extracción.

## Casos de uso

- Orquestación de un asistente conversacional con múltiples herramientas: el adaptador decide qué herramienta invocar (`internal_memory` frente a `web_search`) según si la pregunta es de conocimiento o de precio, pago, retirada o legitimidad, reduciendo la lógica de enrutamiento en código.
- Recomendación de sitios competidores: ante una pregunta que nombra un sitio concreto, el adaptador combina `site_recommendation` con la herramienta informativa adecuada, lo que permite construir respuestas comparativas sin escribir reglas ad hoc.
- Normalización de fechas en aplicaciones de agenda: el modelo resuelve "el próximo puente", "mañana a las 18:00" o festivos en varios idiomas hacia `schedule_date`, de modo que la aplicación lee la fecha ya resuelta en lugar de implementar su propio calendario de festivos.
- Trazabilidad de respuestas: cuando el usuario pregunta "¿de dónde sale eso?", el adaptador genera una búsqueda web con el tema anterior y el término "source", lo que facilita mostrar fuentes citables en productos de investigación o atención al cliente.
- Búsqueda de productos en comercio electrónico: los nombres de producto enviados de forma aislada se enrutan a `shopping` con una consulta en inglés, lo que simplifica la integración con APIs de compra.
- Extracción de metadatos de perfil en pipelines de personalización: las señales de perfil se extraen de forma estructurada (961/978 en evaluación) y pueden alimentar sistemas de recomendación o segmentación.
- Filtrado y moderación de consultas: la separación entre `shopping` y `porn_search` permite clasificar términos ambiguos antes de enviarlos a un backend u otro.

## Benchmarks y rendimiento

Resultados de evaluación offline publicados en la model card (5.395 muestras, coincidencia estricta con el objetivo):

| Tarea | Resultado |
|---|---|
| Coincidencia estricta global | 4.827 / 5.395 (89,47%) |
| Release anterior `4f6ea4da` (mismas muestras) | 4.814 / 5.395 (89,23%) |
| Selección de herramienta raíz, estricta | 2.033 / 2.534 |
| Filtros de búsqueda | 845 / 880 |
| Geolocalización | 988 / 1.003 |
| Señales de perfil | 961 / 978 |

Desglose por sección frente a la release anterior:

| Sección | Esta release | `4f6ea4da` |
|---|---|---|
| Sitios competidores | 13 / 32 | 5 / 32 |
| Días de calendario (`schedule_date`) | 114 / 114 | 106 / 114 |
| Días de calendario, filas antiguas | 29 / 30 | 27 / 30 |
| Seguimientos de fuente | 4 / 13 | 1 / 13 |
| Nombres de producto sueltos | 39 / 43 | 34 / 43 |

En selección de herramienta raíz, contando solo las rutas elegidas (no la redacción de la consulta), el resultado es 2.393 frente a 2.387 de 2.427 filas cuyo objetivo no cambió, y 104 frente a 78 de 107 filas nuevas o reetiquetadas. Las rutas de sitios competidores son correctas en 30 de 32 muestras reservadas (frente a 10 en la release anterior). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador se sirve sobre el modelo base de 35B parámetros totales; la VRAM necesaria depende de la cuantización del base y no se detalla en la información disponible.
- Con base en 4 bits, un MoE de 35B requiere del orden de 20-25 GB solo para pesos, más overhead de contexto y caché KV; no es una estimación publicada por el autor.
- GPU recomendadas: no disponibles de forma explícita; por tamaño del base, encajan A100 80 GB, H100 y, con cuantización agresiva, GPUs de consumo de 24 GB o más.
- Despliegue: vLLM 0.26.0 con soporte de LoRA MoE 3D (`is_3d_lora_weight=true`); el adaptador se exportó específicamente para vLLM. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-heretic-lora (este) | 35B totales / ~3B activos | 20.480 tokens (entrenamiento) | Adaptador LoRA de enrutamiento de herramientas | No disponible | Hugging Face, 120 descargas |
| llmfan46/Qwen3.6-35B-A3B-uncensored-heretic | 35B totales / ~3B activos | No disponible | Modelo base sin adaptador especializado | No disponible | Hugging Face |
| Release `4f6ea4da` del mismo pipeline | 35B totales / ~3B activos | No disponible | Adaptador previo de la misma familia | No disponible | Uso interno del proyecto hot-llm |

No se dispone de información sobre modelos comparables de otros autores para la tarea específica de enrutamiento de herramientas en este pipeline.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autónomo: requiere cargar el modelo base llmfan46/Qwen3.6-35B-A3B-uncensored-heretic en la revisión `dbfd9eb0cdc7c33fc970b06429f6e043b6851190`.
- La evaluación es offline; el comportamiento en la aplicación en vivo no ha sido evaluado para esta release.
- Debilidades conocidas declaradas por el autor: una pregunta en francés con "c'est quoi" ejecutó `site_recommendation` sin `internal_memory`, y un seguimiento "what is it" ejecutó `web_search` en lugar de `internal_memory` (un caso cada uno).
- La redacción de las consultas de conocimiento a menudo difiere del objetivo aunque la ruta sea correcta, lo que puede afectar a sistemas que comparan texto exacto.
- El adaptador está entrenado para un conjunto cerrado de herramientas y un dominio concreto (sitios de anuncios, productos, fechas); fuera de ese dominio no hay garantías.
- El término "heretic" y la orientación "uncensored" del modelo base implican un filtrado de seguridad reducido; el adaptador incluye una ruta `porn_search`, por lo que no es adecuado para aplicaciones con requisitos estrictos de moderación sin capas adicionales.
- Licencia no disponible: no puede confirmarse el uso comercial.
- Idiomas soportados no declarados; la cobertura multilingüe se limita a los ejemplos de fechas del dataset de entrenamiento.
- Riesgo de alucinación en la selección de herramienta y en la extracción de parámetros; conviene validar la salida estructurada antes de ejecutar acciones.

## Enlaces

- Hugging Face: https://huggingface.co/AlisherAmirbek/Qwen3.6-35B-A3B-heretic-lora
- Modelo base: https://huggingface.co/llmfan46/Qwen3.6-35B-A3B-uncensored-heretic
- Dataset de entrenamiento: https://huggingface.co/datasets/AlisherAmirbek/hot-llm-specialized
- Repositorio del proyecto hot-llm: no disponible como enlace público en la información proporcionada
- Paper o blog técnico: no disponible
