# komsan/Qwen3-1.7B-Decision-General

## Resumen

Qwen3-1.7B-Decision-General es un ajuste fino completo del modelo Qwen3-1.7B de Alibaba, publicado por el usuario komsan en Hugging Face. No es un modelo generativo convencional: está especializado en responder preguntas de decisión (elección múltiple, sí/no y puntuación) con probabilidades calibradas, en una sola pasada de inferencia y emitiendo un único token como respuesta. Su propósito es actuar como componente de enrutamiento, triaje y toma de decisiones dentro de sistemas de agentes y pipelines de atención al cliente.

El modelo parte de la arquitectura transformer densa de Qwen3-1.7B (1.720.574.976 parámetros, según los safetensors del repositorio) y ha sido entrenado para leer texto plano, objetos JSON o conversaciones, y devolver la letra o el número de la opción elegida, incluyendo la posibilidad de responder "ninguna de estas". La calibración es una de sus señas de identidad: el autor reporta reducciones drásticas del error de calibración esperado (ECE) en todas las tareas evaluadas.

Es relevante porque ofrece una alternativa ligera y desplegable en hardware modesto (3,5 GB de pesos en safetensors) para tareas de clasificación y decisión que normalmente requerirían modelos mucho mayores o lógica ad hoc. Soporta inglés y tailandés, y se distribuye con licencia Apache 2.0, lo que facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-1.7B) |
| Parámetros totales | 1.720.574.976 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no indicadas) |
| Idiomas soportados | Inglés (en), tailandés (th) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-1.7B y ha sido sometido a un ajuste fino completo (full fine-tune) de todos sus parámetros, no a LoRA ni a adaptadores. El entrenamiento se orientó a convertir el modelo generativo en un clasificador de decisión: cada pregunta se formula con una plantilla concreta (pregunta, opciones etiquetadas con letras o números, e instrucción de responder solo con la etiqueta) y la respuesta se obtiene leyendo la probabilidad del token correspondiente a cada etiqueta en una única pasada forward.

El autor no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. Sí indica que las filas "held out" de la tabla de resultados corresponden a fuentes de tarea no utilizadas en el entrenamiento, lo que sugiere una separación por origen de datos más que por muestra. La innovación técnica principal es el uso de la distribución de probabilidad del primer token como salida calibrada, lo que permite obtener probabilidades por opción sin generación autoregresiva completa y con un ECE muy bajo.

## Capacidades

- Clasificación de intención y enrutamiento, incluyendo la opción explícita "ninguna de estas".
- Comprensión de comandos de asistente en inglés y tailandés.
- Entrada de texto plano, objetos JSON (renderizados como JSON compacto) o conversaciones.
- Filtrado de toxicidad en modo sí/no y con puntuación de gravedad.
- Clasificación de temática.
- Puntuaciones de 1 a 5 estrellas y análisis de sentimiento en inglés y tailandés.
- Preguntas de sí/no sobre un pasaje (comprensión lectora).
- Detección de apoyo o contradicción entre afirmaciones (entailment).
- Preguntas de elección múltiple de sentido común, ciencia y conocimiento general.
- Razonamiento de rellenar huecos (fill-in-the-blank).
- Salida de un único token por respuesta, con probabilidades por opción en una sola pasada.
- Modo de pensamiento desactivable mediante `enable_thinking: False` en el chat template.
- Compatibilidad con SGLang (endpoint `/v1/decisions`) y vLLM (API compatible con OpenAI).

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el mensaje del cliente y una lista de equipos o categorías, y devuelve la opción más probable con su probabilidad, permitiendo derivar automáticamente a "pagos con tarjeta", "tarjetas perdidas" o "ninguna de estas" cuando no encaja.
- Triaje de urgencia en atención al cliente: con preguntas de tipo sí/no ("¿el cliente necesita ayuda ahora mismo?") y de puntuación ("¿cómo de frustrado está el cliente?"), se prioriza la cola de atención con una confianza medible.
- Moderación de contenido: cribado de toxicidad en modo sí/no y con nivel de gravedad, adecuado para prefiltrar comentarios antes de una revisión humana.
- Análisis de opiniones en tailandés: clasificación de reseñas en 1-5 estrellas y sentimiento, útil para negocios con clientela tailandesa que necesitan procesar volumen alto de texto en ese idioma.
- Verificación de afirmaciones en pipelines RAG: dado un pasaje recuperado y una afirmación, el modelo indica si la apoya o la contradice, lo que permite filtrar respuestas no fundamentadas antes de mostrarlas.
- Comprensión de comandos de asistente: interpretación de órdenes en inglés y tailandés para asistentes de voz o chatbots, devolviendo la intención como etiqueta única.
- Clasificación temática a escala: al requerir una sola pasada y un solo token de salida, es adecuado para etiquetar grandes volúmenes de documentos con bajo coste computacional.

## Benchmarks y rendimiento

Los resultados publicados por el autor comparan el modelo base Qwen3-1.7B con el ajuste fino, junto con el ECE antes y después:

