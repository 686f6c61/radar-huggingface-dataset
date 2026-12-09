# NanoCode365/Jev-Qwen3.5-4B-TriDecision-LoRA

## Resumen

Jev-Qwen3.5-4B-TriDecision-LoRA es un adaptador LoRA de tipo "decision model" desarrollado por NanoCode365 sobre el modelo base Qwen/Qwen3.5-4B. No es un modelo generativo de propósito general, sino un adaptador especializado que transforma al modelo base en un clasificador de decisiones de un solo paso: dado un enunciado y un conjunto de opciones, devuelve la opción más probable leyendo los logits de los códigos de token A, B (y C cuando aplica) en la posición final de la secuencia.

El adaptador cubre tres tareas concretas: selección de intención o acción entre opciones suministradas (`choice`), juicio binario sí/no (`noul`) y asignación de nivel de impacto según una rúbrica (`score`). Está entrenado sobre escenarios de negocio sintéticos en chino simplificado, inglés y japonés, y se distribuye como adaptador PEFT (LoRA de rango 16 sobre `q_proj` y `v_proj`) que debe montarse sobre el modelo base oficial.

La relevancia de esta ficha es acotada: se trata de un experimento (versión `jev-mixed-v4`) con 37 descargas y sin licencia declarada, cuyos resultados se han medido únicamente sobre un conjunto sintético de evaluación. Aun así, ilustra un patrón técnico interesante para producción: usar el scoring de logits por token en lugar de la generación libre para obtener decisiones deterministas y comparables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder Qwen3.5-4B |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 4B según su denominación) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens recomendados en la configuración de despliegue (límite de partida para entradas cortas de decisión) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el despliegue de referencia usa bfloat16) |
| Idiomas soportados | Chino simplificado (zh), inglés (en), japonés (ja) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA en BF16 aplicado sobre las proyecciones `q_proj` y `v_proj` del modelo base Qwen3.5-4B, con rango 16 y alpha 32. El entrenamiento usó 444 ejemplos tras aplicar aumentación por orden de opciones y padding, generados a partir de escenarios de negocio sintéticos en tres idiomas. No se documenta el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO; el adaptador no modifica el comportamiento generativo general del modelo base, sino que reorienta la distribución de logits hacia los códigos de opción.

La innovación técnica principal no está en la arquitectura sino en el protocolo de inferencia: se renderiza la plantilla de chat con el modo de razonamiento desactivado (etiquetas think deshabilitadas), se añade al enunciado la rúbrica específica de tarea e idioma desde `rubrics.json`, y en un único forward pass se leen los logits de la posición final para los tokens A, B y, si procede, C. Se aplica softmax sobre las opciones válidas y se elige la de mayor puntuación. El autor advierte explícitamente de que esas puntuaciones no están calibradas como probabilidades de acierto.

## Capacidades

- Clasificación de intención o acción (`choice`): selecciona una opción entre un conjunto cerrado suministrado en el prompt.
- Juicio binario sí/no (`noul`): responde a preguntas de decisión con dos opciones.
- Puntuación por rúbrica (`score`): asigna un nivel de impacto a partir de una rúbrica proporcionada.
- Scoring por logits de token: devuelve puntuaciones comparables entre opciones, no solo la etiqueta ganadora.
- Multilingüe en chino simplificado, inglés y japonés.
- Integración con vLLM mediante LoRA dinámico y API compatible con OpenAI.
- No soporta tool calling, agentes multi-paso, visión, audio ni generación libre de texto como capacidad objetivo.

## Casos de uso

- Triaje de tickets de soporte: dado un texto de incidencia y un catálogo cerrado de categorías, el adaptador selecciona la categoría mediante `choice` con una sola pasada, lo que permite clasificar a bajo coste en pipelines de alta volumetría.
- Enrutamiento de intenciones en asistentes conversacionales: con opciones como "consultar pedido", "devolución" o "hablar con agente", el scoring por logits permite umbralizar la confianza y derivar a un humano cuando ninguna opción supera el umbral.
- Moderación binaria de contenido: la tarea `noul` responde sí/no ante políticas concretas, útil como primer filtro en colas de revisión con intervención humana posterior.
- Evaluación de riesgo o impacto: la tarea `score` con rúbrica permite asignar niveles (por ejemplo, bajo/medio/alto) a solicitudes o incidencias, con la rúbrica explícita en el prompt para auditar el criterio.
- Atención al cliente multilingüe en Asia-Pacífico: al cubrir chino, inglés y japonés, un mismo adaptador puede servir tres mercados sin duplicar infraestructura, siempre que las opciones se traduzcan por idioma.
- Enrutamiento en pipelines RAG o de agentes: usar el adaptador como clasificador de "¿requiere recuperación?", "¿qué herramienta invocar?" o "¿es una consulta fuera de alcance?" antes de llamar al modelo generativo principal.
- Preetiquetado para anotación humana: generar decisiones preliminares sobre lotes de escenarios de negocio para que los anotadores solo revisen los casos de baja puntuación.

