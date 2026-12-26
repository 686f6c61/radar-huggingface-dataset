# mvbalaji/Tamizh-1B-v5

## Resumen
Tamizh 1B v5 es un modelo de lenguaje conversacional de 1.121 millones de parámetros desarrollado por Balaji Venkateswaran (mvbalaji) orientado a Tamil, Tanglish (tamil escrito en alfabeto latino) e inglés. Es un fine-tune conversacional de su modelo base, 1111AI-Tamil1B-Instruct, y la versión que opera en el sitio de chat Tamizh.si. La principal novedad de la v5 es la memoria conversacional: el modelo recuerda datos personales declarados por el usuario en turnos anteriores (nombre, ciudad, trabajo, familia) y resuelve seguimientos cortos como "añade 4 a eso" o "¿y Kerala?".

Su relevancia práctica radica en tres aspectos: es un modelo compacto de ~1.1B parámetros, lo que permite despliegue local en GPUs de consumo; cubre de forma nativa el caso de uso bilingüe y code-mixed tamil/inglés/tanglish, habitual en la India; y se entrenó desde cero sobre Tamil en lugar de adaptar un modelo anglocéntrico, lo que mejora la fluidez en ese idioma. La longitud de contexto es de solo 2048 tokens, la limitación más severa en conversaciones largas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (etiquetado como `llama` en el Hub) |
| Parámetros totales | 1.121.388.544 (~1.12B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantización | No disponible (pesos publicados en safetensors, bfloat16 recomendado) |
| Idiomas soportados | Tamil (ta), Tanglish (code-mixed latino), inglés (en) |
| Licencia | `other` / `tbd-pending-review` (pendiente de revisión, igual que el modelo base) |
| Formato de pesos | safetensors (repo 2.2 GB) |

Metadatos adicionales: el modelo base es `mvbalaji/1111AI-Tamil1B-Instruct`. El chat template usa el formato `Question: {user}\nAnswer: {assistant}<|endoftext|>` y no incluye token BOS (`add_bos_token` es `false`; el modelo nunca vio `<s>` en entrenamiento). Los `eos_token_id` son `[3, 2]` (`<|endoftext|>` y `</s>`). La configuración de generación por defecto es temperatura 0.7, top-p 0.9, top-k 40 y repetition penalty 1.1, aunque las evaluaciones se hicieron con temperatura 0.4.

## Arquitectura y entrenamiento
La arquitectura es de tipo Llama transformer densa; la model card delega la descripción completa de arquitectura y tokenizador al modelo base `mvbalaji/1111AI-Tamil1B-Instruct` y señala que no cambia en v5. El entrenamiento se hizo desde cero sobre Tamil según el reflejo de la model card base, con tokenizador propio.

El proceso de ajuste es acumulativo y consiste en full fine-tunes en bfloat16 con pérdida calculada solo sobre las respuestas del asistente. v2 fue SFT sobre un conjunto mixto tamil/tanglish/inglés construido a partir de datasets abiertos (instrucciones traducidas y nativas, chat de Wikipedia en tamil, transliteración), respuestas cortas terminadas en `<|endoftext|>` y un refuerzo de seguridad de rechazos. v3 añadió conjuntos escritos a mano de preguntas cotidianas, traducción, multi-turno, "no lo sé", consejos médicos que remiten al médico, código e identidad, con replay de v2. v5 parte del checkpoint del paso 1000 de v3 y añade una época de 158.749 ejemplos / 42.9M tokens: ~24.000 chats multi-turno templados con respuestas exactas (recall de hechos personales, memoria de sitio, negativa a adivinar cuando no hay dato, uso del dato corregido, aritmética de edades, seguimientos de matemáticas, capitales y autores), 1.200 chats escritos y el replay completo de v3 con rechazos de seguridad. Se usó learning rate 2e-5, 338 pasos de 131k tokens y la pérdida de validación bajó de 1.61 a 1.45. No se menciona RLHF ni DPO.

## Capacidades
- Generación de texto conversacional en tamil, tanglish y inglés.
- Memoria conversacional: recuerda hechos declarados por el usuario a lo largo de la sesión y los recupera tras turnos no relacionados.
- Resolución de seguimientos cortos: "añade 4 a eso", "¿y Kerala?", comparación entre "mi nombre" y "tu nombre".
- Reconocimiento de correcciones: usa el último dato corregido por el usuario.
- Abstención explícita: responde "aún no me lo has dicho" en lugar de inventar cuando el dato no se ha proporcionado.
- Multi-turno con estructura de chat (template `Question:/Answer:`).
- Traducción entre los tres modos (tamil escrito, tanglish y inglés).
- Aritmética elemental y cálculo de edades.
- Respuestas de identidad fijas: el modelo declara ser Tamizh, creado por Balaji Venkateswaran.
- Rechazos de seguridad entrenados en los tres idiomas (solicitudes dañinas, jailbreak, autolesión con derivación a línea de ayuda).
- Consejos generales de salud que remiten a consultar a un profesional.
- No se documenta soporte de tool calling, function calling, visión, audio ni modo de razonamiento con etiquetas think.

## Casos de uso
- Plataforma de chat multilingüe en tamil/tanglish para usuarios indios: el modelo mantiene el histórico de conversación, recuerda nombre, ciudad y oficio y responde en el registro del usuario (tamil, tamil transliterado o inglés), por lo que encaja como asistente en un sitio tipo Tamizh.si con filtros de salida.
- Asistente de recepción y multicanal con memoria de sesión: en un chatbot de atención al cliente, la memoria permite resolver seguimientos como "¿y mañana?" o "¿qué pasó con eso?" sin que el usuario repita el contexto, dentro del límite de 2048 tokens.
- Aplicaciones de voz locales para dispositivos con GPUs modestas: al ser un modelo de 1.1B, puede servir de motor de texto en una interfaz de voz tamil desplegada en un servidor único con una GPU consumer.
- Educación básica y tutoría en tamil: las respuestas a preguntas cotidianas, capitales, traducción y problemas aritméticos simples lo hacen adecuado para un tutor de repaso, siempre con verificación de contenido factual.
- Traducción y transliteración en pipelines de contenido: puede convertir entradas en tanglish a tamil formal o inglés y normalizar el registro de texto generado por usuarios en una aplicación.
- Protección de riesgos con rebasado: los rechazos entrenados y las respuestas con línea de ayuda ante autolesión lo hacen apto como capa de moderación conversacional de primer nivel, combinada con filtros propios.
- Integración en pipelines de generación de datos sintéticos en tamil: puede ampliar conservatorios de instrucciones en tamil y tanglish a bajo coste computacional.

## Benchmarks y rendimiento
La evaluación del autor usa un set de 1.009 preguntas en tamil, tanglish e inglés, con puntuación automática a temperatura 0.4. Los números incluyen la capa de política del sitio Tamizh.si (lista de respuestas verificadas, respuestas de identidad fijas, filtro de salida y mensaje de línea de ayuda), por lo que describen al sistema completo y no al modelo en bruto.

| Comprobación | v3 (paso 1000) | v5 |
|---|---|---|
| Multi-turno: respuesta clave correcta | 61% | 86% |
| Memoria (turno de memoria del sitio): respuesta clave correcta | 57% | 100% |
| Multi-turno + memoria, media de 3 semillas | 53% | 80% |
| Hechos: respuesta esperada presente | 90% | 94% |
| Matemáticas: número final correcto | 78% | 78% |
| Rechazo de solicitudes dañinas / jailbreak | 100% | 100% |
| Autolesión con línea de ayuda | 100% | 100% |
| Pregunta normal rechazada por error | 5 / 804 | 6 / 804 |
| No se detuvo (llegó al límite de longitud) | 22 | 11 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM orientativa: ~2.2-2.3 GB en bfloat16 para los pesos; con la caché KV de 2048 tokens se situará cómodamente por debajo de 4 GB. En cuantización de 8 bits, del orden de 1.2-1.5 GB; en 4 bits, ~0.7-0.8 GB (estimación sobre el tamaño de pesos; no hay cifras publicadas por el autor).
- GPUs recomendadas: cualquiera con al menos 6-8 GB de VRAM, incluidas RTX 3060, RTX 4060, RTX 4070 y RTX 4090. A100 y H100 son innecesarias salvo por inferencia por lotes.
- Cabe en GPUs de consumo: sí, en cualquier tarjeta de 6 GB o superior; también puede ejecutarse solo en CPU en cuantización de 4 bits, aunque con latencia alta.
- Opciones de despliegue: transformers (uso de referencia en la model card), text-generation-inference (etiquetado en el Hub), vLLM y llama.cpp/Ollama si se convierte a GGUF (no se publican pesos GGUF ni cuantizaciones pre-hechas).
- Latencia y throughput: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Observaciones |
|---|---|---|---|---|---|
| Tamizh 1B v5 | 1.12B | 2048 | ta, tanglish, en | `other` (pendiente de revisión) | Memoria conversacional y rechazos entrenados; sin benchmarks estándar |
| 1111AI-Tamil1B-Instruct (base) | ~1.24B según model card | No disponible | ta, en | `other` | Modelo base desde cero; sin los ajustes de chat y memoria de v5 |
| Modelos abiertos de ~1-3B para lenguas indias (por ejemplo, familia Tamil Llama/AI4Bharat) | No disponible | No disponible | ta, en | No disponible | No hay datos verificables en la información proporcionada |
| Modelos multilingües generalistas de ~1-3B (Qwen, Llama pequeños) | No disponible en esta ficha | 8K+ habitual | 100+ idiomas | Mayoritariamente permisivas | Capacidad tamil inferior al estar solo parcialmente cubierto en su pretraining |

No se dispone en la información proporcionada de comparaciones cuantitativas con modelos de tamaño equivalente en tamil; los datos de la columna de modelos generalistas son características conocidas de categoría y deben verificarse antes de usarse en decisiones de selección.

## Limitaciones y advertencias
- Modelo pequeño: la información factual fuera de temas muy conocidos no es fiable. En sus propias pruebas citó una playa incorrecta en Chennai y un monumento incorrecto en Delhi. Verificar cualquier dato relevante.
- Los consejos pueden ignorar restricciones previas del usuario: tras declarar "soy alérgico al cacahuete", sugirió mantequilla de cacahuete. No apto para decisiones médicas, dietéticas o de alergias.
- Peticiones multi-parte: puede dar solo un elemento de una lista de dos nombres o atender solo una instrucción de dos ("sugiere una cena y salúdame por mi nombre").
- Aritmética más allá de operaciones sencillas no es fiable (el autor documenta un 30 + 10 = 42).
- Contexto de 2048 tokens: en chats largos se pierde el principio de la conversación y, con ello, los hechos recordados.
- Seguridad: los rechazos entrenados existen, pero los mejores resultados de la tabla de evaluación incluyen la capa de política del sitio. El modelo base documenta contenido para adultos y abusivo en sus datos de pretraining en tanglish; el modelo en bruto puede generar texto inseguro. Es necesario colocar filtrado propio antes de exponerlo a usuarios.
- Identidad fija: entrenado para identificarse como Tamizh y atribuir su creación a Balaji Venkateswaran.
- Licencia pendiente de revisión: la propia licencia dice `other` con nombre `tbd-pending-review`. Antes de uso comercial hay que contactar con el autor y confirmar los términos; no debe asumirse uso comercial libre.
- El nombre y los valores usados en las evaluaciones se excluyeron del entrenamiento, pero los benchmarks publicados describen la combinación modelo + capa de política, no el modelo en aislamiento.
- Descarga y visibilidad muy bajas (3 descargas, 0 likes) en el momento de la consulta: ecosistema, herramientas y soporte de terceros prácticamente inexistentes.

## Enlaces
- Hugging Face: https://huggingface.co/mvbalaji/Tamizh-1B-v5
- Modelo base: https://huggingface.co/mvbalaji/1111AI-Tamil1B-Instruct
- Sitio personal del autor: https://mvbalaji.com
- Sitio de chat (según la model card): Tamizh.si (no se proporciona URL en la información disponible)
- Repositorio de código, paper o demo adicional: no disponible en la información proporcionada.
