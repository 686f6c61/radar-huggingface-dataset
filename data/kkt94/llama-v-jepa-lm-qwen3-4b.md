# kkt94/Llama-V-JEPA-LM-Qwen3-4B

## Resumen

Llama-V-JEPA-LM-Qwen3-4B es un modelo de lenguaje y vídeo multimodal desarrollado por kkt94 (autor individual) que combina un codificador de vídeo congelado V-JEPA 2.1 (ViT-g, orientado a modelado de mundo) con el modelo de lenguaje Qwen3-4B-Instruct-2507, unidos mediante un puente espectral que convierte cada clip de 32 fotogramas en tokens que el LLM puede procesar. El resultado es un modelo de respuesta a preguntas sobre vídeo (video question answering) que hereda las capacidades de razonamiento y generación de texto de Qwen3.

El modelo pertenece a la familia Llama-V-JEPA-LM y se publica bajo licencia Apache-2.0, aunque el prefijo "Llama" en el nombre se debe a que los datos de entrenamiento incluyen el split FGQA de PLM-Video-Human, un conjunto generado con Llama 3.2 cuya licencia exige ese prefijo en los modelos derivados. El repositorio ocupa 10,1 GB y contiene 5.057.113.088 parámetros totales según los pesos en safetensors.

Es relevante porque aplica la representación de mundo de V-JEPA al razonamiento temporal sobre vídeo con un LLM compacto de 4B, logrando resultados destacados en benchmarks de comprensión temporal (declara estado del arte en MVP, TempCompass MCQ y Vinoground según los badges de Papers with Code). La información disponible sobre arquitectura interna, datos de entrenamiento y contexto es limitada, por lo que varios apartados se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: codificador de vídeo V-JEPA 2.1 (ViT-g, congelado) + LLM Qwen3-4B-Instruct-2507, unidos por un puente espectral |
| Parámetros totales | 5.057.113.088 (según safetensors) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers, custom_code) |

## Arquitectura y entrenamiento

El modelo sigue un diseño de acoplamiento entre un codificador visual y un LLM. El componente visual es V-JEPA 2.1, un codificador de vídeo basado en ViT-g que se mantiene congelado y que proviene de la línea de modelos de mundo de V-JEPA. El componente lingüístico es Qwen3-4B-Instruct-2507, un transformer decoder de 4B parámetros. La conexión entre ambos se realiza mediante un "puente espectral" que transforma cada clip de 32 fotogramas en una secuencia de tokens que el LLM interpreta como entrada multimodal.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición exacta del dataset (más allá de la mención al split FGQA de PLM-Video-Human), ni sobre si se aplicaron etapas de RLHF o DPO. Tampoco se especifican innovaciones adicionales como decodificación especulativa o atención lineal. La model card menciona soporte de inferencia rápida con FlashAttention 2, vLLM, SGLang y TokenSpeed, lo que sugiere que el modelo está preparado para despliegue de alto rendimiento, pero no se detallan optimizaciones internas de arquitectura.

## Capacidades

- Respuesta a preguntas sobre vídeo (video question answering) en inglés, con entrada de clips de 32 fotogramas.
- Razonamiento temporal sobre secuencias de vídeo, incluyendo orden de eventos y comprensión de dinámicas.
- Generación de texto y razonamiento heredados de Qwen3-4B-Instruct-2507.
- Procesamiento multimodal vídeo-texto a texto (pipeline video-text-to-text).
- Extracción de características (feature-extraction) según los tags del repositorio.
- Inferencia por lotes con FlashAttention 2 y servicio mediante vLLM, SGLang y TokenSpeed.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, audio ni visión de imagen fija en la información disponible.

## Casos de uso

