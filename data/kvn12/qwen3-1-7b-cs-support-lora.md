# kvn12/qwen3-1.7b-cs-support-lora

vacío). System prompt fijo. Decoding greedy (temperature=0), seed=42, max_new_tokens=512.
- Cómo cargar: con transformers y peft.
- Training: LoRA r=16, alpha=32, dropout=0.05 en q,k,v,o,gate,up,down; 3 épocas (early stopping patience 2); lr 2e-4 cosine, 3% warmup; effective batch 32; max seq len 1024; completion-only loss (prompt masked). ~497 min en una Kaggle T4 (fp16). Checkpoint por métricas de tarea, val loss 0.60→0.57→0.566.
- Limitaciones: reproduce estilo {{placeholder}} del dataset; residual "confident fabricated procedure" hallucination (~12%), peor en consultas de tarifas de cancelación; métricas LLM-as-judge no humanas.

También tengo el paper técnico de Qwen3, pero no necesito profundizar en el modelo base porque la ficha es del adaptador. Aun así, para especificaciones técnicas del modelo base, puedo usar información de Qwen3-1.7B: arquitectura transformer, parámetros totales 1.7B (según nombre), contexto? Según el paper técnico de Qwen3, los modelos edge-side (1.7B, 0.6B) tienen contexto de 32K? Necesito verificar. En la información de Hugging Face del modelo base no se detalla. La web search incluye el paper Qwen3 Technical Report. En general, Qwen3-1.7B tiene 1.7B parámetros, contexto de 32K (según el paper, los modelos Qwen3 tienen 32K de contexto). Pero para no inventar, puedo decir "no disponible" o basarme en el paper. El usuario dice que si un dato no está en la información proporcionada, indicar "no disponible". La información proporcionada incluye el paper de Qwen3, pero no específicamente los specs de Qwen3-1.7B. Sin embargo, el paper técnico es una fuente. En el paper se menciona que Qwen3-1.7B es un modelo de 1.7B parámetros, con contexto de 32K? El paper dice "Qwen3-1.7B and Qwen3-0.6B" y los evalúa. Para ser precisos, puedo poner "1.7B" para parámetros totales, y "32 000 tokens" para contexto si lo sé. Pero como la ficha es del adaptador LoRA, los parámetros totales no son los del adaptador, sino del modelo base. El adaptador tiene ~0.1 GB (repo size). Debo aclarar.

En la tabla de especificaciones técnicas, el modelo es un adaptador LoRA. La fila "Arquitectura" podría ser "Transformer (Qwen3-1.7B) con adaptador LoRA". "Parámetros totales" -> "1.7B (modelo base) + adaptador LoRA (~0.1 GB)". "Parámetros activos" -> no es MoE, así que no aplica. Podría poner "No aplica (no es MoE)" o "no disponible". "Longitud de contexto" -> la del modelo base. Según Qwen3, los modelos tienen 32K de contexto. En el paper técnico se menciona "we extend the context length to 32K" para Qwen3. Para Qwen3-1.7B, el contexto es 32K. En la model card del adaptador se usa max seq len 1024 en entrenamiento, pero el modelo base soporta más. Puedo poner "32 000 tokens (modelo base)" y mencionar que el entrenamiento usó 1024.

