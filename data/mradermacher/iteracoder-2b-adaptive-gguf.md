# mradermacher/IteraCoder-2B-Adaptive-GGUF

## Resumen

IteraCoder-2B-Adaptive es un modelo de lenguaje especializado en generación de código y tareas de agente (SWE-agent, tool calling, function calling) desarrollado por IteraCompute. Se presenta como un modelo de aproximadamente 2.000 millones de parámetros construido sobre la arquitectura Qwen 3.5, con un enfoque explícito en razonamiento adaptativo: la etiqueta "adaptive-reasoning" sugiere que el modelo modula el esfuerzo de razonamiento según la complejidad de la tarea. El modelo se distribuye bajo licencia Apache 2.0 y soporta inglés y chino.

La ficha que nos ocupa no es el modelo original, sino la colección de cuantizaciones GGUF publicada por mradermacher, un conocido cuantizador de la comunidad. Esta versión ofrece los pesos en múltiples formatos (Q2_K hasta Q8_0, f16 y cuantizaciones IQ) junto con un suplemento multimodal (mmproj) que sugiere capacidades de visión. El repositorio ocupa 19,7 GB en total, aunque cada cuantización individual ocupa entre 1,1 GB y 4,0 GB.

Su relevancia actual radica en que combina un tamaño reducido (apto para hardware de consumo) con capacidades de agente y tool calling, además de un modo de razonamiento adaptativo que busca equilibrar latencia y calidad. El modelo base ha sido afinado con ORPO (un método de alineación que combina SFT y preferencias en una sola etapa) sobre el dataset IteraCoder-Adaptive-Agent-SFT-ORPO, lo que indica un entrenamiento orientado a comportamiento agéntico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen 3.5 (según tags) |
| Parámetros totales | no disponible (el nombre indica 2B; recuento sin verificar) |
| Parámetros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (también existen pesos originales en el repo base, presumiblemente safetensors) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen 3.5, un transformer denso de aproximadamente 2.000 millones de parámetros según la nomenclatura del modelo. Los tags incluyen "mtp" (multi-token prediction) y "multimodal", lo que sugiere que el modelo incorpora predicción multi-token y capacidades multimodales (confirmadas por la presencia de archivos mmproj en la distribución GGUF). También se etiqueta como "lora", lo que podría indicar que el ajuste se realizó mediante adaptadores LoRA fusionados posteriormente.

El entrenamiento combina SFT (supervised fine-tuning) y ORPO sobre el dataset IteraCoder-Adaptive-Agent-SFT-ORPO, orientado específicamente a comportamiento de agente y tool use. La etiqueta "adaptive-reasoning" indica que el modelo puede ajustar la profundidad de su razonamiento según la tarea. No se dispone de información sobre el número de tokens de entrenamiento ni la composición detallada del dataset más allá de su nombre.

## Capacidades

- Generación de código y tareas de programación (etiqueta "coding").
- Comportamiento de agente de software (SWE-agent): resolución de issues, navegación de repositorios.
- Tool calling y function calling estructurado.
- Razonamiento adaptativo: modulación del esfuerzo de razonamiento según la complejidad.
- Capacidades multimodales (presencia de mmproj en la distribución GGUF).
- Predicción multi-token (MTP).
- Soporte multilingüe limitado a inglés y chino.
- Conversación multi-turno (etiqueta "conversational").

## Casos de uso

- Agente de resolución de issues en repositorios: el modelo puede recibir un issue de GitHub, inspeccionar archivos mediante tool calling y proponer un parche, gracias a su entrenamiento específico en SWE-agent.
- Asistente de código en IDE: con cuantización Q4_K_M (1,4 GB) puede ejecutarse localmente en portátiles y ofrecer autocompletado y explicación de código con baja latencia.
- Automatización de pipelines CI/CD: integrado como paso de revisión que invoca herramientas (linters, tests) mediante function calling para validar cambios antes de fusionar.
- Enrutamiento de herramientas en aplicaciones: uso como capa de decisión que, dado un input de usuario, selecciona y parametriza la función adecuada entre un conjunto definido.
- Procesamiento de documentación técnica con capturas: gracias al suplemento multimodal, puede interpretar diagramas o capturas junto con texto para generar explicaciones o código.
- Despliegue en entornos con recursos limitados: al caber en GPUs de consumo (incluso en 4-6 GB de VRAM con cuantizaciones Q4/Q5), sirve para prototipos y demos de agentes sin infraestructura cloud.
- Generación de tests unitarios a partir de código fuente, apoyándose en el modo de razonamiento adaptativo para tareas simples.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño de archivo GGUF, sin contar overhead de contexto):
  - Q2_K / Q3_K_S: ~1,1 GB de pesos, ~2 GB de VRAM en total con contexto moderado.
  - Q4_K_M (recomendado): ~1,4 GB de pesos, ~3 GB de VRAM en total.
  - Q6_K: ~1,7 GB de pesos, ~3,5 GB de VRAM en total.
  - Q8_0: ~2,2 GB de pesos, ~4 GB de VRAM en total.
  - f16: ~4,0 GB de pesos, ~6 GB de VRAM en total.
- GPU recomendadas: cualquier GPU de consumo con 6 GB o más (RTX 3060, RTX 4060, RTX 4090) para cuantizaciones Q4-Q8; A100/H100 no son necesarias dado el tamaño, pero permitirían mayor throughput y contextos más largos.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 6 GB o más; incluso en iGPU con suficiente memoria compartida para cuantizaciones bajas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio (formato GGUF); vLLM y TGI requerirían los pesos originales en safetensors del repo base.
- Latencia y throughput: no disponible (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| IteraCoder-2B-Adaptive (este) | ~2B (sin verificar) | no disponible | Apache 2.0 | GGUF, safetensors (base) | Especializado en agente y tool use; multimodal |
| Qwen2.5-Coder-1.5B | 1,5B | 32K (típico en la familia) | Apache 2.0 | GGUF, safetensors | Referencia en código de tamaño similar; sin enfoque agéntico explícito |
| Qwen2.5-Coder-3B | 3B | 32K (típico) | Apache 2.0 | GGUF, safetensors | Mayor tamaño y presumiblemente mayor calidad; sin modo adaptativo |
| DeepSeek-Coder-1.3B | 1,3B | 16K (típico) | DeepSeek License | GGUF, safetensors | Enfoque en código; licencia más restrictiva |

Nota: los datos de contexto y rendimiento de los modelos comparables no se han verificado en la información proporcionada; se indican como referencia orientativa de la familia, no como medición.

## Limitaciones y advertencias

- El recuento de parámetros (2B) proviene del nombre del modelo y no está verificado; el tamaño real podría diferir.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de su calidad frente a alternativas.
- Riesgo de alucinación inherente a modelos de este tamaño, especialmente en tareas de razonamiento complejo o código extenso.
- El modo de razonamiento adaptativo puede producir respuestas inconsistentes si no se controla mediante prompting adecuado.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), conviene verificar la licencia del modelo base y de los datos de entrenamiento.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) degradan notablemente la calidad; se recomienda Q4_K_M o superior para producción.
- El repositorio incluye archivos multimodales (mmproj), pero no se detalla qué modalidades exactas soporta ni su calidad.
- No hay información sobre la longitud de contexto efectiva; podría ser insuficiente para repositorios grandes en tareas de agente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/IteraCoder-2B-Adaptive-GGUF
- Modelo base: https://huggingface.co/IteraCompute/IteraCoder-2B-Adaptive
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/IteraCoder-2B-Adaptive-i1-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#IteraCoder-2B-Adaptive-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Comparativa de calidad de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
