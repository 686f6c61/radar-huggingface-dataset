# fengpeisheng1/Qwen3.8-9B-Distill-SLERP-F451-Pro-Writer-Uncensored-HighIQ

## Resumen

Qwen3.8-9B-Distill-SLERP-F451-Pro-Writer-Uncensored-HighIQ es un modelo de 9,41 mil millones de parámetros obtenido mediante fusión SLERP con mergekit de dos finetunes de Qwen3.5-9B: un especialista en escritura creativa y novelas en chino sin censura (`nuofang/Qwen3.8-9B-Distill-SLERP-F451-Pro-Writer-Uncensored`) y un modelo instruct destilado de Claude 4.6 con baja tasa de rechazos (`DavidAU/Qwen3.5-9B-Claude-4.6-HighIQ-INSTRUCT-HERETIC-UNCENSORED`). Lo publica el usuario `fengpeisheng1` con licencia Apache-2.0.

El objetivo declarado es combinar el "cerebro" instructivo del segundo con la "pluma" narrativa del primero, manteniendo una ventana de contexto nativa de 262.144 tokens. Está orientado a ficción de formato largo, roleplay multi-turno y contenido para adultos, en chino como idioma principal y en inglés como secundario. Su relevancia práctica es que un modelo denso de 9B con atención híbrida (24 capas de atención lineal y 8 de atención completa) puede ejecutarse en una única GPU de consumo cuantizado a 4 bits en torno a 5,6 GB.

