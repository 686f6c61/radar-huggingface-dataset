# ConnorYU/Qwen3.5-9B-Medical-SFT-3e-compile-ep1

## Resumen

ConnorYU/Qwen3.5-9B-Medical-SFT-3e-compile-ep1 es un ajuste fino (SFT) del modelo base unsloth/Qwen3.5-9B, publicado por el usuario ConnorYU bajo licencia Apache 2.0. Se trata de un modelo multimodal de tipo image-text-to-text, es decir, capaz de procesar entradas que combinan imagen y texto, y generar texto como salida. El nombre del repositorio sugiere un entrenamiento orientado al dominio médico ("Medical-SFT"), aunque la model card no documenta el dataset, la metodología ni los objetivos concretos del ajuste.

El modelo cuenta con 9.653.104.368 parámetros totales (aproximadamente 9,65 mil millones) según los pesos en safetensors, y el repositorio ocupa 19,3 GB. La arquitectura declarada es qwen3_5, propia de la familia Qwen 3.5, y el pipeline asociado es image-text-to-text, lo que confirma su naturaleza multimodal. El entrenamiento se realizó con Unsloth y la librería TRL de Hugging Face, según indica el autor.

La relevancia de esta ficha es limitada pero informativa: se trata de un modelo derivado de una familia reciente (Qwen 3.5) con un ajuste específico de dominio médico, publicado sin documentación técnica detallada. Resulta útil para quienes exploran variantes especializadas de Qwen 3.5, pero debe tratarse con cautela en producción dada la ausencia de benchmarks, de descripción del dataset y de validación clínica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer multimodal, image-text-to-text) |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion via herramientas externas) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Qwen 3.5, según la etiqueta qwen3_5 del repositorio, y el pipeline image-text-to-text indica que el modelo acepta entradas multimodales de imagen y texto. No se dispone de información detallada sobre el número de capas, dimensiones ocultas, mecanismo de atención ni sobre el codificador visual empleado. Tampoco se documenta si el modelo incorpora innovaciones como decodificación especulativa, atención lineal o arquitecturas híbridas.

El entrenamiento consistió en un ajuste fino supervisado (SFT) sobre el modelo base unsloth/Qwen3.5-9B, realizado con Unsloth y TRL, según la model card. El autor afirma que el entrenamiento fue "2x más rápido" gracias a Unsloth, pero no se especifican el número de tokens de entrenamiento, la composición del dataset médico, ni si hubo fases de RLHF o DPO. El sufijo "3e-compile-ep1" del nombre sugiere una configuración concreta de entrenamiento (posiblemente 3 épocas, compilación y época 1), pero no se detalla su significado.

## Capacidades

- Generación de texto multimodal: procesa entradas de imagen y texto y genera respuestas textuales, según el pipeline image-text-to-text.
- Ajuste orientado al dominio médico: el nombre del repositorio indica una especialización en SFT médico, aunque no se documentan las tareas concretas.
- Generación de texto general: al derivar de Qwen3.5-9B, se espera capacidad de generación de texto, razonamiento y respuesta conversacional, aunque no se verifica en la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta language: en.
- Capacidades especiales (thinking mode, audio, etc.): no disponible en la información proporcionada.

## Casos de uso

- Asistencia en documentación clínica: el modelo podría emplearse para resumir o estructurar informes médicos a partir de texto e imágenes (por ejemplo, radiografías), aprovechando su naturaleza image-text-to-text, aunque sin validación clínica documentada.
- Apoyo a la formación médica: generación de explicaciones y material didáctico sobre casos clínicos, siempre con supervisión humana dada la ausencia de benchmarks.
- Procesamiento de imágenes médicas con descripción textual: el pipeline image-text-to-text permite generar descripciones de imágenes, útil en prototipos de investigación, no en diagnóstico.
- Investigación en ajuste fino de dominio: sirve como referencia para estudiar cómo un SFT médico sobre Qwen3.5-9B afecta al comportamiento del modelo base.
- Prototipos de triaje conversacional: conversaciones multi-turno en inglés sobre síntomas, con la advertencia de que no sustituye a un profesional sanitario.
- Extracción de información de documentos escaneados: combinación de OCR implícito y generación de texto para estructurar datos de informes, en entornos de investigación.
- Evaluación comparativa de variantes Qwen 3.5: útil para experimentos que comparen el modelo base con este ajuste médico en tareas de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 19,3 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 24 GB para inferencia básica y 40-80 GB para contextos largos o batch.
- Cuantización a 8 bits: en torno a 10-12 GB de VRAM, viable en GPUs consumer de gama alta.
- Cuantización a 4 bits: en torno a 6-8 GB de VRAM, viable en RTX 3090, RTX 4090, RTX 4080 y similares.
- GPUs recomendadas: A100 (40/80 GB), H100 para producción; RTX 4090 o A6000 para desarrollo; RTX 3090 para pruebas en 4-8 bits.
- Cabe en GPU consumer: sí, en cuantizaciones de 4-8 bits (RTX 3090, 4090, 4080).
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM (si la arquitectura qwen3_5 está soportada), llama.cpp/Ollama para GGUF si se generan cuantizaciones.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ConnorYU/Qwen3.5-9B-Medical-SFT-3e-compile-ep1 | 9,65 B | no disponible | image-text-to-text | apache-2.0 | Hugging Face |
| unsloth/Qwen3.5-9B (base) | ~9 B | no disponible | multimodal (base) | no disponible en la información | Hugging Face |
| Qwen3.5 (familia) | variable | no disponible | multimodal | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Ausencia de benchmarks: no hay resultados publicados que permitan evaluar la calidad del ajuste médico.
- Riesgo de alucinación: especialmente crítico en dominio médico; el modelo puede generar información clínica incorrecta.
- Sin validación clínica: no debe usarse para diagnóstico, tratamiento ni decisiones sanitarias.
- Idioma: solo se declara inglés; el rendimiento en castellano no está garantizado.
- Documentación escasa: no se describe el dataset de entrenamiento, la metodología ni los criterios de evaluación.
- Sesgos: al derivar de Qwen3.5-9B, puede heredar sesgos del modelo base y del dataset de SFT, no documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base y de los datos de entrenamiento.
- Contexto: no se especifica la longitud de contexto soportada, lo que dificulta planificar su uso en producción.
- Repositorio con 0 descargas y 0 likes: sin evidencia de uso comunitario ni validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/ConnorYU/Qwen3.5-9B-Medical-SFT-3e-compile-ep1
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-9B
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
