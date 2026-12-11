# doughmi-ilyas/qwen2.5-1.5b-customer-support-lora

## Resumen

El modelo `qwen2.5-1.5b-customer-support-lora` es un adaptador LoRA (Low-Rank Adaptation) desarrollado por el usuario doughmi-ilyas sobre el modelo base Qwen2.5-1.5B-Instruct de Alibaba. Está especializado en generar respuestas de atención al cliente para comercio electrónico, cubriendo dominios como pedidos, pagos, reembolsos, entregas y gestión de cuentas. El adaptador se entrenó mediante supervisión fina (SFT) sobre el dataset público Bitext Customer Support, que contiene 26.872 filas brutas reducidas a 24.274 tras limpieza y deduplicación.

La relevancia de esta ficha reside en que muestra un caso práctico de especialización de un modelo pequeño (1.560 millones de parámetros) mediante LoRA, con un coste de entrenamiento de apenas 1 hora y 39 minutos en una única RTX 4090 y un pico de memoria de 10,3 GB. El adaptador entrena solo 18,5 millones de parámetros (1,18% del total), lo que lo hace extremadamente ligero y desplegable en hardware de consumo. Sin embargo, el autor documenta un sobreajuste temprano: la pérdida de validación mínima se alcanza en la época 3 (0,597) y empeora en las épocas posteriores, por lo que el checkpoint publicado no es el último sino el mejor.

El modelo no ha sido evaluado en benchmarks estándar de razonamiento, código o matemáticas; su única métrica reportada es la pérdida de validación sobre 500 conversaciones de validación del propio dataset. Se trata, por tanto, de un artefacto de proyecto de formación más que de un modelo listo para producción sin trabajo adicional de anclaje a políticas reales de empresa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA sobre proyecciones q, k, v, o, gate, up, down |
| Parametros totales | 1.560 millones (modelo base) + 18,5 millones entrenables en el adaptador (1,18%) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (longitud máxima de secuencia durante el entrenamiento); el contexto nativo del modelo base Qwen2.5-1.5B-Instruct no se especifica en la información disponible |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; el modelo base admite las cuantizaciones estándar de Qwen2.5, pero no se documentan en la ficha) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere fusión o carga junto al modelo base para su despliegue |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.560 millones de parámetros. La configuración LoRA emplea rango 16, alpha 32 y dropout 0,05, con módulos objetivo en las proyecciones de atención (q, k, v, o) y en las proyecciones del feed-forward (gate, up, down). El entrenamiento se realizó en precisión bf16 con gradient checkpointing, optimizador AdamW, tasa de aprendizaje 2e-4 con schedule coseno y 3% de warmup, batch efectivo de 16 (8 × 2 de acumulación) y 10 épocas que sumaron 12.140 pasos. La pérdida se calcula únicamente sobre los tokens del asistente, enmascarando el prompt de sistema y el mensaje del usuario.

Los datos provienen del Bitext Customer Support LLM Chatbot Training Dataset, con 26.872 filas brutas, 24.274 tras limpieza y deduplicación, y un split estratificado por intención: 19.419 de entrenamiento (80%), 2.427 de validación (10%) y 2.428 de test (10%). El dataset cubre 11 categorías y 27 intenciones, y cada ejemplo se formatea con la plantilla de chat de Qwen (sistema + usuario + asistente), descartando conversaciones de más de 512 tokens. No se documenta el uso de RLHF ni DPO; el entrenamiento es SFT puro. La innovación técnica destacable es la eficiencia: el adaptador se entrenó en 1 h 39 min en una sola RTX 4090 con 10,3 GB de pico de memoria.

## Capacidades

