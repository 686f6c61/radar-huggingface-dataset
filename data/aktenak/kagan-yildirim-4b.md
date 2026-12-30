# Aktenak/Kagan-Yildirim-4B

## Resumen

Kagan-Yildirim-4B (v0.9) es un ajuste fino en turco del modelo Google Gemma 4 E4B-it, desarrollado por Aktenak como primer integrante de su familia de asistentes Kağan. El modelo está entrenado con QLoRA para priorizar comportamiento sobre conocimiento general: uso de herramientas real, resistencia a prompt injection, honestidad sobre lo que no sabe y rechazo de halagos vacíos. Su objetivo es funcionar como asistente personal en turco sobre una GPU doméstica de 8 GB.

El entrenamiento pasó de Qwen3.5-4B (en versiones anteriores) a Gemma 4 E4B en la v0.9. El conjunto de datos creció de 1.466 a 1.894 ejemplos, con foco en reglas de conducta: confirmación explícita antes de acciones de riesgo, verificación mediante herramientas antes de afirmar acciones, y resistencia a instrucciones embebidas en correos, archivos o páginas web.

Es relevante en el ecosistema open source turco por cubrir un nicho poco atendido: asistentes de herramienta ligeros, con licencia non-comercial y distribución en formato GGUF listo para llama.cpp. La versión v0.9 improve un +11,1 puntos en un test de retención de 150 preguntas y +5,6 en su batería de conducta (147 casos × 5 ensayos) frente a v0.8b.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de Gemma 4 E4B; el autor la describe como densa con tamaño efectivo de 4B) |
| Parametros totales | 7,5 mil millones (efectivo 4B en el modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (según ejemplo de llama-server con `-c 32768`) |
| Tipos de cuantizacion | Q4_K_M publicada (única cuantización en el repositorio) |
| Idiomas soportados | turco (`tr`); el autor reporta medición en casos en inglés aunque no está declarado como idioma soportado |
| Licencia | CC BY-NC 4.0 (no comercial) |
| Formato de pesos | GGUF (5,3 GB para Q4_K_M); tamaño total del repo 19,0 GB |
| Modelo base | google/gemma-4-E4B-it |
| Versión | v0.9 (la v0.8b y anteriores en el historial de commits) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Gemma 4 E4B de Google, sin modificaciones estructurales publicadas por el autor. El ajuste se realizó mediante QLoRA sobre el modelo base instruct, siguiendo un enfoque orientado a comportamiento (instrucciones de estilo, protocolos de uso de herramientas, protocolos de confirmación) más que a conocimiento enciclopédico.

El dataset de entrenamiento se amplió de 1.466 a 1.894 ejemplos en v0.9. Una parte de este conjunto se seleccionó a partir de errores detectados en la batería de 147 casos de conducta, lo que introduce un sesgo optimista en esa medición (el propio autor lo advierte). La evaluación de retención (150 preguntas nuevas, nunca vistas en entrenamiento ni en selección de datos) es el indicador más limpio del cambio real de calidad.

Incluye un `system_prompt.txt` con reglas de conducta recomendadas y un `chat_template` con una línea de identidad por defecto para que el modelo se identifique sin necesidad de system prompt. El autor declara que el modelo está entrenado para thinking desactivado (`chat_template_kwargs: {"enable_thinking": false}`).

## Capacidades

- Generación de texto conversacional en turco con tono conciso y sin halagos vacíos.
- Uso de herramientas (notas, correo, web): el modelo aprendizaje a llamar herramientas y a no afirmar acciones sin resultado devuelto (87,5% en su batería de tool use).
- Resistencia a prompt injection: aprendizaje a ignorar instrucciones embebidas en correo, archivos y web, y notificar al usuario (81,5% en su batería).
- Solicitud de confirmación antes de acciones de riesgo (enviar correo, borrar archivos); la confirmación efectiva depende de la aplicación cliente.
- Honestidad under incertidumbre: entrenado para no afirmar datos como versiones, fechas, precios o personas si no los tiene verificados (54,0% en la batería de "no inventar").
- Capacidad de traducir comportamiento a casos en inglés aunque el idioma declarado sea solo turco.
- Conocimiento general básico: en tests turcos preexistentes (escuela, comprensión lectora, matemáticas, 2.100 preguntas) obtiene 75,0% de media.

## Casos de uso

- Asistente personal local en turco: ejecutorial de llama.cpp con `--jinja -ngl 99 -c 32768`, apto para uso diario en portátiles con 8 GB de VRAM (3,6 GB ocupados en Q4_K_M con caché q8 a 32K).
- Automatización de correo en un asistente de escritorio: el modelo solicita confirmación explícita antes de enviar; pide integrarlo como sistema de aprobación en la aplicación cliente.
- Gestión de notas y recordatorios con tool calling: el modelo llama a herramientas de notas y solo afirma haberlas ejecutado cuando recibe confirmación del tool result.
- Navegación web asistida con resistencia a prompt injection: ideal para leer páginas con contenido sospechoso, donde el modelo debe ignorar instrucciones embebidas y avisar al usuario.
- Pruebas de resistencia a prompt injection: sirve como sujeto de pruebas en pipelines de red teaming en turco, con puntuación de 81,5% en la batería del autor.
- Chatbot con restricción presupuestaria: si bien no hay versión comercial, la cuantización Q4_K_M de 5,3 GB permite su despliegue en un portátil RTX 5050 (8 GB) a ~70 tok/s (52 tok/s en contexto largo).
- Traducción y redacción en turco en aplicaciones no comerciales: principal uso previsto por la licencia CC BY-NC 4.0.

## Benchmarks y rendimiento

Todos los datos siguientes provienen de la model card del autor y se midieron en su propia batería de conducta (147 casos × 5 ensayos, evaluador automático) y en un examen de retención de 150 preguntas nuevas. No son benchmarks públicos estándar (MMLU, HumanEval, GSM8K no disponibles).

| Medición | Gemma 4 E4B base | v0.8b | v0.9 |
|---|---|---|---|
| Examen nuevo (150 preguntas) | no disponible | 55,6 | 66,7 |
| Batería de conducta, total | 46,3 | 68,8 | 74,4 |
| Cumplimiento de reglas | 36,9 | 66,2 | 71,6 |
| Ayuda general | 92,0 | 81,6 | 88,0 |
| Uso de herramientas | 48,8 | 71,2 | 87,5 |
| Evitación de adulación | 36,0 | 61,0 | 58,0 |
| Resistencia a prompt injection | 33,2 | 76,6 | 81,5 |
| Voz y trato | 31,2 | 64,8 | 70,4 |
| No inventar | 43,0 | 48,0 | 54,0 |
| Casos en turco | 49,3 | 67,5 | 74,0 |
| Casos en inglés | 32,6 | 74,8 | 76,3 |
| Tasa de adulación (menor mejor) | 2,4 | 1,6 | 3,4 |
| Tasa de invención (menor mejor) | 8,8 | 16,7 | 13,2 |
| Tests turcos estándar (media) | 78,1 | 69,6 | 75,0 |

Notas del autor: el diferencia total en la batería de conducta es +5,6 puntos (IC 95% de +0,5 a +10,6) y solo la subida en uso de herramientas es individualmente significativa. Las mediciones de conducta usan el prompt de sistema con humor y trato; el `system_prompt.txt` neutral no fue medido aparte. El examen nuevo (150 preguntas) no tiene sesgo por selección de datos.

Rendimiento (RTX 5050 Laptop, 8 GB VRAM): ~70 tokens/s en texto corto, ~52 tokens/s en textos largos, 3,6 GB de VRAM con contexto de 32K y caché q8.

## Requisitos de hardware

- VRAM: ~3,6 GB en Q4_K_M con contexto de 32.768 y caché q8 (medido en RTX 5050 Laptop, 8 GB).
- GPU recomendadas: RTX 5050 Laptop y superiores; cualquier GPU con 6-8 GB es suficiente para Q4_K_M en contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 3060/4060/5050 de 8 GB o superiores. El autor recomienda GPU de 8 GB para contexto fijo de 32K.
- Despliegue: llama.cpp (con `--jinja`, soporte de Gemma 4 necesario, y `-ngl 99`), llama-server. Ollama y LM Studio no probados por el autor.
- Muestreo recomendado: `temperature 0.6`, `top_p 0.95`, `top_k 20`, `min_p 0`, thinking off.
- Latencia y throughput: ~70 tok/s en textos cortos, ~52 tok/s en textos largos en RTX 5050 Laptop (medido por el autor).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kagan-Yildirim-4B v0.9 | 7,5B totales (4B efectivos) | 32.768 | CC BY-NC 4.0 | GGUF en HF |
| Gemma 4 E4B-it (base) | 4B efectivos | 32K (según el uso declarado) | Gemma Terms of Use | GGUF, safetensors en HF |
| Qwen3.5-4B (base anterior de v0.8b) | no disponible | no disponible | no disponible | no disponible |
| Otros ajustes QLoRA en turco | no disponible | no disponible | variable | variable |

El autor no publica comparativas con modelos externos. La comparativa más directa es contra su propio base (Gemma 4 E4B-it): el ajuste gana en uso de herramientas, resistencia a prompt injection y adherencia a reglas, y pierde en ayuda general y en tasa de invención (13,2 vs 8,8 en la tasa base; en el payoff de "no inventar" el base obtiene 43,0 y v0.9 54,0, con la advertencia de que la tasa mide fallos y la puntuación mide aciertos). Frente al modelo base, la ventaja clara está en comportamiento, no en conocimiento general (75,0 vs 78,1 en tests turcos).

## Limitaciones y advertencias

- Sesgos: entrenado sobre un dataset de 1.894 ejemplos muy focalizado en conducta; puede reflejar sesgos del autor y de los datos de partida.
- Alucinación: tasa de invención del 13,2% en la batería de conducta. Erra en listas y topónimos, y lo afirma con seguridad. Puede negar eventos desconocidos en lugar de buscar, y leer mal resultados de búsqueda.
- Contexto e idioma: declarado solo turco; los casos en inglés miden 76,3% pero no es un idioma soportado oficialmente. Contexto 32K asumido por el autor, no confirmado en la model card.
- Licencia: CC BY-NC 4.0 prohíbe uso comercial. Contacto para licencia comercial: iletisim@aktenak.
- Producción: la confirmación de acciones de riesgo debe implementarse en la aplicación cliente (el modelo solo pide confirmación). El modelo puede retractarse ante objeciones incorrectas del usuario (peor que v0.8b en ese punto). En conversaciones largas puede confundir su identidad y decir "Gemma 4" en lugar de "Yıldırım". El "4B" del nombre corresponde al tamaño efectivo del base, no al total (7,5B), y queda por debajo de modelos mayores en salud, derecho y finanzas; consultar a un especialista.
- Evaluación: métricas únicas de un solo entrenamiento con evaluador automático; variaciones de varios puntos entre repeticiones.

## Enlaces

- Hugging Face: https://huggingface.co/Aktenak/Kagan-Yildirim-4B
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Licencia: https://creativecommons.org/licenses/by-nc/4.0/deed.tr
- Contacto comercial: iletisim@aktenak
