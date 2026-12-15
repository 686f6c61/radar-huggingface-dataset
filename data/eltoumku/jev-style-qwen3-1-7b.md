# EltoumKU/jev-style-qwen3-1.7b

## Resumen

`jev-style-qwen3-1.7b` es un adaptador LoRA de QLoRA (4 bits NF4) sobre el modelo base Qwen/Qwen3-1.7B, desarrollado por el usuario EltoumKU y entrenado con la receta mini-jev v2. No es un modelo generativo de texto: es un **modelo de decisión tipada** que recibe un `state` y una `question` con entre 2 y 16 opciones etiquetadas de la A a la P, y devuelve en un único forward pass una distribución de probabilidad sobre esas opciones, sin generar texto. La distribución se obtiene aplicando softmax sobre los logits del siguiente token restringidos a las letras válidas.

El adaptador se destila a partir de las distribuciones de probabilidad de un modelo profesor (Jev 1.13) presentes en el corpus SargeDev/jev-distill-corpus-v3, con 511.145 filas limpias de 655.806 originales y 19.393 filas de entrenamiento efectivas. El objetivo es ofrecer decisiones locales y baratas con probabilidades calibradas (ECE de 0,003 en el examen de validación), de modo que un umbral de confianza tenga significado práctico. Su relevancia radica en cubrir tareas de enrutamiento, clasificación y puntuación ordinal con un modelo de 1.700 millones de parámetros que cabe en una GPU de consumo.

El uso previsto se limita a decisiones tipadas en inglés; queda fuera de alcance la generación abierta, las preguntas con más de 16 opciones y cualquier entrada que no sea en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-1.7B) con adaptador LoRA |
| Parametros totales | 1.700 millones en el modelo base; adaptador LoRA de 17,4 millones entrenables (1,00 %) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 640 tokens de longitud máxima durante el entrenamiento; contexto nativo del base Qwen3-1.7B no disponible en la ficha |
| Tipos de cuantizacion | 4 bits NF4 con doble cuantización (el adaptador se entrenó contra el base en 4 bits) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B cargado en 4 bits NF4 y aplica un adaptador LoRA con rango 16, alpha 32 y dropout 0,05 sobre las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El adaptador entrena 17,4 millones de parámetros, un 1,00 % del total. La decisión se formula como una clasificación sobre el vocabulario restringido a las letras A–P: se calcula la softmax sobre los logits de las letras correspondientes a las opciones válidas.

El entrenamiento emplea destilación de distribuciones del profesor Jev 1.13 sobre el corpus SargeDev/jev-distill-corpus-v3 (Apache-2.0, revisión `75111a13a8455032f0435050bfc7e0c9026ecfe8`). Tras limpiar los datos (se eliminan objetivos uniformes, empates en la cima, objetivos que no suman 1 y recuentos de opciones fuera de 2–16, lo que descarta las filas placeholder `[0.5, 0.5]` de `yuri_v1`), se conservan 511.145 de 655.806 filas. Se muestrean 20.000 filas estratificadas por `(kind, family)` con semilla 42, se descartan 103 prompts de más de 640 tokens y se reservan 500 filas para validación, quedando 19.393 filas de entrenamiento. La función de pérdida es entropía cruzada suave sobre el vocabulario completo restringido a las letras válidas, equivalente a KL(profesor ‖ estudiante) salvo la entropía del profesor. La optimización usa 1 época (606 pasos), batch efectivo 32 (micro 8 × acumulación 4), AdamW con lr 2e-4, schedule coseno con 3 % de warmup, grad clip 1,0, precisión mixta fp16, gradient checkpointing, longitud máxima 640 y semilla 42. El entrenamiento se ejecutó en una NVIDIA A10G en 46 minutos y 44 segundos con un pico de 4,71 GB de VRAM.

## Capacidades

- Decisión tipada sobre 2 a 16 opciones etiquetadas de la A a la P en un único forward pass, sin generación de texto.
- Tareas de relevancia (`noul`: P(true)), enrutamiento y clasificación (`choice`) y severidad ordinal (`score`).
- Salida probabilística calibrada (ECE 0,003 en el examen de validación), apta para aplicar umbrales de confianza.
- Funcionamiento en inglés exclusivamente.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio según la información disponible.
- No es un modelo de generación abierta: la salida se restringe a la distribución sobre letras válidas.

## Casos de uso

