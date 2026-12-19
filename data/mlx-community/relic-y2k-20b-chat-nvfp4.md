# mlx-community/Relic-Y2K-20B-Chat-nvfp4

## Resumen

Relic-Y2K-20B-Chat-nvfp4 es una conversión a formato MLX en cuantización NVFP4 (4 bits) del modelo GeneralReasoning/Relic-Y2K-20B-Chat, realizada por la comunidad mlx-community con mlx-lm 0.32.2. El modelo base está orientado a tareas de "point-in-time" y pronóstico histórico con un enfoque temático en el año 2000 (Y2K), lo que sugiere un ajuste específico para razonamiento sobre información contextualizada en una fecha concreta.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 20B de parámetros en hardware Apple Silicon con un peso de repositorio de 11,5 GB gracias a la cuantización de 4 bits, manteniendo el pipeline de generación de texto conversacional. La arquitectura declarada en los metadatos es Qwen3, con licencia Apache 2.0 y soporte exclusivo para inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3 (según etiquetas del repositorio) |
| Parámetros totales | 20B (según el nombre del modelo; recuento sin verificar) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (4 bits) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Qwen3, según las etiquetas del repositorio, y ha sido convertido al formato MLX mediante mlx-lm 0.32.2. La cuantización aplicada es NVFP4, un esquema de precisión de 4 bits nativo de las plataformas NVIDIA/MLX que reduce el tamaño de los pesos a 11,5 GB en el repositorio. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO.

La model card no detalla innovaciones técnicas específicas del modelo base más allá de su orientación a tareas de "point-in-time" y pronóstico histórico (tags: relic, point-in-time, historical, y2k, forecasting). Se desconoce si el modelo base emplea decodificación especulativa, atención lineal u otras optimizaciones.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento y pronóstico con conciencia temporal ("point-in-time"), orientado a información contextualizada en el año 2000 (Y2K).
- Soporte de chat multi-turno mediante plantilla de chat (chat_template) cuando está disponible en el tokenizer.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Análisis histórico con corte temporal: el modelo puede responder preguntas sobre el estado del mundo en torno al año 2000 sin filtrar información posterior, útil para estudios de forecasting y evaluación de sesgos temporales.
- Simulación de escenarios Y2K: generación de narrativas y respuestas coherentes con el contexto tecnológico y cultural de finales de los años 90 y principios de los 2000.
- Asistentes conversacionales en inglés para aplicaciones de nicho histórico: integración en chatbots que requieran un tono y conocimiento anclados en una fecha concreta.
- Investigación sobre razonamiento point-in-time: evaluación de cómo los modelos manejan información limitada temporalmente, útil en papers de forecasting y epistemología de modelos.
- Prototipado en Apple Silicon: ejecución local de un modelo de 20B en 4 bits (11,5 GB) para desarrolladores que trabajan en macOS con hardware unificado.
- Generación de texto en pipelines de experimentación con mlx-lm: uso en scripts de Python para pruebas de generación y evaluación rápida sin necesidad de GPUs dedicadas.
- Educación y divulgación: demostraciones de modelos cuantizados en 4 bits ejecutándose localmente en portátiles Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11,5 GB de pesos en cuantización NVFP4 de 4 bits; el consumo real de memoria unificada en Apple Silicon será algo superior por el contexto y los buffers de activación (estimación no verificada).
- GPU recomendadas: hardware Apple Silicon (M1/M2/M3/M4 con memoria unificada de al menos 16 GB); el formato MLX está optimizado para estas plataformas.
- Compatibilidad con GPU consumer: sí, en Apple Silicon con 16 GB o más de memoria unificada; no está pensado para GPUs NVIDIA/AMD convencionales en este formato.
- Opciones de despliegue: mlx-lm (librería oficial para MLX); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Relic-Y2K-20B-Chat-nvfp4 | 20B (sin verificar) | no disponible | Apache 2.0 | safetensors (MLX, 4 bits) | Hugging Face (mlx-community) |
| GeneralReasoning/Relic-Y2K-20B-Chat | 20B (sin verificar) | no disponible | Apache 2.0 | safetensors | Hugging Face |
| Qwen3 (familia base) | no disponible | no disponible | Apache 2.0 | safetensors, GGUF | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; el enfoque Y2K puede introducir sesgos temporales y culturales propios de la época.
- Riesgo de alucinación: no cuantificado; como modelo de 20B en 4 bits, la cuantización puede degradar ligeramente la precisión respecto al modelo base.
- Limitaciones de contexto o idioma: solo inglés; longitud de contexto no especificada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución, pero se recomienda revisar los términos del modelo base.
- Caveats para producción: el recuento de parámetros no está verificado; el formato MLX limita el despliegue a hardware Apple Silicon; no se han publicado benchmarks que validen el rendimiento tras la cuantización NVFP4.

## Enlaces

- Hugging Face: https://huggingface.co/mlx-community/Relic-Y2K-20B-Chat-nvfp4
- Modelo base: https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Chat
