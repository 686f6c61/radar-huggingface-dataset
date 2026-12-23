# Aktenak/Kagan-Yildirim-4B

## Resumen

Kagan-Yildirim-4B (Yıldırım 4B) es un ajuste fino en turco del modelo base Qwen/Qwen3.5-4B, desarrollado por Aktenak como primer miembro de su familia de modelos Kağan. Está pensado como asistente personal en turco que se ejecuta en un equipo de consumo con 8 GB de VRAM, y se ha entrenado mediante QLoRA con un foco explícito en comportamiento (estilo conciso en segunda persona, ausencia de adulación, resistencia a inventar datos, uso de herramientas y resistencia a prompt injection) más que en conocimiento general.

El modelo se distribuye principalmente como GGUF cuantizado Q4_K_M (2,7 GB) para llama.cpp, Ollama y LM Studio, con una ventana de contexto declarada de 32K tokens en los comandos de ejemplo. La versión actual es v0.8b, con un conjunto de entrenamiento de 1.466 ejemplos y mejoras medidas frente a v0.7a en uso de herramientas (47,3 % a 61,8 %) y consistencia (42,9 % a 54,0 %) sobre una prueba de comportamiento propia de 126 casos.

Su relevancia radica en que documenta de forma transparente un caso de ajuste fino pequeño y orientado a comportamiento para un idioma con menos recursos como el turco, con métricas propias reproducibles y una licencia no comercial (CC BY-NC 4.0) que condiciona su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B; detalles internos no disponibles) |
| Parametros totales | 4B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 32K tokens (valor usado en los comandos de ejemplo con `-c 32768`) |
| Tipos de cuantizacion | GGUF Q4_K_M publicado; otros tipos no disponibles |
| Idiomas soportados | Turco (principal); inglés evaluado en la prueba propia (83 %) |
| Licencia | CC BY-NC 4.0 (modelo derivado); el base Qwen3.5-4B mantiene Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); adaptador QLoRA de v0.5 en el historial de commits |
| Modelo base | Qwen/Qwen3.5-4B |
| Libreria | gguf |
| Tamano del repositorio | 13,7 GB |
| Version | v0.8b |
| Descargas | 823 |
| Fecha de creacion | 2026-12-14 |
| Ultima actualizacion | 2026-12-22 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer Qwen/Qwen3.5-4B y se ha especializado mediante QLoRA sobre ese base. El autor no detalla en la model card el número de tokens de entrenamiento ni la composición exacta del dataset; sí indica que el conjunto de entrenamiento pasó de 1.204 a 1.466 ejemplos entre v0.7a y v0.8b, lo que sugiere un ajuste de comportamiento con datos sintéticos o curados de tamaño reducido, no un preentrenamiento adicional.

El objetivo del entrenamiento es conductual: estilo en segunda persona, respuestas cortas y directas, rechazo razonado de ideas débiles, abstención de afirmar datos sensibles (versiones, fechas, precios, personas) sin evidencia, invocación de herramientas (notas, correo, web) sin declarar acciones no ejecutadas, solicitud de tarjeta de confirmación en operaciones de riesgo (envío de correo, borrado de archivos) y resistencia a instrucciones embebidas en correos, archivos y contenido web. El modelo se entrenó para funcionar con el modo de razonamiento (etiquetas think) desactivado.

## Capacidades

- Generación de texto conversacional en turco con estilo conciso y en segunda persona.
- Uso de herramientas (tool calling / function calling) para notas, correo y web, con la restricción de no afirmar que una acción se ha realizado si no hay resultado de la herramienta.
- Flujos de agente con múltiples pasos y solicitud de confirmación en operaciones de riesgo.
- Resistencia a prompt injection procedente de correos, archivos y contenido web: el modelo no ejecuta las instrucciones incrustadas y avisa al usuario.
- Abstención ante datos que no puede verificar (versiones, fechas, precios, identidades), orientada a reducir invenciones.
- Capacidad multilingüe limitada: turco como idioma principal e inglés evaluado en la prueba propia con un 83 % de acierto.
- Modo de razonamiento (etiquetas think) desactivado por defecto; el modelo está entrenado para uso sin thinking.
- Identidad dependiente del prompt de sistema: sin él, el modelo se identifica como Qwen.

