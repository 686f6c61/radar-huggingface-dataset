# mimr05-dev/Llama-3.1-8B-triage-hellokitty

## Resumen

Llama-3.1-8B-triage-hellokitty es un adaptador LoRA (PEFT) construido sobre Llama 3.1 8B Instruct que realiza triaje de mensajes de clientes para una tienda online en Malasia. El modelo no genera texto libre: devuelve un único objeto JSON con tres campos (categoría, urgencia y necesidad de intervención humana), lo que lo convierte en un clasificador estructurado más que en un asistente conversacional. Lo desarrolla el usuario mimr05-dev como proyecto vinculado a un curso de IA generativa, y se distribuye con licencia Llama 3.1.

La relevancia del modelo es acotada pero clara: demuestra que con 994 ejemplos de entrenamiento, un ajuste QLoRA de aproximadamente una hora sobre una GPU y una salida de clasificación corta se puede pasar de un 31 % de acierto completo del modelo base a un 75 % en un conjunto de test de 100 mensajes, con un 94 % de acierto en categoría y un 91 % en urgencia. El adaptador ocupa unos 0,4 GB, lo que permite desplegarlo sobre el modelo base cuantizado en 4 bits en hardware de consumo.

Es un modelo de nicho, orientado a un caso de uso concreto (soporte al cliente en inglés, malayo y manglish), y debe tratarse como una herramienta de ayuda al triaje con revisión humana, no como un clasificador de producción autónomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Llama 3.1 8B Instruct; transformer decoder-only con atención por grupos (GQA) en el modelo base |
| Parametros totales | Adaptador LoRA de rango 32 sobre un modelo base de 8 000 millones de parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens en entrenamiento (el modelo base Llama 3.1 admite 128 000) |
| Tipos de cuantizacion | El adaptador se publica en safetensors; el modelo base se carga en 4 bits (bnb-4bit); existe versión GGUF Q4_K_M para Ollama |
| Idiomas soportados | Inglés, malayo y manglish (principales); chino, tamil, hindi/hinglish, español y francés en menor proporción |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en el repositorio complementario |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama 3.1 8B Instruct, un transformer decoder-only con atención por grupos. El ajuste es QLoRA supervisado con Unsloth Studio, con la pérdida calculada únicamente sobre las completaciones (loss on completions only), lo que concentra el aprendizaje en el JSON de salida. Los módulos adaptados son q, k, v, o, gate, up y down, con rango 32, alpha 32 y dropout 0,05.

El entrenamiento usó 994 ejemplos en formato chat (system prompt, mensaje del cliente y respuesta JSON correcta), procedentes de unas 207 filas de datos de clase del curso GEN AI EEP más filas redactadas por el equipo, muchas redactadas con asistencia de IA y revisadas contra una guía de etiquetado. La cobertura incluye reglas de escalado, pares de contraste entre categorías, casos difíciles (sarcasmo, inyección de prompt, intención mixta) y filas multilingües. Se entrenó 3 épocas (357 pasos), learning rate 1e-4, schedule coseno, 20 pasos de warmup, batch efectivo 8 (2 × 4), AdamW de 8 bits, weight decay 0,01, longitud máxima 2048 y semilla 3407, en una NVIDIA GB10 (120 GB) durante aproximadamente 1 h 12 min. La pérdida de evaluación bajó de ~0,02 a ~0,003 sin signos de sobreajuste; la pérdida final de entrenamiento fue 0,0003.

## Capacidades

- Clasificación estructurada de mensajes de cliente en un JSON con tres campos: `category` (delivery, refund_return, product_fault, payment_billing, account_access, general_enquiry), `urgency` (low, medium, high) y `needs_human` (true/false).
- Detección de escalado: marca para intervención humana casos de seguridad, fraude, amenazas legales y plazos de menos de dos días.
- Comprensión multilingüe: inglés, malayo y manglish como idiomas principales; chino, tamil, hindi/hinglish, español y francés con cobertura menor y no evaluada por separado.
- Salida JSON limpia: el 99 % de las respuestas del conjunto de test contuvieron solo JSON, sin texto adicional.
- Manejo de casos difíciles: sarcasmo, inyección de prompt e intención mixta (con limitaciones, ver sección de limitaciones).
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido; su función es exclusivamente el triaje.

## Casos de uso

- Triaje de bandeja de entrada de soporte: el modelo lee cada mensaje entrante y devuelve categoría y urgencia, permitiendo enrutar automáticamente los tickets al equipo adecuado (logística, devoluciones, facturación) sin intervención manual.
- Priorización de colas de atención: con la etiqueta de urgencia, los equipos pueden ordenar los tickets y garantizar que los casos de alta urgencia (fraude, plazos inminentes) se atiendan primero.
- Detección de escalado a humano: el campo `needs_human` permite desviar a un agente los mensajes que requieren decisión humana, reduciendo el riesgo de respuestas automáticas inadecuadas en casos sensibles.
- Clasificación de mensajes en malayo y manglish: adecuado para tiendas online que operan en Malasia y reciben mensajes en registros coloquiales que los clasificadores entrenados solo en inglés manejan mal.
- Preetiquetado para revisión humana: el modelo puede generar una primera etiqueta que un agente revisa y corrige, acelerando el trabajo de un equipo de soporte y generando datos etiquetados para reentrenamientos.
- Filtro de seguridad y fraude: los casos de amenaza legal, fraude o riesgo de seguridad se marcan como urgentes y con intervención humana, sirviendo como primera barrera antes de la cola general.
- Despliegue local en tienda pequeña: con la versión GGUF Q4_K_M y Ollama, una tienda sin infraestructura cloud puede ejecutar el triaje en local sobre hardware modesto.

