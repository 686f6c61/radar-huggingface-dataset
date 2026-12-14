# GyrTech/saif-9b-r3

## Resumen

Saif 9B r3 es un modelo de decisión tipada desarrollado por GyrTech, construido mediante técnicas avanzadas de merging (extrapolación de vectores de tarea) sobre varios modelos de decisión entrenados de forma independiente. Su base es Qwen/Qwen3.5-9B, un transformer de 32 capas con 4096 dimensiones ocultas y embeddings de salida no atados, con 8.953.803.264 parámetros en total. El modelo no genera texto: recibe un estado (un correo, ticket, factura, log de chat, traza de agente o fila tabular) junto con una o más preguntas de tipo `choice` o `noul`, y devuelve probabilidades calibradas para cada opción en un único forward pass.

La relevancia del modelo radica en su enfoque especializado: en lugar de un LLM generativo generalista, se trata de un clasificador de decisiones con motor propio incluido en el repositorio (`engine/saif_di_panel_engine.py`), que convierte los logits de language modelling en decisiones puntuando el código de opción de un solo token en la última posición. En el panel público del Decision Index 0.3, con su propio motor, obtiene una puntuación de 72.04 sobre 140.178 peticiones puntuadas. El modelo se distribuye bajo licencia Apache-2.0 y está orientado a casos de uso en inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, 32 capas, 4096 hidden, untied output embeddings) |
| Parámetros totales | 8.953.803.264 (~9B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | bfloat16 (según la model card); no se documentan otras |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un merge de varios modelos de decisión entrenados de forma independiente, combinados mediante extrapolación de vectores de tarea que amplifica la contribución conjunta de todas las fuentes más allá de un simple promediado. El backbone es Qwen3.5-9B, de 32 capas con 4096 dimensiones ocultas y embeddings de salida no atados, en precisión bfloat16. Todos los modelos upstream combinados son Apache-2.0 y están acreditados en el archivo NOTICE del repositorio.

El entrenamiento original de los modelos fuente no se detalla en la información disponible (ni número de tokens, ni composición del dataset, ni si hubo RLHF/DPO). La innovación técnica destacable es el motor de decisión incluido en el repositorio: renderiza un prompt de chat por pregunta, permite que las capas de atención completa lean todo el prompt y puntúa cada opción mediante el logit de su código de opción de un solo token en la última posición. No se truncan prompts ni se descartan opciones: un prompt que excede el contexto del modelo se reporta como no soportado en lugar de responderse.

## Capacidades

- Decisión tipada: responde preguntas de tipo `choice` o `noul` devolviendo probabilidades calibradas (softmax plano sobre los códigos de opción).
- Procesamiento de estados heterogéneos: correos, tickets, facturas, logs de chat, trazas de agente y filas tabulares.
- No genera texto: el modelo emite logits de language modelling que el motor convierte en decisiones.
- Soporte de múltiples preguntas por estado en un único forward pass.
- Atención completa sobre el prompt (las capas de atención completa leen todo el prompt).
- Clasificación de texto (pipeline tag: text-classification).
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni modo thinking.

## Casos de uso

- Triaje de tickets de soporte: el modelo recibe el texto del ticket como estado y preguntas de tipo `choice` (categoría, prioridad, equipo destinatario) y devuelve probabilidades por opción en un solo forward pass, lo que permite enrutar automáticamente sin generar texto.
- Clasificación de correos entrantes: dado un correo como estado, se puntúan opciones como departamento, urgencia o acción requerida; las probabilidades calibradas permiten aplicar umbrales de confianza para derivar a revisión humana los casos dudosos.
- Procesamiento de facturas: con la fila tabular o el texto extraído de la factura como estado, el modelo responde preguntas de decisión sobre validez, categoría contable o necesidad de aprobación.
- Enrutamiento en trazas de agente: dado un log de chat o una traza de agente como estado, el modelo decide la siguiente acción entre un conjunto de opciones, integrándose en pipelines de agentes como componente de decisión determinista.
- Moderación y clasificación de contenido: el modelo puntúa opciones de política sobre logs de chat, devolviendo probabilidades que permiten configurar umbrales de escalado.
- Evaluación de decisiones en paneles de benchmark: el motor incluido (`saif_di_panel_engine.py`) permite reproducir exactamente la ejecución del panel público del Decision Index 0.3, útil para validación y comparación de sistemas de decisión.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Decision Index 0.3, panel público (motor propio) | 72.04 |
| Raw score | 78.74 |
| Peticiones puntuadas | 140.178 (`complete: true`) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18 GB en bfloat16 para los ~9B parámetros (el tamaño del repositorio es de 17.9 GB); no se documentan cuantizaciones alternativas.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, encaja en GPU de 24 GB o superiores (por ejemplo, RTX 4090, A100, H100) en bfloat16.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 24 GB de VRAM en bfloat16 (RTX 4090, RTX 3090); no se documentan opciones de cuantización para GPUs más pequeñas.
- Opciones de despliegue: transformers con `AutoModelForCausalLM` y `device_map="cuda"`; el motor de decisión se ejecuta con `PYTHONPATH=../saif-9b-r3/engine python -m decision_index run --engine saif_di_panel_engine:Qwen35SoupEngine`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GyrTech/saif-9b-r3 | ~9B | No disponible | Decisión tipada (merge de modelos de decisión) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | ~9B | No disponible | LLM generativo generalista | No disponible en la información | Hugging Face |
| Otros modelos de decisión del panel Decision Index 0.3 | No disponible | No disponible | Decisión tipada | No disponible | No disponible |

La comparativa con alternativas concretas de la misma categoría (modelos de decisión tipada) no está disponible en la información proporcionada. El modelo base Qwen3.5-9B es el punto de referencia directo por tamaño y arquitectura, pero difiere en propósito (generación de texto frente a decisión).

## Limitaciones y advertencias

- Es un merge de modelos existentes y hereda su comportamiento, incluidos los sesgos que estos arrastren.
- No se incluyen archivos de calibración ni de temperatura: las probabilidades son un softmax plano sobre los códigos de opción.
- El modelo no genera texto; requiere el motor de decisión incluido para producir decisiones.
- Solo soporta inglés según los metadatos del modelo.
- Los prompts que exceden el contexto del modelo se reportan como no soportados en lugar de responderse; la longitud de contexto no está documentada.
- La licencia Apache-2.0 cubre los pesos, pero los modelos upstream de decisión listados en NOTICE pueden tener términos distintos que apliquen a las partes derivadas de ellos.
- Riesgo de alucinación: no se documenta explícitamente; al tratarse de un modelo de clasificación por logits, el riesgo se traslada a la fiabilidad de las probabilidades sin calibración.
- No se documentan resultados de benchmarks independientes más allá del panel propio del autor.

## Enlaces

- Hugging Face: https://huggingface.co/GyrTech/saif-9b-r3
- Repositorio del Decision Index: https://github.com/apolinario/decision-index
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
