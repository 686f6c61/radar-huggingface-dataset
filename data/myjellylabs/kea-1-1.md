# myjellylabs/Kea-1.1

## Resumen

Kea 1.1 es un modelo de lenguaje multimodal de tipo image-text-to-text desarrollado por myjellylabs, un ajuste fino (finetune) del modelo base thinkingmachines/Inkling-2-Mini de Thinking Machines Lab. Se trata de un Mixture-of-Experts (MoE) con 26.388.641.280 parámetros totales (26,4B) y una arquitectura de transformer con bucles de tres pasadas (looped-transformer), con 8 de 128 expertos activos por token y una torre de visión multimodal. El modelo base es Apache-2.0 y Kea 1.1 conserva esa misma licencia.

El objetivo del ajuste es mejorar tres aspectos concretos: la adherencia estricta a esquemas JSON, el cumplimiento del modo de razonamiento cero (reasoning_effort="none") y el control de identidad y system prompt, manteniendo intactas las capacidades nativas de tool calling y visión del modelo base. Para ello se empleó QLoRA de 4 bits (r=8, lora_alpha=16, lr=8e-5, 1 época / 600 pasos, max_seq_length=2048) sobre 2.400 filas curadas, con una fusión WiSE-FT (scale=0.8) que integra los pesos LoRA directamente en los pesos base de 16 bits.

La relevancia de Kea 1.1 reside en su enfoque de post-entrenamiento quirúrgico: en lugar de un ajuste masivo, aplica una corrección selectiva sobre un modelo MoE multimodal ya capaz, con un merge en BF16/F32 (11 shards, ~52,8 GB) que evita la doble desquantización NF4. El resultado es un modelo que duplica la tasa de JSON estricto (40,0% → 80,0%) y alcanza el 100% de cumplimiento en modo zero-think, a costa de una caída en Pass@1 de Python (87,5% → 75,0%) y en matemáticas diagnósticas (83,3% → 66,7%).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE 3-pass looped transformer (`inkling2_loop`), multimodal (image-text-to-text) |
| Parámetros totales | 26.388.641.280 (26,4B) |
| Parámetros activos | 3,4B únicos activos / 5,4B efectivos activos (8 de 128 expertos) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 / F32 (pesos publicados); QLoRA 4 bits usada solo en entrenamiento |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (11 shards, ~52,8 GB) |

## Arquitectura y entrenamiento

Kea 1.1 hereda la arquitectura `inkling2_loop` del modelo base Inkling 2 Mini: un transformer con bucles de tres pasadas y mezcla de expertos con 8 de 128 expertos activos por token, lo que da 3,4B parámetros únicos activos y 5,4B efectivos. Incluye una torre de visión que habilita el pipeline image-text-to-text, un vocabulario de 200K tokens y una plantilla de chat con etiquetas específicas para invocación de herramientas (`<|content_invoke_tool_json|>`, `<|message_tool|>`) y control de esfuerzo de razonamiento.

El post-entrenamiento se realizó con QLoRA de 4 bits (r=8, lora_alpha=16, lr=8e-5, 1 época, 600 pasos, max_seq_length=2048) sobre 2.400 filas curadas de 2025–2026 que cubren instruction following, salidas estructuradas, tool calling agéntico, código, matemáticas e identidad. Los datasets de referencia son openbmb/UltraData-SFT-2605, HuggingFaceTB/smoltalk2, nvidia/Nemotron-Instruction-Following-Chat-v1, nvidia/Nemotron-SFT-Agentic-v4 y nvidia/OpenCodeInstruct. La fusión final emplea WiSE-FT con scale=0.8 sobre el checkpoint-600, integrando los pesos LoRA en los pesos base de 16 bits mediante el merger dedicado de Unsloth para Inkling 2, sin doble desquantización NF4 y preservando los controladores del looped-transformer, el vocabulario de 200K, la plantilla de chat y la torre de visión.

## Capacidades

- Generación de texto y razonamiento con esfuerzo configurable mediante `reasoning_effort` ("none", "low", "medium", "high") y escalado monotónico del pensamiento.
- Cumplimiento estricto de esquemas JSON y enums, sin fences de markdown ni prosa infiltrada en modo `reasoning_effort="none"`.
- Tool calling nativo mediante `<|content_invoke_tool_json|>`, con síntesis multi-turno de resultados de herramientas.
- Capacidades agénticas y razonamiento multi-paso.
- Generación de código (Python verificado en la evaluación interna).
- Matemáticas y resolución de problemas cuantitativos.
- Visión multimodal (entrada image-text-to-text).
- Control de identidad y de system prompt.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Generación de salidas estructuradas en producción: el modelo puede emitir JSON válido contra un esquema estricto con `reasoning_effort="none"` y `temperature=0.0`, lo que lo hace adecuado para pipelines que parsean respuestas automáticamente sin necesidad de post-procesado ni limpieza de fences.
- Agentes con tool calling: su precisión nativa del 100% en invocación de herramientas y síntesis de resultados multi-turno permite integrarlo en orquestadores de agentes que encadenan llamadas a APIs externas.
- Enrutamiento y clasificación con formato fijo: la adherencia a enums y esquemas lo hace útil para tareas de extracción de entidades o clasificación donde la salida debe encajar en un contrato de datos predefinido.
- Asistencia de código en IDE o CI/CD: genera funciones Python (verificado con Pass@1 del 75,0%) y puede integrarse en pipelines de revisión o generación de tests, aunque con cautela por la caída frente al base.
- Procesamiento de documentos con imagen: al conservar la torre de visión, puede extraer información de capturas, formularios o diagramas y devolverla en JSON estructurado.
- Control de identidad en asistentes desplegados: el 100% de cumplimiento en identidad y system prompt permite fijar la persona y las restricciones del asistente de forma fiable en entornos de atención al cliente.
- Razonamiento con coste controlado: el modo `reasoning_effort="none"` elimina el gasto de tokens de pensamiento en tareas deterministas, mientras que "low"/"medium"/"high" permiten escalar el razonamiento cuando la tarea lo requiere.

