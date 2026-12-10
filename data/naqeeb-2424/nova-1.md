# Naqeeb-2424/Nova-1

## Resumen

NOVA-1 es un modelo de lenguaje de tipo decoder-only desarrollado desde cero por Muhammad Naqeeb (cuenta de Hugging Face Naqeeb-2424). Se trata de un transformer compacto de aproximadamente 139 millones de parámetros no pertenecientes a los embeddings (unos 170 millones en total), disenado para inferencia eficiente en hardware con recursos limitados. Emplea atención con consultas agrupadas (grouped-query attention), embeddings posicionales rotatorios con escalado de frecuencias tipo YaRN y una capa feed-forward con compuerta.

La relevancia del modelo reside en su enfoque: es un modelo base (pretrained) pensado como punto de partida para ajuste fino y para el estudio de arquitecturas eficientes en despliegue local o en dispositivo. No está ajustado por instrucciones ni alineado en seguridad, por lo que su uso directo en conversación no es fiable. El contexto de entrenamiento es de solo 1024 tokens, lo que lo sitúa en la gama baja de ventana de contexto.

La implementación está en JAX/Flax y los pesos se distribuyen como árboles de parámetros serializados con `flax.serialization` en formato msgpack, lo que implica que no son cargables directamente con `AutoModel` de transformers. La licencia es Apache 2.0. El modelo tiene un volumen de descargas muy reducido y no cuenta con resultados formales de benchmarks publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only |
| Parámetros totales | Aproximadamente 170 millones |
| Parámetros activos | No aplica (no es MoE) |
| Parámetros no-embedding | Aproximadamente 139 millones |
| Longitud de contexto | 1024 tokens (entrenamiento) |
| Tipos de cuantización | No disponible (pesos en float32 y float16) |
| Idiomas soportados | Inglés (predominante); otros idiomas con rendimiento limitado |
| Licencia | Apache 2.0 |
| Formato de pesos | msgpack (Flax serialization); float32 y float16 |

Especificaciones adicionales de arquitectura:

| Parámetro | Valor |
|---|---|
| Capas | 18 |
| Dimensión oculta | 640 |
| Atención | Grouped-query attention, 10 cabezas de consulta / 5 de clave-valor, dimensión de cabeza 96 |
| Feed-forward | Con compuerta, activación SiLU, dimensión oculta 3072 |
| Tamaño de vocabulario | 49152 |
| Normalización | RMSNorm (pre-norm) con normalización de query/key |
| Escalado residual | Layer scale aprendible por canal |
| Codificación posicional | RoPE con escalado de frecuencias tipo YaRN |
| Embeddings | Entrada y salida atados (tied) |
| Framework | JAX / Flax |
| Tokens especiales | PAD = 0, BOS = 4, EOS = 5 |

## Arquitectura y entrenamiento

NOVA-1 es un transformer decoder-only de 18 capas con dimensión oculta de 640 y una capa feed-forward con compuerta de dimensión 3072 activada con SiLU. La atención utiliza consultas agrupadas (10 cabezas de consulta frente a 5 de clave-valor, con dimensión de cabeza 96), lo que reduce aproximadamente a la mitad el tamaño de las proyecciones de clave/valor respecto a la atención multi-cabeza estándar y disminuye el uso de memoria en inferencia. La estabilidad se apoya en RMSNorm pre-norm, normalización de query y key en la atención y un layer scale residual aprendible por canal. Los embeddings de entrada y salida están atados y el vocabulario es de 49152 tokens.

El modelo se entrenó desde cero sobre una mezcla que incluye lenguaje natural, código fuente y texto matemático, con una longitud de contexto de 1024 tokens. La model card no especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO; tampoco documenta innovaciones como decodificación especulativa. El escalado de frecuencias tipo YaRN en RoPE sugiere una intención de extensión de contexto, pero no se aportan datos sobre evaluación con secuencias más largas. Los pesos se ofrecen en float32 y float16.

