# canhettg113/tft-qwen35-2b-gguf

## Resumen

TFT-AI Qwen3.5-2B es un ajuste fino del modelo base `unsloth/Qwen3.5-2B` (aproximadamente 1.940 millones de parámetros) especializado en asistencia táctica para el videojuego Teamfight Tactics (TFT). Lo desarrolla el autor independiente canhettg113 y se distribuye en formato GGUF, lo que facilita su ejecución en entornos de inferencia locales y en CPU. El modelo está entrenado específicamente para el idioma vietnamita y su pipeline de entrenamiento combina dos fases: ajuste supervisado (SFT) seguido de optimización por refuerzo con GRPO.

La relevancia de este modelo es acotada y de nicho: no compite como modelo generalista, sino que demuestra el patrón de especialización de un modelo pequeño (~2B) mediante SFT más RL para una tarea concreta y con un idioma concreto. Para desarrolladores interesados en fine-tuning de bajo coste, en GRPO aplicado a dominios cerrados o en despliegue GGUF de modelos de 2B, sirve como referencia práctica.

No se dispone de información sobre la arquitectura interna del modelo base Qwen3.5-2B en la información proporcionada, ni de detalles sobre el dataset de entrenamiento, el número de tokens empleados o los hiperparámetros de GRPO. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 3,4 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen3.5-2B; detalles no especificados) |
| Parámetros totales | 1.942.653.248 (~1,94B) |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q8_0 (~1,93 GB) y Q4_K_M (~1,23 GB) |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen3.5-2B` y se entrena en dos fases explícitas según la model card: primero ajuste supervisado (SFT) y después optimización por refuerzo con GRPO (Group Relative Policy Optimization). Esta combinación es habitual para especializar modelos pequeños en tareas con recompensa verificable o evaluable, como es el caso de un asistente de estrategia de un juego con reglas conocidas. No se especifica en la información disponible la arquitectura exacta del transformer subyacente, la composición del dataset de SFT, el número de tokens de entrenamiento ni los detalles del reward model o de las funciones de recompensa usadas en GRPO.

La innovación técnica destacable es el propio pipeline SFT → GRPO aplicado a un modelo de ~2B y a un dominio cerrado (TFT en vietnamita), empaquetado directamente en GGUF para inferencia local. No se documentan técnicas adicionales como decodificación especulativa, atención lineal o modos de razonamiento extendido.

## Capacidades

- Generación de texto conversacional en vietnamita orientada a asistencia táctica de TFT.
- Razonamiento de dominio: recomendaciones de composición, economía, posicionamiento y decisiones de ronda, según el propósito declarado del modelo.
- Formato conversacional (tag `conversational`), apto para diálogos multi-turno.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que sugiere integración con infraestructura de inferencia estándar.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso general.
- No se documenta capacidad de visión, audio ni modo de razonamiento explícito.
- Multilingüismo: limitado al vietnamita según la metadata del modelo.

## Casos de uso

- Asistente de estrategia para TFT en vietnamita: el modelo responde consultas sobre composiciones, objetos y economía dentro del juego, aprovechando el ajuste SFT + GRPO específico del dominio.
- Chatbot de comunidad para jugadores vietnamitas: puede desplegarse en un Discord o foro para resolver dudas recurrentes de TFT con respuestas en el idioma nativo.
- Herramienta de análisis de partidas: integrado en una interfaz que envíe el estado de la partida como texto, el modelo puede sugerir decisiones de compra, nivel o posicionamiento.
- Demostración de fine-tuning con GRPO: sirve como caso de estudio reproducible para investigadores que quieran replicar el pipeline SFT → GRPO sobre un modelo de ~2B.
- Inferencia local en hardware modesto: con la cuantización Q4_K_M (~1,23 GB) puede ejecutarse en CPU o en GPUs de consumo mediante llama.cpp u Ollama, útil para prototipos sin infraestructura cloud.
- Base para especialización en otros juegos o dominios: el patrón de entrenamiento y el empaquetado GGUF son reutilizables para adaptar el modelo a otras tareas cerradas con recompensa evaluable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,5-2,5 GB para Q4_K_M y 2,5-3,5 GB para Q8_0, incluyendo overhead de contexto (estimación basada en el tamaño de los ficheros GGUF; no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q8_0; GPUs de consumo como RTX 3060, RTX 4060 o superiores son suficientes. Para Q4_K_M basta con 2-3 GB de VRAM.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs modernas de consumo, e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF (por ejemplo, llama-cpp-python o servidores OpenAI-compatibles basados en llama.cpp). No se documenta soporte nativo en vLLM o TGI para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| TFT-AI Qwen3.5-2B (este) | ~1,94B | No disponible | Apache 2.0 | GGUF | Especializado en TFT en vietnamita, SFT + GRPO |
| Qwen3.5-2B (base, unsloth) | ~1,94B | No disponible | No disponible en esta ficha | safetensors/GGUF | Modelo generalista del que deriva; sin especialización de dominio |
| Modelos generalistas de ~2B (p. ej. Qwen2.5-1.5B/3B, Llama 3.2 1B/3B) | 1-3B | 32K-128K según modelo | Apache 2.0 / Llama license | safetensors, GGUF | Mayor cobertura multilingüe y de tareas, pero sin ajuste específico de TFT |

La comparación con alternativas generalistas es aproximada: no se dispone de benchmarks del modelo especializado que permitan una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado para TFT en vietnamita; su rendimiento fuera de ese dominio o idioma es previsiblemente bajo.
- Riesgo de alucinación: al ser un modelo de ~2B ajustado a un dominio concreto, puede inventar parches, composiciones o mecánicas inexistentes, especialmente si el juego cambia de versión.
- Desactualización: las estrategias de TFT cambian con cada parche; el modelo no incorpora conocimiento posterior a su entrenamiento.
- Idiomas: solo se declara vietnamita; no hay garantía de respuestas correctas en castellano u otros idiomas.
- Sesgos: no documentados por el autor; un modelo pequeño entrenado con datos de una comunidad concreta puede reflejar sesgos de esa comunidad.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base `unsloth/Qwen3.5-2B` y de Qwen3.5, ya que la licencia del derivado no anula las del original.
- Madurez: 0 descargas y 0 likes; no hay evidencia de uso en producción ni validación externa.
- Sin datos de evaluación: no se publican benchmarks, por lo que la calidad real del ajuste no está verificada.
- Formato GGUF únicamente: no se ofrecen pesos en safetensors para este ajuste, lo que limita el reentrenamiento o la conversión a otros formatos sin partir del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/canhettg113/tft-qwen35-2b-gguf
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-2B
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios o demos.
