# arianraje/kafka-205m-trunk-120b

## Resumen

`arianraje/kafka-205m-trunk-120b` es un conjunto de checkpoints reanudables de un modelo de lenguaje de 254.857.216 parámetros (aproximadamente 205 M no-embedding) entrenado por el usuario arianraje dentro de un proyecto denominado Kafka Mitosis. El modelo se presenta como una versión escalada a la mitad de Qwen3-4B en cuanto a profundidad y anchura, con 18 capas, dimensión de modelo 1280, dimensión feed-forward 4864 y head_dim 128, e incorpora un esquema de atención configurable por fase (prefill, decode y stock) con CacheAdapter.

El entrenamiento corresponde a un run de pretraining de 120.000 millones de tokens con un scheduler WSD (warmup-stable-decay) cuyo decaimiento comienza en el token 120 B, batch global de 1.048.576 tokens, learning rate pico de 0.002 y mínimo de 0.0. El repositorio ocupa 21,4 GB y se distribuye en formato safetensors bajo licencia Apache 2.0.

Su relevancia es metodológica más que de producto: documenta una arquitectura "disaggregated modeling" con attention distinta según fase y un vocabulario compartido con SmolLM2 de 49.152 entradas, lo que permite estudiar el escalado de un transformer pequeño hasta 120 B tokens con checkpoints intermedios reanudables. No hay pipeline declarado, ni idiomas documentados, ni resultados de benchmarks publicados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atención por fase (Stock 16Q/4KV, Prefill 8Q/8KV, Decode 32Q/2KV), CacheAdapter 8→2, Peri-LN, shared QK-Norm, RoPE θ=500k |
| Parametros totales | 254.857.216 (embedding 50.331.648 + non-embedding 204.525.568) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de 18 capas con dimensión oculta 1280 y dimensión feed-forward 4864, descrita por el autor como una versión a exactamente la mitad de escala de Qwen3-4B. La innovación principal es la atención "disaggregated": en lugar de usar una única configuración de cabezas Q/KV, el modelo emplea tres perfiles distintos según la fase de inferencia (Stock con 16 queries y 4 KV, Prefill con 8 queries y 8 KV, Decode con 32 queries y 2 KV) más un CacheAdapter que proyecta de 8 a 2 cabezas KV. Se añaden Peri-LN (normalización por capa periférica), shared QK-Norm y RoPE con theta 500.000. El vocabulario está atado (tied embeddings) y toma las 49.152 entradas de SmolLM2.

El entrenamiento cubre 120.000 millones de tokens con un batch global de 1.048.576 tokens, learning rate pico de 0.002 y mínimo de 0.0, usando un scheduler WSD con inicio de decaimiento en el token 120 B (es decir, el checkpoint corresponde al final del decaimiento). El run se denomina `kafka-205m-trunk-0B-to-120B` y se registra en un proyecto de Weights & Biases alojado en infraestructura de CoreWeave. No se documentan en la información disponible la composición del dataset, si hubo RLHF/DPO ni detalles del pipeline de datos.

## Capacidades

- Generación de texto autoregresiva como modelo base de pretraining (no se documenta fine-tuning instructivo).
- Razonamiento y generación de código: capacidades esperables por tratarse de un modelo de lenguaje entrenado sobre 120 B tokens, pero no verificadas con benchmarks en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Capacidad especial: checkpoints reanudables para continuar el pretraining desde el token 120 B, y atención con perfiles diferenciados para prefill y decode.

## Casos de uso

- Investigación sobre escalado eficiente: el modelo sirve como punto de partida para estudiar curvas de escalado y el efecto del scheduler WSD en modelos de ~250 M de parámetros entrenados hasta 120 B tokens, con checkpoints intermedios reanudables.
- Experimentos de atención disaggregated: permite comparar en un mismo modelo el rendimiento de perfiles de atención distintos para prefill (8Q/8KV) y decode (32Q/2KV) frente a una configuración stock (16Q/4KV), útil para investigar trade-offs de memoria KV y latencia.
- Base para fine-tuning de dominio: al ser un modelo pequeño (205 M no-embedding) con licencia Apache 2.0, es adecuado como inicialización para ajuste supervisado en tareas específicas de bajo coste computacional.
- Prototipado de pipelines de inferencia: su tamaño permite desplegarlo en una sola GPU consumer para validar infraestructura (vLLM, llama.cpp, TGI) antes de escalar a modelos mayores.
- Evaluación de CacheAdapter: el mecanismo 8→2 cabezas KV es un caso de estudio concreto para medir el impacto de comprimir la caché KV en calidad y throughput.
- Docencia y formación: modelo de escala manejable para explicar arquitecturas transformer modernas con RoPE, QK-Norm y atención por fase en cursos de IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16/BF16, los 254,9 M de parámetros ocupan aproximadamente 510 MB de pesos; en cuantización de 8 bits, unos 255 MB; en 4 bits, unos 128 MB. La caché KV depende de la longitud de contexto, que no está documentada.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente para inferencia en precisión completa; no se requieren A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier RTX moderna (por ejemplo RTX 3060, RTX 4090) e incluso en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: no se documentan opciones específicas; al distribuirse en safetensors, es compatible con frameworks estándar como Transformers, vLLM o TGI, aunque la arquitectura personalizada (atención por fase, CacheAdapter) puede requerir código de modelado propio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| arianraje/kafka-205m-trunk-120b | 254,9 M totales (205 M non-embedding) | no disponible | Apache 2.0 | Hugging Face |
| SmolLM2-135M | 135 M | 8.192 tokens (según documentación pública del modelo) | Apache 2.0 | Hugging Face |
| Qwen3-4B | 4 B | 32.768 tokens (según documentación pública del modelo) | Apache 2.0 | Hugging Face |

La comparativa con SmolLM2-135M y Qwen3-4B es orientativa: el primero comparte vocabulario (49.152 entradas) y el segundo es la referencia de la que deriva la escala del modelo. No hay datos de rendimiento del modelo evaluado que permitan comparar calidad.

## Limitaciones y advertencias

- Es un modelo base de pretraining sin ajuste instructivo documentado; no debe usarse directamente como asistente conversacional sin fine-tuning.
- No se han publicado benchmarks, por lo que su calidad real es desconocida.
- La arquitectura de atención por fase y el CacheAdapter son personalizados; es probable que no funcione con implementaciones estándar de Transformers sin código adicional.
- No se documentan idiomas soportados ni composición del dataset de entrenamiento, lo que impide evaluar sesgos y cobertura lingüística.
- La longitud de contexto no está declarada; no debe asumirse un contexto largo.
- Riesgo de alucinación presente como en cualquier modelo de lenguaje de pretraining.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no incluye garantías ni documentación de seguridad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/arianraje/kafka-205m-trunk-120b
- Weights & Biases (run): https://forge.coreweave.com/wandb/araje/Kafka_Mitosis/runs/kafka-205m-trunk-0B-to-120B
- Weights & Biases (proyecto): https://forge.coreweave.com/wandb/araje/Kafka_Pretraining/runs/kafka-205m-trunk-0B-to-120B-pretraining
