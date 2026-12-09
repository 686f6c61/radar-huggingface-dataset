# manina-ai/Manina-4B-HD-1.1

## Resumen

Manina-4B-HD-1.1 es un modelo de visión-lenguaje especializado en *GUI grounding* y *computer use* sobre dispositivos móviles, desarrollado por manina-ai. Se construye como un ajuste fino del modelo base Qwen/Qwen3.5-4B (arquitectura Qwen3.5, pipeline image-text-to-text) y resuelve el problema de localizar elementos de interfaz en capturas de pantalla: devuelve la caja delimitadora de un objetivo descrito en lenguaje natural y un punto de clic calibrado. Su relevancia radica en que combina dos rutas de inferencia: una lectura espacial de un solo paso con cabeza externa y una generación nativa de coordenadas en formato JSON que funciona en `transformers`, `vLLM`, `llama.cpp`, LM Studio y Ollama.

La versión 1.1 corrige el problema de la 1.0, que al convertirse a GGUF sin su cabeza de lectura espacial externa arrojaba una precisión del 0 % en la generación de coordenadas. Ahora el modelo emite directamente JSON `{"bbox_2d": [x1, y1, x2, y2]}` con coordenadas relativas de 0 a 1000 a través de una chat completion estándar, y se publican GGUF pre-cuantizados oficiales. El presupuesto visual está fijado en un máximo de 1.280 tokens visuales (32x32 px por token fusionado), sin recorte iterativo ni zoom-in multi-turno.

Con 4.659.865.088 parámetros totales y un repositorio de 9,4 GB, el modelo se posiciona en la categoría de 4B para agentes móviles, con resultados declarados de 96,41 % en ScreenSpot-v2 mobile y 94,34 % en ScreenSpot-v2 global mediante la cabeza espacial. La licencia es propietaria de investigación (manina-research-1.0), lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer multimodal vision-language), con cabeza externa de lectura espacial opcional |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 y Q4_K_M publicados oficialmente; bfloat16 en safetensors |
| Idiomas soportados | no disponible |
| Licencia | manina-research-1.0 (etiquetada como "other") |
| Formato de pesos | safetensors (transformers) y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal de tipo vision-language, y se ajusta para tareas de GUI grounding. La innovación principal es la lectura espacial de un solo paso: un módulo externo (`manina_hd.py`, aproximadamente 139 líneas) junto con `locator.safetensors` decodifica en una única pasada la presencia del objetivo, la caja normalizada `[x1, y1, x2, y2]`, el punto de clic `(x, y)` y una confianza calibrada. El presupuesto visual se limita a 1.280 tokens, con 32x32 px por token visual fusionado, y se elimina por completo el recorte iterativo o el zoom-in multi-turno.

En paralelo, el ajuste permite la generación nativa de coordenadas como texto: el modelo emite JSON `{"bbox_2d": [x1, y1, x2, y2]}` con coordenadas relativas de 0 a 1000, lo que lo hace compatible con pilas de inferencia estándar. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La model card referencia el paper arXiv:2612.00985 como documentación técnica del método.

## Capacidades

- Localización de elementos de interfaz (*GUI grounding*) a partir de una descripción en lenguaje natural sobre capturas de pantalla.
- Generación de cajas delimitadoras normalizadas y puntos de clic con confianza calibrada en una sola pasada.
- Generación nativa de coordenadas en JSON (`bbox_2d`, rango 0–1000) mediante chat completion estándar.
- Soporte de *computer use* y *mobile agent*: interacción con pantallas de dispositivos móviles y escritorio.
- Inferencia multimodal image-text-to-text con plantilla de chat de Qwen3.5.
- Compatibilidad con `transformers`, `vLLM`, `llama.cpp`, LM Studio y Ollama a través de los GGUF oficiales.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo *thinking* o etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Automatización de pruebas de interfaz móvil: el modelo localiza botones, iconos y campos de texto en capturas de pantalla reales y devuelve el punto de clic, lo que permite generar scripts de test end-to-end sobre emuladores o dispositivos físicos con un presupuesto visual acotado de 1.280 tokens.
- Agentes de operación de teléfono: integrado en un agente tipo ESP32/iPhone, el modelo traduce instrucciones como "pulsa compartir en la barra superior" en coordenadas ejecutables, con la ruta GGUF Q4_K_M para despliegue en hardware limitado.
- Asistencia a usuarios con accesibilidad: descripción de pantallas y localización de controles para personas con dificultades motoras, usando la confianza calibrada para decidir si se requiere confirmación humana antes del clic.
- RPA de escritorio y web: localización de elementos en entornos de escritorio (95,21 % en ScreenSpot-v2 desktop) y web (91,30 %) para pipelines de automatización de procesos con `vLLM` como servidor de inferencia.
- Extracción de datos de interfaz: detección de regiones de texto e iconos en capturas para construir datasets etiquetados de UI o alimentar sistemas de documentación automática de aplicaciones.
- Despliegue en local con privacidad: ejecución con `llama.cpp` u Ollama en estaciones de trabajo sin GPU dedicada, manteniendo las capturas de pantalla dentro de la infraestructura del cliente gracias a los GGUF Q8_0 y Q4_K_M.
- Evaluación comparativa de modelos de grounding: uso de la cabeza espacial con confianza calibrada para medir precisión y calibración en benchmarks propios de ScreenSpot-v2.

