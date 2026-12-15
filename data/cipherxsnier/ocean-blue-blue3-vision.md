# cipherxsnier/ocean-blue-blue3-vision

## Resumen

Ocean Blue: Blue-3 Vision es un modelo vision-language especializado en observación de la Tierra, desarrollado por el usuario de Hugging Face `cipherxsnier`. Se trata de un ajuste fino mediante LoRA sobre Qwen/Qwen2.5-VL-7B-Instruct, orientado a la identificación de metadatos derivados de imágenes satelitales de disco completo de los satélites NOAA GOES-19 (Este) y GOES-18 (Oeste) en composición GeoColor. El modelo resuelve tareas como determinar qué satélite generó una imagen, estimar la hora UTC y clasificar si en el centro del disco es de día o de noche a partir de geometría solar.

El ajuste se realizó sobre 1150 fotogramas GeoColor, de los cuales 284 fueron notarizados por Omega TV y verificados mediante SHA-256. Según la model card, el modelo mejora la precisión global en el conjunto de prueba retenido (las últimas 36 horas, nunca vistas en entrenamiento) del 64,7 % al 99,4 %. Es relevante porque demuestra cómo un modelo base generalista de 7B parámetros puede especializarse con datos etiquetados de forma determinista (calculados, no anotados manualmente) para tareas de teledetección con muy alta fiabilidad. La licencia es Apache-2.0 y el repositorio ocupa 16,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (Qwen2.5-VL) con adaptador LoRA |
| Parametros totales | No disponible (recuento sin verificar; modelo base de 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-VL-7B-Instruct, un transformer multimodal de tipo vision-language con capacidad de entrada imagen-texto y salida de texto. Sobre esa base se aplicó un ajuste fino con LoRA (Low-Rank Adaptation) utilizando 1150 fotogramas de disco completo GeoColor procedentes de los satélites NOAA GOES-19 (Este) y GOES-18 (Oeste). Las etiquetas de entrenamiento no fueron anotadas manualmente: se calcularon de forma determinista a partir de los propios fotogramas (satélite y hora UTC extraídos del frame; condición día/noche en el centro del disco derivada de geometría solar). De los 1150 fotogramas, 284 fueron notarizados por Omega TV y verificados con SHA-256.

El conjunto de evaluación retenido corresponde a las últimas 36 horas de datos, nunca utilizadas en entrenamiento. No se dispone de información sobre el número total de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO adicionales. La model card menciona un sistema de verificación criptográfica (AgentProof) que ancla el hash SHA-256 de la propia tarjeta en un registro público firmado.

## Capacidades

- Generación de texto a partir de imágenes (image-text-to-text) mediante el pipeline estándar de transformers.
- Identificación del satélite de origen (GOES-19 Este o GOES-18 Oeste) en imágenes de disco completo GeoColor.
- Estimación de la hora UTC a partir del contenido visual de la imagen.
- Clasificación día/noche en el centro del disco mediante geometría solar.
- Conversación multimodal de un solo turno o multi-turno (etiqueta `conversational`).
- Compatibilidad con text-generation-inference y endpoints compatibles.
- Capacidades generales heredadas de Qwen2.5-VL-7B-Instruct (visión general, razonamiento visual, descripción de imágenes), aunque el ajuste LoRA está orientado a la tarea satelital.
- No se documentan capacidades de tool calling, agentes multi-paso, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Verificación automática de procedencia de imágenes satelitales: el modelo puede determinar si un fotograma GeoColor proviene de GOES-19 o GOES-18 y estimar su hora UTC, útil en pipelines de control de calidad de datos de observación de la Tierra.
- Indexación y catalogación de archivos de teledetección: dado un conjunto de imágenes sin metadatos fiables, el modelo permite reconstruir satélite y marca temporal aproximada para poblar catálogos.
- Detección de inconsistencias en datasets: al comparar la predicción del modelo con los metadatos declarados se pueden detectar fotogramas mal etiquetados o corruptos antes de entrenar otros modelos.
- Monitorización operativa de cobertura diurna/nocturna: la clasificación día/noche en el centro del disco permite filtrar automáticamente imágenes útiles para análisis de nubosidad o temperatura superficial.
- Integración en asistentes conversacionales especializados en meteorología: el modelo puede responder preguntas sobre una imagen satelital concreta aportada por el usuario (satélite, hora, condiciones de iluminación).
- Automatización de auditorías de cadena de custodia: combinado con la verificación SHA-256 y AgentProof descrita en la model card, sirve para validar que un fotograma notarizado corresponde a la fuente declarada.
- Prototipado de aplicaciones de observación de la Tierra de bajo coste: al estar basado en un modelo de 7B con licencia Apache-2.0, puede desplegarse en infraestructura modesta para pruebas de concepto.

## Benchmarks y rendimiento

Datos publicados en la model card sobre el conjunto de prueba retenido (últimas 36 horas, no vistas en entrenamiento):

| Tarea (held-out) | Antes (base) | Después (ajustado) |
|---|---|---|
| Identificación del satélite | 99,2 % | 100,0 % |
| Hora UTC (margen de 1 h) | 36,8 % | 98,5 % |
| Día o noche en el centro del disco | 56,7 % | 100,0 % |
| Global | 64,7 % | 99,4 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 16,6 GB, lo que sugiere pesos en precisión completa o mixta del modelo base de 7B; en cuantización de 8 bits cabría en torno a 8-9 GB y en 4 bits en torno a 5-6 GB, aunque estos valores son estimaciones y no están confirmados por el autor.
- GPU recomendadas: no especificadas por el autor. Por el tamaño del modelo base (7B) y el uso de transformers con `device_map="auto"`, cabría esperar funcionamiento en GPUs de 16-24 GB (RTX 4090, A10, L4) en cuantización reducida y en A100/H100 para precisión completa.
- Cabe en GPU de consumo: previsiblemente sí en RTX 4090 (24 GB) y posiblemente en GPUs de 16 GB con cuantización, aunque no está documentado.
- Opciones de despliegue: transformers (código de ejemplo en la model card), text-generation-inference y endpoints compatibles según las etiquetas del repositorio. No se mencionan llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ocean Blue: Blue-3 Vision | ~7B (base) + LoRA | No disponible | Satélite GOES GeoColor | Apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-VL-7B-Instruct | 7B | No disponible en la información | Vision-language generalista | Apache-2.0 | Hugging Face |
| Otros modelos de teledetección | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información suficiente para comparar con alternativas específicas de teledetección satelital. La comparación más directa es con su modelo base Qwen2.5-VL-7B-Instruct, del que hereda arquitectura y licencia y sobre el que mejora notablemente en las tres tareas satelitales evaluadas (del 64,7 % al 99,4 % global).

## Limitaciones y advertencias

- El ajuste LoRA está especializado únicamente en imágenes GeoColor de disco completo de GOES-19 y GOES-18; fuera de ese dominio (otras bandas, otros satélites, otras resoluciones) el rendimiento no está garantizado.
- El conjunto de evaluación es pequeño y temporal (últimas 36 horas); no hay validación cruzada ni pruebas con datos de otras épocas del año o condiciones extremas documentadas.
- Riesgo de alucinación: como todo modelo generativo, puede producir respuestas plausibles pero incorrectas cuando la imagen no corresponde al dominio entrenado; no se documentan mecanismos de abstención.
- Idiomas soportados no documentados; se desconoce si el ajuste conserva el multilingüismo del modelo base.
- Longitud de contexto no documentada; no se puede asumir la ventana del modelo base sin verificación.
- La model card incluye enlaces comerciales (pilot de pago, suscripción Pro de Ocean Code) y un sistema de verificación propio (AgentProof); conviene evaluar de forma independiente las afirmaciones de rendimiento antes de usarlo en producción.
- El recuento de parámetros no está verificado y el tamaño del repositorio (16,6 GB) no debe interpretarse directamente como tamaño del modelo; puede incluir pesos del adaptador, del modelo base o artefactos adicionales.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen2.5-VL-7B-Instruct también es Apache-2.0 según la información disponible; conviene revisar las condiciones del modelo base por si hubiera términos adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/cipherxsnier/ocean-blue-blue3-vision
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Ocean Code (herramienta asociada): https://huggingface.co/cipherxsnier/ocean-code
- Verificación AgentProof del modelo: https://aioceanblue.com/agentproof/log/libt3rxvduica
- Información sobre AgentProof: https://aioceanblue.com/agentproof/
- Prueba gratuita de verificación: https://aioceanblue.com/agentproof/prove/
- Fuente de imágenes (NOAA/NESDIS STAR): no se proporciona URL directa en la información disponible.
