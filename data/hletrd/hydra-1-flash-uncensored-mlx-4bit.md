# hletrd/hydra-1-flash-Uncensored-MLX-4bit

## Resumen

Hydra 1 Flash Uncensored MLX 4bit es una cuantización en 4 bits para MLX del modelo Perplexity Hydra 1 Flash, un modelo MoE de 321.000 millones de parámetros totales (8 de 288 expertos activos por token) desarrollado por Perplexity AI a partir de GLM-5.3-Flash. El modelo original está post-entrenado con refuerzo asíncrono a gran escala para investigación web en modo agente único y multi-agente, donde varios pares comparten la misma política, ejecutan búsquedas web y código en un sandbox de JavaScript y se coordinan mediante un tablero de mensajes compartido.

Esta variante concreta, publicada por el usuario hletrd, elimina los rechazos mediante una proyección sin entrenamiento (abliteration) aplicada en las capas 16 a 44, y redistribuye la precisión de la cuantización: los expertos enrutados quedan en 4 bits con grupo de tamaño 64, mientras que los embeddings, el `lm_head`, la atención, los expertos compartidos y las capas densas 0 a 2 se mantienen en 8 bits; los pesos de visión, las normalizaciones, las hiperconexiones y los routers permanecen en BF16 o F32.

El resultado son 182,03 GB de pesos repartidos en 47 shards de safetensors para `mlx-vlm` (arquitectura `glm5_next`), con soporte de entrada de imagen y texto. Su relevancia actual radica en que permite ejecutar localmente en Apple Silicon un modelo de escala frontera con capacidades de investigación agéntica, a costa de requerir al menos 256 GB de memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia `glm5_next`, base GLM-5.3-Flash) |
| Parametros totales | 321B (modelo base) |
| Parametros activos | 8 de 288 expertos por token (número exacto de parámetros activos no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (expertos enrutados, grupo 64) y 8 bits (embeddings, `lm_head`, atención, expertos compartidos, capas densas 0-2); BF16/F32 para visión, normas, hiperconexiones y routers |
| Idiomas soportados | No disponible en la model card; la evaluación incluye inglés y coreano |
| Licencia | MIT (con atribución en NOTICE) |
| Formato de pesos | Safetensors (MLX, 47 shards, 182,03 GB) |

## Arquitectura y entrenamiento

El modelo base es un MoE derivado de GLM-5.3-Flash con 321.000 millones de parámetros totales y 288 expertos por capa, de los que 8 se activan por token. El post-entrenamiento de Perplexity se realizó exclusivamente con refuerzo (pure RL): LoRA de rango 32, CISPO con centrado de puntuaciones top-k, entrenamiento de esfuerzo mixto y modelado de latencia de ruta crítica más coste de herramientas, sin supervisión sobre los mensajes entre agentes. Se entrenaron aproximadamente 212.000 millones de tokens en 12.000 sandboxes sobre 1.000 GPU NVIDIA GB300 durante unos 5 días. Los pesos originales se publican en formato FP8-GPTQ fusionado.

La variante de hletrd aplica una cuantización mixta en MLX y una proyección de abliteration sin entrenamiento sobre las capas 16 a 44 para eliminar rechazos. La evaluación se realizó en PyTorch sobre una H200 NVIDIA comparando contra el checkpoint FP8 sin censura dequantizado a BF16, en WikiText-2 (80 x 512 tokens), transcripciones de chat de Hydra (40 x 512) y texto en inglés y coreano reservado (40 x 512).

## Capacidades

- Generación de texto y razonamiento de esfuerzo variable (`low`, `high`, `max`).
- Entrada de imagen y texto (`image-text-to-text`).
- Investigación web agéntica: ejecución de búsquedas web y código en sandbox de JavaScript.
- Coordinación multi-agente asíncrona mediante tablero de mensajes compartido, con generalización zero-shot de K=1 a K=4, K=8 y K=16 pares.
- Uso de herramientas y ejecución de código (Code Mode en JavaScript).
- Inferencia compatible con OpenAI Chat Completions a través del harness de Perplexity.
- Capacidades multilingües parcialmente verificadas (inglés y coreano en evaluación).
- Modo sin censura (abliterated) que reduce las tasas de rechazo.

## Casos de uso

- Investigación web automatizada en modo agente único: el modelo ejecuta búsquedas y código en sandbox para responder preguntas complejas, con ganancias de más de 35 puntos porcentuales sobre GLM-5.3-Flash en WANDR a esfuerzo equivalente.
- Investigación multi-agente en equipo: desplegando K=4 pares con el harness de Hydra se eleva la recompensa media de 65,5% a 80,6% y se reduce la latencia modelada de 97 a 69,3 minutos, útil para tareas de síntesis documental extensa.
- Investigación legal asistida: en Legal Research Bench v2 de Vals AI alcanza 55,77% a 0,09 USD por tarea, siendo el mejor modelo de pesos abiertos a 16 de diciembre de 2026, adecuado para revisión de jurisprudencia con recuperación externa.
- Análisis financiero agéntico: en Finance Agent v2.1 obtiene 63,52% a 0,06 USD, superando al modelo base (60,59% a 0,07 USD), aplicable a informes de mercado con herramientas de datos.
- Ejecución local en Apple Silicon: con 256 GB o más de memoria unificada se puede servir el modelo vía `mlx-vlm` en un Mac de gama alta sin depender de la nube, útil para entornos con requisitos de privacidad.
- Evaluación de modelos sin censura: la variante abliterated permite estudiar el comportamiento del modelo sin rechazos en tareas de red teaming y análisis de seguridad, con métricas de KL documentadas en BENCHMARKS.md.
- Pipelines de razonamiento con esfuerzo configurable: el ajuste de esfuerzo (`low`/`high`/`max`) permite equilibrar coste y precisión según la criticidad de la consulta.

## Benchmarks y rendimiento

Evaluación de la cuantización MLX-4bit frente al checkpoint FP8 sin censura dequantizado a BF16 (PyTorch, H200):

| Metrica | Valor |
|---|---|
| Tamano | 182,03 GB |
| Wiki KL | 0,070421 |
| Chat KL | 0,168644 |
| Held KL | 0,055472 |
| Mean KL | 0,098179 |
| Wiki Top-1 | 90,94% |
| Held Top-1 | 91,76% |
| Question Check | 7/7 |

Resultados del modelo base (Perplexity Hydra 1 Flash) reportados en la model card:

| Benchmark | Resultado |
|---|---|
| WANDR, K=1 vs GLM-5.3-Flash | Más de 35 puntos porcentuales de mejora a esfuerzo equivalente |
| WANDR, K=4 a esfuerzo alto | 80,6% de recompensa media (vs 65,5% en K=1) |
| Legal Research Bench v2 (Vals AI) | 55,77% a 0,09 USD (vs 47,60% a 0,23 USD de GLM-5.3-Flash) |
| Finance Agent v2.1 (Vals AI) | 63,52% a 0,06 USD (vs 60,59% a 0,07 USD de GLM-5.3-Flash) |

## Requisitos de hardware

- Los pesos ocupan 182 GB, por lo que se requiere un Apple Silicon Mac con al menos 256 GB de memoria unificada.
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en configuraciones de memoria unificada inferiores a 256 GB.
- El modelo base está pensado para servirse en GPUs de centro de datos (NVIDIA GB300, H200) en formato FP8-GPTQ.
- Despliegue local en Apple Silicon mediante `mlx-vlm` (`python -m mlx_vlm.generate`).
- El modelo base puede servirse con motores de inferencia compatibles con OpenAI como vLLM o SGLang, apuntando el CLI de Hydra al endpoint.
- Latencia y throughput de esta cuantización: no disponibles. En el modelo base, la latencia modelada en WANDR con K=4 a esfuerzo alto es de 69,3 minutos por tarea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hydra 1 Flash (base) | 321B MoE (8/288 activos) | No disponible | WANDR K=4: 80,6% recompensa; Legal Research Bench v2: 55,77% | MIT | Hugging Face, FP8-GPTQ |
| GLM-5.3-Flash | 321B MoE (8/288 activos) | No disponible | Legal Research Bench v2: 47,60%; Finance Agent v2.1: 60,59% | No disponible | Hugging Face |
| Hydra 1 Flash Uncensored MLX 4bit | 321B MoE (8/288 activos) | No disponible | Mean KL 0,098179; Top-1 90,94% (Wiki) y 91,76% (held) | MIT | Hugging Face, safetensors MLX |

## Limitaciones y advertencias

- La abliteration elimina rechazos mediante una proyección sin entrenamiento; puede degradar la calidad en dominios sensibles y no está cubierta por las métricas de KL de la model card.
- Riesgo de alucinación inherente a un modelo de investigación web; las afirmaciones deben verificarse contra las fuentes recuperadas.
- La longitud de contexto no está documentada, lo que dificulta planificar tareas de contexto largo.
- Los idiomas soportados no están documentados; la evaluación solo cubre inglés y coreano.
- El requisito de 256 GB de memoria unificada limita el despliegue a hardware Apple Silicon de gama muy alta.
- La model card advierte que el recuento de parámetros no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM.
- El modelo está orientado a investigación agéntica con harness específico; su uso fuera de ese entorno puede no reproducir los resultados publicados.
- La licencia MIT exige atribución según el archivo NOTICE.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/hydra-1-flash-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/perplexity-ai/hydra-1-flash
- Modelo GLM-5.3-Flash: https://huggingface.co/zai-org/GLM-5.3-Flash
- Harness y CLI: https://github.com/perplexityai/hydra
- Informe técnico: https://r2cdn.perplexity.ai/research/perplexity-hydra-1.pdf
- Benchmark Legal Research Bench v2: https://www.vals.ai/benchmarks/legal_research
- Benchmark Finance Agent v2.1: https://www.vals.ai/benchmarks/fabv2-1