La ficha se basa únicamente en los metadatos del Hub y en la model card del autor; no hay documentación adicional ni resultados de evaluación publicados por el autor de esta fusión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido (Qwen3.5-9B): 32 capas, 24 de atención lineal y 8 de atención completa; incluye torre visual (`model.visual.blocks`, 27 bloques) |
| Parametros totales | 9.409.813.744 (9,41 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (según la configuración de Qwen3.5-9B citada en la model card) |
| Tipos de cuantizacion | GGUF Q4_K_M (5,63 GB) publicado por el autor; la model card menciona además ejecución en 4 bits (~5,6 GB) y BF16 (~18,8 GB) |
| Idiomas soportados | Chino (principal) e inglés; los metadatos del Hub no declaran lista de idiomas |
| Licencia | Apache-2.0 (heredada de Qwen3.5-9B y de los modelos padre) |
| Formato de pesos | safetensors (transformers); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo es el resultado de una fusión SLERP (interpolación esférica) por capas mediante mergekit, no de un entrenamiento adicional. Los dos progenitores son finetunes de Qwen3.5-9B: el primero aporta una línea de escritura en chino con contenido NSFW y roleplay; el segundo es un finetune de Unsloth sobre un conjunto de destilación de Claude 4.6, con decensurado de tipo Heretic/abliterated. La model card del segundo progenitor reporta KL 0.0793 y 6/100 rechazos, datos que corresponden al padre y no a esta fusión.

La receta aplica un factor `t` variable con la profundidad: en `self_attn` va de 0,0 en la capa 0 a 0,4 en la capa 31 (más peso del progenitor HighIQ en capas superficiales), mientras que en `mlp` va de 0,4 a 0,0 (más peso del escritor en capas profundas). El resto de módulos usa `t = 0,3`. La misma programación se aplica a los 27 bloques de la torre visual. El resultado se guarda en BF16.

La arquitectura subyacente de Qwen3.5-9B combina atención lineal y atención completa en un mismo stack de 32 capas, lo que reduce el coste de memoria y cómputo a 256K de contexto frente a un transformer de atención completa equivalente. No se documentan en la información disponible detalles sobre datos de entrenamiento, número de tokens, RLHF o DPO de los progenitores.

## Capacidades

- Generación de texto en chino e inglés, con orientación a ficción de formato largo y capítulos de novela web.
- Escritura creativa: escenas, diálogo, descripción y continuidad narrativa en ventanas de contexto muy largas.
- Roleplay multi-turno con fichas de personaje y sesiones extensas sin trocear el contexto.
- Contenido para adultos (NSFW) y tramas oscuras o violentas: ambos progenitores están decensurados, por lo que la tasa de rechazo esperada es baja.
- Razonamiento e instrucciones generales, heredados del progenitor HighIQ destilado de Claude 4.6.
- Capacidad de imagen a texto: los metadatos y la receta de fusión incluyen la torre visual (`model.visual.blocks`), aunque la model card no detalla el uso práctico de visión.
- No se documenta soporte explícito de tool calling, function calling ni de modo de razonamiento con etiquetas think en la información disponible.

## Casos de uso

- Escritura de novelas web en chino por capítulos: la ventana de 262.144 tokens permite mantener arcos argumentales completos, fichas de personajes y capítulos previos en el mismo prompt, evitando resúmenes que degradan la coherencia.
- Roleplay multi-turno con personajes: el modelo está ajustado para mantener voz y estilo de personaje durante sesiones largas, y su decensurado evita rechazos en tramas románticas o explícitas.
- Ficción para adultos: generación de narrativa NSFW sin las negativas de modelos instruct convencionales, con licencia Apache-2.0 que no restringe el uso comercial del peso.
- Asistente de guion y diálogo: generación de escenas y diálogos para guiones o videojuegos narrativos, aprovechando la mezcla de estilo del progenitor escritor y la adherencia a instrucciones del progenitor HighIQ.
- Continuación y reescritura de textos largos: reescritura de capítulos manteniendo el estilo del autor original, con contexto suficiente para incluir varios capítulos de referencia.
- Despliegue en hardware de consumo: la versión Q4_K_M de 5,63 GB permite servir el modelo en una RTX 4090, una RTX 3090 o un Mac con Apple Silicon, con llama.cpp u Ollama, para prototipos de escritura asistida.
- Generación bilingüe chino-inglés: traducción creativa o adaptación de ficción entre ambos idiomas, aunque el chino es el idioma principal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni evaluaciones de escritura o de tasa de rechazo para esta fusión concreta; los únicos datos numéricos citados (KL 0.0793 y 6/100 rechazos) pertenecen al progenitor `DavidAU/Qwen3.5-9B-Claude-4.6-HighIQ-INSTRUCT-HERETIC-UNCENSORED`.

## Requisitos de hardware

- VRAM en BF16: aproximadamente 18,8 GB de pesos, más overhead de contexto; requiere GPU de 24 GB o más (RTX 4090, A6000, L40S, A100 40 GB, H100).
- VRAM en Q4_K_M: 5,63 GB de pesos; con overhead de contexto y KV cache cabe en GPU de 8-12 GB para ventanas moderadas.
- GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 y similares con cuantización 4 bits; en Apple Silicon con memoria unificada de 16 GB o más.
- Despliegue: transformers (formato safetensors), llama.cpp y Ollama con el GGUF Q4_K_M; vLLM y TGI no están confirmados para esta arquitectura híbrida en la información disponible.
- Latencia y throughput: no disponibles. La atención lineal en 24 de las 32 capas debería reducir el coste a contextos largos frente a atención completa, pero no hay mediciones publicadas.
- Contexto largo: 262.144 tokens nativos, aunque la KV cache a esa longitud exige memoria adicional considerable y probablemente cuantización de caché o hardware de gama alta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este modelo (SLERP de dos finetunes de Qwen3.5-9B) | 9,41 B | 262.144 | Apache-2.0 | Fusión decensurada orientada a escritura en chino e inglés; GGUF Q4_K_M disponible |
| nuofang/Qwen3.8-9B-Distill-SLERP-F451-Pro-Writer-Uncensored | ~9 B | 262.144 (heredado de Qwen3.5-9B) | Apache-2.0 | Progenitor A; especialista en escritura y NSFW en chino; GGUF con IQ4_XS a Q8_0 y mmproj |
| DavidAU/Qwen3.5-9B-Claude-4.6-HighIQ-INSTRUCT-HERETIC-UNCENSORED | ~9 B | 262.144 (heredado de Qwen3.5-9B) | Apache-2.0 | Progenitor B; instruct destilado de Claude 4.6, decensurado, con plantilla Jinja instruct |
| petruhonk/Qwen3.8-9B-Distill-uncensored-heretic | ~9 B | 262.144 (heredado de Qwen3.5-9B) | Apache-2.0 | Abuelo del progenitor A; destilación general de razonamiento, código y function calling |

No se dispone de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Contenido NSFW y decensurado: el modelo está diseñado para no rechazar prompts explícitos o violentos; no es apto para entornos infantiles ni para productos sin moderación de salida.
- Riesgo de alucinación: es un modelo de 9B sin datos de evaluación publicados; no hay evidencia de rendimiento en tareas factuales o de razonamiento verificable.
- Idiomas: el chino es el idioma principal; el inglés está soportado, pero no hay garantías de calidad en otros idiomas.
- Contexto largo: los 262.144 tokens son el máximo de la configuración de Qwen3.5-9B; la calidad efectiva a esa longitud no está medida y la memoria de la KV cache puede ser limitante.
- Licencia: Apache-2.0 permite uso comercial, pero el contenido generado puede estar sujeto a normativa local sobre material para adultos; la responsabilidad recae en quien despliega.
- Fusión no validada: no hay benchmarks ni evaluación de tasa de rechazo de esta fusión concreta; los datos de los progenitores no garantizan el comportamiento del híbrido.
- Capacidad visual: la torre visual está presente en los pesos, pero la model card no documenta su uso ni su calidad; no debe asumirse soporte de visión fiable.
- Repositorio con pocas descargas (80) y un único like en el momento de la consulta: no hay validación comunitaria significativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fengpeisheng1/Qwen3.8-9B-Distill-SLERP-F451-Pro-Writer-Uncensored-HighIQ
- GGUF Q4_K_M: https://huggingface.co/fengpeisheng1/Qwen3.8-9B-Distill-SLERP-F451-Pro-Writer-Uncensored-HighIQ-Q4_K_M-GGUF
- Progenitor A: https://huggingface.co/nuofang/Qwen3.8-9B-Distill-SLERP-F451-Pro-Writer-Uncensored
- Progenitor A (GGUF): https://huggingface.co/nuofang/Qwen3.8-9B-Distill-SLERP-F451-Pro-Writer-Uncensored-GGUF
- Progenitor B: https://huggingface.co/DavidAU/Qwen3.5-9B-Claude-4.6-HighIQ-INSTRUCT-HERETIC-UNCENSORED
- Abuelo del progenitor A: https://huggingface.co/petruhonk/Qwen3.8-9B-Distill-uncensored-heretic
- mergekit: https://github.com/arcee-ai/mergekit