## Benchmarks y rendimiento

Resultados declarados en la model card para ScreenSpot-v2, ejecuciones deterministas con decodificación greedy y presupuesto visual de 1.280 tokens, sin recorte iterativo ni ensembles:

| Modelo / modo de inferencia | Parametros | Mobile Text (290) | Mobile Icon (211) | Mobile Total (501) | Desktop (334) | Web (437) | All (1.272) |
|---|---:|---:|---:|---:|---:|---:|---:|
| GUI-Owl-1.5-4B | 4B | — | — | 94,3 % | — | — | — |
| UI-Venus-1.5-2B | 2B | — | — | 95,4 % | — | — | — |
| UI-Venus-1.5-8B | 8B | — | — | 96,6 % | — | — | — |
| Qwen/Qwen3.5-4B (`computer_use`, matched) | 4B | 99,31 % | 89,57 % | 95,21 % (477) | 93,41 % | 90,39 % | 93,08 % (1.184) |
| Manina-4B-HD-1.0 (`support_kl`, referencia del paper) | 4B | 99,31 % | 93,36 % | 96,81 % (485) | 94,91 % (317) | 90,62 % (396) | 94,18 % (1.198) |
| Manina-4B-HD-1.1 (`support_kl`, cabeza espacial) | 4B | 99,31 % | 92,42 % | 96,41 % (483) | 95,21 % (318) | 91,30 % (399) | 94,34 % (1.200) |
| Manina-4B-HD-1.1 (`support_kl_iou`, cabeza espacial) | 4B | 99,31 % | 92,42 % | — | — | — | 94,26 % (1.199) |
| Manina-4B-HD-1.1 en llama.cpp Q8_0 GGUF | 4B | — | — | 94,01 % (471) | — | — | 91,90 % (1.169) |
| Manina-4B-HD-1.1 en llama.cpp Q4_K_M GGUF | 4B | — | — | 93,81 % | — | — | — |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 9,3 GB solo para pesos (4,66 mm de parámetros), más overhead de activaciones y del procesador visual; se recomienda un mínimo de 12–16 GB de VRAM.
- GGUF Q8_0: aproximadamente 5 GB de pesos; GGUF Q4_K_M: aproximadamente 3 GB, adecuado para GPU de consumo y para CPU.
- GPU recomendadas: A100 o H100 para despliegues de alto throughput con `vLLM`; RTX 4090 o RTX 3090 para la ruta `transformers` en bfloat16; RTX 4060 Ti de 16 GB o superiores para GGUF Q8_0.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más usando GGUF Q4_K_M o Q8_0; también en CPU mediante `llama.cpp`, LM Studio u Ollama.
- Opciones de despliegue: `transformers`, `vLLM`, `llama.cpp`, LM Studio, Ollama y la cabeza espacial `manina_hd.py` con `locator.safetensors`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto visual | ScreenSpot-v2 mobile | ScreenSpot-v2 global | Licencia |
|---|---:|---:|---:|---:|---|
| Manina-4B-HD-1.1 | 4B | 1.280 tokens | 96,41 % | 94,34 % | manina-research-1.0 |
| GUI-Owl-1.5-4B | 4B | no disponible | 94,3 % | no disponible | no disponible |
| UI-Venus-1.5-2B | 2B | no disponible | 95,4 % | no disponible | no disponible |
| UI-Venus-1.5-8B | 8B | no disponible | 96,6 % | no disponible | no disponible |
| Qwen/Qwen3.5-4B (computer_use) | 4B | 1.280 tokens | 95,21 % | 93,08 % | no disponible |

## Limitaciones y advertencias

- La licencia manina-research-1.0 es de tipo "other" y está orientada a investigación; el uso comercial requiere revisar el archivo LICENSE y, presumiblemente, contactar con el autor. Existe una API comercial "Manina Lite" separada.
- La precisión en GGUF cae respecto a la cabeza espacial: 94,01 % en mobile con Q8_0 frente a 96,41 % con la ruta espacial, y 91,90 % frente a 94,34 % en el global. La cuantización Q4_K_M reduce aún más el rendimiento (93,81 % en mobile).
- La cabeza espacial requiere descargar y ejecutar `manina_hd.py` y `locator.safetensors`; sin ella, la generación nativa de coordenadas es menos precisa.
- El presupuesto visual está limitado a 1.280 tokens y no hay zoom-in iterativo, lo que puede penalizar interfaces con elementos muy pequeños o densos.
- No se dispone de información sobre sesgos, idiomas soportados ni tasas de alucinación; en producción conviene validar la confianza calibrada antes de ejecutar clics reales.
- El modelo está especializado en grounding de UI; su uso como modelo de propósito general no está documentado.
- No se han publicado datos sobre contexto textual máximo ni sobre el dataset de entrenamiento, lo que dificulta la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manina-ai/Manina-4B-HD-1.1
- GGUF oficial: https://huggingface.co/manina-ai/Manina-4B-HD-1.1-GGUF
- Modelo predecesor: https://huggingface.co/manina-ai/Manina-4B-HD-1.0
- Paper: https://arxiv.org/abs/2612.00985
- Demo interactiva: https://huggingface.co/spaces/henryht11111/Manina-4B-HD-1.0-Demo
- Repositorio del agente móvil: https://github.com/onehumanbeing/esp32-iphone-agent
- API comercial Manina Lite: https://manina.ai/llm
