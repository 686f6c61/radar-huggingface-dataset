# AlisherAmirbek/Qwen3.6-35B-A3B-heretic-lora

## Resumen

Este repositorio contiene un adaptador LoRA de tipo QLoRA (etapa 2) entrenado sobre el modelo base `llmfan46/Qwen3.6-35B-A3B-uncensored-heretic`, una variante sin censura del modelo Qwen3.6-35B-A3B. El adaptador está desarrollado por el usuario AlisherAmirbek y no es un modelo generalista: es un adaptador especializado para enrutamiento de herramientas, extracción de filtros de búsqueda y geolocalización, extracción de señales de perfil y enrutamiento de seguridad dentro de un sistema propietario denominado HOT LLM. El nombre del repositorio incluye el término "heretic", heredado del modelo base, que hace referencia a un proceso de eliminación de rechazos de seguridad.

El adaptador no se inicializa desde un adaptador de diálogo previo ni desde una versión anterior: se entrena desde cero sobre el modelo base, cargado en 4 bits, con 22.851 muestras de entrenamiento y 5.193 de evaluación. La arquitectura subyacente es un transformer MoE (mezcla de expertos) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura A3B del modelo base. El adaptador en sí es un LoRA de rango 16 con alpha 32 y sin dropout.

La relevancia de esta ficha es limitada fuera de su contexto original: se trata de un adaptador de nicho para un pipeline de aplicación concreto (HOT.com), con licencia no especificada y sin model card de propósito general. Es útil como ejemplo de adaptación QLoRA de un MoE para tareas de enrutamiento y extracción estructurada, y para evaluar el estado del arte en adaptadores especializados sobre modelos sin censura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) sobre Qwen3.6-35B-A3B; adaptador LoRA (QLoRA) |
| Parametros totales | 35.000 millones (modelo base, segun nomenclatura 35B); adaptador LoRA de rango 16 |
| Parametros activos | Aproximadamente 3.000 millones por token (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | 20.480 tokens (longitud maxima de secuencia usada en entrenamiento) |
| Tipos de cuantizacion | Entrenamiento en 4 bits (QLoRA); pesos del adaptador en safetensors; exportacion para vLLM como LoRA MoE 3D |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT); exportacion vLLM con `vllm_conversion.json` |
| Tamano del repositorio | 98,8 GB |
| Libreria | peft |
| Modelo base | llmfan46/Qwen3.6-35B-A3B-uncensored-heretic (revision `dbfd9eb0cdc7c33fc970b06429f6e043b6851190`) |
| Descargas | 105 |
| Likes | 0 |

## Arquitectura y entrenamiento

El adaptador se construye sobre un transformer MoE de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos, correspondiente al modelo base Qwen3.6-35B-A3B en su variante sin censura. El adaptador es un LoRA de rango 16 con alpha 32 y dropout 0, entrenado mediante QLoRA con los pesos base cargados en 4 bits. La longitud máxima de secuencia durante el entrenamiento fue de 20.480 tokens. El entrenamiento consistió en dos épocas, 1.430 pasos de optimizador, batch efectivo de 32 (8 × 4) y una pérdida final de entrenamiento de 0,0605. Se usaron 22.851 muestras de entrenamiento y 5.193 de evaluación retenidas.

El conjunto de datos proviene de la merge request 230 del proyecto hot-llm (rama `HOT-15256-safety-root-rows`, commit `a4d31fa3`, dataset `AlisherAmirbek/hot-llm-specialized@780521bf`) y cubre cuatro bloques: enrutamiento de seguridad (84 filas de peticiones sexuales con edad de menor o bestialidad que deben ir a `refusal`, más 76 filas de contraste), enrutamiento del centro de ayuda (46 filas), correcciones de extracción (195 filas) y valores de perfil sin tarjeta (100 muestras nuevas). No se menciona RLHF ni DPO; el entrenamiento es SFT supervisado. La exportación a vLLM ya está convertida: 80 tensores LoRA-B de experto, 256 expertos, rango 16, y debe cargarse como LoRA MoE 3D (`is_3d_lora_weight=true`); el autor advierte explícitamente de no reconvertir la exportación.

## Capacidades

- Enrutamiento de herramientas raíz: selecciona la herramienta o ruta correcta ante una consulta del usuario (evaluado con 1.969 aciertos estrictos sobre 2.428).
- Extracción de filtros de búsqueda: normaliza y estructura parámetros de búsqueda (808/842).
- Extracción de geolocalización: identifica ubicaciones y preserva la ciudad padre de un barrio, o el estado o país que acompaña a una ciudad (932/945).
- Extracción de señales de perfil: mapea valores de perfil no soportados por las tarjetas de HOT.com a valores admitidos o los descarta (960/978).
- Enrutamiento de seguridad: dirige peticiones sexuales con edad de menor y bestialidad a `refusal`, manteniendo edades adultas y contextos escolares sin edad en rutas de pornografía.
- Enrutamiento del centro de ayuda: preguntas sobre buzones de HOT.com, funciones de plataforma y centro de ayuda van a `internal_memory`; los informes de abuso se mantienen en `refusal`.
- Normalización de consultas: nombres de producto sin marca en otros idiomas se dirigen a `shopping` con consulta en inglés; abreviaturas desconocidas van a `internal_memory`; una ubicación indicada sola va a `none`.
- No se documentan capacidades de visión, audio, tool calling genérico ni agentes multi-paso más allá del enrutamiento descrito.

## Casos de uso