## Benchmarks y rendimiento

Evaluación sobre 12 escenarios de negocio sintéticos, cada uno con tres variantes y tres traducciones (108 casos en total), comparando el modelo base con el adaptador V4:

| Idioma | Modelo base | V4 (adaptador) |
|---|---:|---:|
| Chino simplificado | 33/36 | 36/36 |
| Inglés | 33/36 | 36/36 |
| Japonés | 32/36 | 35/36 |
| Global | 98/108 | 107/108 |

Los resultados se midieron con Transformers y PEFT. El autor indica que el rendimiento sobre registros de negocio reales aún no se ha medido y que debe repetirse la evaluación antes de asumir el mismo comportamiento bajo vLLM.

## Requisitos de hardware

- VRAM estimada: no disponible de forma específica; el modelo base de 4B en bfloat16 requiere aproximadamente 8 GB de pesos, más overhead de activaciones y caché KV. El adaptador LoRA añade una fracción mínima.
- GPU recomendadas: A100, H100 o L40S para servir con vLLM en producción; RTX 4090 o A10G suficientes para bfloat16 en una sola GPU.
- GPU de consumo: cabe en tarjetas con 12-16 GB de VRAM (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090) en bfloat16 o cuantización del modelo base.
- Despliegue: vLLM con `--enable-lora --max-lora-rank 16`, o Transformers + PEFT para el protocolo de scoring exacto. No se documenta soporte con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Al ser una sola pasada con `max_tokens=1`, la latencia esperada es baja en comparación con generación libre, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, se puede contrastar con el modelo base sin adaptador:

| Modelo | Parametros | Contexto | Evaluación sintética (108 casos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jev-Qwen3.5-4B-TriDecision-LoRA | 4B (base) + LoRA r16 | 4096 recomendado | 107/108 | No disponible | Hugging Face (37 descargas) |
| Qwen3.5-4B (base) | 4B | No disponible | 98/108 | No disponible | Hugging Face |
| Alternativas de clasificación de intenciones | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Evaluación exclusivamente sintética: los 107/108 provienen de 12 escenarios generados, no de datos reales; el propio autor reconoce que falta medir sobre registros de negocio.
- Puntuaciones no calibradas: los valores de softmax sobre los logits de opción no son probabilidades de acierto, por lo que no deben usarse directamente como umbrales de confianza sin calibración previa.
- Dependencia estricta del protocolo: un chat normal que devuelva una letra no contiene las puntuaciones de los candidatos; hay que replicar el formato de prompt de `infer_one.py` y las rúbricas de `rubrics.json`.
- Cobertura lingüística limitada a chino, inglés y japonés; no hay evidencia de comportamiento en castellano ni en otras lenguas.
- Licencia no declarada: no se puede asumir uso comercial permitido; es imprescindible contactar con el autor o verificar la licencia del modelo base antes de producción.
- Riesgo de alucinación bajo si se respeta el conjunto cerrado de opciones, pero el modelo puede verse afectado por sesgos de los escenarios sintéticos de entrenamiento, cuya composición no se detalla.
- Contexto corto recomendado (4096 tokens) y adaptador de rango bajo (16): no está pensado para entradas largas ni para razonamiento multi-paso.
- Sin soporte documentado de tool calling, agentes o multimodalidad; usarlo fuera de las tres tareas previstas no está validado.
- Proyecto experimental con 37 descargas y 0 likes: no hay evidencia de uso en producción ni mantenimiento a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NanoCode365/Jev-Qwen3.5-4B-TriDecision-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Rúbricas del adaptador: https://huggingface.co/NanoCode365/Jev-Qwen3.5-4B-TriDecision-LoRA/blob/main/rubrics.json
- Script de inferencia: https://huggingface.co/NanoCode365/Jev-Qwen3.5-4B-TriDecision-LoRA/blob/main/infer_one.py
- Soporte de modelos en vLLM: https://docs.vllm.ai/en/latest/models/supported_models/
- Servicio LoRA en vLLM: https://docs.vllm.ai/en/latest/features/lora/
- SamplingParams de vLLM: https://docs.vllm.ai/en/latest/api/vllm/#vllm.SamplingParams
