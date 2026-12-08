# ImAXISOG/iris-gemma-4-e2b-it-gguf

## Resumen

Iris Gemma 4 E2B (GGUF) es un ajuste fino mediante LoRA de google/gemma-4-E2B-it, desarrollado por ImAXISOG para la aplicación Iris, una herramienta de escritura y corrección gramatical que se ejecuta en el dispositivo. El modelo está especializado en dos tareas concretas: "Fix", que corrige ortografía, gramática, mayúsculas y puntuación sin alterar el estilo ni el registro del usuario, y "Tones", que reescribe un mensaje en tono profesional, amable, más corto, más claro o divertido. Con 4.628.569.635 parámetros totales, se distribuye en formato GGUF cuantizado Q4_K_M con un tamaño de 2,81 GB, lo que lo hace apto para equipos de consumo.

El modelo lee inglés, hindi (devanagari) y hinglish (hindi escrito con caracteres latinos), pero siempre responde en inglés. Está pensado para inferencia local mediante llama.cpp y se integra en la aplicación Iris como modelo "Lighter". Según la model card, ha sido reemplazado en Iris 0.7.0 por el modelo Fast (Qwen 3.5 2B), que iguala su rendimiento en inglés con menos de la mitad del tamaño de descarga y aproximadamente 1,4 veces más velocidad en Windows 11, aunque este repositorio se mantiene disponible para usuarios existentes y para uso directo.

La relevancia de esta ficha radica en que documenta un caso de ajuste fino muy especializado sobre un modelo base pequeño de Google, orientado a corrección y reescritura de texto en local, con licencia Apache 2.0 modificada y métricas de evaluación propias del autor (no verificadas de forma independiente).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base google/gemma-4-E2B-it), ajuste fino con LoRA |
| Parámetros totales | 4.628.569.635 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF Q4_K_M, con tabla de palabras por capa (`per_layer_token_embd`) en Q4_K; existe variante MLX |
| Idiomas soportados | en, hi (entrada también en hinglish; salida siempre en inglés) |
| Licencia | Apache 2.0 (versión modificada de la licencia Gemma 4) |
| Formato de pesos | GGUF (2,81 GB); variante MLX de 3,72 GB en repo separado |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, un transformer de aproximadamente 4.628 millones de parámetros, y se ajusta mediante LoRA para dos tareas de escritura: corrección ("Fix") y reescritura con tono ("Tones"). La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación destacable es la inclusión de una tabla de palabras por capa (`per_layer_token_embd`) cuantizada en Q4_K dentro del GGUF, lo que sugiere una adaptación específica del tokenizador o de los embeddings para el flujo de trabajo del modelo. No se documentan innovaciones como decodificación especulativa ni atención lineal.

El ajuste está orientado a preservar la voz del usuario en la tarea Fix: las palabras, formas abreviadas, jerga y registro casual se mantienen tal cual, y un mensaje sin errores se devuelve sin cambios. En la tarea Tones, el modelo reescribe conservando todos los puntos, quién hace qué y las preguntas como preguntas. El modelo base es de Google; el ajuste fino y la distribución corresponden a ImAXISOG.

## Capacidades

- Corrección de texto ("Fix"): ortografía, gramática, mayúsculas y puntuación sin alterar el contenido ni el estilo.
- Reescritura con tono ("Tones"): profesional, amable, más corto, más claro y divertido.
- Comprensión de entrada en inglés, hindi (devanagari) y hinglish, con salida siempre en inglés.
- Generación de texto conversacional (pipeline text-generation).
- Ejecución en dispositivo mediante llama.cpp y formato GGUF.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Corrección de correos electrónicos en local: el modelo corrige ortografía y puntuación sin reescribir el mensaje, por lo que el usuario mantiene su voz y solo elimina errores antes de enviar.
- Reescritura de mensajes de trabajo en tono profesional: a partir de un borrador informal, genera una versión profesional conservando todos los puntos y preguntas, útil para comunicación con clientes o superiores.
- Adaptación de mensajes para atención al cliente: la función "Friendly" permite suavizar el tono de respuestas sin perder información, adecuada para equipos que redactan respuestas en inglés.
- Acortado de textos largos: la función "Shorter" condensa mensajes manteniendo los puntos clave, útil en chats y notificaciones con límite de caracteres.
- Normalización de hinglish a inglés: el modelo acepta mensajes en hindi transliterado y los corrige o reescribe en inglés, lo que facilita la comunicación de equipos multilingües en la India.
- Integración en aplicaciones de escritura de escritorio: al ser un GGUF de 2,81 GB, puede ejecutarse en un PC con Windows de 8 GB o más mediante llama.cpp, ofreciendo corrección y tono sin conexión ni envío de datos a la nube.
- Procesamiento por lotes de borradores: la función Fix devuelve sin cambios los mensajes correctos, lo que permite filtrar grandes volúmenes de texto y revisar solo los que contienen errores.