| Tarea | Qwen3-1.7B | Este modelo | ECE antes | ECE después |
|---|---|---|---|---|
| Clasificación temática | 92,6 % | 99,6 % | 0,07 | 0,003 |
| Enrutamiento con "ninguna de estas" | 63,2 % | 97,0 % | 0,32 | 0,015 |
| Intención de cliente | 78,8 % | 96,6 % | 0,17 | 0,016 |
| Cribado de toxicidad | 16,6 % | 92,4 % | 0,81 | 0,017 |
| Comandos de asistente (inglés) | 54,8 % | 91,8 % | 0,40 | 0,026 |
| Comandos de asistente (tailandés) | 51,6 % | 90,2 % | 0,41 | 0,023 |
| Apoyo/contradicción | 59,2 % | 89,5 % | 0,36 | 0,019 |
| Comprensión lectora sí/no | 80,4 % | 88,8 % | 0,18 | 0,017 |
| Elección múltiple de ciencia | 77,0 % | 87,0 % | 0,18 | 0,027 |
| Continuación plausible | 55,6 % | 85,0 % | 0,27 | 0,032 |
| Sentimiento en tailandés | 49,6 % | 79,4 % | 0,42 | 0,048 |
| Razonamiento científico con hechos | 60,0 % | 78,8 % | 0,36 | 0,086 |
| Elección múltiple de sentido común | 61,8 % | 77,0 % | 0,33 | 0,016 |
| Rellenar huecos | 51,8 % | 66,4 % | 0,46 | 0,125 |
| Conocimiento general | 53,5 % | 60,3 % | 0,34 | 0,095 |
| Valoración de reseñas en tailandés (1-5) | 48,6 % | 59,8 % | 0,49 | 0,041 |
| Ciencia a libro abierto (held out) | 62,4 % | 75,8 % | 0,34 | 0,041 |
| Entailment (held out) | 79,1 % | 83,4 % | 0,20 | 0,053 |
| **Total (9.038)** | 60,7 % | 83,3 % | 0,34 | 0,011 |

No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16/FP16): en torno a 3,5 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica unos 5-6 GB.
- En cuantización de 8 bits: aproximadamente 2 GB de pesos; en 4 bits, en torno a 1 GB. El autor no publica cuantizaciones oficiales, por lo que habría que generarlas.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16; A100, H100, L40S o RTX 4090 para despliegues de producción con concurrencia.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores; también en GPUs de 8 GB con cuantización.
- Opciones de despliegue: SGLang (con endpoint `/v1/decisions`), vLLM (API compatible con OpenAI), transformers, y servidores compatibles con OpenAI. El autor no menciona llama.cpp, Ollama ni TGI explícitamente, aunque al ser un transformer estándar deberían ser viables.
- Latencia y throughput: no disponibles en la información proporcionada. Al requerir una sola pasada y un solo token de salida, la latencia por consulta es baja en comparación con modelos generativos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Qwen3-1.7B-Decision-General | 1,72 B | No disponible | Clasificación/decisión con un token | Apache 2.0 |
| Qwen3-1.7B (base) | 1,72 B | No disponible | Generación de texto general | Apache 2.0 |
| Modelos de clasificación BERT pequeños | 0,1-0,3 B típicamente | 512 tokens típicamente | Clasificación supervisada clásica | Variable |

La comparación con alternativas específicas de clasificación con calibración (por ejemplo, adaptadores sobre Qwen o modelos de enrutamiento dedicados) no está disponible en la información proporcionada. Frente al Qwen3-1.7B base, la mejora reportada es sustancial en todas las tareas de decisión, con una reducción del ECE de 0,34 a 0,011 en el conjunto completo.

## Limitaciones y advertencias

- El modelo está especializado en decisiones de un token; no es adecuado para generación de texto libre, redacción ni conversación abierta.
- Solo soporta inglés y tailandés de forma declarada; el rendimiento en otros idiomas no está documentado.
- La longitud de contexto no está especificada, lo que dificulta planificar entradas largas.
- El ECE es peor en tareas de razonamiento complejo (rellenar huecos: 0,125; conocimiento general: 0,095), por lo que la confianza en esas tareas es menos fiable.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin validación independiente de la comunidad.
- El autor no detalla la composición del dataset ni los métodos de alineación, lo que limita la auditoría de sesgos.
- Riesgo de alucinación en preguntas de conocimiento general y científico, donde la precisión es más baja (60,3 % y 78,8 % respectivamente).
- Aunque la licencia Apache 2.0 permite uso comercial, conviene verificar las condiciones del modelo base Qwen3-1.7B y de los datos de entrenamiento no publicados.
- El uso de `enable_thinking: False` es necesario para el formato de un token; activar el modo de pensamiento puede romper el contrato de salida esperado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/komsan/Qwen3-1.7B-Decision-General
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- SGLang: https://github.com/sgl-project/sglang
- vLLM: https://github.com/vllm-project/vllm
