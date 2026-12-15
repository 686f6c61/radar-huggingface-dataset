# internlm/Sage-Decision-1.5-2B

## Resumen

Sage-Decision-1.5-2B es un modelo multimodal de decisión estructurada desarrollado por InternLM, afinado a partir de Qwen3.5-2B. Forma parte de la familia Sage-Decision-1.5, que incluye variantes de 0,8B, 2B, 4B, 9B y 27B. Su particularidad es que no genera texto libre: recibe un estado compartido (`state`), un esquema de preguntas con nombre (`questions`) y, opcionalmente, imágenes, y devuelve en una sola pasada forward una distribución de probabilidad calibrada para cada pregunta.

El modelo emplea una arquitectura híbrida con 6 capas de atención completa bidireccional (no causal) y 18 capas Gated DeltaNet causales, lo que permite puntuar candidatos de forma estructurada sin recurrir a `generate()` ni a muestreo. Con 2B parámetros y una ventana de contexto de hasta 32.768 tokens, está pensado para tareas de clasificación, puntuación y decisión tipada en pipelines de producción donde se requiere JSON determinista y probabilidades calibradas.

Su relevancia actual radica en que ofrece un rendimiento competitivo frente a modelos mucho mayores en el Public Decision Index 0.3 (59,18) y el Public Vision Decision Index 0.3 (68,62), con licencia Apache 2.0 y pesos en safetensors compatibles con Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 6 capas de atención completa bidireccional + 18 capas Gated DeltaNet causales (base Qwen3.5-2B) |
| Parametros totales | 2B (según nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (configurable mediante `max_length`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-2B y combina capas de atención completa con máscara bidireccional (6 capas) y capas Gated DeltaNet causales (18 capas). La configuración se lee de `sage_decision_attention` en `config.json` y `inference.py` activa automáticamente la atención no causal en las capas full-attention. El proceso de inferencia ejecuta una única pasada forward y lee los logits en la posición inmediatamente anterior a cada marcador `<decision>`, aplica softmax restringido a los símbolos candidatos permitidos para ese campo y aplica una temperatura de calibración específica del checkpoint.

El modelo no utiliza `generate()` ni muestreo de texto libre. Cada pregunta del esquema se mapea a símbolos de respuesta de un solo token (A–Z, a–z, 0–9 y símbolos CJK existentes, hasta 1.203 opciones). El prompt incluye el system prompt, el `state`, el esquema de decisión y un esqueleto JSON de asistente con un marcador `<decision>` por campo, preservando la plantilla de chat del checkpoint y el bloque de pensamiento vacío. No se han publicado detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Decisión estructurada multimodal: acepta texto e imágenes y devuelve distribuciones de probabilidad calibradas por pregunta.
- Tipos de pregunta soportados: `choice` (selección entre opciones), `score` (puntuación ordinal) y `noul` (booleano sí/no), según los ejemplos de la model card.
- Puntuación de múltiples campos en una sola pasada forward, sin insertar respuestas gold en el prompt.
- Soporte de hasta 1.203 opciones por pregunta mediante símbolos de un solo token.
- Procesamiento de imágenes opcional con control de `max_pixels`.
- Salida JSON serializable compatible con Jev.
- Procesamiento por lotes de peticiones independientes mediante `predict_many`.
- No genera texto libre ni razonamiento abierto; es un motor de scoring estructurado.

## Casos de uso

- Enrutamiento de tickets de atención al cliente: el modelo recibe el texto del ticket como `state` y un esquema con preguntas de tipo `choice` (equipo responsable) y `score` (urgencia), devolviendo en una sola pasada la distribución calibrada para cada campo, lo que permite umbralizar y derivar automáticamente.
- Clasificación de solicitudes de reembolso: con preguntas `noul` (¿pide reembolso?) y `choice` (motivo), el modelo produce probabilidades calibradas que pueden alimentar reglas de negocio o revisiones humanas según el nivel de confianza.
- Moderación de contenido multimodal: combinando `images` y `state` de texto, se pueden puntuar múltiples criterios (categoría de infracción, severidad) en un único forward pass con salida JSON tipada.
- Triage de documentación con imágenes: para facturas, albaranes o capturas, el modelo puntúa campos estructurados (tipo de documento, urgencia, departamento) sin necesidad de OCR previo completo.
- Evaluación de calidad en pipelines de datos: usar `score` para puntuar respuestas o pares en escalas ordinales con probabilidades calibradas, útil para filtrado y ranking.
- Sistemas de decisión en agentes: integrar el motor como componente de scoring determinista dentro de un agente mayor, donde cada paso requiere elegir entre opciones discretas con confianza cuantificada.
- Análisis de encuestas y feedback: mapear respuestas abiertas a categorías predefinidas y niveles de satisfacción mediante preguntas `choice` y `score` en lote con `predict_many`.

## Benchmarks y rendimiento

Evaluado en Public Decision Index 0.3 (37 benchmarks públicos, 110.087 peticiones) y Public Vision Decision Index 0.3 (11 benchmarks multimodales, 12.210 peticiones):

| Modelo | Public Decision Index 0.3 ↑ | Public Vision Decision Index 0.3 ↑ | Knowledge | Language | Retrieval | Tools | Arts |
|---|---:|---:|---:|---:|---:|---:|---:|
| GPT-6 Luna (Decisions) | 47,34 | 59,89 | 31,34 | 51,06 | 49,37 | 68,05 | 37,13 |
| Microsoft Decision 1.1 | 60,78 | 68,71 | 50,32 | 63,51 | 65,28 | 75,90 | 44,07 |
| Gemini Decision 1 | 60,82 | 73,34 | 51,06 | 63,50 | 65,93 | 75,87 | 41,37 |
| Jev 1.14 | 60,70 | 74,08 | 57,12 | 61,18 | 63,53 | 73,78 | 39,16 |
| Intern-Decision-0.8B | 8,45 | 38,82 | 6,87 | 9,92 | 1,56 | 16,67 | 7,48 |
| Intern-Decision-2B | 14,99 | 53,40 | 11,50 | 18,98 | 10,81 | 19,33 | 14,17 |
| Intern-Decision-4B | 25,48 | 61,83 | 22,94 | 36,29 | 11,43 | 28,15 | 27,35 |
| Sage-Decision-1.5-0.8B | 50,82 | 58,71 | 26,50 | 53,51 | 66,14 | 71,82 | 37,64 |
| **Sage-Decision-1.5-2B** | **59,18** | **68,62** | **35,42** | **61,96** | **69,75** | **82,26** | **50,05** |
| Sage-Decision-1.5-4B | 68,63 | 75,61 | 51,59 | 71,58 | 74,28 | 88,20 | 58,00 |
| Sage-Decision-1.5-9B | 70,60 | 76,24 | 55,79 | 73,39 | 75,26 | 88,29 | 60,04 |
| Sage-Decision-1.5-27B | 73,76 | 79,35 | 62,99 | 76,03 | 76,14 | 89,01 | 63,11 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada (tamaño del repo: 4,4 GB; en bfloat16, 2B parámetros implican aproximadamente 4 GB de pesos, más overhead de activaciones y KV cache).
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada explícitamente, aunque 2B parámetros en bfloat16 suelen caber en GPU de consumo con 8 GB o más.
- Opciones de despliegue: Transformers con `inference.py` y `DecisionEngine` (device `cuda`, dtype `bfloat16` por defecto; `attn_implementation` `sdpa`, `flash_attention_2` o `eager`). Se recomienda instalar `flash-linear-attention` y `causal-conv1d` para kernels fusionados de Gated DeltaNet. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Advertencia de despliegue: no servir con wrappers causales únicamente, ya que el enmascaramiento causal degrada la precisión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Public Decision Index 0.3 | Public Vision Decision Index 0.3 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sage-Decision-1.5-2B | 2B | 32.768 | 59,18 | 68,62 | Apache 2.0 | Hugging Face |
| Sage-Decision-1.5-0.8B | 0,8B | no disponible | 50,82 | 58,71 | no disponible | Hugging Face |
| Sage-Decision-1.5-4B | 4B | no disponible | 68,63 | 75,61 | no disponible | Hugging Face |
| Intern-Decision-2B | 2B | no disponible | 14,99 | 53,40 | no disponible | Hugging Face |
| Microsoft Decision 1.1 | no disponible | no disponible | 60,78 | 68,71 | no disponible | no disponible |
| Gemini Decision 1 | no disponible | no disponible | 60,82 | 73,34 | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo generativo: no llama a `generate()` ni produce texto libre; su uso está restringido a scoring estructurado con esquema de preguntas.
- Requiere preservar el orden de preguntas y opciones, mapear a símbolos de un solo token y leer logits en la posición anterior a cada marcador `<decision>`; un uso incorrecto del prompt o del wrapper degrada los resultados.
- El enmascaramiento causal en las capas full-attention degrada la precisión; no debe servirse con wrappers causales únicamente.
- Los inputs que exceden `max_length` (32.768 por defecto) se rechazan sin truncar, lo que puede provocar errores en producción si no se gestiona.
- No se han publicado datos sobre sesgos, idiomas soportados ni composición del dataset de entrenamiento.
- Riesgo de alucinación no evaluado en la información disponible; al ser un modelo de scoring, el riesgo se traslada a calibración incorrecta en dominios fuera de distribución.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los términos del modelo base Qwen3.5-2B.
- No se han publicado requisitos de hardware ni cifras de latencia/throughput.

## Enlaces

- Hugging Face: https://huggingface.co/internlm/Sage-Decision-1.5-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Resultado de búsqueda web: https://www.instagram.com/ (no relevante para el modelo)