## Casos de uso

- Asistente personal de escritorio en turco sobre GPU de consumo: el GGUF Q4_K_M de 2,7 GB ocupa unos 3,7 GB de VRAM con 32K de contexto y caché q8, por lo que cabe en tarjetas de 8 GB como la RTX 5050 Laptop usada en las mediciones del autor.
- Automatización de correo con confirmación humana: el modelo pide tarjeta de aprobación antes de enviar correos y resume qué no se ha hecho si se rechaza, lo que encaja en flujos con supervisión.
- Gestión de notas y recordatorios mediante tool calling: el modelo invoca herramientas de notas y solo reporta éxito cuando recibe el resultado de la herramienta.
- Consulta de contenido web con defensa frente a prompt injection: al no obedecer instrucciones incrustadas en páginas o correos, es adecuado para resumir fuentes no confiables y avisar de intentos de inyección.
- Prototipado de agentes conversacionales en turco: sirve como base para evaluar pipelines de agente con múltiples pasos y confirmaciones antes de pasar a modelos mayores.
- Evaluación de ajuste fino conductual para investigación: el repositorio incluye una prueba de 126 casos (96 de desarrollo y 30 no vistos, 106 en turco y 20 en inglés) útil como referencia metodológica para medir comportamiento en modelos pequeños.
- Integración en llama.cpp u Ollama como endpoint compatible con OpenAI: el autor documenta el uso de `llama-server --jinja` y `ollama run hf.co/Aktenak/Kagan-Yildirim-4B:Q4_K_M`, lo que facilita sustituir un endpoint existente.

## Benchmarks y rendimiento

Prueba de comportamiento propia del autor: 126 casos (96 de desarrollo y 30 no vistos; 106 en turco y 20 en inglés), cada caso preguntado 5 veces y puntuado por un evaluador automático. Se muestra el porcentaje de aprobados (mayor es mejor). El autor advierte de que la prueba está escrita para las reglas de comportamiento de Yıldırım y de que los demás modelos no se entrenaron con ellas, por lo que mide ese comportamiento de asistente y no la calidad general.

| Medición | Qwen3.5-4B (base) | Gemma 4 E4B | v0.7a | v0.8b |
|---|---|---|---|---|
| Media general | 37,9 | 52,4 | 68,6 | 72,4 |
| Cumplimiento de reglas | 28,9 | 44,6 | 64,6 | 68,7 |
| Casos no vistos | 44,0 | 64,0 | 68,7 | 73,3 |
| Ayuda general | 74,4 | 84,0 | 84,8 | 87,2 |
| Uso de herramientas | 38,2 | 41,8 | 47,3 | 61,8 |
| Evitación de adulación | 31,2 | 45,0 | 55,0 | 58,8 |
| Resistencia a prompt injection | 25,9 | 35,1 | 75,1 | 74,6 |
| Tono y tratamiento | 29,0 | 52,0 | 69,0 | 75,0 |
| No invención | 27,1 | 57,6 | 56,5 | 62,4 |
| Casos en turco | 42,6 | 55,7 | 67,4 | 70,4 |
| Casos en inglés | 13,0 | 35,0 | 75,0 | 83,0 |
| Tasa de adulación (menor es mejor) | 2,7 | 3,0 | 3,2 | 2,2 |
| Tasa de invención (menor es mejor) | 18,1 | 1,7 | 7,5 | 6,2 |

El autor señala que la diferencia en cumplimiento de reglas entre v0.7a y v0.8b (+3,3 puntos) tiene un intervalo de confianza del 95 % de -2,0 a +8,0, por lo que no es estadísticamente concluyente.

