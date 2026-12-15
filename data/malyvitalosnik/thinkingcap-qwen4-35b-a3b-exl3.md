# MalyVitalosnik/ThinkingCap-Qwen4-35B-A3B-exl3

## Resumen

ThinkingCap-Qwen4-35B-A3B-exl3 es un conjunto de cuantizaciones en formato EXL3 del modelo ThinkingCap-Qwen4-35B-A3B, publicado por el usuario MalyVitalosnik y derivado a su vez de Qwen/Qwen4-35B-A3B mediante un ajuste fino de BottleCap AI. Se trata de un modelo de arquitectura MoE (Mixture of Experts) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos, orientado a generación de texto con razonamiento extendido y capacidades multimodales (incluye torre de visión).

La relevancia de esta publicación radica en que ofrece cinco niveles de cuantización (de 2.1 a 8.0 bits por peso) optimizados por medición por capa y por experto, permitiendo ejecutar un modelo MoE de 35B en GPUs de consumo desde 12 GB de VRAM hasta configuraciones multi-GPU de 64 GB. El autor recomienda la variante de 4.35 bpw como equilibrio entre calidad y requisitos de memoria, con rendimiento prácticamente idéntico a la referencia de 8 bits en los benchmarks publicados.

El modelo está licenciado bajo Apache 2.0 y se distribuye en formato safetensors compatible con ExLlamaV3 1.7.2 o superior y TabbyAPI. Incluye una cabeza de borrador MTP para decodificación especulativa y mantiene la tabla de embeddings n-gram en memoria del sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) tipo transformer, con atención lineal y cabeza de borrador MTP; clase `Qwen4ExpForConditionalGeneration` |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | 3B (según nomenclatura del modelo base) |
| Longitud de contexto | Hasta 262.144 tokens (256K) según la variante; 32K en la variante 2.1bpw; 224K en 6.4bpw |
| Tipos de cuantizacion | EXL3 a 2.1, 2.3, 4.35, 6.4 y 8.0 bits por peso (bpw) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3) |

## Arquitectura y entrenamiento

El modelo base ThinkingCap-Qwen4-35B-A3B es un MoE derivado de Qwen4-35B-A3B con 35B parámetros totales y 3B activos por token. La arquitectura incluye atención estándar combinada con atención lineal, expertos enrutados (routed experts) y un experto compartido, además de una torre de visión para entradas multimodales y una cabeza MTP (multi-token prediction) destinada a decodificación especulativa. La model card menciona la clase `Qwen4ExpForConditionalGeneration` como arquitectura del modelo.

El proceso de cuantización EXL3 de MalyVitalosnik se basa en medir el impacto de cada capa y cada experto a distintas anchuras de bits, y después elegir la combinación con menor error para cada tamaño objetivo. Todos los expertos enrutados reciben al menos 2 bits; en las variantes de 2.3 a 6.4 bpw, la atención, la atención lineal y el experto compartido se mantienen en 7-8 bits, mientras que los expertos enrutados absorben el ahorro. La variante 2.1bpw baja la atención a unos 4 bits para caber en 12 GB. La cabeza de salida se cuantiza a 6 bits (5 bits en 2.1bpw), la torre de visión queda sin cuantizar y la tabla de embeddings n-gram permanece en memoria del sistema. Los datos de calibración mezclan texto general con sesiones reales de agentes de código y seguridad, con secretos eliminados previamente.

## Capacidades

- Generación de texto con modo de razonamiento extendido (reasoning effort configurable, incluido `xhigh`).
- Razonamiento complejo y matemáticas, evaluado en GPQA Diamond.
- Capacidades multimodales de visión (torre de visión incluida, evaluada en RealWorldQA).
- Soporte de decodificación especulativa mediante la cabeza MTP incluida.
- Capacidades de agente y sesiones multi-turno de código y seguridad (los datos de calibración provienen de ese tipo de sesiones).
- Contexto largo de hasta 256K tokens en las variantes superiores, adecuado para documentos extensos y razonamiento de largo alcance.
- Compatible con ExLlamaV3 y TabbyAPI para despliegue con caché KV de 8 bits.
- Soporte de tool calling / function calling: no disponible de forma explícita en la información proporcionada.

## Casos de uso