## Benchmarks y rendimiento

Los resultados proceden del model-index de la model card del autor y no están verificados de forma independiente (`verified: false`). Se basan en el "Iris blind test", un conjunto de evaluación propio.

| Tarea | Conjunto de evaluación | Métrica | Valor |
|---|---|---|---|
| English Fix | Iris blind test, English Fix (50 borradores) | accepted (%) | 86 |
| Professional and Friendly | Iris blind test (100 respuestas) | would send (%) | 88 |
| Shorter and Clearer | Iris blind test (100 respuestas) | would send (%) | 86 |
| Funny | Iris blind test (50 respuestas) | would send (%) | 56 |
| Hindi and Hinglish, Fix (into English) | Iris blind test (82 borradores) | accepted (%) | 71 |
| Hindi and Hinglish, tones (into English) | Iris blind test (240 respuestas) | would send (%) | 47 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el GGUF Q4_K_M ocupa 2,81 GB en disco; la model card indica que el modelo E4B (superior) necesita unos 5,5 GB de memoria de trabajo, por lo que este E2B requiere bastante menos, aunque no se especifica una cifra exacta.
- GPU recomendadas: no se especifican modelos concretos; al ser un modelo pequeño cuantizado, cabe en GPUs de consumo y en CPU.
- Cabe en GPU de consumo: sí, por tamaño (2,81 GB) es apto para tarjetas con 4-8 GB de VRAM, aunque la model card no detalla modelos concretos.
- Opciones de despliegue: llama.cpp (formato GGUF); existe variante MLX para Mac (3,72 GB).
- Latencia y throughput: no disponibles de forma numérica; la model card indica que el modelo Fast (Qwen 3.5 2B) es aproximadamente 1,4 veces más rápido en Windows 11, lo que sitúa a este E2B por debajo en velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Iris Gemma 4 E2B (este) | 4.628.569.635 | no disponible | 86 % accepted en English Fix; 88 % would send en Professional and Friendly | Apache 2.0 (Gemma 4 modificada) | GGUF y MLX en Hugging Face |
| Iris Qwen 3.5 2B (Fast) | no disponible | no disponible | Iguala a E2B en inglés según el autor, con menos de la mitad de tamaño y ~1,4× más rápido en Windows 11 | no disponible en la información | GGUF y MLX en Hugging Face |
| Iris Gemma 4 E4B (Best quality) | no disponible | no disponible | Mejor calidad, especialmente en hindi y hinglish; ~5,5 GB de memoria de trabajo | no disponible en la información | GGUF y MLX en Hugging Face |
| google/gemma-4-E2B-it (base) | no disponible | no disponible | Sin ajuste específico para Fix/Tones | licencia Gemma 4 | Hugging Face |

## Limitaciones y advertencias

- Modelo especializado: solo realiza corrección y reescritura con tono; no está entrenado para otras tareas y su uso fuera de ese ámbito no está garantizado.
- Salida siempre en inglés: aunque entiende hindi y hinglish, no responde en esos idiomas.
- Rendimiento limitado en hindi y hinglish: 71 % accepted en Fix y 47 % would send en tones, muy por debajo de los resultados en inglés.
- Tono "Funny" con rendimiento bajo: 56 % would send, lo que indica que la reescritura humorística es poco fiable.
- Métricas no verificadas: los resultados proceden de un test propio del autor y no han sido validados de forma independiente.
- Riesgo de alucinación y de alteración del contenido: aunque el modelo está diseñado para no cambiar el significado, no se documentan garantías formales.
- Licencia: Apache 2.0, pero se trata de una versión modificada de la licencia Gemma 4; conviene revisar los términos enlazados antes de un uso comercial.
- Modelo reemplazado: en Iris 0.7.0 fue sustituido por Qwen 3.5 2B; se mantiene por compatibilidad con usuarios existentes.
- No se documentan sesgos conocidos ni longitud de contexto, lo que limita la planificación de despliegues con entradas largas.

## Enlaces

- Hugging Face: https://huggingface.co/ImAXISOG/iris-gemma-4-e2b-it-gguf
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Variante MLX: https://huggingface.co/ImAXISOG/iris-gemma-4-e2b-it-mlx
- Modelo Fast (Qwen 3.5 2B): https://huggingface.co/ImAXISOG/iris-qwen-3.5-2b-gguf
- Modelo Best quality (Gemma 4 E4B): https://huggingface.co/ImAXISOG/iris-gemma-4-e4b-it-gguf
- Modelo Tiny (Qwen 3.5 0.8B): https://huggingface.co/ImAXISOG/iris-qwen-3.5-0.8b-gguf
- Colección de modelos de escritura Iris: https://huggingface.co/collections/ImAXISOG/iris-writing-models-6afd5f1c54a5d9692f56c625
- Aplicación Iris: https://iris.imabhishek.fyi/
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
