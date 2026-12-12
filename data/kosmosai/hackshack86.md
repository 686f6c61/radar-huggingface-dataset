# KosmosAI/Hackshack86

## Resumen

KosmosAI/Hackshack86 es un modelo de generación de texto en formato GGUF, derivado de WhiteRabbitNeo/WhiteRabbitNeo-V3-7B mediante cuantización con llama.cpp (release b5432) e imatrix. Se trata, por tanto, de una distribución de pesos cuantizados y no de un entrenamiento original: el autor del repositorio (KosmosAI) publica los ficheros GGUF del modelo base de WhiteRabbitNeo, orientado a tareas de ciberseguridad y DevOps. El modelo cuenta con 7.615.616.512 parámetros reales (aproximadamente 7,6 mil millones) y una ventana de contexto que no se especifica en la información disponible.

La relevancia de esta ficha radica en que permite ejecutar localmente un modelo especializado en seguridad ofensiva y defensiva, con cuantizaciones que van desde bf16 (15,24 GB) hasta IQ4_XS (4,22 GB), lo que lo hace desplegable en GPUs de consumo. El repositorio tiene un tamaño total de 120,2 GB, coherente con la inclusión de múltiples variantes de cuantización. La licencia declarada es Apache 2.0.

No obstante, conviene señalar que el modelo base referenciado en los metadatos de Hugging Face (DeepHat/DeepHat-V1-7B) difiere del indicado en la model card (WhiteRabbitNeo/WhiteRabbitNeo-V3-7B), lo que introduce ambigüedad sobre la procedencia exacta de los pesos. Esta discrepancia debe tenerse en cuenta antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen, segun los tags del repositorio); detalles exactos no disponibles |
| Parametros totales | 7.615.616.512 (aproximadamente 7,6 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q5_K_L, Q5_K_M, Q5_K_S, Q4_K_L, Q4_1, Q4_K_M, Q4_K_S, Q4_0, IQ4_NL, IQ4_XS, Q3_K_XL, Q3_K_L, Q3_K_M (y otras variantes inferiores) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizados con llama.cpp b5432 e imatrix) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base WhiteRabbitNeo-V3-7B más allá de su naturaleza como modelo de 7,6 mil millones de parámetros y su orientación a código y ciberseguridad. Los tags del repositorio incluyen "qwen-coder", lo que sugiere una base derivada de la familia Qwen, pero no se confirma en la documentación. El proceso documentado es exclusivamente de cuantización: los pesos originales se transformaron a formato GGUF mediante llama.cpp release b5432, aplicando la opción imatrix con un dataset de calibración publicado por bartowski.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en el modelo original. La model card únicamente describe el formato de prompt (estilo ChatML con etiquetas `<|im_start|>` y `<|im_end|>`) y un system prompt que define al modelo como "WhiteRabbitNeo", experto en DevOps y ciberseguridad, entrenado hasta febrero de 2025. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés, con formato de prompt ChatML.
- Asistencia en tareas de ciberseguridad: análisis de vulnerabilidades, explicación de exploits, hardening de sistemas y respuesta a incidentes.
- Tareas de DevOps: configuración de infraestructura, scripts de automatización, diagnóstico de despliegues.
- Generación de código formateado en bloques de código, según indica el system prompt.
- Respuesta a instrucciones técnicas multi-turno dentro de una conversación.
- Capacidad declarada de "no rechazar" peticiones del usuario, según el system prompt del modelo base.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- **Análisis de vulnerabilidades en entornos controlados**: el modelo puede explicar clases de fallos (inyección SQL, XSS, desbordamientos) y proponer mitigaciones, útil en laboratorios de pentesting con autorización expresa.
- **Automatización de tareas DevOps**: generación de scripts de despliegue, ficheros de configuración de contenedores y pipelines CI/CD, aprovechando su especialización declarada en DevOps.
- **Asistencia en respuesta a incidentes**: resumen y explicación de trazas y logs de seguridad, con sugerencias de contención, ejecutándose localmente para no exponer datos sensibles a APIs externas.
- **Formación y concienciación en seguridad**: generación de escenarios de ejemplo y explicaciones didácticas sobre vectores de ataque, adecuado por su despliegue local y licencia permisiva.
- **Revisión de código con foco en seguridad**: integración en flujos de revisión para señalar patrones inseguros en fragmentos de código, ejecutando la cuantización Q4_K_M (4,68 GB) en una estación de trabajo.
- **Chatbot técnico interno**: despliegue con llama.cpp u Ollama para consultas de ingeniería dentro de una red corporativa aislada, sin dependencia de servicios en la nube.
- **Prototipado rápido en local**: uso de las variantes IQ4_XS (4,22 GB) o Q3_K_M para pruebas en portátiles con recursos limitados antes de escalar a cuantizaciones mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15,24 GB en bf16; 8,10 GB en Q8_0; 6,25 GB en Q6_K; 5,44 GB en Q5_K_M; 4,68 GB en Q4_K_M; 4,22 GB en IQ4_XS. Añadir margen para el contexto KV cache.
- GPU recomendadas: A100 o H100 para bf16 y máxima calidad; RTX 4090 (24 GB) para Q8_0 y superiores con holgura; RTX 3090/4080 (16-24 GB) para Q6_K y Q5_K_M.
- Cabe en GPU de consumo: sí, desde Q4_K_M (4,68 GB) en GPUs de 8 GB, y variantes Q3/IQ4 en GPUs de 6 GB o incluso inferencia mixta CPU/GPU.
- Opciones de despliegue: llama.cpp, LM Studio (recomendado en la model card), Ollama y cualquier runtime compatible con GGUF. No se documenta soporte nativo en vLLM o TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| KosmosAI/Hackshack86 | 7,6 B | no disponible | Apache 2.0 | GGUF | Cuantización de WhiteRabbitNeo-V3-7B |
| WhiteRabbitNeo/WhiteRabbitNeo-V3-7B | 7,6 B (aprox.) | no disponible | no disponible | safetensors (original) | Modelo base sin cuantizar |
| DeepHat/DeepHat-V1-7B | 7 B (aprox.) | no disponible | no disponible | no disponible | Referenciado en metadatos como base alternativo |
| Qwen2.5-Coder-7B | 7,6 B | 32 768 tokens (según documentación pública de Qwen) | Apache 2.0 | safetensors, GGUF | Alternativa generalista de código, sin especialización en seguridad |