- Razonamiento científico y preguntas de dominio experto: el modelo obtiene entre 77% y 83,8% en GPQA Diamond según la variante, lo que permite usarlo en asistentes de investigación que requieren respuestas razonadas con contexto largo y modo de razonamiento extendido.
- Análisis de documentos extensos: con ventanas de hasta 256K tokens en las variantes 2.3bpw y superiores, puede procesar contratos, informes o bases de código completas en una sola pasada sin fragmentación agresiva.
- Agentes de código en producción: la calibración con sesiones reales de coding agents y la inclusión de cabeza MTP para decodificación especulativa lo hacen adecuado para pipelines de generación y revisión de código con latencia reducida.
- Asistentes multimodales: la torre de visión sin cuantizar y el 83-85% en RealWorldQA permiten construir aplicaciones que respondan preguntas sobre imágenes, capturas o diagramas técnicos.
- Despliegue en estaciones de trabajo con GPU de consumo: la variante 2.1bpw cabe en 12 GB y la 2.3bpw en 16 GB, habilitando asistentes locales de razonamiento en portátiles o equipos con RTX 4070/4080.
- Servidores de inferencia autoalojados: la variante 4.35bpw (recomendada por el autor) cabe en 24 GB (RTX 4090, A10, L4 de 24 GB) y ofrece calidad equivalente a la referencia de 8 bits en los benchmarks publicados.
- Evaluación de seguridad y análisis de sesiones de agentes: los datos de calibración incluyen sesiones de security agents, lo que sugiere buen comportamiento en tareas de análisis de logs, detección de patrones y revisión de configuraciones.

## Benchmarks y rendimiento

Los benchmarks publicados por el autor se ejecutaron con reasoning effort `xhigh`, temperatura 1.0, top_p 0.95, top_k 20 y hasta 32.768 tokens de salida. GPQA Diamond se evaluó con 198 preguntas y 2 semillas; RealWorldQA con 765 preguntas de imagen en una sola pasada.

| Modelo | GPQA Diamond | RealWorldQA | Respuestas en bucle |
|---|---:|---:|---:|
| 8.0bpw (referencia) | 83,8% | 83,5% | 0 |
| 6.4bpw | 82,3% | 84,2% | 0 |
| 4.35bpw | 82,6% | 85,0% | 0 |
| 2.3bpw | 79,8% | 83,7% | 0 |
| 2.1bpw | 77,0% | 80,9% | 0 |

El autor indica que los resultados de GPQA varían unos 3 puntos entre ejecuciones y que las tres variantes mayores son indistinguibles dentro de ese margen. Las primeras subidas de 1.9bpw y 2.3bpw (retiradas el 2026-12-11) obtenían 42% y 51% en GPQA Diamond por degradar muchos expertos de capas tardías a 1 bit.

## Requisitos de hardware

- VRAM estimada y GPU objetivo por variante (según el autor):
  - 2.1bpw: 12 GB de VRAM, contexto 32K, descarga de 22 GB.
  - 2.3bpw: 16 GB de VRAM, contexto 256K, descarga de 23 GB.
  - 4.35bpw: 24 GB de VRAM o más, contexto 256K, descarga de 31 GB (recomendada).
  - 6.4bpw: 32 GB de VRAM, contexto 224K, descarga de 39 GB.
  - 8.0bpw: 2 x 32 GB probado en dos AMD Radeon AI PRO R9700 con tensor parallelism, contexto 262.144 con caché KV FP8, descarga de 80 GB.