## Capacidades

- Generación de texto en modo base: continuación de texto, no instrucciones ni diálogo.
- Finalización de código y texto matemático, con calidad limitada y propensión a errores plausibles.
- Capacidades multilingües limitadas: el entrenamiento es predominantemente en inglés.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Apropiado como base para ajuste fino (instruction tuning, adaptación de dominio).

## Casos de uso

- Investigación sobre modelos pequeños: sirve como banco de pruebas reproducible para estudiar arquitecturas eficientes (GQA, layer scale, RoPE con YaRN) en entornos JAX/Flax.
- Punto de partida para ajuste fino por instrucciones: al ser un modelo base con licencia Apache 2.0, un equipo puede aplicar SFT o DPO para adaptarlo a una tarea concreta de dominio.
- Autocompletado de código en entornos locales: su tamaño reducido permite ejecutarlo en hardware modesto para sugerencias de continuación, siempre con verificación humana.
- Experimentación con despliegue en dispositivo: sus 139M parámetros no-embedding y la atención GQA lo hacen idóneo para probar inferencia en CPU o GPU de gama baja.
- Adaptación de dominio en nichos técnicos: ajuste fino sobre corpus de matemáticas o código para tareas de generación asistida con validación posterior.
- Docencia y formación: ejemplo didáctico de arquitectura transformer moderna y de flujo de serialización de pesos en Flax.
- Prototipado rápido de pipelines de generación de texto antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se reportan resultados formales de evaluación con esta release y que el modelo se entrega para pruebas de benchmark oficiales a Mikel Palokaj (fundador de True Performance Network).

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en float16, aproximadamente 0,35 GB solo para pesos (170M parámetros × 2 bytes); en float32, unos 0,7 GB. El consumo real añade memoria para activaciones y caché KV, que con contexto de 1024 tokens y GQA es reducida.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo está sobredimensionado para estas últimas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna e incluso en CPU.
- Opciones de despliegue: al estar en JAX/Flax y formato msgpack, no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI sin conversión previa de pesos y tokenizador. El despliegue natural es mediante código JAX/Flax propio.
- Latencia y throughput: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| NOVA-1 | ~170M (139M no-embedding) | 1024 | Apache 2.0 | msgpack (Flax) | Hugging Face |
| GPT-2 small | 124M | 1024 | MIT | safetensors, GGUF | Amplia |
| SmolLM-135M | 135M | 2048 | Apache 2.0 | safetensors, GGUF | Amplia |
| Qwen2.5-0.5B | 494M | 32768 | Apache 2.0 | safetensors, GGUF | Amplia |

La comparación con GPT-2 small y SmolLM-135M es la más directa por rango de parámetros. NOVA-1 ofrece una arquitectura más moderna (GQA, RMSNorm, RoPE) que GPT-2, pero carece del ecosistema de herramientas y del soporte de formatos (GGUF, safetensors) que sí tienen los modelos comparables, lo que limita su adopción inmediata. No se dispone de datos de rendimiento para comparar calidad.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones ni alineación de seguridad: no es fiable para conversación ni para seguir instrucciones directas.
- Escala pequeña: propenso a errores factuales, repeticiones y razonamiento inconsistente.
- Ventana de contexto de solo 1024 tokens; el comportamiento con entradas más largas no ha sido evaluado.
- Cobertura lingüística limitada al inglés, con rendimiento pobre en otros idiomas.
- Puede generar código y texto matemático verosímil pero incorrecto; requiere verificación.
- Refleja sesgos del corpus de entrenamiento y puede producir contenido sesgado u ofensivo.
- Ausencia de benchmarks publicados: no hay evidencia cuantitativa de calidad.
- Incompatibilidad con `transformers` `AutoModel` y con formatos estándar de despliegue; requiere conversión de pesos y tokenizador.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de alineación y de evaluación hace necesario un ajuste fino y auditoría previos a producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Naqeeb-2424/Nova-1
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