- Enrutamiento de consultas en un sistema de atención al cliente: el modelo recibe el estado de la conversación y una pregunta con las categorías posibles (facturación, soporte técnico, devoluciones, etc.) y devuelve la probabilidad de cada categoría para dirigir el ticket al equipo adecuado, aprovechando que la distribución calibrada permite fijar un umbral de derivación a revisión humana.
- Control de despliegues en CI/CD: con un estado que describe métricas de canary (por ejemplo, latencia p99 subida un 40 %) y una pregunta binaria como "¿debería pausarse el rollout?", el modelo devuelve P(true) y P(false) para decidir si se detiene automáticamente el despliegue.
- Clasificación de severidad de incidencias: usando el tipo `score`, se asigna una distribución ordinal sobre niveles de gravedad a partir de la descripción del incidente, lo que permite priorizar la cola de soporte sin un modelo generativo.
- Filtrado de relevancia en pipelines de datos: con el tipo `noul`, se puntúa P(true) para decidir si un documento o fragmento es relevante para una consulta antes de pasarlo a etapas más costosas de procesamiento.
- Moderación de contenido con opciones tipadas: se plantea una pregunta con opciones como "permitir", "revisar" o "bloquear" y se usa la probabilidad para aplicar políticas automáticas o escalar a revisión humana según el umbral.
- Evaluación de respuestas en un pipeline de anotación: dado un estado con una pregunta y una respuesta candidata, se ofrecen opciones de calidad y se usa la distribución para priorizar qué ejemplos revisar manualmente.
- Triage de alertas de monitorización: el estado incluye las métricas anómalas y la pregunta ofrece opciones de causa probable; la salida probabilística alimenta un sistema de alertas con confianza explícita.

## Benchmarks y rendimiento

Evaluación sobre un examen retenido de 2.000 filas estratificadas (semilla 42) del split `test_set_30k` limpio (27.324 filas tras la limpieza), con 1.998 filas puntuadas. La referencia es la distribución completa del profesor, no etiquetas gold.

| Metrica | n | Agreement | KL | Brier | ECE |
|---|---:|---:|---:|---:|---:|
| Prior baseline (media de la distribución del profesor) | no disponible | no disponible | no disponible | no disponible | no disponible |
| jev-style-qwen3-1.7b | 1.998 | no disponible | no disponible | no disponible | 0,003 |

La model card solo reporta explícitamente el ECE de 0,003 para el modelo; el resto de celdas de la tabla de evaluación no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en 4 bits NF4 con doble cuantización más el adaptador LoRA ocupa del orden de 1–2 GB de VRAM; el pico registrado durante el entrenamiento fue de 4,71 GB en una A10G.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el entrenamiento se realizó en una NVIDIA A10G (a10g-small).
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores con 8 GB o más.
- Opciones de despliegue: transformers con bitsandbytes (4 bits NF4) y peft, tal como muestra el código de la model card; no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada; el entrenamiento de 606 pasos tardó 46 minutos y 44 segundos en una A10G.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo de tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jev-style-qwen3-1.7b | 1.700 M base + 17,4 M adaptador | 640 tokens de entrenamiento | Decisión tipada con distribución sobre 2–16 opciones | Apache-2.0 | Hugging Face (PEFT) |
| Qwen/Qwen3-1.7B | 1.700 M | no disponible | Generación de texto general | no disponible en la ficha | Hugging Face |
| Modelos de clasificación tipo BERT/RoBERTa | no disponible | no disponible | Clasificación con etiquetas fijas | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo admite inglés; las entradas en otros idiomas quedan fuera de alcance.
- No es un modelo generativo: no debe usarse para generación abierta de texto.
- Solo admite entre 2 y 16 opciones; las preguntas con más opciones quedan fuera de alcance.
- Imita la distribución del profesor Jev 1.13, no conoce la verdad de referencia; si el profesor se equivoca, el modelo también.
- Riesgo de alucinación en el sentido de que la distribución puede asignar alta probabilidad a opciones incorrectas cuando el profesor lo hace; la calibración reportada (ECE 0,003) es frente al profesor, no frente a etiquetas gold.
- La evaluación se realizó contra la distribución del profesor, no contra etiquetas humanas, por lo que el rendimiento real en tareas downstream no está validado de forma independiente.
- El adaptador se entrenó contra el modelo base en 4 bits NF4; cargarlo en otra precisión puede degradar el comportamiento.
- Licencia Apache-2.0: permite uso comercial, pero debe verificarse el cumplimiento de las condiciones de la licencia del modelo base Qwen3-1.7B, no detallada en la ficha.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EltoumKU/jev-style-qwen3-1.7b
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de destilación: https://huggingface.co/datasets/SargeDev/jev-distill-corpus-v3
- Receta mini-jev v2: https://github.com/Shauryagulati/mini-jev
- Evaluación en JevBench (enlace de la model card): https://hf.co/chat?mode=ml-intern&prompt=Evaluate%20EltoumKU%2Fjev-style-qwen3-1.7b%20on%20the%20public%20JevBench%20tasks
- Escalado a 2B (enlace de la model card): https://hf.co/chat?mode=ml-intern&prompt=Train%20a%202B%20Jev-style%20decision%20model%20with%20the%20LoRA%20plus%2024-slot%20head%20recipe
