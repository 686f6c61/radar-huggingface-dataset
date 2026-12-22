# Adel9st/Eldrade-9B-Turkish-Offensive-Cybersecurity-v7

## Resumen

Eldrade-9B-Turkish-Offensive-Cybersecurity-v7 es un modelo de lenguaje de 9B parámetros derivado de Qwen/Qwen3.5-9B mediante ajuste fino y cuantización, publicado por el usuario Adel9st en Hugging Face. Está especializado en ciberseguridad ofensiva (red team, pentesting, auditoría de código) con soporte específico para turco e inglés, e incluye capacidades de razonamiento con modo thinking, tool calling y procesamiento image-text-to-text.

El modelo se distribuye bajo licencia Apache 2.0, con acceso restringido (gated) que requiere aceptar condiciones en Hugging Face. El repositorio ocupa 25,3 GB y ofrece pesos en safetensors y GGUF, lo que permite despliegue tanto en transformers como en entornos locales tipo Ollama o llama.cpp. Su relevancia radica en cubrir un nicho poco atendido: asistencia ofensiva de seguridad en turco, un idioma con escasa representación en modelos especializados de este tipo.

La información pública disponible es limitada: no se detallan datos de entrenamiento, benchmarks ni hiperparámetros, por lo que esta ficha marca explícitamente como "no disponible" todo aquello que no consta en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.5-9B); detalles internos no disponibles |
| Parametros totales | 9B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (incluido en el repo); niveles concretos no disponibles |
| Idiomas soportados | en, tr |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer de 9B parámetros, y se presenta como un ajuste fino orientado a ciberseguridad ofensiva con capacidades multimodales (pipeline image-text-to-text) y de razonamiento (tags think). La model card etiqueta el modelo con términos como red-team, offensive-security, pentesting, code-audit, reasoning, thinking y tool-calling, lo que sugiere un entrenamiento orientado a tareas de auditoría y explotación asistida.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). Tampoco se documenta si el ajuste fino fue completo o mediante LoRA/QLoRA, ni qué método de cuantización se aplicó para generar los GGUF. Todos estos datos deben considerarse no disponibles.

## Capacidades

- Generación de texto y razonamiento en modo thinking (etiquetas think).
- Soporte de tool calling / function calling.
- Capacidades multimodales image-text-to-text (según el pipeline declarado).
- Especialización en ciberseguridad ofensiva: red team, pentesting y auditoría de código.
- Soporte multilingüe limitado a inglés y turco.
- Capacidad de conversación multi-turno (pipeline conversational).
- Compatibilidad con endpoints (tag endpoints_compatible) y despliegue en Ollama.
- No se documentan capacidades de audio, visión detallada ni agentes multi-paso más allá de lo inferible de las etiquetas.

## Casos de uso

- Auditoría de código en turco: el modelo puede revisar fragmentos de código y señalar vulnerabilidades comunes (inyección SQL, XSS, deserialización insegura) explicando el hallazgo en turco, gracias a su especialización en code-audit y su soporte de idioma tr.
- Asistencia en pruebas de penetración: generación de payloads y checklists de reconocimiento en entornos controlados, aprovechando su orientación red-team y su modo thinking para razonar sobre la cadena de ataque.
- Formación y concienciación en seguridad: creación de escenarios de laboratorio y explicaciones didácticas de técnicas ofensivas para equipos de seguridad turcos, con salida en inglés o turco.
- Automatización de triaje de vulnerabilidades: integración vía tool calling en pipelines que consultan bases de datos CVE y resumen el impacto, usando el modelo como capa de razonamiento.
- Análisis de informes y logs: resumen y correlación de hallazgos de escaneos (Nmap, Nessus) en conversaciones multi-turno con contexto amplio (longitud exacta no disponible).
- Evaluación de configuraciones: revisión de ficheros de configuración (Docker, Kubernetes, nginx) para detectar malas prácticas de seguridad, con salida estructurada gracias al soporte de function calling.
- Soporte bilingüe en equipos mixtos: traducción y adaptación de recomendaciones de seguridad entre inglés y turco en flujos de trabajo de red team.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; como referencia general para un modelo de 9B, la inferencia en FP16 requeriría del orden de 18-20 GB, y en cuantizaciones GGUF de 4-5 bits del orden de 6-8 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no especificadas por el autor; por tamaño, cabría en GPUs consumer de 12-24 GB (RTX 3090, 4090) en cuantización, y en A100/H100 para FP16.
- Cabe en GPU consumer: probablemente sí en cuantización GGUF, aunque no está documentado.
- Opciones de despliegue: transformers, GGUF (llama.cpp), Ollama (tag explícito), endpoints compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eldrade-9B-Turkish-Offensive-Cybersecurity-v7 | 9B | no disponible | Ciberseguridad ofensiva, tr/en | apache-2.0 | Gated en HF |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | Propósito general | no disponible en esta ficha | Público en HF |
| Alternativas especializadas en seguridad | no disponible | no disponible | Ciberseguridad | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con benchmarks; la comparación se limita a parámetros, enfoque y licencia.

## Limitaciones y advertencias

- Riesgo de alucinación: como todo LLM de 9B, puede generar payloads o explicaciones incorrectas; requiere validación humana en entornos de seguridad.
- Uso dual: el modelo está orientado a ciberseguridad ofensiva; su uso debe restringirse a entornos autorizados y con fines legales.
- Sesgos: no documentados; el ajuste fino en un nicho concreto puede degradar capacidades generales respecto al modelo base.
- Cobertura de idiomas limitada a inglés y turco; rendimiento en castellano no garantizado.
- Longitud de contexto no documentada, lo que dificulta planificar casos de uso con documentos extensos.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar.
- Datos de entrenamiento y benchmarks ausentes: no es posible verificar calidad ni reproducibilidad.
- Licencia Apache 2.0 permite uso comercial, pero el uso ofensivo puede incumplir normativas locales; revisar legislación aplicable.
- Tamaño del repo (25,3 GB) implica requisitos de almacenamiento considerables.

## Enlaces

- Hugging Face: https://huggingface.co/Adel9st/Eldrade-9B-Turkish-Offensive-Cybersecurity-v7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