- Análisis de vigilancia y seguridad: el modelo puede responder preguntas sobre secuencias de vídeo para identificar eventos y su orden temporal, aprovechando su entrenamiento en benchmarks de razonamiento temporal como TempCompass y NExT-QA.
- Moderación de contenido audiovisual: clasificación y descripción de clips de 32 fotogramas para detectar escenas no deseadas en plataformas de vídeo, con inferencia por lotes mediante vLLM.
- Indexación y búsqueda semántica de vídeo: generación de descripciones textuales de clips que alimenten un motor de búsqueda, usando la capacidad de feature-extraction y el pipeline video-text-to-text.
- Asistentes para accesibilidad: descripción de contenido de vídeo para personas con discapacidad visual, respondiendo a preguntas sobre lo que ocurre en la secuencia.
- Análisis deportivo automatizado: consultas sobre acciones y su orden en clips de 32 fotogramas, apoyándose en los resultados declarados en SSv2 y MotionBench.
- Investigación en modelos de mundo: uso del codificador V-JEPA congelado y del puente espectral como base para experimentos de representación de vídeo y razonamiento temporal.
- Evaluación de sistemas de vídeo-comprensión: servir como referencia en pipelines de benchmarking con MVBench, PerceptionTest o TVBench.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`):

| Benchmark | Métrica | Valor |
|---|---|---|
| MVBench | accuracy | 72,1 |
| PerceptionTest | accuracy | 78,2 |
| TVBench | accuracy | 74,8 |
| TempCompass | accuracy | 79,9 |
| TOMATO | accuracy | 53,5 |
| MotionBench | accuracy | 59,1 |
| NExT-QA | accuracy | 79,3 |
| MVP | pair accuracy | 58,1 |
| TemporalBench (binary) | accuracy | 75,7 |
| SSv2 (multiple choice) | accuracy | 92,2 |
| Vinoground text | text pair accuracy | 76,0 |
| Vinoground video | video pair accuracy | 66,8 |

Los badges de Papers with Code citados en la model card indican estado del arte en MVP, TempCompass (MCQ), Vinoground (text score) y Vinoground (video score), y tercera posición en MotionBench. No se han publicado resultados de benchmarks de lenguaje general (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 5.057 millones de parámetros, en FP16 se requieren aproximadamente 10 GB solo para pesos, más memoria para activaciones y el codificador de vídeo.
- En cuantización de 8 bits cabría en GPUs de 16 GB; en 4 bits, en GPUs de 12 GB, aunque no se documentan formatos de cuantización oficiales.
- GPU recomendadas: A100 o H100 para despliegue de producción con vLLM, SGLang o TokenSpeed; RTX 4090 (24 GB) para inferencia en FP16 con margen.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090 y posiblemente en RTX 3090/4080 con cuantización, aunque no hay cifras oficiales.
- Opciones de despliegue: transformers con FlashAttention 2, vLLM, SGLang y TokenSpeed (según la actualización de diciembre de 2026). No se menciona soporte de llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-V-JEPA-LM-Qwen3-4B | 5,06B | no disponible | Vídeo-LLM con V-JEPA 2.1 + Qwen3-4B | Apache-2.0 | Hugging Face |
| Llama-V-JEPA-LM-Llama3.1-8B | no disponible | no disponible | Variante de la misma familia con Llama 3.1 8B | no disponible | Hugging Face (demo ZeroGPU) |
| Qwen3-4B-Instruct-2507 | 4B | no disponible | LLM de texto base | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos directos con otros vídeo-LLM de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se documenta multilingüismo.
- La entrada de vídeo se limita a clips de 32 fotogramas según la descripción del puente espectral; no se especifica la resolución ni la tasa de fotogramas.
- Los resultados de benchmarks son declarados por el autor y no están verificados (`verified: false`).
- Riesgo de alucinación inherente a los LLM, especialmente en preguntas sobre eventos sutiles o de larga duración.
- El codificador V-JEPA está congelado, lo que limita la adaptación a dominios visuales muy alejados del entrenamiento.
- La licencia Apache-2.0 permite uso comercial, pero el prefijo "Llama" obliga a revisar las condiciones derivadas de PLM-Video-Human (licencia de Llama 3.2) para modelos derivados.
- No se documentan sesgos específicos ni evaluaciones de seguridad.
- Información incompleta sobre contexto, cuantización y datos de entrenamiento, lo que dificulta la planificación de producción.

## Enlaces

- Hugging Face: https://huggingface.co/kkt94/Llama-V-JEPA-LM-Qwen3-4B
- Paper: https://arxiv.org/abs/2611.17831
- Código y reporte técnico: https://github.com/kkt94/Llama-V-JEPA-LM
- Demo en navegador (variante 8B): https://huggingface.co/spaces/kkt94/llama-v-jepa-lm-8b
- Inferencia: https://github.com/kkt94/Llama-V-JEPA-LM/tree/main/inference
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset PLM-Video-Human: https://huggingface.co/datasets/facebook/PLM-Video-Human