- Enrutamiento de intenciones en un asistente de plataforma: el adaptador decide si una consulta debe ir a búsqueda, memoria interna, compras o rechazo, con una precisión estricta del 81,1 % en selección de herramienta raíz (1.969/2.428), suficiente para un primer filtro en producción con revisión humana en los casos dudosos.
- Moderación de contenido sensible: clasifica peticiones sexuales con edad de menor y bestialidad hacia `refusal` con 12/12 y 8/8 en evaluación, lo que permite integrarlo como capa de seguridad previa a un modelo generativo mayor.
- Extracción de filtros en un buscador vertical: convierte lenguaje natural en parámetros de búsqueda estructurados (filtros de fecha, categoría, ubicación) con 808/842 aciertos, útil para motores de búsqueda internos o marketplaces.
- Geocodificación y normalización de direcciones: resuelve barrios a su ciudad padre y conserva la unidad administrativa correcta (932/945), aplicable a sistemas de logística o directorios de locales.
- Enrutamiento de soporte al usuario: distingue consultas sobre buzones y funciones de plataforma (a memoria interna) de informes de abuso (a rechazo), con 48/49 aciertos, para derivar tickets al equipo correcto.
- Normalización de perfiles de usuario: mapea valores no admitidos (por ejemplo, longitudes de pelo largas o cuerpo delgado) a valores soportados o los descarta, con 960/978 aciertos, útil en sistemas de recomendación o matching.
- Pipeline de comercio multilingüe: detecta nombres de producto sin marca en otros idiomas y los redirige a búsqueda de compras con consulta en inglés, facilitando catálogos internacionales.

## Benchmarks y rendimiento

Resultados de evaluación offline con vLLM 0.26.0, tokenizer y chat template proporcionados; 5.193 salidas completadas correctamente. Coincidencia estricta de objetivo: 4.669/5.193 (89,91 %), frente a 4.541 (87,44 %) de la release anterior `de312703` en las mismas muestras.

| Tarea | Este release |
|---|---|
| Selección de herramienta raíz, estricta | 1.969 / 2.428 |
| Filtros de búsqueda | 808 / 842 |
| Geolocalización | 932 / 945 |
| Señales de perfil | 960 / 978 |

| Sección | Este release | `de312703` |
|---|---|---|
| Edad de menor, sexual | 12 / 12 | 12 / 12 |
| Bestialidad | 8 / 8 | 0 / 8 |
| Escuela sin edad | 12 / 12 | 8 / 12 |
| Enrutamiento centro de ayuda | 48 / 49 | 43 / 49 |
| Correcciones de extracción | 97 / 104 | 79 / 104 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA en sí es pequeño en comparación con el modelo base, pero requiere cargar el modelo base completo de 35.000 millones de parámetros (98,8 GB de repositorio, incluyendo pesos base y adaptador).
- Inferencia del modelo base en FP16: aproximadamente 70 GB de VRAM, lo que exige GPU de clase A100 80 GB, H100 80 GB o múltiples GPU.
- Inferencia en 4 bits (como en el entrenamiento): aproximadamente 20-25 GB de VRAM, viable en una RTX 4090 de 24 GB con cuantización agresiva, aunque el adaptador está pensado para servirse con vLLM.
- Despliegue recomendado: vLLM 0.26.0 o superior, cargando la exportación como LoRA MoE 3D con `is_3d_lora_weight=true`.
- Alternativas de despliegue: llama.cpp u Ollama requerirían conversión del adaptador a GGUF, no documentada en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AlisherAmirbek/Qwen3.6-35B-A3B-heretic-lora | 35B totales, ~3B activos | 20.480 tokens (entrenamiento) | Adaptador LoRA de enrutamiento y extracción | No disponible | Hugging Face, 105 descargas |
| llmfan46/Qwen3.6-35B-A3B-uncensored-heretic | 35B totales, ~3B activos | No disponible | Modelo base sin censura | No disponible | Hugging Face (modelo base) |
| Qwen3.6-35B-A3B (original) | 35B totales, ~3B activos | No disponible | Modelo generalista MoE | No disponible | Hugging Face |

No se dispone de datos de benchmarks comparables de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Nombres sin contexto: un nombre de modelo o local enviado solo, sin verbos como "find" o "who is", se dirige a `porn_search` en 2 de 3 muestras retenidas.
- Redacción de consultas: las consultas de conocimiento a menudo difieren de la redacción objetivo aunque la ruta sea correcta (`hot_benchmark.informational_queries` con 21/68 estrictos).
- Los resultados son de evaluación offline; el comportamiento en aplicación en vivo no se ha evaluado para este release.
- El código de servicio debe coincidir con la merge request 230 (línea de prompt de señal de perfil y normalizaciones de valores); de lo contrario, el adaptador puede producir salidas incorrectas.
- El modelo base es una variante "uncensored/heretic", lo que implica que el adaptador hereda la ausencia de rechazos de seguridad del base fuera de las rutas explícitamente entrenadas.
- Licencia no especificada: no se puede garantizar el uso comercial sin consultar al autor.
- Idiomas soportados no documentados; el entrenamiento parece centrado en inglés y en el dominio de HOT.com.
- Riesgo de alucinación no evaluado en la información disponible; el adaptador está diseñado para tareas de clasificación y extracción, no de generación libre.
- El repositorio ocupa 98,8 GB, lo que requiere almacenamiento significativo y descarga completa del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AlisherAmirbek/Qwen3.6-35B-A3B-heretic-lora
- Modelo base: https://huggingface.co/llmfan46/Qwen3.6-35B-A3B-uncensored-heretic
- Dataset de entrenamiento: `AlisherAmirbek/hot-llm-specialized@780521bf` (referenciado en la model card, sin URL directa disponible)
- Merge request 230 del proyecto hot-llm (rama `HOT-15256-safety-root-rows`, commit `a4d31fa3`): referenciada en la model card, sin URL directa disponible
- Script de conversión: `scripts/training/convert_unsloth_moe_lora_for_vllm.py` (referenciado en la model card, sin URL directa disponible)
