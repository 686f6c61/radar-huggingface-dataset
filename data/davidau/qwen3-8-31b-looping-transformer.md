# DavidAU/Qwen3.8-31B-Looping-Transformer

## Resumen

Qwen3.8-31B-Looping-Transformer es un fine-tune experimental publicado por DavidAU sobre el modelo base Qwen/Qwen3.8-27B. Su particularidad es una expansión manual de la arquitectura hasta los 30.825.577.520 parámetros (unos 30,8 mil millones, de ahí el nombre comercial "31B") mediante la inserción de secciones adicionales de cómputo en puntos concretos de la red, lo que el autor denomina "looping transformer": la idea es crear zonas donde el modelo pueda "re-pensar" y profundizar en planes y detalles críticos antes de generar la respuesta final.

El modelo se distribuye como un fine-tune multietapa con un tune muy ligero para corregir los defectos introducidos por la manipulación estructural, y se ofrece en dos ramas: una base y otra "abliterated/heretic/uncensored" (sin rechazos de contenido). Incorpora además un sistema propietario de instrucciones y modos de razonamiento (27 modos de razonamiento, 27 modos instruct, 15 "AI Constructs" y 5 "Super AI Constructs") que se activan escribiendo `help` en el chat.

Es relevante ahora por dos motivos: primero, porque explora una vía poco habitual (modificar el grafo del transformer en lugar de solo reentrenar) para mejorar el razonamiento sin disparar el coste de inferencia de forma lineal; segundo, porque su pipeline declarado es `image-text-to-text` sobre una familia Qwen3.8, lo que sugiere capacidades multimodales heredadas del base. El autor advierte explícitamente que es un prototipo "funcional pero experimental" y recomienda probarlo con cuidado antes de llevarlo a producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.8) con expansión estructural "looping transformer" (secciones insertadas para re-cómputo); pipeline declarado image-text-to-text |
| Parámetros totales | 30.825.577.520 (≈30,8B) |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 256k máximo según el autor; mínimo recomendado 32k, óptimo 64k–128k |
| Tipos de cuantización | GGUF (quants publicados en el árbol del modelo, p. ej. Q4KS mencionado); pesos base en bfloat16 |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi (16 idiomas declarados en la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 61,7 GB); GGUF para los quants |

## Arquitectura y entrenamiento

La base es un transformer denso de la familia Qwen3.8 (27B en origen). El autor expande manualmente el modelo hasta ~30,8B parámetros insertando secciones adicionales en ubicaciones específicas de la red para que el modelo pueda "ponderar" y "re-ponderar" información, generando planes más detallados y respuestas más profundas. Según las notas de desarrollo, el efecto observado en pruebas es un razonamiento más profundo y respuestas más verbosas, aunque con glitches menores en la versión sin entrenar (repetición de palabras, salidas complejas que requieren "continuar").

El entrenamiento es deliberadamente muy ligero ("very light tune") y multietapa: la etapa 1 corrige los defectos causados por la manipulación estructural manteniendo la funcionalidad, e incluye una variante "abliterated" (eliminación de la dirección de rechazo) sobre la rama heretic/uncensored. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO. El autor menciona técnicas propias como "Cold Fusion", "GAIN Training" y "Multi-stage tuning", y el uso de Unsloth en el pipeline, aunque sin detallar su funcionamiento.

## Capacidades

- Generación de texto y razonamiento profundo, con modo "thinking" y 27 modos de razonamiento preconfigurados (incluidos 9 modos "Xhigh reasoning").
- 27 modos instruct y un sistema de "AI Constructs" (15 generales + 5 "Super AI Constructs": Brainstorm, Brainstorm Business, Universal Teacher, Agent y Coder) activables escribiendo `help` en el chat.
- Generación de código y tareas de programación a través del construct "Coder".
- Capacidades multimodales heredadas: el pipeline declarado es image-text-to-text (entrada de imagen y texto), aunque el autor no detalla el alcance exacto de la visión en la información disponible.
- Escritura creativa, ficción, roleplaying y todos los géneros literarios, con énfasis explícito en la rama uncensored.
- Soporte multilingüe en 16 idiomas (árabe, chino, inglés, francés, alemán, hindi, indonesio, italiano, japonés, coreano, polaco, portugués, ruso, español, tailandés y vietnamita).
- Comportamiento sin rechazos (abliterated/uncensored) en la rama heretic.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible, aunque el construct "Agent" y los ajustes recomendados para tools/agents (temp 0,6–0,7) apuntan a uso agéntico.

## Casos de uso