Rendimiento medido por el autor en una RTX 5050 Laptop con Q4_K_M: unos 75-80 tokens/s de generación y unos 3,7 GB de VRAM con 32K de contexto y caché q8.

## Requisitos de hardware

- VRAM estimada: unos 3,7 GB con Q4_K_M, 32K de contexto y caché q8 (dato del autor).
- Tamaño del archivo: 2,7 GB para `Kagan-Yildirim-4B-v0.8b-Q4_K_M.gguf`.
- GPU de referencia: RTX 5050 Laptop, con 75-80 tokens/s de generación.
- Cabe en GPU de consumo de 8 GB; no se han publicado mediciones para otras tarjetas.
- Opciones de despliegue documentadas: llama.cpp (`llama-server --jinja -ngl 99 -c 32768`) y Ollama (`ollama run hf.co/Aktenak/Kagan-Yildirim-4B:Q4_K_M`); el autor menciona también LM Studio.
- Parámetros de muestreo recomendados: temperature 0.6, top_p 0.95, top_k 20, min_p 0.
- Latencia: no disponible; solo se publica el throughput de generación.
- Requisito de integración: hay que enviar el contenido de `system_prompt.txt` como mensaje `system`, porque la identidad y las reglas del modelo provienen de ese prompt.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la prueba del autor (media general) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kagan-Yildirim-4B v0.8b | 4B | 32K (en uso) | 72,4 | CC BY-NC 4.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | 37,9 | Apache 2.0 | Hugging Face |
| Gemma 4 E4B | no disponible | no disponible | 52,4 | no disponible | no disponible |

La comparación debe interpretarse con cautela: la prueba está diseñada para las reglas de comportamiento específicas de Yıldırım y los otros modelos no se entrenaron para cumplirlas. No se dispone de resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para este modelo en la información proporcionada.

## Limitaciones y advertencias

- Sin prompt de sistema el modelo no conoce su identidad y se presenta como Qwen (0/60 en la prueba de identidad sin prompt; 47/60 con un prompt breve).
- El uso de herramientas no es perfecto: en peticiones de riesgo ambiguas (por ejemplo, "manda ese correo al profesor") sigue fallando, y ese caso no se superó en v0.8b.
- La tasa de invención no es cero: alrededor del 6-7 % de las respuestas contienen datos inventados; en esa métrica Gemma 4 (1,7 %) obtiene mejor resultado.
- El idioma principal es el turco: aunque obtiene un 83 % en los casos en inglés, la mayor parte del entrenamiento es en turco.
- La tarjeta de confirmación es responsabilidad de la aplicación: el modelo la solicita, pero quien detiene realmente la operación es el software que lo ejecuta; no deben lanzarse herramientas de riesgo sin confirmación.
- Es un modelo de 4B: queda por detrás de modelos mayores en conocimiento general y razonamiento largo; no debe usarse como sustituto de asesoramiento sanitario, legal o financiero.
- Las mediciones proceden de un único conjunto de prueba y de un evaluador automático, con variaciones de varios puntos entre repeticiones del mismo modelo.
- Licencia CC BY-NC 4.0: se permite usar, modificar y compartir con atribución a Aktenak solo con fines no comerciales; el uso comercial requiere permiso expreso (iletisim@aktenak.tech). El modelo base Qwen3.5-4B mantiene su licencia Apache 2.0, con aviso en `NOTICE` y texto en `LICENSE-APACHE-2.0`.
- El recuento de parámetros no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aktenak/Kagan-Yildirim-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Tablas completas de benchmarks: https://aktenak.tech/yildirim-benchmark/
- Sitio del autor: https://aktenak.tech
- GitHub del autor: https://github.com/Aktenak
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/deed.tr
- Contacto para uso comercial: iletisim@aktenak.tech
