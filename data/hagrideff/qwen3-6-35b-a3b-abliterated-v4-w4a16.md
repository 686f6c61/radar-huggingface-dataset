# HagridEFF/Qwen3.6-35B-A3B-abliterated-v4-W4A16

## Resumen

Qwen3.6-35B-A3B-abliterated-v4-W4A16 es una versión cuantizada a 4 bits de un modelo de lenguaje de tipo mixture-of-experts (MoE) derivado de la familia Qwen3.6. Lo publica el usuario HagridEFF sobre el checkpoint abliterado de Bahushruth, que a su vez parte de la arquitectura Qwen3.6-35B-A3B de Alibaba. El modelo conserva los 34.660 millones de parámetros totales del original pero activa aproximadamente 3.000 millones por token, lo que permite servir un modelo de gran tamaño con el coste computacional de uno pequeño.

La aportación principal de esta ficha es la cuantización W4A16 realizada con AutoRound 0.14.2: los pesos pasan de unos 69,3 GB en BF16 a aproximadamente 19,4 GB, lo que permite desplegarlo en una única GPU de 40 GB. El formato de pesos es `compressed-tensors` (`pack-quantized`), compatible con vLLM sin necesidad de pasar el argumento `--quantization`, ya que el motor detecta la configuración automáticamente y usa núcleos Marlin.

La variante "abliterated" elimina la dirección de rechazo de las activaciones, de modo que el modelo responde sin filtros de negación. Está pensado para entornos de investigación y para aplicaciones donde se requiere control total sobre el filtrado, que debe implementarse en la capa de aplicación. La licencia es Apache-2.0 y los idiomas declarados son francés e inglés, aunque al derivar de Qwen mantiene capacidades multilingües.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE con 256 expertos (top-8) más experto compartido; 40 capas híbridas (30 gated delta net + 10 atenciones), hidden 2.048, 16 cabezas / 2 KV |
| Parámetros totales | 34.660.610.688 (~34,66 mil millones) |
| Parámetros activos | ~3 mil millones por token |
| Longitud de contexto | 65.536 tokens servidos en esta configuración; 262.144 nativo |
| Tipos de cuantización | W4A16 (pesos 4 bits, activaciones 16 bits), grupo de 128; capas seleccionadas en BF16 |
| Idiomas soportados | Francés, inglés y multilingüe (herencia del modelo Qwen) |
| Licencia | Apache-2.0 |
| Formato de pesos | `compressed-tensors` (`pack-quantized`), safetensors en 5 shards, 93.273 tensores |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con enrutamiento top-8 sobre 256 expertos más un experto compartido. Cada token atraviesa 8 expertos, lo que proporciona el rendimiento de un modelo pequeño con el conocimiento de uno de 35 mil millones de parámetros. La arquitectura alterna 30 capas de atención lineal (gated delta net) con 10 capas de atención clásica, una combinación híbrida que reduce el coste de memoria del caché KV en contextos largos.

La cuantización se realizó con AutoRound 0.14.2 en esquema W4A16, con 120 iteraciones sobre 192 muestras de 2.048 tokens del conjunto público `NeelNanda/pile-10k`. No se usaron datos de clientes en la calibración. Se mantuvieron en BF16 los enrutadores MoE (`mlp.gate`, `mlp.shared_expert_gate`), las proyecciones `linear_attention.in_proj_a/b`, la cabeza MTP (`mtp.*`), los embeddings y las normalizaciones; los expertos, las proyecciones de atención y la cabeza de salida se cuantizaron a 4 bits. El modelo base incorpora la técnica de abliteración v4, que elimina la dirección de rechazo de las activaciones conservando las capacidades del original. No se dispone de información sobre el número de tokens de entrenamiento ni sobre el proceso de RLHF/DPO del modelo original.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con modo "thinking" opcional (etiquetas think), desactivado por defecto en la configuración de servicio recomendada.
- Tool calling compatible con OpenAI, con parseador `qwen3_coder` y soporte de `--enable-auto-tool-choice` en vLLM.
- Capacidades multilingües heredadas de Qwen, con francés e inglés declarados explícitamente.
- Respuesta sin filtros de rechazo (variante abliterada), con un 8,3 % de tasa de rechazo residual en la suite de validación.
- Contexto largo: recuperación de información tipo "aguja en un pajar" verificada a 51.000 tokens.
- Soporte de salida en formato JSON y generación de código Python (validado en las sondas funcionales).

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 65.536 tokens, suficiente para mantener el historial completo de una sesión sin truncamientos y con tool calling para consultar sistemas internos.
- Generación de código en producción: soporta tool calling y salida JSON estructurada, lo que permite integrarlo en pipelines de CI/CD para generación de tests, revisión de parches o documentación automática.
- Investigación sobre alineación y seguridad: la variante abliterada permite estudiar el comportamiento del modelo sin los filtros de rechazo del original, útil para análisis de sesgos y de mecanismos de negación.
- Procesamiento de documentos largos en francés e inglés: con 65.536 tokens servidos puede resumir contratos, informes técnicos o expedientes completos en una sola pasada.
- Despliegue en infraestructura limitada: al ocupar ~19,4 GB en W4A16 cabe en una única GPU de 40 GB (A100 40 GB validada), lo que reduce el coste frente al BF16 de ~69,3 GB.
- Asistentes de agente multi-paso: la combinación de tool calling, modo thinking opcional y contexto largo permite construir agentes que planifican, ejecutan herramientas y mantienen estado a lo largo de varias interacciones.
- Servicio mediante API compatible con OpenAI: el autor lo sirve en producción a través de Effrenus (alojamiento en la UE, sin registro de contenido), lo que facilita la integración con clientes existentes.

