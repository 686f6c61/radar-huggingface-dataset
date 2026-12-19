# Adel9st/Eldrade-9B-Turkish-Offensive-Cybersecurity-v6

## Resumen

Eldrade-9B-Turkish-Offensive-Cybersecurity-v6 es un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.5-9B, desarrollado por el usuario Adel9st y publicado en Hugging Face bajo acceso restringido (gated). Está especializado en ciberseguridad ofensiva, pentesting, auditoría de código y red-team, con soporte específico para turco además del inglés. El modelo se distribuye con pesos en safetensors y GGUF, lo que facilita su despliegue en entornos locales mediante herramientas como Ollama o llama.cpp.

El modelo hereda la arquitectura Qwen3.5 (familia transformer con capacidades multimodales image-text-to-text, razonamiento con etiquetas think y tool calling) y añade un ajuste orientado a tareas de seguridad ofensiva. Su relevancia radica en cubrir un nicho poco habitual: modelos abiertos con competencia declarada en turco para tareas de seguridad, un idioma con escasa representación en modelos especializados de este dominio.

Al tratarse de un modelo con acceso restringido, su uso requiere aceptar las condiciones del repositorio en Hugging Face antes de descargar los pesos. La información pública disponible es limitada: no se detallan volúmenes de entrenamiento, composición del dataset ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), multimodal image-text-to-text |
| Parametros totales | 9B (según nombre del modelo; no verificado en la información disponible) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuye GGUF, cuantizaciones concretas no especificadas) |
| Idiomas soportados | Inglés (en) y turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen3.5-9B, un transformer de la familia Qwen3.5 con soporte multimodal image-text-to-text, razonamiento con etiquetas think y tool calling. El ajuste fino está orientado a ciberseguridad ofensiva, pentesting, auditoría de código y red-team, según las etiquetas del repositorio.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de ajuste, ni si se emplearon técnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones técnicas específicas introducidas por este fine-tune más allá de las heredadas del modelo base. El tamaño del repositorio (25,3 GB) es coherente con la distribución de pesos en múltiples formatos (safetensors y GGUF), aunque no se detalla el desglose.

## Capacidades

- Generación de texto en inglés y turco.
- Razonamiento con modo de pensamiento (etiquetas think).
- Soporte de tool calling / function calling (heredado de Qwen3.5).
- Capacidades multimodales image-text-to-text (heredadas del modelo base).
- Especialización declarada en ciberseguridad ofensiva: pentesting, red-team, auditoría de código.
- Soporte de agentes y razonamiento multi-paso (según etiquetas del repositorio).
- Compatibilidad con endpoints y despliegue tipo Ollama.

## Casos de uso

- Auditoría de código de seguridad: el modelo puede revisar fragmentos de código en busca de vulnerabilidades comunes (inyección, desbordamientos, malas prácticas criptográficas) y proponer correcciones, aprovechando su especialización declarada en code-audit.
- Pentesting asistido: generación de comandos, payloads de prueba y guías de enumeración en entornos controlados, con soporte de tool calling para integrarse en flujos automatizados.
- Red-team en turco: redacción de informes y análisis de hallazgos en turco, un idioma con poca cobertura en modelos especializados de seguridad.
- Formación y concienciación: explicación de técnicas de ataque y defensa en inglés y turco para equipos de seguridad, con modo de razonamiento para desglosar pasos.
- Análisis de imágenes de documentación técnica: al heredar capacidades image-text-to-text, puede procesar capturas de configuración o diagramas de red y extraer información relevante.
- Asistente de agentes de seguridad: integración en pipelines con tool calling para consultar APIs, ejecutar comprobaciones y resumir resultados multi-paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de 9B, la inferencia en FP16 requeriría aproximadamente 18-20 GB de VRAM, y en cuantizaciones GGUF de 4-8 bits podría situarse en torno a 6-10 GB; estos valores son estimaciones generales, no datos del repositorio.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño, cabría en GPUs consumer de gama alta (por ejemplo, RTX 4090 con 24 GB) en cuantizaciones reducidas, y en GPUs de datacenter (A100, H100) en precisión completa.
- Cabe en consumer GPU: probablemente sí en cuantizaciones GGUF de 4-8 bits, aunque no se confirma en la información disponible.
- Opciones de despliegue: transformers, Ollama (etiqueta presente), llama.cpp (por disponibilidad de GGUF), y endpoints compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eldrade-9B-Turkish-Offensive-Cybersecurity-v6 | 9B (según nombre) | No disponible | Sin benchmarks publicados | Apache 2.0 | Gated en Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | No disponible en esta ficha | Apache 2.0 (según modelo base) | Público en Hugging Face |
| Alternativas especializadas en ciberseguridad de 7-9B | No disponible | No disponible | No disponible | Variable | Variable |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- Especialización en ciberseguridad ofensiva: el uso debe limitarse a entornos autorizados y legales; existe riesgo de uso indebido en actividades no consentidas.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar comandos, payloads o explicaciones incorrectas; requiere validación humana en contextos de seguridad.
- Cobertura lingüística limitada a inglés y turco; no se garantiza calidad en otros idiomas.
- Sin benchmarks publicados: no hay evidencia cuantitativa del rendimiento en tareas de seguridad ni en tareas generales.
- Longitud de contexto no documentada: limita la planificación de casos de uso con documentos extensos.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y las condiciones del repositorio gated pueden imponer restricciones adicionales que deben revisarse.
- Datos de entrenamiento no documentados: no se puede evaluar la composición del dataset ni posibles sesgos heredados.

## Enlaces

- Hugging Face: https://huggingface.co/Adel9st/Eldrade-9B-Turkish-Offensive-Cybersecurity-v6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
