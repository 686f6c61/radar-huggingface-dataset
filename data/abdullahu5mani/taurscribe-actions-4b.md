# Abdullahu5mani/Taurscribe-Actions-4B

## Resumen

Taurscribe Actions 4B es un ajuste fino (fine-tune) de Qwen/Qwen3.5-4B orientado a la extracción estructurada de tareas pendientes a partir de transcripciones de reuniones. El modelo recibe una transcripción y devuelve un JSON con los action items abiertos, incluyendo tarea, responsable, fecha límite, tipo (committed, requested o tentative), turnos de origen y una cita textual de evidencia. Lo publica el usuario Abdullahu5mani bajo licencia Apache 2.0.

El ajuste se realizó mediante LoRA (rango 32, alpha 64) sobre todas las capas lineales del modelo de lenguaje, durante 2 épocas, con el mejor checkpoint en el paso 800, y posteriormente se fusionó en los pesos completos en formato safetensors. El modelo base Qwen3.5-4B aporta la ventana de contexto y las capacidades multilingües del backbone, aunque el ajuste se ha entrenado exclusivamente en inglés y solo con texto: los pesos de visión del modelo base permanecen sin modificar.

Su relevancia radica en que ofrece una tarea muy concreta (extracción de action items con evidencia verificable) en un tamaño de 4B parámetros, ejecutable en hardware de consumo mediante cuantización, lo que facilita integrarlo en flujos de transcripción de reuniones sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-4B) con LoRA fusionado |
| Parametros totales | 4.539.265.536 (aproximadamente 4,54B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF (versiones cuantizadas en el repo Abdullahu5mani/Taurscribe-Actions-4B-GGUF); safetensors en precision completa |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo separado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer decoder-only de aproximadamente 4,54B parámetros. Sobre él se aplicó un ajuste fino con LoRA de rango 32 y alpha 64 en todas las capas lineales del modelo de lenguaje, durante 2 épocas, seleccionando el checkpoint del paso 800 como mejor modelo. Posteriormente, los adaptadores LoRA se fusionaron en los pesos completos, dando lugar a los safetensors publicados.

El entrenamiento se realizó únicamente con datos de texto en inglés, centrados en transcripciones de reuniones y sus correspondientes action items anotados. No se modificaron los pesos de visión del modelo base. La model card indica que la inferencia debe hacerse con decodificación greedy y con el prompt fijo descrito en la tarjeta del repositorio GGUF, que también contiene la gramática JSON y la metodología de evaluación. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Extracción de action items desde transcripciones de reuniones en formato JSON estructurado.
- Identificación por elemento de: tarea, responsable (owner), fecha límite (deadline), tipo (committed, requested o tentative), turnos de origen y cita textual de evidencia.
- Generación de texto conversacional heredada del modelo base Qwen3.5-4B.
- Capacidad de visión heredada del modelo base, aunque no fue entrenada ni ajustada en esta tarea.
- Soporte multilingüe limitado al inglés en la tarea ajustada (el backbone puede tener más idiomas, pero el fine-tune es solo en inglés).
- No se documenta soporte explícito de tool calling, function calling ni modo de razonamiento con etiquetas think en la información disponible.

## Casos de uso

- Resumen operativo de reuniones: el modelo procesa la transcripción completa y devuelve una lista JSON de tareas pendientes con responsable y plazo, lista para volcar en un gestor de tareas (Jira, Linear, Asana) mediante un conector.
- Automatización de seguimiento post-reunión: integrado en un pipeline que transcribe audio (por ejemplo, con Whisper) y luego llama a Taurscribe Actions 4B para generar el resumen de compromisos y enviarlo por correo o Slack.
- Auditoría de compromisos con evidencia: al devolver la cita textual y los turnos de origen, permite verificar manualmente cada action item extraído, útil en entornos legales, de consultoría o de cumplimiento.
- Clasificación de compromisos por tipo: distinguir entre tareas comprometidas (committed), solicitadas (requested) y tentativas (tentative) permite priorizar el seguimiento y separar obligaciones firmes de propuestas.
- Asistente de gestión de proyectos: alimentar un tablero Kanban con las tareas extraídas de reuniones recurrentes de equipo, manteniendo trazabilidad con la fuente original.
- Despliegue local en entornos con requisitos de privacidad: al ser un modelo de 4B con versiones GGUF, puede ejecutarse en portátiles o estaciones de trabajo sin enviar transcripciones confidenciales a servicios en la nube.
- Generación de actas estructuradas: combinar la salida JSON con plantillas para producir actas de reunión con secciones de decisiones y acciones pendientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card menciona que el repositorio GGUF contiene la evaluación del modelo, pero no se incluyen cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 9-10 GB para los pesos, más overhead de contexto y activaciones (en torno a 12-14 GB en total).
- VRAM estimada con cuantización GGUF Q4_K_M: aproximadamente 3-4 GB, apta para GPUs de consumo.
- GPUs recomendadas: A100, H100 o L40S para despliegue en producción con precisión completa; RTX 4090, RTX 3090 o RTX 4080 para cuantizaciones de 8 bits o menos.
- Cabe en GPU de consumo: sí, en configuraciones cuantizadas (Q4/Q5/Q8) en GPUs con 8 GB o más de VRAM.
- Opciones de despliegue: llama.cpp y Ollama para las versiones GGUF; vLLM y TGI para safetensors en servidores; transformers para inferencia directa.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Taurscribe Actions 4B | 4,54B | no disponible | Extraccion de action items de reuniones | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| Qwen/Qwen3.5-4B (base) | 4,54B | no disponible | Generacion de texto general y vision | Apache 2.0 | Hugging Face |
| Alternativas especializadas en extraccion de tareas | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base Qwen3.5-4B es el comparable más directo: comparte arquitectura, tamaño y licencia, pero Taurscribe añade el ajuste específico para salida JSON de action items. No se dispone de información sobre otros modelos especializados comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Entrenado únicamente en inglés: las transcripciones en otros idiomas pueden producir extracciones incompletas o incorrectas.
- El ajuste se realizó solo con texto; las capacidades de visión del modelo base no fueron entrenadas y no deben asumirse fiables en esta variante.
- La inferencia debe hacerse con decodificación greedy y el prompt fijo documentado en el repo GGUF; desviarse de ese formato puede degradar la calidad del JSON.
- Riesgo de alucinación en la cita de evidencia y en la atribución de responsables si la transcripción es ambigua o incompleta.
- No se han publicado benchmarks ni métricas de evaluación en la información disponible, por lo que el rendimiento real en producción no está cuantificado.
- El modelo tiene 26 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y el cumplimiento de la licencia del modelo base.
- El repo principal pesa 9,1 GB; para despliegue en producción se recomienda usar el repo GGUF con cuantizaciones.

## Enlaces

- Repositorio principal: https://huggingface.co/Abdullahu5mani/Taurscribe-Actions-4B
- Repositorio GGUF (prompt, gramática JSON y evaluación): https://huggingface.co/Abdullahu5mani/Taurscribe-Actions-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
