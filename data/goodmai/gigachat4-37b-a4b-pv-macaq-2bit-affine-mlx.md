# goodmai/GigaChat4-37B-A4B-PV-MACaQ-2bit-Affine-MLX

## Resumen

GigaChat4-37B-A4B-PV-MACaQ-2bit-Affine-MLX es una cuantización de 2 bits de los expertos enrutados del modelo GigaChat4-37B-A4B (base `ai-sage/GigaChat4-37B-A4B-bf16`), publicada por el usuario `goodmai` para su uso en Apple Silicon mediante MLX. El modelo original es un transformer disperso (MoE) de 37B parámetros totales con aproximadamente 4B activos por token, orientado a generación de texto conversacional. Esta variante aplica la receta propietaria PV-MACaQ (rotación Walsh-Hadamard por bloques de 64, normalización `pre_scale`, barrido de clipping MSE y refinado por mínimos cuadrados) para comprimir el checkpoint hasta 11,72 GB, lo que permite ejecutarlo de forma residente en un Mac con 24 GB de memoria unificada.

La relevancia de esta ficha radica en que demuestra que un MoE de 37B puede caber y ejecutarse en hardware de consumo Apple con una pérdida de calidad controlada (SQNR medio de 18,11 dB frente a 16,47 dB de una cuantización affine RTN ingenua). El autor reporta métricas medidas en un M4 Pro de 24 GB: 385 tok/s de prefill y 50,43 tok/s de decode en modo residente, con 13,82 GB de pico de GPU. No obstante, la licencia del modelo base es Noncommercial 1.0, lo que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (sparse mixture-of-experts) con capas GDN (Gated DeltaNet) y expertos compartidos |
| Parametros totales | 37B (según nombre del modelo base; no verificado en esta variante) |
| Parametros activos | ~4B (según nombre del modelo base A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos enrutados: 2-bit PV-MACaQ (g64, WHT-64); densas/GDN/experto compartido: 4-bit PV-MACaQ (g64); embeddings y LM head: 6-bit affine (g64) |
| Idiomas soportados | no disponibles |
| Licencia | Noncommercial License 1.0 (heredada del modelo base según el autor) |
| Formato de pesos | MLX (safetensors), 33 shards + sidecar `dflash_draft/` |
| Tamano del checkpoint | 11,72 GB |
| Libreria | mlx |
| Modelo base | ai-sage/GigaChat4-37B-A4B-bf16 |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) que combina capas densas con capas GDN (Gated DeltaNet, una variante de atención lineal) y expertos compartidos. De los 37B parámetros totales, aproximadamente 4B se activan por token, lo que reduce el coste computacional por paso frente a un modelo denso del mismo tamaño. Esta variante no ha sido reentrenada: es una cuantización post-entrenamiento del checkpoint `ai-sage/GigaChat4-37B-A4B-bf16` realizada con la herramienta PV-MACaQ del autor.

La receta de cuantización aplica una rotación Walsh-Hadamard por bloques de 64 (`g64`, WHT-64) antes de cuantizar, con normalización `pre_scale = std^0.5` de media 1, barrido de clipping por error cuadrático medio (MSE), pulido V-step de ±1 y refinado por mínimos cuadrados del `pre_scale`. Los expertos enrutados se cuantizan a 2 bits (SQNR medio 18,11 dB frente a 16,47 dB de affine RTN), las capas densas, GDN y el experto compartido a 4 bits, y los embeddings y la LM head a 6 bits affine. El checkpoint incluye un sidecar `dflash_draft/` para decodificación especulativa (DFlash2), aunque el autor recomienda no usarlo en MoE a 2 bits porque la verificación de bloques multi-token amplía el número de expertos activos por paso a los 64 expertos enrutados.

## Capacidades

- Generación de texto conversacional y multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generación de código: capacidades heredadas del modelo base GigaChat4-37B-A4B; no se detallan en la información disponible.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el servidor Basalt expone endpoints OpenAI (`/v1/*`), Anthropic (`/v1/messages`) y MCP (`basalt serve --mcp`), lo que habilita integración con agentes.
- Capacidades multilingües: no disponibles (el modelo base GigaChat está orientado al ruso, pero no se confirma en esta ficha).
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.
- Decodificación especulativa opcional mediante el sidecar DFlash2 (`--mtp`), aunque el autor desaconseja su uso en esta configuración de 2 bits.

## Casos de uso

- Asistente conversacional local en Mac: el modelo cabe en 13,82 GB de GPU en un M4 Pro de 24 GB y ofrece 50,43 tok/s de decode en modo residente, suficiente para chat interactivo con TTFT de 0,48 s sin depender de la nube.
- Prototipado de agentes con MCP: el servidor Basalt expone `--mcp` y endpoints compatibles con OpenAI y Anthropic, lo que permite conectar el modelo a herramientas locales (ficheros, shell, APIs) en un flujo de agente de un solo equipo.
- Evaluación de cuantización extrema en MoE: investigadores pueden comparar la calidad de 2 bits PV-MACaQ frente a affine RTN (18,11 dB vs 16,47 dB de SQNR) y medir el impacto en tareas reales antes de adoptar la receta en otros MoE.
- Generación de texto offline en entornos sin conectividad: al ejecutarse íntegramente en Apple Silicon con MLX, el modelo funciona sin red, útil para entornos air-gapped donde no se permite enviar datos a servicios externos.
- Investigación académica no comercial: la licencia Noncommercial 1.0 del modelo base permite su uso en proyectos de investigación, tesis y experimentos docentes sobre inferencia eficiente en hardware de consumo.
- Benchmarking de decodificación especulativa en MoE: el sidecar DFlash2 permite estudiar el compromiso entre throughput y número de expertos activos por paso, un fenómeno relevante para el diseño de kernels MoE de baja precisión.
- Generación de código y documentación técnica asistida: heredando las capacidades del modelo base GigaChat4, puede usarse como copiloto local en editores compatibles con la API OpenAI, aunque la cuantización de 2 bits puede degradar tareas sensibles a precisión.