## Benchmarks y rendimiento

Evaluación interna de 39 comprobaciones programáticas sobre prompts held-out (max_seq_length=2048; temp=0.0 en código, JSON, restricciones, tool calling e identidad; temp=1.0 con semillas emparejadas en calibración de esfuerzo y matemáticas diagnósticas).

| Variante | Python Pass@1 | JSON estricto | Restricciones (IF) | Zero-Think (`none`) | Esfuerzo monotónico | Matemáticas (diag) | Tool calling | Identidad / SysPrompt | Compuesto |
|---|---|---|---|---|---|---|---|---|---|
| Base Inkling 2 Mini | 87,5% | 40,0% | 100,0% | 0,0% | Sí | 83,3% | 100,0% | 20,0% | 69,88 |
| Kea 1.1 (ckpt-600, scale=1.0) | 37,5% | 80,0% | 83,3% | 100,0% | Sí | 83,3% | 100,0% | 100,0% | 78,03 |
| **Kea 1.1 (ckpt-600, scale=0.8) (publicado)** | **75,0%** | **80,0%** | **66,7%** | **100,0%** | **Sí** | **66,7%** | **100,0%** | **100,0%** | **84,09** |
| Kea 1.1 (ckpt-300, scale=1.0) | 25,0% | 80,0% | 66,7% | 100,0% | Sí | 50,0% | 100,0% | 100,0% | 71,59 |

Deltas del modelo publicado frente al base: compuesto +14,21 puntos, JSON estricto +40,0%, zero-think +100,0%, identidad/system prompt +80,0%, tool calling +0,0%, Python Pass@1 −12,5%, matemáticas diagnósticas −16,6%, restricciones IF −33,3%. Se trata de una suite interna de 39 prompts, no de un benchmark industrial a gran escala.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 52,8 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda un mínimo de 64 GB de VRAM.
- En F32 los pesos ocuparían el doble (~105 GB), por lo que no es práctico para despliegue estándar.
- GPU recomendadas: H100 80 GB (una unidad suficiente en BF16), A100 80 GB, o múltiples A100 40 GB con tensor parallelism. No cabe en una RTX 4090 de 24 GB en BF16.
- Cuantización a 4 bits (GGUF/AWQ/GPTQ) no está publicada en el repo; sería necesaria para intentar caber en GPU de consumo, pero no hay datos de calidad disponibles para esas cuantizaciones.
- Opciones de despliegue: transformers >= 5.24.0 con soporte nativo de `inkling2_loop` (vía `AutoModelForImageTextToText` y `AutoProcessor`); no se documentan recetas para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Kea 1.1 (myjellylabs) | 26,4B | 3,4B únicos / 5,4B efectivos | no disponible | Apache-2.0 | Finetune de Inkling 2 Mini; JSON estricto 80%, zero-think 100% |
| Inkling 2 Mini (Thinking Machines Lab) | 26,4B | 3,4B únicos / 5,4B efectivos | no disponible | Apache-2.0 | Modelo base; JSON estricto 40%, zero-think 0%, Python Pass@1 87,5% |
| Alternativas de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de comparación en la información proporcionada |

La única comparación con datos verificables es contra el modelo base. No se dispone de información sobre otros modelos de la misma categoría (MoE multimodales de ~26B) en la documentación proporcionada.

## Limitaciones y advertencias

- La evaluación es una suite interna de 39 prompts, no un benchmark industrial; los porcentajes no son directamente comparables con MMLU, HumanEval o GSM8K.
- Regresión en código: Python Pass@1 cae del 87,5% (base) al 75,0% (publicado), y en el checkpoint con scale=1.0 llegó a caer al 37,5%.
- Regresión en matemáticas diagnósticas: del 83,3% al 66,7%.
- Regresión en restricciones de instruction following: del 100,0% al 66,7%.
- Solo declara inglés como idioma soportado; el rendimiento en otros idiomas no está documentado.
- Longitud de contexto no disponible en la información proporcionada.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base también debe cumplir su propia licencia (Apache-2.0).
- Requiere transformers >= 5.24.0 con soporte nativo de `inkling2_loop`; versiones anteriores no cargarán el modelo.
- El modo `reasoning_effort="none"` debe combinarse con `temperature=0.0` para tareas deterministas; en tareas de razonamiento se recomienda `temperature=1.0`, `top_p=1.0`, `top_k=0`.
- El modelo tiene solo 30 descargas y 0 likes en Hugging Face en el momento de la ficha; madurez de la comunidad muy baja.
- No hay cuantizaciones publicadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/myjellylabs/Kea-1.1
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset openbmb/UltraData-SFT-2605: https://huggingface.co/datasets/openbmb/UltraData-SFT-2605
- Dataset HuggingFaceTB/smoltalk2: https://huggingface.co/datasets/HuggingFaceTB/smoltalk2
- Dataset nvidia/Nemotron-Instruction-Following-Chat-v1: https://huggingface.co/datasets/nvidia/Nemotron-Instruction-Following-Chat-v1
- Dataset nvidia/Nemotron-SFT-Agentic-v4: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Agentic-v4
- Dataset nvidia/OpenCodeInstruct: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