- Cabe en GPU de consumo: sí, desde 12 GB (variante 2.1bpw) hasta 32 GB (variante 6.4bpw). La 4.35bpw encaja en RTX 4090 de 24 GB.
- Memoria del sistema: unos 10 GB de RAM libre para las variantes 2.1-6.4bpw (la tabla de embeddings n-gram en 4 bits reside en RAM). La referencia 8.0bpw mantiene la tabla en BF16 y necesita más RAM del sistema (el archivo `ngram_bf16.safetensors` ocupa unos 41 GB).
- Opciones de despliegue: ExLlamaV3 1.7.2 o superior, TabbyAPI construido sobre ExLlamaV3. El autor menciona un setup con vLLM y una extensión personalizada `exl3_vllm` con offload de la tabla n-gram a CPU para la variante 8.0bpw.
- Caché KV: se recomienda cargar a 8 bits (`-cq 8` en ExLlamaV3, `cache_mode: 8,8` en TabbyAPI); los tamaños de contexto de la tabla asumen esta configuración.
- Latencia y throughput: no disponible; el autor solo indica que las variantes 2.1-6.4bpw se verificaron con unos 0,5 GB de VRAM libre al contexto indicado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-exl3 (4.35bpw) | 35B totales / 3B activos | 256K | Apache 2.0 | Cuantización EXL3 optimizada por capa; GPQA 82,6%, RealWorldQA 85,0% |
| ThinkingCap-Qwen4-35B-A3B (base, BF16) | 35B totales / 3B activos | no disponible | Apache 2.0 (según modelo base) | Modelo sin cuantizar; requiere mucha más VRAM (no cuantificado) |
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | no disponible | Modelo base del que deriva ThinkingCap; sin ajuste específico de razonamiento |
| ThinkingCap-Qwen4-35B-A3B-exl3 (8.0bpw) | 35B totales / 3B activos | 256K | Apache 2.0 | Referencia de alta fidelidad; GPQA 83,8%, RealWorldQA 83,5%; requiere 2 x 32 GB |

No se dispone de datos comparativos frente a otros modelos de la misma categoría (p. ej. otros MoE de ~30-40B) en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks de GPQA Diamond tienen una variabilidad de unos 3 puntos entre ejecuciones; las diferencias entre las variantes 4.35bpw, 6.4bpw y 8.0bpw no son estadísticamente distinguibles con los datos publicados.
- Las cuantizaciones de muy baja precisión (2.1bpw y 2.3bpw) degradan el rendimiento en razonamiento experto (77,0% y 79,8% en GPQA frente a 83,8% de la referencia). En razonamiento largo, el autor advierte que las versiones antiguas de 1.9bpw y 2.3bpw entraban en bucles de repetición; las actuales corrigen el problema, pero conviene validar en producción.
- La variante 2.1bpw limita el contexto a 32K y reduce la atención a ~4 bits; el razonamiento largo puede superar esa ventana.
- La tabla de embeddings n-gram reside en RAM del sistema (unos 10 GB en las variantes 2.1-6.4bpw; unos 41 GB en BF16 para la 8.0bpw). Es un requisito que puede excluir entornos con poca memoria del host.
- La variante 8.0bpw requiere un fork de EXL3 1.6.2 y, para vLLM, una extensión `exl3_vllm` personalizada con offload a CPU; el autor recomienda verificar el soporte del runtime antes de descargar.
- La torre de visión no está cuantizada, por lo que el consumo de VRAM en tareas multimodales puede ser mayor que el estimado solo para el decodificador.
- El modelo hereda los sesgos y riesgos de alucinación del modelo base Qwen4-35B-A3B y del ajuste fino de BottleCap AI; no se han publicado evaluaciones de sesgo o seguridad en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base (Qwen4-35B-A3B) y del ajuste fino de BottleCap AI, ya que la información proporcionada no detalla sus términos.
- Los idiomas soportados no están documentados en la model card.
- El repositorio pesa 168,9 GB porque contiene las cinco variantes; es necesario usar `--include` para descargar solo una carpeta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MalyVitalosnik/ThinkingCap-Qwen4-35B-A3B-exl3
- Modelo base (ajuste fino): https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- ExLlamaV3 (motor y formato EXL3): https://github.com/turboderp-org/exllamav3
- Carpeta 2.1bpw: https://huggingface.co/MalyVitalosnik/ThinkingCap-Qwen4-35B-A3B-exl3/tree/main/2.1bpw
- Carpeta 2.3bpw: https://huggingface.co/MalyVitalosnik/ThinkingCap-Qwen4-35B-A3B-exl3/tree/main/2.3bpw
- Carpeta 4.35bpw: https://huggingface.co/MalyVitalosnik/ThinkingCap-Qwen4-35B-A3B-exl3/tree/main/4.35bpw
- Carpeta 6.4bpw: https://huggingface.co/MalyVitalosnik/ThinkingCap-Qwen4-35B-A3B-exl3/tree/main/6.4bpw
- Carpeta 8.0bpw: https://huggingface.co/MalyVitalosnik/ThinkingCap-Qwen4-35B-A3B-exl3/tree/main/8.0bpw
