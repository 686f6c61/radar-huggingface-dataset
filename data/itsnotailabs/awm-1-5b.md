# ItsnotAilabs/AWM-1.5B

## Resumen

AWM-1.5B es un modelo de lenguaje publicado por ItsnotAilabs en Hugging Face bajo el identificador `ItsnotAilabs/AWM-1.5B`. A pesar de la denominación "1.5B" en el nombre, el recuento real de parámetros en los pesos safetensors es de 165.858.304 (aproximadamente 166 millones), lo que lo sitúa en la categoría de modelos pequeños, más cercano a la familia Qwen2-0.5B que a un modelo de 1.500 millones de parámetros. El tag `qwen2` indica que se trata de un ajuste fino o derivado de la arquitectura Qwen2.

La model card es extremadamente escasa: menciona métricas empíricas de "planning accuracy" y "forecast horizon decay", lo que sugiere un enfoque hacia tareas de planificación o razonamiento multi-paso, pero no aporta detalles sobre el dataset de entrenamiento, el proceso de ajuste ni los resultados numéricos concretos. No se declara licencia, idiomas soportados ni pipeline de uso.

El modelo tiene un interés limitado para producción dada la ausencia de documentación técnica verificable, pero puede resultar relevante para quienes experimentan con modelos pequeños de planificación o como base para ajustes finos ligeros. Su tamaño reducido (2,7 GB en el repositorio) permite desplegarlo en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, segun tag) |
| Parametros totales | 165.858.304 (aprox. 166 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se publican GGUF) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El tag `qwen2` en el repositorio indica que el modelo emplea la arquitectura Qwen2, un transformer decoder-only con atención causal estándar, normalización RMSNorm y activación SwiGLU. Sin embargo, no se especifica si se trata de un modelo entrenado desde cero con esa arquitectura o de un ajuste fino de un checkpoint Qwen2 existente. El recuento de 166 M de parámetros no coincide con ninguno de los tamaños oficiales de Qwen2 (0.5B, 1.5B, 7B, etc.), lo que apunta a una configuración personalizada o a un modelo destilado.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o supervisión instruct. La model card menciona "planning horizon decay computed recursively" y "planning accuracy", lo que sugiere un entrenamiento orientado a tareas de planificación, pero sin datos verificables sobre el proceso. No se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto autoregresiva propia de un transformer decoder-only.
- Posible orientación a tareas de planificación y razonamiento multi-paso, segun la model card ("planning accuracy", "forecast horizon decay").
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no confirmado; la model card sugiere planificación pero sin evidencia reproducible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Experimentación con modelos pequeños de planificación: el modelo puede servir como base para probar pipelines de razonamiento multi-paso en entornos con recursos limitados, dado su tamaño de 166 M de parámetros.
- Prototipado rápido en local: al ocupar 2,7 GB en safetensors, se puede cargar en una GPU de consumo para pruebas de generación de texto sin infraestructura dedicada.
- Ajuste fino ligero (fine-tuning): su tamaño reducido permite entrenar adaptadores LoRA en una sola GPU consumer, útil para investigación académica.
- Generación de texto de baja latencia: un modelo de 166 M puede ofrecer throughput alto en CPU o GPU modesta para tareas de completado simple.
- Base para destilación: puede emplearse como estudiante en experimentos de destilación de conocimiento desde modelos mayores.
- Evaluación comparativa de arquitecturas Qwen2 a pequeña escala: útil para estudiar el comportamiento de la familia Qwen2 en configuraciones no estándar.
- Docencia y formación: adecuado para demostrar el ciclo completo de carga, inferencia y evaluación de un modelo Hugging Face en un curso técnico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona métricas de "planning accuracy" y "forecast horizon decay" pero no proporciona valores numéricos, metodología ni conjuntos de evaluación, por lo que no es posible presentar una tabla comparativa verificable.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,33 GB para los pesos (166 M × 2 bytes), más overhead de activaciones y KV cache; en la práctica, menos de 1 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 0,17 GB para pesos; en 4 bits, alrededor de 0,09 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (PyTorch), llama.cpp si se convierte a GGUF (no se publica GGUF oficial), vLLM y TGI son compatibles con arquitecturas Qwen2 pero requieren verificar la configuración exacta.
- Latencia y throughput estimados: no disponibles; para 166 M de parámetros se espera un throughput alto (cientos de tokens por segundo en GPU moderna) pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AWM-1.5B | 166 M | No disponible | No disponible | Hugging Face (5 descargas) |
| Qwen2-0.5B | 494 M | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-0.5B | 494 M | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente usado |
| SmolLM2-135M | 135 M | 8.192 tokens | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos de tamaño similar de la familia Qwen2 y alternativas pequeñas. AWM-1.5B no declara licencia ni contexto, lo que dificulta una comparación rigurosa; los modelos Qwen2 oficiales ofrecen documentación completa y licencia permisiva.

## Limitaciones y advertencias

- La model card no declara licencia, lo que impide determinar si el uso comercial está permitido; se debe contactar con el autor antes de usarlo en producción.
- No se especifican los idiomas soportados ni la composición del dataset, por lo que el rendimiento multilingüe es desconocido.
- El nombre "1.5B" no coincide con el recuento real de parámetros (166 M), lo que puede inducir a error en la selección del modelo.
- Riesgo de alucinación elevado en modelos pequeños sin documentación de ajuste instruct; no se recomienda para tareas de alta precisión sin validación.
- No hay evidencia reproducible de las capacidades de planificación mencionadas en la model card.
- El modelo tiene muy pocas descargas (5) y ningún like, lo que sugiere ausencia de validación por parte de la comunidad.
- No se publican pesos cuantizados (GGUF, AWQ, GPTQ), lo que limita el despliegue en entornos con llama.cpp u Ollama sin conversión manual.
- La fecha de creación (2026-09-21) y actualización (2026-10-02) son recientes; el modelo puede estar en fase experimental.

## Enlaces

- Hugging Face: https://huggingface.co/ItsnotAilabs/AWM-1.5B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