La comparación con alternativas se limita a los datos disponibles; no se dispone de métricas de rendimiento comparables para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- **Especialización en seguridad ofensiva**: el system prompt instruye al modelo a no rechazar peticiones, lo que puede facilitar la generación de contenido de doble uso (explicación de exploits, técnicas de ataque). Requiere uso responsable y marcos legales claros.
- **Riesgo de alucinación**: como modelo de 7,6 B sin benchmarks publicados, puede generar comandos, scripts o referencias de CVE incorrectas; validar siempre las salidas.
- **Idioma**: solo inglés declarado; el rendimiento en castellano no está garantizado.
- **Ambigüedad de procedencia**: los metadatos indican DeepHat-V1-7B como base, mientras la model card indica WhiteRabbitNeo-V3-7B; conviene verificar la trazabilidad antes de producción.
- **Contexto desconocido**: no se documenta la longitud de ventana, lo que impide planificar cargas con contexto largo.
- **Licencia**: Apache 2.0 declarada, pero al ser una cuantización de un modelo de terceros, deben respetarse también las condiciones del modelo base original.
- **Sin benchmarks**: no hay evidencia publicada de calidad frente a alternativas; realizar evaluación propia antes de adoptarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KosmosAI/Hackshack86
- Modelo base en Hugging Face: https://huggingface.co/WhiteRabbitNeo/WhiteRabbitNeo-V3-7B
- Repositorio de cuantizaciones de referencia (bartowski): https://huggingface.co/bartowski/WhiteRabbitNeo_WhiteRabbitNeo-V3-7B-GGUF
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Release de llama.cpp b5432: https://github.com/ggerganov/llama.cpp/releases/tag/b5432
- LM Studio: https://lmstudio.ai/
- Dataset de calibración imatrix: https://gist.github.com/bartowski1182/eb213dccb3571f863da82e99418f81e8