- Generación de texto conversacional en inglés orientada a atención al cliente de comercio electrónico.
- Respuestas sobre pedidos, pagos, reembolsos, entregas y gestión de cuentas, con estilo educado y paso a paso.
- Formato de respuesta con marcadores de plantilla (`{{Order Number}}`, `{{Customer Support Phone Number}}`) que el sistema de producción debe rellenar con datos reales.
- Soporte del template de chat de Qwen (roles system, user, assistant) mediante `apply_chat_template`.
- Compatibilidad con PEFT y vLLM (este último mediante fusión del adaptador o `--enable-lora`).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Atención al cliente automatizada de primer nivel: el adaptador gestiona consultas frecuentes sobre pedidos y reembolsos con un tono consistente y plantillas predecibles, adecuado para desviar tickets repetitivos de un equipo humano.
- Clasificación y enrutamiento de intenciones: dado que el dataset cubre 27 intenciones, el modelo puede usarse como base para etiquetar consultas entrantes antes de derivarlas al departamento correcto.
- Generación de borradores de respuesta para agentes humanos: el modelo produce respuestas paso a paso que un operador revisa y completa con datos reales del pedido, reduciendo el tiempo de redacción.
- Prototipado rápido de chatbots de soporte: al ser un adaptador LoRA de 0,1 GB sobre un modelo de 1,5B, permite iterar en local en una GPU de consumo antes de invertir en modelos mayores.
- Sistemas de FAQ dinámicas: integrado en un pipeline que rellena los marcadores `{{...}}` con información del CRM, puede servir respuestas personalizadas sobre plazos de entrega o políticas de devolución.
- Evaluación de técnicas de fine-tuning: sirve como caso de estudio reproducible (código y notebooks en GitHub) para equipos que quieran medir el impacto del sobreajuste en datasets altamente templados.
- Filtrado de consultas fuera de dominio: combinado con un clasificador previo, el modelo puede marcar consultas ajenas al soporte de e-commerce, aunque el autor advierte que tiende a responder con estilo de soporte incluso ante temas fuera de dominio.

## Benchmarks y rendimiento

Los únicos datos reportados por el autor son la pérdida de entrenamiento y validación por época sobre el dataset Bitext Customer Support (500 conversaciones de validación). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

| Epoca | Perdida de entrenamiento | Perdida de validacion |
|---|---|---|
| 1 | 0,733 | 0,658 |
| 2 | 0,589 | 0,600 |
| 3 | 0,534 | 0,597 (mejor checkpoint) |
| 4 | 0,484 | 0,611 |
| 5 | 0,425 | 0,621 |
| 6 | 0,356 | 0,678 |
| 7 | 0,285 | 0,777 |
| 8 | 0,223 | 0,921 |
| 9 | 0,182 | 1,044 |

El checkpoint publicado corresponde al paso 3600 (época 3), con pérdida de validación 0,597. La validación se evaluó cada 200 pasos.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA ocupa 0,1 GB; el modelo base Qwen2.5-1.5B-Instruct en bf16 requiere aproximadamente 3,1 GB, y en cuantización de 4 bits alrededor de 1 GB (estimación estándar para 1,5B, no documentada en la ficha).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bf16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas. El entrenamiento se realizó en una RTX 4090 con 10,3 GB de pico.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más en bf16 y en 2 GB o más con cuantización de 4 bits.
- Opciones de despliegue: Transformers + PEFT (`AutoPeftModelForCausalLM`), vLLM con `--enable-lora` o tras `merge_and_unload()`, y llama.cpp/Ollama tras convertir el modelo fusionado a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-1.5b-customer-support-lora | 1,56B + 18,5M (LoRA) | 512 tokens de entrenamiento | SFT sobre Bitext Customer Support | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen2.5-1.5B-Instruct (base) | 1,56B | Contexto nativo de Qwen2.5 (no especificado en la información) | Instrucción general | Apache 2.0 | Hugging Face, ampliamente usado |
| Adaptadores LoRA similares para soporte | No disponible | No disponible | SFT sobre datasets de soporte | Variable | No disponible |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada. La comparación se limita a parámetros, contexto de entrenamiento y licencia.

## Limitaciones y advertencias

- Solo inglés y dominio de soporte de comercio electrónico; las preguntas fuera de tema pueden recibir respuestas con estilo de soporte igualmente.
- Las respuestas contienen marcadores de plantilla (`{{Order Number}}`, `{{Customer Support Phone Number}}`) en lugar de datos reales; un sistema de producción debe rellenarlos.
- Riesgo de alucinación procedimental: el modelo puede inventar rutas de menú o políticas plausibles pero inexistentes; es imprescindible anclarlo a las políticas reales de la empresa.
- Sobreajuste documentado: la pérdida de validación mínima se alcanza en la época 3 y empeora después; el checkpoint publicado es el mejor, no el último.
- No evaluado para seguridad ni para prompts adversariales; es un proyecto de formación.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento en producción.
- Contexto de entrenamiento limitado a 512 tokens; conversaciones más largas quedaron fuera del dataset.
- Sin datos de benchmarks estándar (MMLU, HumanEval, GSM8K) que permitan comparar su calidad general frente a otros modelos.

## Enlaces

- Hugging Face: https://huggingface.co/doughmi-ilyas/qwen2.5-1.5b-customer-support-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset: https://huggingface.co/datasets/bitext/Bitext-customer-support-llm-chatbot-training-dataset
- Repositorio GitHub (código, notebooks y evaluación): https://github.com/doughmi-ilyas/llm-customer-support-chatbot
