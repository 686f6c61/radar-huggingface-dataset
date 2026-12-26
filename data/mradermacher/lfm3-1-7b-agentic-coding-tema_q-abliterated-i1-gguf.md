# mradermacher/LFM3-1.7B-Agentic-Coding-Tema_Q-Abliterated-i1-GGUF

## Resumen

LFM3-1.7B-Agentic-Coding-Tema_Q-Abliterated-i1-GGUF es una cuantización en formato GGUF del modelo yuna1126/LFM3-1.7B-Agentic-Coding-Tema_Q-Abliterated, realizada por mradermacher con el método i1 (imatrix/weighted). El modelo base deriva de la familia LFM3 (Liquid Foundation Model 3) de Liquid AI, orientada a despliegue en el borde (edge) y a tareas de codificación agéntica, uso de herramientas y razonamiento multi-paso. El proceso de ajuste incluye destilación y SFT sobre el dataset ortexvortex/Qwen4Max-Hy4Flash-Distill, junto con un merge y una modificación del proyecto Tema_Q-Abliterated.

Con 1.990.945.600 parámetros de pesos completos y un tamaño de repositorio de 24,3 GB (que incluye todas las variantes de cuantización), el modelo está pensado para ejecutarse en hardware modesto, desde GPUs de consumo hasta CPU. La información disponible no detalla la longitud de contexto, los idiomas soportados ni datos de benchmarks.

La relevancia de esta ficha radica en que ofrece una alternativa cuantizada y lista para usar con llama.cpp/Ollama de un modelo pequeño especializado en agentes y código, con licencia lfm1.0 (no comercial sin condiciones específicas), lo que exige revisar los términos antes de un uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia LFM3 de Liquid AI; detalles concretos no disponibles) |
| Parametros totales | 1.990.945.600 (aproximadamente 1,99 B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, i1-Q8_0 (según etiquetas del repo; el listado completo de archivos no está disponible en la información proporcionada) |
| Idiomas soportados | Inglés (según metadatos de la model card) |
| Licencia | lfm1.0 (license: other) |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base está en formato transformers/safetensors |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia LFM3 de Liquid AI, una arquitectura de tipo transformer optimizada para despliegue en el borde. La model card no proporciona detalles sobre el número de capas, dimensiones de atención, mecanismos de atención lineal ni otros componentes concretos de la arquitectura. El modelo fue ajustado mediante destilación y SFT sobre el dataset ortexvortex/Qwen4Max-Hy4Flash-Distill, e incorpora un merge y una modificación denominada Tema_Q-Abliterated. Los tags indican especialización en agentic-coding, tool-use y opencode.

La cuantización i1 de mradermacher emplea pesos/imatrix para generar las variantes GGUF, lo que mejora la calidad de las cuantizaciones de baja precisión respecto a las cuantizaciones estándar. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional (tag "conversational").
- Codificación agéntica (agentic-coding) y generación de código.
- Uso de herramientas y function calling (tool-use).
- Razonamiento multi-paso orientado a agentes.
- Integración con el ecosistema opencode.
- Capacidades multilingües: no disponibles más allá del inglés indicado en los metadatos.
- No se indica soporte de visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Asistente de codificación en el borde: el modelo puede ejecutarse en un portátil o una GPU de consumo gracias a sus cuantizaciones de 0,7 a 1,3 GB, ofreciendo autocompletado y generación de fragmentos de código sin conexión.
- Agente de uso de herramientas en local: su especialización en tool-use permite integrarlo en flujos de agentes que invocan APIs o funciones locales mediante function calling.
- Automatización de tareas de programación en CI/CD: puede generar parches o sugerencias en pipelines de integración continua donde el coste de un modelo grande no está justificado.
- Prototipado rápido de agentes: por su tamaño reducido (1,99 B parámetros) permite iterar sobre prompts y flujos agénticos en una sola máquina.
- Despliegue en dispositivos con recursos limitados: las variantes IQ2/IQ3 (0,8-1,1 GB) caben en GPUs integradas o CPU con pocos recursos.
- Evaluación de modelos destilados: útil para investigadores que quieran comparar el efecto de la destilación y el merge Tema_Q-Abliterated frente al modelo base.
- Uso educativo y de experimentación: permite estudiar el comportamiento de un modelo pequeño ajustado para agentes y código sin requerir infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,7 GB (i1-IQ1_S) y 1,3 GB (i1-Q4_K_M), aproximadamente, según el tamaño de archivo de cada cuantización.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para las cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090 o superiores son más que suficientes. No se dispone de recomendaciones específicas de A100 o H100 en la información proporcionada.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en GPUs integradas con 2-4 GB de memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; la model card indica compatibilidad con "endpoints_compatible" y transformers como librería.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos de rendimiento en la información proporcionada. Como referencia estructural, se puede comparar con otros modelos de ~2 B en formato GGUF:

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| LFM3-1.7B-Agentic-Coding (este) | ~1,99 B | No disponible | lfm1.0 | GGUF (i1) |
| Modelo base yuna1126/LFM3-1.7B-Agentic-Coding-Tema_Q-Abliterated | ~1,99 B | No disponible | lfm1.0 | transformers/safetensors |
| Versión estática mradermacher/LFM3-1.7B-Agentic-Coding-Tema_Q-Abliterated-GGUF | ~1,99 B | No disponible | lfm1.0 | GGUF (estáticas) |
| Otros modelos ~2 B (p. ej. Qwen2.5-1.5B, Gemma-2B) | ~1,5-2 B | No disponible | variable | GGUF |

No se dispone de comparativas de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado en la información disponible; al ser un modelo ajustado sobre un dataset específico de destilación, puede heredar sesgos del dataset y del modelo profesor.
- Riesgo de alucinación: presente, como en cualquier modelo de este tamaño; la falta de benchmarks publicados impide cuantificarlo.
- Limitaciones de contexto o idioma: la model card solo indica inglés; no se especifica la longitud de contexto, lo que limita el diseño de aplicaciones que dependan de ventanas largas.
- Restricciones de licencia: licencia lfm1.0 (license: other). Es imprescindible revisar el archivo LICENSE del repositorio antes de cualquier uso comercial, ya que las condiciones no están detalladas en la información proporcionada.
- Caveats para producción: las cuantizaciones de baja precisión (IQ1, IQ2) pueden degradar notablemente la calidad; se recomienda IQ4_XS o Q4_K_M para uso real. El repositorio ocupa 24,3 GB por incluir todas las variantes, por lo que conviene descargar solo el archivo necesario.
- La información sobre arquitectura, contexto y entrenamiento es escasa; conviene consultar el modelo base y la documentación de Liquid AI antes de adoptarlo.

## Enlaces

- Hugging Face (cuantización i1): https://huggingface.co/mradermacher/LFM3-1.7B-Agentic-Coding-Tema_Q-Abliterated-i1-GGUF
- Modelo base: https://huggingface.co/yuna1126/LFM3-1.7B-Agentic-Coding-Tema_Q-Abliterated
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/LFM3-1.7B-Agentic-Coding-Tema_Q-Abliterated-GGUF
- Página de resumen de mradermacher: https://hf.tst.eu/model#LFM3-1.7B-Agentic-Coding-Tema_Q-Abliterated-i1-GGUF
- Dataset de destilación: https://huggingface.co/datasets/ortexvortex/Qwen4Max-Hy4Flash-Distill
- README de referencia sobre GGUF de TheBloke: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
