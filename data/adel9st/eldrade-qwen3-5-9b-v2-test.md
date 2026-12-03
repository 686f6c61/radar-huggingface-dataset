# Adel9st/Eldrade-Qwen3.5-9B-v2-test

## Resumen

Eldrade-Qwen3.5-9B-v2-test es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-9B, publicado por el usuario Adel9st en Hugging Face. El modelo está orientado a tareas de ciberseguridad ofensiva y defensiva: red-team, auditoría de código, razonamiento y análisis de seguridad, según declaran sus etiquetas. Se distribuye bajo licencia Apache 2.0, aunque el acceso al repositorio está restringido (gated) y requiere aceptar condiciones en la plataforma.

Con 9.409.813.744 parámetros (aproximadamente 9,4 mil millones), se trata de un modelo denso de la familia Qwen3.5, heredando la arquitectura transformer del modelo base. Soporta modalidad image-text-to-text, tool calling, modo thinking y generación conversacional. Los idiomas declarados son inglés y turco, lo que sugiere un ajuste orientado a una comunidad lingüística concreta.

Es relevante por su especialización vertical en seguridad y por su doble formato de pesos (safetensors y GGUF), que facilita despliegue tanto en entornos de servidor como en local mediante Ollama o llama.cpp. No obstante, la ausencia de benchmarks publicados y el escaso historial del autor exigen cautela antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (disponible en el repo); otras no disponibles |
| Idiomas soportados | en, tr |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer denso de aproximadamente 9,4 mil millones de parámetros. Las etiquetas del repositorio indican soporte de razonamiento con modo thinking, tool calling y entrada multimodal image-text-to-text, capacidades heredadas del modelo base. El ajuste fino se orienta a dominios de ciberseguridad (red-team, offensive-security, code-audit) y razonamiento.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o SFT. Tampoco se detalla ninguna innovación técnica propia más allá de las capacidades del modelo base. El repositorio incluye pesos en safetensors y GGUF, lo que indica que se ha realizado al menos una conversión a formato cuantizado para inferencia local.

## Capacidades

- Generación de texto y conversación multi-turno.
- Razonamiento con modo thinking (etiquetas think).
- Tool calling / function calling.
- Razonamiento multi-paso orientado a agentes.
- Entrada multimodal image-text-to-text (visión según etiquetas del repo).
- Especialización en ciberseguridad: red-team, análisis ofensivo, auditoría de código.
- Generación y revisión de código.
- Capacidades multilingües limitadas a inglés y turco según la model card.
- Compatibilidad con endpoints (tag endpoints_compatible) y despliegue vía Ollama.

## Casos de uso

- Auditoría de código de seguridad: el modelo puede revisar fragmentos de código en busca de vulnerabilidades (inyección SQL, XSS, desbordamientos) y proponer parches, aprovechando su ajuste en code-audit y su capacidad de razonamiento multi-paso.
- Ejercicios de red-team controlados: generación de escenarios de ataque, análisis de superficies de exposición y redacción de informes de pentesting en entornos autorizados, gracias a su especialización ofensiva.
- Asistente de triaje de alertas SOC: clasificación y explicación de alertas de seguridad en conversaciones multi-turno, con soporte de tool calling para consultar APIs de SIEM.
- Análisis de imágenes de capturas o diagramas de red: al soportar image-text-to-text, puede interpretar capturas de pantalla de paneles o diagramas y describir riesgos potenciales.
- Generación de reglas y firmas de detección: redacción de reglas YARA, Sigma o Snort a partir de descripciones de comportamiento malicioso, apoyándose en el modo thinking para justificar cada regla.
- Formación y concienciación en seguridad: simulación de conversaciones de ingeniería social para entrenamiento de empleados, con control de tono y contexto largo.
- Integración en pipelines de CI/CD: uso mediante tool calling para bloquear merges que introduzcan patrones inseguros detectados por el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 19-20 GB (9,4 mil millones de parámetros × 2 bytes), más overhead de contexto.
- VRAM estimada en cuantización GGUF Q4: aproximadamente 6-7 GB; en Q8: aproximadamente 10-11 GB.
- GPU recomendadas para FP16: A100 40 GB, H100, L40S, RTX A6000.
- GPU consumer: cabe en RTX 4090 (24 GB) en FP16 ajustado o en cuantizaciones Q4/Q8; en RTX 3090 (24 GB) de forma similar; en GPUs de 8-12 GB solo mediante GGUF Q4.
- Opciones de despliegue: transformers, llama.cpp, Ollama (tag ollama), vLLM y TGI previsiblemente compatibles al ser un transformer estándar de Qwen3.5, aunque no se confirma en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Eldrade-Qwen3.5-9B-v2-test | 9,4 B | no disponible | Apache 2.0 | Ciberseguridad, red-team | Gated en HF |
| Qwen/Qwen3.5-9B (base) | ~9,4 B | no disponible | Apache 2.0 | Propósito general | Público en HF |
| Modelos de seguridad especializados de 7-9 B | variable | variable | variable | Seguridad | variable |

La comparación directa con alternativas especializadas en ciberseguridad no está disponible en la información proporcionada. El principal referente es su propio modelo base, del que hereda arquitectura y licencia, pero del que se diferencia por el ajuste vertical y los formatos GGUF.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente al modelo base.
- Riesgo elevado de alucinación en dominios de seguridad: las recomendaciones ofensivas pueden ser incorrectas o peligrosas si se aplican sin validación humana.
- Especialización ofensiva: el uso para red-team debe limitarse a entornos autorizados; existe riesgo de uso indebido.
- Idiomas limitados a inglés y turco según la model card; el rendimiento en castellano no está garantizado.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas de contexto largo sin verificación previa.
- Autor con historial escaso (0 descargas, 0 likes en el momento de la ficha): madurez y mantenimiento inciertos.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base Qwen3.5-9B para uso comercial.
- No se documentan sesgos conocidos; se recomienda evaluación propia antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/Adel9st/Eldrade-Qwen3.5-9B-v2-test
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