- Razonamiento multi-paso y planificación: las secciones "looping" permiten al modelo re-ponderar planes complejos antes de responder, lo que encaja en tareas de descomposición de problemas y generación de planes detallados con contexto de 64k–128k tokens.
- Generación de código en producción: el construct "Coder" y los 27 modos instruct permiten adaptar el estilo de salida a pipelines de CI/CD, revisión de código o generación de tests, con temperatura recomendada de 0,6–0,7 para uso con herramientas.
- Agentes autónomos: el construct "Agent" y la ventana de hasta 256k tokens facilitan conversaciones multi-turno con historial largo y llamadas a herramientas en flujos de automatización.
- Escritura creativa y ficción: la rama uncensored y los modos de escritura por géneros están pensados para generación de relatos, novelas y roleplaying sin filtros de contenido, con respuestas más detalladas gracias a la expansión estructural.
- Asistencia educativa: el construct "Universal Teacher" permite configurar el modelo como tutor que explica conceptos con distintos niveles de profundidad, apoyándose en los modos de razonamiento para adaptar la explicación.
- Brainstorming de negocio: el construct "Brainstorm Business" está orientado a generar ideas, análisis y propuestas en contextos empresariales, con el modo de razonamiento profundo para evaluar alternativas.
- Investigación sobre arquitecturas: al ser un prototipo abierto (Apache 2.0) con pesos safetensors, sirve como banco de pruebas para estudiar el efecto de insertar secciones de re-cómputo en transformers densos.
- Procesamiento multimodal: al declarar pipeline image-text-to-text, puede emplearse en tareas de descripción de imágenes o razonamiento sobre documentos con figuras, aunque el alcance real debe validarse.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor menciona que está "benching changes" y que las pruebas iniciales muestran efectos positivos (ejemplos más profundos, respuestas más útiles en contexto, mayor verbosidad), pero no aporta cifras de MMLU, HumanEval, GSM8K ni comparativas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: ~61,7 GB solo para pesos (30,8B × 2 bytes), más overhead de KV cache; requiere GPUs de 80 GB (A100, H100) o multi-GPU.
- Cuantización Q8: ~31 GB, cabe en una RTX 5090 (32 GB) o A100 40 GB con contexto moderado.
- Cuantización Q4 (p. ej. Q4KS): ~16–18 GB, cabe en RTX 4090 (24 GB) y en GPUs consumer de 16 GB con contexto reducido; el autor confirma que algunos prompts funcionan "perfectamente incluso en Q4KS".
- Contexto: a 64k–128k tokens el KV cache crece de forma significativa; para contexto completo de 256k se recomienda hardware de datacenter con memoria abundante.
- Opciones de despliegue: transformers (librería declarada), llama.cpp/Ollama/LM Studio para GGUF, y potencialmente vLLM/TGI si la arquitectura modificada es compatible (no confirmado).
- Ajustes recomendados por el autor: temp 1 (0,6–0,7 para tools/agents), top_k 64, top_p 0,95, min_p 0,05, repetition penalty desactivada.
- Latencia y throughput: no disponibles; la expansión estructural añade cómputo extra por token, por lo que se espera un throughput inferior al del Qwen3.8-27B base, aunque no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.8-31B-Looping-Transformer | 30,8B | 256k | Apache 2.0 | Expansión estructural experimental, rama uncensored, 27 modos de razonamiento |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible en la información | Apache 2.0 (según base) | Modelo original sin modificar; referencia directa de comparación |
| Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x | 27B | no disponible | Apache 2.0 | Otro fine-tune del mismo autor con sistema Turbo Brilliance y 21 constructs AGI |
| Qwen4-35B-A3B-Turbo-Brilliance-V2.0 | 35B totales (A3B, MoE) | no disponible | no disponible | Alternativa MoE del mismo autor, con solo ~3B activos |

La comparación numérica de rendimiento entre estos modelos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo explícitamente experimental: el autor advierte de glitches menores (repetición de palabras, salidas complejas que requieren "continuar") incluso tras el tune ligero; probar a fondo antes de producción.
- La rama abliterated/uncensored elimina los rechazos de contenido, lo que implica riesgos de generar material inapropiado, dañino o no alineado con políticas de uso; no apta para aplicaciones dirigidas al público general sin filtros adicionales.
- Sesgos: al derivar de Qwen3.8 y entrenarse con tune ligero, hereda los sesgos del base y no se documenta ningún proceso de mitigación específico.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; la mayor verbosidad y profundidad de razonamiento puede aumentar la confianza en respuestas incorrectas.
- La arquitectura modificada ("looping") puede no ser compatible con todos los frameworks de inferencia y herramientas de cuantización estándar; verificar compatibilidad con vLLM, TGI o llama.cpp antes de desplegar.
- El pipeline declarado image-text-to-text no está detallado en la model card; las capacidades de visión deben validarse empíricamente.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías y recomienda leer las notas del proyecto antes de usar.
- El sistema de constructs y modos se activa con comandos de chat (`help`), lo que añade complejidad operativa y puede no ser adecuado para APIs programáticas sin adaptación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DavidAU/Qwen3.8-31B-Looping-Transformer
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Documentación de uso y Turbo Brilliance 50X V2: https://huggingface.co/DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO-GGUF
- Proyecto Qwen3.8-27B-Ultimate: https://huggingface.co/DavidAU/Qwen3.8-27B-Ultimate
- Perfil del autor: https://huggingface.co/DavidAU
- Colecciones del autor: https://huggingface.co/DavidAU/collections
- FAQs y soporte: https://huggingface.co/DavidAU/support
- Colección Turbo Brilliance AI Constructs: https://huggingface.co/collections/DavidAU/turbo-brilliance-ai-constructs-50x-reasoning-instruct