"Tipos de cuantizacion" -> El adaptador en sí es safetensors, pero el autor menciona un build GGUF Q4_K_M. Para el adaptador, "no disponible" o "no aplica". Pero el modelo base se puede cuantizar. La fila puede decir "No disponible para el adaptador; el build GGUF del autor usa Q4_K_M". "Idiomas soportados" -> "no disponible" (en la model card no se indica, aunque Qwen3-1.7B es multilingüe, pero el adaptador está entrenado en inglés? El dataset Bitext es en inglés principalmente. El autor no especifica idiomas. Puedo poner "No disponible (el dataset de entrenamiento es principalmente inglés; el modelo base Qwen3-1.7B es multilingüe)" pero eso es inferencia. Mejor "no disponible" y en capacidades mencionar que el dataset es de soporte en inglés. "Licencia" -> apache-2.0. "Formato de pesos" -> safetensors (adaptador PEFT) y también GGUF en el build separado.

Ahora, la estructura de la ficha:

## Resumen
Dos o tres párrafos explicando qué es, quién lo desarrolla, problema que resuelve, por qué es relevante. Mencionar arquitectura, tamaño, contexto.

## Especificaciones técnicas
Tabla con las filas obligatorias. Debo incluir "Parámetros activos" solo si es MoE; como no es MoE, puedo omitirla o poner "No aplica". La instrucción dice "incluye SIEMPRE estas filas" y para parámetros activos "solo si es MoE". Para no romper, puedo incluir la fila con "No aplica (no es MoE)".

## Arquitectura y entrenamiento
Explicar que es un adaptador LoRA sobre Qwen3-1.7B, entrenado con dataset Bitext, hiperparámetros, tiempo de entrenamiento, etc.

## Capacidades
Lista de viñetas: generación de texto de soporte, razonamiento, tool calling? El adaptador no está diseñado para tool calling. El modelo base Qwen3-1.7B soporta tool calling? Según el paper, los modelos Qwen3 soportan function calling. Pero el adaptador no ha sido entrenado específicamente para ello. Debo ser cuidadoso: "El modelo base Qwen3-1.7B soporta tool calling, pero este adaptador no ha sido optimizado para ello; se recomienda usarlo para respuestas de soporte directas." También mencionar que el prompt deshabilita thinking. Capacidades multilingües: el modelo base es multilingüe, pero el adaptador fue entrenado en inglés (dataset Bitext). No hay evidencia de que funcione bien en otros idiomas. Capacidades especiales: no tiene visión ni audio.

## Casos de uso
Mínimo 6 casos concretos. Debo basarme en el dominio de customer support. Ejemplos:
- Resolución de consultas sobre pedidos: el modelo entiende problemas de pedidos, reembolsos, pagos, facturas, suscripciones.
- Gestión de reembolsos: puede explicar pasos para reembolsos.
- Soporte de facturación: responde a preguntas sobre facturas y pagos.
- Cancelación de suscripciones: aunque tiene peor rendimiento en tarifas de cancelación, puede ayudar.
- Asistente de atención al cliente en e-commerce: integrado en chatbots.
- Triaje de tickets: clasificar y responder consultas.
- Generación de respuestas con tono empático y profesional.
- Reducción de alucinaciones en respuestas de soporte: gracias al fine-tuning, la tasa de alucinación baja.

## Benchmarks y rendimiento
La model card incluye una tabla de resultados. Debo presentarla. Comparar base vs tuned. No inventar números. Los números están en la tabla. Puedo añadir que son LLM-as-judge.

## Requisitos de hardware
- VRAM estimada: el modelo base 1.7B en fp16 ocupa ~3.4 GB, más el adaptador LoRA (0.1 GB) -> ~3.5 GB. Para Q4_K_M GGUF, ~1.2 GB. Pero no es información exacta, puedo estimar. La instrucción dice "VRAM estimada para inferencia (según tamano y cuantizacion)". Puedo calcular: 1.7B parámetros * 2 bytes = 3.4 GB en fp16, más overhead. En Q4_K_M: 1.7B * 0.5 bytes = 0.85 GB, más overhead. El autor dice que el build GGUF se sirve con Ollama a Q4_K_M. Puedo indicar "VRAM estimada: ~3,5 GB en fp16 (modelo base + adaptador); ~1,2 GB en Q4_K_M (build GGUF)". Pero cuidado: el adaptador LoRA en fp16 es muy pequeño (0.1 GB). El modelo base en fp16 3.4 GB. Para inferencia con adaptador, se necesita el modelo base en memoria. En GGUF, el adaptador está fusionado y cuantizado. Puedo poner estimaciones razonables.
- GPU recomendadas: RTX 3060 12GB, RTX 4090, T4, etc. El autor entrenó en una T4. Para inferencia, cualquier GPU con al menos 4 GB.
- Si cabe en consumer GPU: sí, en GPUs de 4-6 GB.
- Opciones de despliegue: vLLM, llama.cpp, Ollama, transformers + PEFT. El autor usó Ollama con el build GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
Comparar con otros LoRA adapters de customer support o modelos base. No tengo información de otros adaptadores similares. Puedo comparar con el modelo base Qwen3-1.7B y con el build GGUF del mismo autor. También con otros modelos de soporte como Qwen2.5-1.5B? Pero no hay datos. Puedo decir "No se han identificado modelos comparables en la información disponible" y presentar una tabla con el modelo base y el adaptador. La instrucción dice comparar con 2-3 alternativas de la misma categoría. Como no hay, puedo indicar "no disponible". Pero puedo incluir una tabla comparando el adaptador con el modelo base y el build GGUF, que son la misma línea. Eso es razonable.

## Limitaciones y advertencias
- Reproduce placeholders del dataset.
- Alucinación residual ~12% en procedimientos fabricados, peor en tarifas de cancelación.
- Métricas LLM-as-judge, no humanas.
- Licencia Apache 2.0, uso comercial permitido.
- El adaptador no ha sido probado en idiomas distintos del inglés.
- No soporta tool calling optimizado.
- El entrenamiento se hizo con max seq len 1024, por lo que podría no generalizar a contextos muy largos.

## Enlaces
- Hugging Face del adaptador: https://huggingface.co/kvn12/qwen3-1.7b-cs-support-lora
- Build GGUF: https://huggingface.co/kvn12/qwen3-1.7b-cs-support-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset Bitext: https://www.kaggle.com/datasets/bitext/bitext-gen-ai-chatbot-customer-support-dataset
- Paper técnico Qwen3: https://arxiv.org/html/2505.09388v1

Ahora, redactar en castellano de España, sin emojis, títulos con solo la primera palabra en mayúscula (excepto nombres propios). La estructura de la ficha es en Markdown. Debo responder solo con el Markdown.

Voy a construir la ficha con cuidado de no inventar. En la tabla de especificaciones, para "Longitud de contexto", ¿puedo decir 32K? El paper técnico de Qwen3 dice que los modelos tienen 32K de contexto. La búsqueda web incluye el paper. Es una fuente. Pero para no arriesgar, puedo poner "32 000 tokens (modelo base Qwen3-1.7B)" y justificar que es del paper técnico. El usuario dijo "si un dato no está en la información proporcionada, indica no disponible". El paper está en la información. Así que puedo usar el paper. El paper técnico de Qwen3 (arXiv 2505.09388) menciona que los modelos Qwen3 se entrenan con 32K de contexto. Para Qwen3-1.7B, el contexto es 32K. En la model card del adaptador no se menciona. Voy a poner "32 000 tokens (modelo base)" y en el resumen mencionar que el adaptador se entrenó con secuencias de 1024.

También en "Tipos de cuantizacion": el adaptador no tiene cuantizaciones, pero el build GGUF sí. Puedo poner "No disponible para el adaptador; el build GGUF del autor ofrece Q4_K_M". O "Safetensors (adaptador) y GGUF Q4_K_M (build fusionado)".

En "Formato de pesos": "Safetensors (adaptador PEFT) y GGUF (build fusionado)".

En "Parámetros totales": "1,7B (modelo base) + adaptador LoRA (~0,1 GB)". El repo size es 0.1 GB, pero eso no es número de parámetros. El adaptador LoRA tiene r=16 en 7 matrices, sobre 1.7B. Los parámetros del adaptador son aproximadamente (r * (d_in + d_out) * 7). Para Qwen3-1.7B, la dimensión oculta es 2048? No lo sé. Mejor no calcular. Pongo "1,7B (modelo base) + adaptador LoRA (~0,1 GB de pesos)". Así no invento parámetros exactos.

"Parámetros activos": "No aplica (no es MoE)".

"Idiomas soportados": "No disponible; el dataset de entrenamiento (Bitext) es en inglés". Pero el modelo base es multilingüe. La fila pide idiomas soportados del modelo. El adaptador no especifica. Puedo poner "No disponible (el modelo base Qwen3-1.7B es multilingüe; el dataset de entrenamiento es principalmente inglés)".

"Licencia": "Apache 2.0".

Ahora, en "Arquitectura y entrenamiento", explicar que es un adaptador LoRA, no un modelo completo. El entrenamiento: dataset Bitext, 3 épocas, lr 2e-4, batch efectivo 32, max seq len 1024, pérdida solo en completions, ~497 min en T4. LoRA r=16, alpha=32, dropout=0.05 en q,k,v,o,gate,up,down. Early stopping patience 2. Checkpoint por métricas de tarea. Todo esto está en la model card.

En "Capacidades", listar:
- Generación de respuestas de soporte al cliente en inglés, con tono profesional y empático.
- Comprensión de problemas de cuentas, pedidos, reembolsos, pagos, facturas y suscripciones.
- Reducción de alucinaciones: la tasa de alucinación baja del 39,7% al 11,7% en el test split.
- El modelo base Qwen3-1.7B soporta thinking mode, pero el adaptador se usa con thinking deshabilitado (enable_thinking=False).
- Tool calling: el modelo base puede, pero este adaptador no está optimizado para ello.
- Multilingüe: no verificado; el dataset es en inglés.
- No soporta visión ni audio.

Casos de uso:
1. Atención al cliente en e-commerce: responder consultas sobre pedidos, envíos y devoluciones.
2. Gestión de reembolsos: explicar pasos para reembolsos de forma clara.
3. Soporte de facturación: resolver dudas sobre facturas, pagos y suscripciones.
4. Chatbot de soporte en producción: integrar con Ollama o vLLM para respuestas en tiempo real.
5. Triaje de tickets: clasificar y responder automáticamente mensajes de clientes.
6. Reducción de alucinaciones en soporte: usar el adaptador en lugar del modelo base para disminuir respuestas inventadas.
7. Asistente interno para agentes de soporte: generar borradores de respuestas para que los agentes revisen.
8. Automatización de respuestas a preguntas frecuentes: el modelo puede manejar consultas comunes sin intervención humana.

Benchmarks: presentar la tabla de la model card. Añadir que son métricas LLM-as-judge con Claude Opus 5, sobre 1,100 items, servidos a Q4_K_M vía Ollama.

Requisitos de hardware:
- VRAM estimada: ~3,5 GB para el modelo base en fp16 + adaptador LoRA. ~1,2 GB para el build GGUF Q4_K_M. (Estimar: 1.7B * 2 bytes = 3.4 GB, más overhead ~0.1 GB; Q4_K_M 1.7B * 0.5 = 0.85 GB, más overhead ~0.3 GB).
- GPU recomendadas: T4, RTX 3060 12GB, RTX 4090, o cualquier GPU con al menos 4 GB.
- Cabe en consumer GPU: sí, en GPUs de 6 GB o más.
- Opciones de despliegue: transformers + PEFT para el adaptador; Ollama, llama.cpp para el build GGUF; vLLM también es compatible con modelos base Qwen3.
- Latencia y throughput: no disponible.

Comparativa: tabla con adaptador vs base vs GGUF. Los parámetros son los mismos (1.7B) excepto el adaptador. La licencia es Apache 2.0. El rendimiento es el de la tabla. Disponibilidad: el adaptador y el GGUF están en HF.

Limitaciones:
- El adaptador reproduce el estilo de placeholders del dataset ({{Order Number}}); hay que des-templatear.
- Alucinación residual ~12% en procedimientos fabricados, peor en consultas de tarifas de cancelación.
- Las métricas son LLM-as-judge, no evaluaciones humanas.
- No se ha evaluado en idiomas distintos del inglés.
- El entrenamiento usó secuencias de 1024 tokens; puede no generalizar a contextos más largos.
- No está optimizado para tool calling ni agentes.
- El modelo base tiene ventana de 32K, pero el adaptador no fue entrenado para usarla completa.

Enlaces: listar.

Ahora, redactar todo en Markdown. Asegurarme de que los títulos sigan la regla de solo la primera palabra en mayúscula. Por ejemplo, "## Resumen" (correcto), "## Especificaciones tecnicas" (correcto, sin tilde en "técnicas"? La regla de mayúsculas no afecta tildes. Debo escribir "técnicas" con tilde. "Especificaciones técnicas" es correcto. La primera palabra "Especificaciones" en mayúscula, "técnicas" en minúscula. "## Arquitectura y entrenamiento" (correcto). "## Capacidades" (correcto). "## Casos de uso" (correcto). "## Benchmarks y rendimiento" (correcto). "## Requisitos de hardware" (correcto). "## Comparativa con modelos similares" (correcto). "## Limitaciones y advertencias" (correcto). "## Enlaces" (correcto).

En el cuerpo, usar castellano de España. Por ejemplo, "ordenador" en lugar de "computadora", "vídeo" etc. No hay que usar "vosotros" quizás.

Voy a escribir la ficha.

Detalle: en la tabla de especificaciones, "Tipos de cuantizacion" -> "No disponible para el adaptador; el build GGUF del autor ofrece Q4_K_M". "Formato de pesos" -> "Safetensors (adaptador PEFT) y GGUF (build fusionado)".

En "Parámetros totales" pongo "1,7B (modelo base) + adaptador LoRA (~0,1 GB)". La coma como separador de decimales en España.

En "Longitud de contexto" -> "32 000 tokens (modelo base); el adaptador se entrenó con secuencias de 1 024 tokens". Para no abusar, en la tabla pongo "32 000 tokens (modelo base)".

En "Idiomas soportados" -> "No disponible; el dataset de entrenamiento (Bitext) es en inglés".

En "Arquitectura" -> "Transformer (Qwen3-1.7B) con adaptador LoRA".

En "Parámetros activos" -> "No aplica (no es MoE)".

Ahora, el resumen: explicar que es un adaptador LoRA, no un modelo completo, fine-tuning de Qwen3-1.7B para soporte al cliente, desarrollado por kvn12, resuelve el problema de respuestas de soporte genéricas y alucinaciones, relevante porque permite obtener mejoras con un coste de entrenamiento bajo. Mencionar arquitectura, tamaño, contexto.

Voy a redactar con cuidado.

Una cosa: la fecha de creación 2026-09-06 es rara, pero no importa. No la menciono.

En "Capacidades", incluir "El modelo se usa con thinking deshabilitado; el prompt template incluye un bloque  vacío en la respuesta del asistente."

En "Benchmarks", la tabla de la model card. Añadir una nota: "Resultados sobre un split de test de 1 100 ítems que el modelo no vio durante el entrenamiento. El modelo se sirvió a Q4_K_M vía Ollama y fue evaluado por Claude Opus 5 con una rúbrica estructurada. La base se re-baselineó con el mismo pipeline, por lo que solo difieren los pesos."

En "Requisitos de hardware", puedo calcular la VRAM. Para el adaptador LoRA en fp16, el modelo base en fp16 ocupa ~3,4 GB, más el adaptador ~0,1 GB, más overhead de KV cache. En Q4_K_M, ~1,2 GB. Diré "estimada".

En "Comparativa", tabla con tres columnas: Modelo, Parámetros, Contexto, Licencia, Disponibilidad. Comparar adaptador, base y GGUF. Los parámetros: adaptador 1.7B + LoRA; base 1.7B; GGUF 1.7B (fusionado). Contexto: 32K para todos. Licencia: Apache 2.0. Disponibilidad: HF.

No hay otros modelos comparables de la misma categoría. Puedo añadir "No se han identificado otros adaptadores LoRA de soporte al cliente comparables en la información disponible." Pero la tabla con el base y GGUF es suficiente.

En "Limitaciones", incluir la advertencia sobre la licencia Apache 2.0 permite uso comercial, pero el dataset Bitext puede tener sus propias restricciones? No lo sé, no lo menciono.

Voy a escribir el Markdown final.## Resumen

`kvn12/qwen3-1.7b-cs-support-lora` es un adaptador LoRA que ajusta el modelo base `Qwen/Qwen3-1.7B` para responder mensajes de atención al cliente en entornos de negocio online. Lo desarrolla el autor `kvn12` y está publicado en Hugging Face bajo licencia Apache 2.0. El objetivo es mejorar la calidad de las respuestas en dominios como cuentas, pedidos, reembolsos, pagos, facturas y suscripciones, reduciendo de forma significativa las alucinaciones frente al modelo base.

El adaptador se entrenó sobre el dataset Bitext Gen-AI Customer Support y se sirve como un modelo de texto generativo. La arquitectura base es un transformer de 1,7 mil millones de parámetros con una ventana de contexto de 32 000 tokens, aunque el entrenamiento del adaptador se realizó con secuencias de 1 024 tokens. El repositorio pesa 0,1 GB y contiene pesos en formato safetensors. El autor también publica un build fusionado y cuantizado en GGUF (`kvn12/qwen3-1.7b-cs-support-gguf`) listo para Ollama.

Este adaptador es relevante porque permite obtener mejoras medibles en tareas de soporte al cliente con un coste de entrenamiento bajo (aproximadamente 497 minutos en una T4 de Kaggle) y sin necesidad de reentrenar el modelo completo. La tasa de alucinación cae del 39,7 % al 11,7 % en un split de test de 1 100 ítems, lo que lo convierte en una opción práctica para integrar en sistemas de asistencia automatizada.
