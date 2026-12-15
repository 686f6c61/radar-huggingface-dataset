# alphaedge-ai/gemma-3-270m-it-sun-32768

## Resumen

`alphaedge-ai/gemma-3-270m-it-sun-32768` es una version recortada (trimmed) de `google/gemma-3-270m-it`, especializada en el idioma sundanés (`su`). El autor, `alphaedge-ai`, aplica la tecnica de trimming de vocabulario documentada por Hugging Face para reducir el vocabulario del modelo original de 262.144 tokens a 32.768 tokens, lo que se traduce en una reduccion del 87,50% en el tamano del vocabulario y del 54,76% en el numero total de parametros (de 268.098.176 a 121.297.536).

El modelo conserva la arquitectura `gemma3_text` de la familia Gemma 3 de Google y esta orientado a generacion de texto conversacional en sundanés. Su interes practico radica en el reducido footprint de memoria (repositorio de 0,2 GB), lo que permite desplegarlo en entornos con recursos muy limitados. La contrapartida es que el recorte de vocabulario elimina tokens poco frecuentes en sundanés, por lo que el rendimiento en otros idiomas puede degradarse notablemente.

La ficha se basa en la informacion disponible en el Hub y en la model card del autor; los datos no publicados se indican explicitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma3_text (transformer decoder-only, derivada de Gemma 3) |
| Parametros totales | 121.297.536 (metadatos del Hub); modelo original: 268.098.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no detalla cuantizaciones publicadas) |
| Idiomas soportados | sundanés (`su`) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |
| Tamano del vocabulario | 32.768 tokens (original: 262.144; reduccion del 87,50%) |
| Tamano del repositorio | 0,2 GB |
| Libreria | transformers |
| Pipeline | text-generation |
| Modelo base | google/gemma-3-270m-it (relacion: quantized) |
| Dataset de minado | lbourdois/fineweb-2-trimming (102.316 textos) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `gemma3_text` del modelo base `google/gemma-3-270m-it`, un transformer decoder-only de la familia Gemma 3 presentada en el informe tecnico arXiv:2503.19786. El proceso de trimming consiste en reducir el vocabulario del tokenizador y recortar las matrices de embedding y de proyeccion de salida a las filas correspondientes a los tokens conservados. En este caso, el vocabulario pasa de 262.144 a 32.768 tokens, lo que explica la reduccion del 54,76% en parametros totales.

La seleccion de tokens se realizo mediante minado sobre 102.316 textos del dataset `lbourdois/fineweb-2-trimming`, orientado al sundanés. No se dispone de informacion sobre el numero total de tokens de entrenamiento del modelo base, la composicion completa del dataset original, ni si hubo fases de RLHF o DPO; estos datos figuran como no disponibles. Tampoco se documentan innovaciones tecnicas adicionales mas alla del propio procedimiento de trimming descrito en el blog de Hugging Face.

## Capacidades

- Generacion de texto conversacional en sundanés, con plantilla de chat (`apply_chat_template`).
- Razonamiento basico y respuesta a instrucciones heredadas del ajuste instructivo del modelo base.
- Generacion de codigo y matematicas: capacidad heredada del modelo base, aunque no hay evaluacion especifica tras el trimming.
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al sundanés; el autor advierte que el rendimiento en otros idiomas puede degradarse porque se eliminaron tokens poco frecuentes en el idioma objetivo.
- Capacidades especiales (modo thinking, vision, audio): no disponibles; el modelo es text-only.

## Casos de uso

- Procesamiento de texto en sundanés en dispositivos con recursos limitados: el modelo ocupa 0,2 GB en el repositorio y 121 millones de parametros, por lo que puede ejecutarse en CPU o en GPUs de gama baja para tareas de generacion de texto y resumen de documentos en sundanés.
- Chatbots de atencion al cliente en sundanés: el modelo soporta la plantilla de chat conversacional y puede gestionar conversaciones multi-turno, aunque la longitud de contexto no esta documentada y conviene validarla antes de producción.
- Normalizacion y clasificacion de texto sundanés: con un footprint minimo, es adecuado para pipelines de etiquetado, extraccion de entidades o generacion de respuestas cortas en entornos embebidos.
- Prototipado rapido de aplicaciones NLP en sundanés: permite iterar en local sin infraestructura GPU dedicada, reduciendo el coste de experimentacion frente al modelo base completo.
- Educacion y divulgacion en sundanés: generacion de explicaciones y material didactico en el idioma, con la advertencia de revisar las salidas por riesgo de alucinacion.
- Fine-tuning ligero en sundanés: al tener menos parametros y un vocabulario reducido, el coste de adaptacion con LoRA o tecnicas similares es menor que el del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni evaluaciones especificas para sundanés, y no se han encontrado mediciones comparativas frente al modelo base en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: con 121 millones de parametros, el modelo en precision completa (fp32) requiere aproximadamente 0,5 GB; en fp16/bf16, alrededor de 0,25 GB; en cuantizacion de 8 bits, unos 0,13 GB. Estas cifras son estimaciones a partir del numero de parametros, no datos publicados por el autor.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con al menos 1 GB de VRAM, y en CPU con memoria RAM suficiente.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`). No se documenta soporte de llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-270m-it-sun-32768 | 121.297.536 | 32.768 | no disponible | gemma | Hugging Face |
| google/gemma-3-270m-it | 268.098.176 | 262.144 | no disponible | gemma | Hugging Face |
| Otros modelos trimmed de Gemma 3 270M | no disponible | no disponible | no disponible | gemma | Hugging Face |

La comparativa principal es frente al modelo base `google/gemma-3-270m-it`: el modelo recortado reduce parametros y vocabulario a cambio de especializarse en sundanés, con la advertencia de que el rendimiento en otros idiomas puede degradarse. No se dispone de datos de benchmarks que permitan comparar el rendimiento efectivo entre ambos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Gemma 3, hereda los sesgos del modelo base.
- Riesgo de alucinacion: presente, como en cualquier modelo de 121 millones de parametros; no hay evaluaciones de fidelidad publicadas.
- Limitaciones de idioma: el recorte de vocabulario elimina tokens poco frecuentes en sundanés, por lo que el rendimiento en otros idiomas puede degradarse significativamente, segun advierte el propio autor.
- Limitaciones de contexto: la longitud de contexto no esta documentada; conviene verificarla experimentalmente antes de usarla en producción.
- Restricciones de licencia: el uso se rige por los Gemma Terms of Use; el modelo no esta afiliado ni respaldado por Google.
- Caveats para producción: el modelo tiene solo 38 descargas y 0 likes en el Hub, lo que sugiere una validacion comunitaria limitada; se recomienda evaluar en el caso de uso concreto antes de desplegarlo. No hay informacion sobre cuantizaciones publicadas ni sobre soporte en motores de inferencia distintos de transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-270m-it-sun-32768
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de introduccion a trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Informe tecnico de Gemma 3: https://arxiv.org/abs/2503.19786
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
