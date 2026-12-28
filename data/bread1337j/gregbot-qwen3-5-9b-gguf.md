# Bread1337j/gregbot-qwen3.5-9b-GGUF

## Resumen

GregBot Qwen3.5-9B (GGUF) es un ajuste fino de tipo hobby del modelo Qwen3.5-9B, publicado por el usuario Bread1337j. El modelo está entrenado sobre el texto de la wiki Greglore, la documentación de la comunidad de Minecraft GregTech, con el objetivo de reproducir el tono y el contenido de dicha wiki. No es un modelo de propósito general: es un adaptador especializado en un corpus de nicho.

Técnicamente se trata de un LoRA entrenado con Unsloth sobre Qwen3.5-9B y posteriormente convertido a GGUF en cuantización Q4_K_M, listo para su uso con Ollama. El modelo base aporta la arquitectura y el conocimiento general; el ajuste fino añade la "personalidad" y el vocabulario del universo Greglore.

Su relevancia es limitada y de carácter experimental: la model card advierte explícitamente de que el modelo inventa datos, incluidos nombres y fechas de personas reales mencionadas en la wiki, y que su salida debe tratarse como ficción. No hay descargas ni "likes" registrados en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Heredada de Qwen3.5-9B (no especificada en la model card); ajuste fino mediante LoRA |
| Parámetros totales | 9B (según el nombre del modelo base) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (único archivo publicado, `greglore.gguf`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | CC BY-SA 4.0 (modelo base Apache 2.0) |
| Formato de pesos | GGUF; incluye `Modelfile` para Ollama |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.5-9B, de la que esta ficha no dispone de detalles específicos en la información proporcionada (tipo de atención, número de capas, contexto máximo, etc.). El ajuste se realizó como un LoRA de 16 bits con Unsloth, aplicado sobre el modelo base congelado.

Los datos de entrenamiento consisten en texto de páginas de la wiki Greglore y pares de pregunta/respuesta generados a partir de ese texto por el propio modelo base. No se menciona el número de tokens empleados ni si hubo fases de RLHF o DPO. La model card indica que el modelo se entrenó con el modo de razonamiento desactivado (etiquetas think desactivadas en la interfaz) y recomienda ejecutarlo con `--think=false` en Ollama.

## Capacidades

- Generación de texto en inglés sobre temática Greglore y GregTech.
- Reproducción del estilo y vocabulario de la wiki Greglore.
- Respuestas a preguntas sobre contenido de la wiki (con riesgo alto de imprecisión).
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta capacidad multilingüe (solo `en`).
- No se documenta visión, audio ni otras modalidades.
- Modo de razonamiento desactivado en el entrenamiento; se recomienda usarlo con las etiquetas think desactivadas.

## Casos de uso

- Chat temático de la comunidad GregTech: el modelo responde en el tono de la wiki Greglore, adecuado para bots de Discord o IRC de la comunidad con fines recreativos.
- Generación de texto de ambientación o "lore" ficticio: útil para redactar borradores de artículos, descripciones de máquinas o entradas de wiki que luego se revisan manualmente.
- Prototipos de NPCs o personajes con trasfondo: el ajuste reproduce el estilo del corpus, aunque cualquier dato concreto debe tratarse como ficción.
- Asistente de nombres y terminología del universo GregTech: puede sugerir nombres de máquinas, procesos o conceptos coherentes con el vocabulario del corpus, siempre con revisión humana.
- Demostración educativa de LoRA + GGUF + Ollama: sirve como ejemplo mínimo de cómo ajustar un modelo de 9B sobre un corpus pequeño y desplegarlo localmente con Ollama.
- Pruebas de robustez frente a alucinación: dado que la model card advierte de invenciones frecuentes, puede usarse como caso de estudio en evaluación de fiabilidad de modelos ajustados con datos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: al estar en Q4_K_M, un modelo de ~9B ocupa del orden de 5-6 GB en disco y requiere aproximadamente 6-8 GB de VRAM para inferencia, aunque esta cifra es una estimación razonada y no está indicada por el autor.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabría en GPUs de consumo con 8 GB o más de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090). En GPUs de datacenter (A100, H100) funcionaría sin problema, aunque el modelo no está pensado para ese entorno.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 8 GB o más de VRAM gracias a la cuantización Q4_K_M.
- Despliegue: Ollama de forma nativa mediante el `Modelfile` incluido. Al ser GGUF, también debería poder cargarse con llama.cpp y, por extensión, con otros runners compatibles con GGUF, aunque el autor solo documenta Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GregBot Qwen3.5-9B GGUF (este) | 9B (base) | no disponible | sin benchmarks publicados | CC BY-SA 4.0 | Hugging Face, 0 descargas |
| Qwen3.5-9B (base) | 9B | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Modelos GGUF de nicho similares | no disponible | no disponible | no disponible | variable | no disponible |

No se dispone de información sobre alternativas directamente comparables (otros ajustes finos en GGUF de temática similar ni benchmarks del modelo base en esta ficha).

## Limitaciones y advertencias

- La model card advierte de que el modelo "inventa cosas": comete errores frecuentes en nombres, fechas y eventos, incluso sobre personas reales mencionadas en la wiki. Su salida debe tratarse como ficción.
- Riesgo elevado de alucinación, acentuado por tratarse de un ajuste fino sobre un corpus pequeño y con pares QA generados por el propio modelo base.
- Solo soporta inglés; no hay datos de calidad en otros idiomas.
- Licencia CC BY-SA 4.0: permite uso comercial con atribución y con obligación de compartir bajo la misma licencia las obras derivadas; además, los datos de entrenamiento provienen de una wiki con CC BY-SA 4.0, lo que refuerza esas obligaciones. El modelo base es Apache 2.0, por lo que conviene revisar la compatibilidad de licencias en un uso productivo.
- No se recomienda su uso en producción para tareas informativas sobre personas o hechos reales.
- No hay benchmarks, ni documentación de longitud de contexto, ni número de descargas que permitan validar su calidad.
- El modo de razonamiento debe mantenerse desactivado (`--think=false`) para el comportamiento para el que fue entrenado.

## Enlaces

- Hugging Face: https://huggingface.co/Bread1337j/gregbot-qwen3.5-9b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Wiki Greglore (datos de entrenamiento): https://greglore.miraheze.org/
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