## Benchmarks y rendimiento

El autor publica mediciones de throughput y latencia con vLLM v0.32.0 sobre A100 40 GB, contexto 65.536, con peticiones "chat corto" de 200 tokens de entrada y 128 de salida, a través de una API compatible con OpenAI con sobrecapa de proxy:

| Concurrencia | Débito agregado | TTFT p50 | Latencia p50 |
|---|---:|---:|---:|
| c=8 | 504 tok/s | 0,93 s | 1,90 s |
| c=16 | 753 tok/s | 1,04 s | 2,55 s |

Como referencia, el autor indica que un checkpoint GPTQ de la misma arquitectura medido en llamada directa al servidor alcanza 655 tok/s a c=8 y 957 tok/s a c=16, y atribuye la diferencia visible a la sobrecapa de red más que a la cuantización.

En cuanto a calidad, el checkpoint superó una puerta de validación en producción con una tasa de rechazo del 8,3 % (1 de cada 12 prompts legítimos) y 6 de 6 sondas funcionales (instrucción exacta, salida JSON, código Python, calidad en francés, tool calling y aguja en contexto de 51.000 tokens). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~19,4 GB de pesos en W4A16; con caché KV y overhead de vLLM, el autor valida el despliegue en una A100 de 40 GB con `--gpu-memory-utilization 0.92`.
- GPU recomendadas: A100 40 GB (validada por el autor); H100 o L40S para mayor throughput; cualquier GPU con al menos ~24-40 GB de VRAM según la longitud de contexto y el número de secuencias concurrentes.
- GPU de consumo: no se confirma compatibilidad con RTX 4090 (24 GB), ya que los pesos solos ocupan ~19,4 GB y el caché KV para 65.536 tokens añade overhead; sería necesario reducir `--max-model-len` o el número de secuencias.
- Opciones de despliegue: vLLM v0.32.0 (probado, con detección automática de cuantización y núcleos Marlin); no se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 504 tok/s agregados a concurrencia 8 y 753 tok/s a concurrencia 16 en A100 40 GB con la configuración del autor; TTFT p50 de 0,93 s y 1,04 s respectivamente.
- El autor recomienda `--enable-prefix-caching`, `--mamba-ssm-cache-dtype bfloat16` y `--prefix-match-unit 16` para el servicio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-abliterated-v4-W4A16 (este) | 34,66 B totales / ~3 B activos | 65.536 servidos (262.144 nativo) | W4A16, ~19,4 GB | Apache-2.0 | Hugging Face, vLLM |
| Bahushruth/Qwen3.6-35B-A3B-abliterated-v4 (base) | 34,66 B totales / ~3 B activos | 262.144 nativo | BF16, ~69,3 GB | Apache-2.0 | Hugging Face |
| Checkpoint GPTQ de la misma arquitectura (referencia del autor) | 34,66 B totales / ~3 B activos | no disponible | GPTQ 4 bits | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo no censurado (abliterado): puede producir contenido sensible o inexacto; es responsabilidad del desplegador implementar filtrado en la capa de aplicación.
- Tasa de rechazo residual del 8,3 % en prompts legítimos, según la validación del autor; un modelo abliterado puede conservar reflejos de prudencia.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad.
- La cuantización a 4 bits puede degradar ligeramente la calidad frente al BF16 original; el autor no publica una comparación cuantitativa de calidad.
- Contexto servido limitado a 65.536 tokens en esta configuración, aunque el modelo soporte 262.144 en nativo.
- Idiomas declarados: francés e inglés; el rendimiento en castellano no está validado explícitamente, aunque la herencia Qwen sugiere capacidades multilingües.
- Licencia Apache-2.0 permite uso comercial, pero el carácter abliterado puede implicar obligaciones adicionales según la jurisdicción y el caso de uso.
- El modelo se sirve en producción a través de la API Effrenus del autor; verificar términos y condiciones de ese servicio antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HagridEFF/Qwen3.6-35B-A3B-abliterated-v4-W4A16
- Modelo base: https://huggingface.co/Bahushruth/Qwen3.6-35B-A3B-abliterated-v4
- AutoRound: https://github.com/intel/auto-round
- Conjunto de calibración: https://huggingface.co/datasets/NeelNanda/pile-10k
- API del autor (Effrenus): https://effrenus.com/en