## Benchmarks y rendimiento

Evaluación sobre 100 mensajes de test (24 estándar, 76 difíciles); un mensaje cuenta como correcto solo si los tres campos son correctos.

| Modelo | Los tres correctos | Categoría | Urgencia | Recall de needs_human | Casos difíciles |
|---|---|---|---|---|---|
| Llama 3.1 8B Instruct (sin ajustar) | 31 % | 84 % | 40 % | 95 % | 30 % |
| Este modelo | 75 % | 94 % | 91 % | 78 % | 75 % |

El recall superior del modelo base en `needs_human` se debe a que envía casi todos los mensajes a una persona (precisión del 58 %), mientras que el modelo ajustado es selectivo. El modelo ajustado respondió solo con JSON, sin texto extra, en el 99 % de los mensajes. Número de modelo en el leaderboard: 1795741468 (checkpoint final, paso 357).

## Requisitos de hardware

- El adaptador pesa unos 0,4 GB; el modelo base cuantizado en 4 bits ocupa aproximadamente 4,5-5 GB, por lo que la inferencia completa requiere en torno a 6-8 GB de VRAM.
- Cabe en GPUs de consumo: RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4070/4080 y RTX 4090; también en GPUs profesionales como A100 o H100, aunque no son necesarias.
- El entrenamiento se realizó en una NVIDIA GB10 con 120 GB, pero el adaptador se puede reentrenar en GPUs de consumo con Unsloth y QLoRA.
- Despliegue: Unsloth (`FastLanguageModel`), Ollama con la versión GGUF Q4_K_M, y bibliotecas PEFT estándar; también es compatible con vLLM o TGI si se fusiona el adaptador con el modelo base.
- Latencia y throughput: no disponibles en la información proporcionada; con salidas de 64 tokens y decodificación greedy, la latencia debería ser baja, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-triage-hellokitty | 8B (adaptador LoRA) | 2048 en entrenamiento | Clasificación de triaje en JSON | Llama 3.1 | Hugging Face y GGUF para Ollama |
| Llama 3.1 8B Instruct (base) | 8B | 128 000 | Asistente general | Llama 3.1 | Hugging Face |
| Clasificadores BERT multilingües ajustados | 100-300M | 512 | Clasificación de texto | Apache 2.0 / MIT | Hugging Face |

Frente al modelo base, este adaptador mejora el acierto completo del 31 % al 75 % en la tarea de triaje, a costa de perder generalidad. Frente a un clasificador BERT ajustado, ofrece salida JSON estructurada con tres campos y mejor manejo de matices semánticos, pero con mayor coste computacional y menor velocidad. No se dispone de comparaciones con otros adaptadores de triaje publicados.

## Limitaciones y advertencias

- El sarcasmo puede reducir la urgencia asignada; las alabanzas sarcásticas se clasifican con menor urgencia de la debida.
- Los mensajes con dos problemas distintos pueden producir dos objetos JSON en lugar de uno, rompiendo el contrato de salida.
- El recall de `needs_human` es del 78 %: algunos mensajes que requieren una persona no se marcan, lo que puede dejar casos sensibles sin escalar.
- Los idiomas adicionales (chino, tamil, hindi, español, francés) no se evaluaron por separado, y las filas en tamil e hindi no fueron revisadas por hablantes nativos.
- El modelo está entrenado con un system prompt concreto y temperatura 0; usarlo con otro prompt o con muestreo degrada la calidad de forma significativa.
- Debe usarse como ayuda al triaje con revisión humana, no como único decisor.
- Licencia Llama 3.1 Community License: el uso comercial está permitido con condiciones (incluida la política de uso aceptable de Llama 3.1 y obligaciones de atribución); conviene revisar los términos antes de integrarlo en producción.
- El conjunto de entrenamiento es pequeño (994 ejemplos) y específico de una tienda en Malasia; la generalización a otros dominios o países no está validada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mimr05-dev/Llama-3.1-8B-triage-hellokitty
- Versión GGUF para Ollama: https://huggingface.co/mimr05-dev/Llama-3.1-8B-triage-hellokitty-GGUF
- Repositorio del proyecto: https://github.com/mimr05-dev/Llama-3.1-8B-triage-hellokitty
- Modelo base: https://huggingface.co/unsloth/Llama-3.1-8B-Instruct-unsloth-bnb-4bit
- Política de uso aceptable de Llama 3.1: https://llama.meta.com/llama3_1/use-policy