## Benchmarks y rendimiento

El autor publica métricas de inferencia medidas en un M4 Pro de 24 GB con Basalt `49bba20` (Release Gate C):

| Modo | Prefill | Decode SLO | Última req. decode | ITL p50 / p95 | TTFT p50 | GPU Peak | Estado |
|---|---:|---:|---:|---:|---:|---:|---|
| Residente (`--no-streaming`) | 385,35 tok/s | 50,43 tok/s | 51,34 tok/s | 19,4 ms / 21,2 ms | 0,480 s | 13,82 GB | 0 non-finite / 0 saturated |
| Residente + DFlash2 (`--mtp`) | 409,42 tok/s | 26,83 tok/s | 26,48 tok/s | 37,8 ms / 41,2 ms | 0,486 s | 15,22 GB | 0 non-finite / 0 saturated |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único indicador de calidad es el SQNR medio de cuantización: 18,11 dB para los expertos enrutados con PV-MACaQ frente a 16,47 dB con affine RTN.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: 13,82 GB de pico de GPU en modo residente (medido en M4 Pro de 24 GB); el checkpoint ocupa 11,72 GB en disco.
- GPU recomendadas: Apple Silicon con al menos 24 GB de memoria unificada (M4 Pro 24 GB es la configuración de referencia medida). No se han probado GPU NVIDIA en esta variante, ya que el formato es MLX.
- Cabe en GPU de consumo: sí, en Mac con 24 GB o más (M4 Pro, M4 Max, M3 Max, M2 Ultra). No cabe en Mac de 16 GB por el pico de 13,82 GB más el overhead del sistema.
- Opciones de despliegue: Basalt (`basalt serve goodmai/GigaChat4-37B-A4B-PV-MACaQ-2bit-Affine-MLX`), con servidor REST compatible con OpenAI, Anthropic y MCP. No es compatible con vLLM, llama.cpp, Ollama ni TGI por el formato MLX y el código personalizado.
- Latencia y throughput: 385,35 tok/s de prefill, 50,43 tok/s de decode, ITL p50 de 19,4 ms y TTFT de 0,480 s en M4 Pro 24 GB (modo residente).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GigaChat4-37B-A4B-PV-MACaQ-2bit-Affine-MLX (esta ficha) | 37B totales / ~4B activos | no disponible | 50,43 tok/s decode en M4 Pro 24 GB; SQNR 18,11 dB | Noncommercial 1.0 | Hugging Face, MLX |
| ai-sage/GigaChat4-37B-A4B-bf16 (base) | 37B totales / ~4B activos | no disponible | no disponible | Noncommercial 1.0 | Hugging Face, bf16 |
| Otras cuantizaciones de GigaChat4-37B-A4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (MoE de ~37B en Apple Silicon) más allá del modelo base. La comparativa con modelos como Mixtral 8x7B o Qwen MoE requeriría datos de rendimiento que no están en la información proporcionada.

## Limitaciones y advertencias

- Licencia Noncommercial 1.0 heredada del modelo base: prohibido el uso comercial sin autorización expresa del titular de `ai-sage/GigaChat4-37B-A4B-bf16`.
- La cuantización a 2 bits de los expertos enrutados introduce pérdida de calidad medible (SQNR 18,11 dB); tareas sensibles a precisión numérica, código o matemáticas pueden degradarse respecto al bf16.
- La decodificación especulativa con DFlash2 reduce el throughput a la mitad (26,83 tok/s frente a 50,43 tok/s) en esta configuración de 2 bits porque amplía los expertos activos a los 64 enrutados; el autor recomienda el modo residente sin `--mtp`.
- Riesgo de alucinación: no evaluado en la información disponible; el modelo base es conversacional y no se han publicado benchmarks de fiabilidad.
- Idiomas soportados no confirmados en esta ficha; el modelo base GigaChat está orientado al ruso, pero no se detalla cobertura multilingüe.
- Longitud de contexto no disponible: no se puede garantizar el comportamiento en conversaciones largas.
- Requiere código personalizado (`custom_code`) y la librería MLX: no es portable a ecosistemas estándar como transformers, vLLM o llama.cpp.
- El repositorio tiene 55 descargas y 0 likes en el momento de la consulta, lo que indica poca validación comunitaria.
- El recuento de parámetros no está verificado en esta variante; los 37B/4B provienen del nombre del modelo base y deben tratarse como no confirmados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/goodmai/GigaChat4-37B-A4B-PV-MACaQ-2bit-Affine-MLX
- Modelo base: https://huggingface.co/ai-sage/GigaChat4-37B-A4B-bf16
- Basalt v0.23.0 (GitHub): https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Agent Index (llms.txt): https://bas-alt.vercel.app/llms.txt
- ModelScope Index: https://www.modelscope.ai/models/goodmai/Basalt
- 1-Click Launcher: https://goodmai-run-with-basalt.static.hf.space/
