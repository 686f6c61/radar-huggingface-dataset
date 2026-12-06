# 0xSero/Qwen4-35B-A3B-EXL3-E3-NE6

## Resumen

Qwen4-35B-A3B-EXL3-E3-NE6 es una cuantización EXL3 del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario 0xSero. El modelo base es un transformer MoE (mixture of experts) de Qwen con 35.000 millones de parámetros totales y 3.000 millones activos por token, orientado a tareas multimodales de imagen-texto a texto. Esta versión cuantizada está pensada específicamente para maximizar la velocidad de decodificación en una única GPU RTX PRO 6000 Blackwell de 96 GB, empleando decodificación especulativa MTP (multi-token prediction).

La particularidad de esta build es la estrategia de cuantización diferenciada: los expertos enrutados (40 capas de texto más la capa MTP, 31.488 lineales) se almacenan en EXL3 trellis con codebook mcg a 3,0 bits por peso, mientras que las proyecciones de atención, atención lineal (GDN), expertos compartidos, proyecciones no-expertas del MTP y la cabeza LM se guardan a 6,0 bits por peso. Esto contrasta con la variante MCG3 del mismo autor, que mantiene las proyecciones no-expertas a 16 bits; el cambio permite activar la ruta de decodificación capturada en grafo del motor, con una mejora de velocidad de 2,5× a cambio de un incremento de divergencia KL de solo 0,0008 nats.

El resultado es un modelo que conserva una fidelidad muy alta respecto al original BF16 (KLD medio de 0,0237 nats, 95,09% de acuerdo top-1) y que alcanza 265,4 tok/s en decodificación a concurrencia 1, escalando hasta 520,9 tok/s a concurrencia 16, con capacidad de contexto de 262.144 tokens. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con atención y atención lineal GDN, capa MTP para decodificación especulativa |
| Parametros totales | 35B (8.368.867.859 según safetensors del repo cuantizado) |
| Parametros activos | 3B (aproximado, según nomenclatura A3B del modelo base) |
| Longitud de contexto | 262.144 tokens (cache configurado en `serve.py`; needle retrieval verificado a 122.622 y 250.122 tokens) |
| Tipos de cuantizacion | EXL3 trellis: expertos enrutados a 3,0 bpw (codebook mcg); atención, GDN, expertos compartidos, proyecciones MTP no-expertas y LM head a 6,0 bpw; routers, gates, norms, hyper-connections, PLE, embeddings y vision tower sin cuantizar (FP16/BF16). Tabla n-gram en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3), requiere exllamav3 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35.000 millones de parámetros totales y 3.000 millones activos, que combina capas de atención estándar con capas de atención lineal GDN (gated delta network). Incluye una capa MTP (multi-token prediction) que se emplea para decodificación especulativa, y una tabla de embeddings n-gram (PLE) de 41,0 GB en BF16 que se mantiene byte-idéntica al modelo fuente. El pipeline es image-text-to-text, por lo que incorpora una torre de visión que no se cuantiza en esta build.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base, ya que la model card de esta cuantización no los detalla. La innovación técnica destacable de esta build es la cuantización diferenciada que permite activar la ruta de decodificación capturada en grafo del motor exllamav3, junto con la decodificación especulativa MTP (k=2) siempre activa, y un conjunto de switches de motor (EXL3_PIECEWISE, EXL3_MOE_SH_STREAM, EXL3_MTP_GRAPH, EXL3_GDN_REWIND_DEFER, entre otros) que optimizan el rendimiento en la RTX PRO 6000 Blackwell.

## Capacidades

- Generación de texto conversacional multi-turno, con separación del razonamiento en el campo `reasoning_content` del servidor OpenAI-compatible.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias a la torre de visión incluida sin cuantizar.
- Razonamiento multi-paso y modo thinking (etiquetas think gestionadas por el servidor).
- Tool calling / function calling: las llamadas a herramientas de Qwen4 se devuelven como `tool_calls` en el servidor `runtime/serve.py`.
- Decodificación especulativa MTP siempre activa para acelerar la generación.
- Recuperación de información en contexto largo (needle retrieval verificado a más de 250.000 tokens).
- Capacidades multilingües: no disponible (no se especifican idiomas en la información).

## Casos de uso

- Asistente conversacional de contexto largo: el modelo puede mantener conversaciones multi-turno con hasta 262.144 tokens de contexto, lo que permite cargar documentos extensos o historiales completos sin truncar, gracias a la ventana verificada mediante needle retrieval.
- Generación de código en producción con tool calling: el servidor OpenAI-compatible devuelve `tool_calls` estructurados, lo que facilita integrarlo en pipelines de CI/CD o agentes que invocan funciones externas.
- Análisis de documentos con imágenes: al ser image-text-to-text, puede procesar capturas, diagramas o páginas escaneadas junto con texto para tareas de extracción y resumen.
- Despliegue de agentes multi-paso: la combinación de razonamiento separado (`reasoning_content`), tool calling y contexto largo lo hace adecuado para agentes que planifican y ejecutan varias acciones encadenadas.
- Servicio de inferencia de alta concurrencia en una sola GPU: con 520,9 tok/s agregados a concurrencia 16 en una RTX PRO 6000 Blackwell, es viable para atender a varios usuarios simultáneamente en un único nodo.
- Prototipado e investigación en local: la cuantización a 3,0/6,0 bpw reduce el peso de los shards a 16,8 GB (más la tabla n-gram de 41,0 GB en RAM de host), lo que permite experimentar con un MoE de 35B en hardware de una sola tarjeta profesional.
- Evaluación de fidelidad de cuantizaciones: los datos de KLD y acuerdo top-1 publicados permiten comparar estrategias de cuantización en paneles reproducibles.

## Benchmarks y rendimiento

Calidad frente al modelo fuente BF16 (panel de 25 ventanas × 2.048 tokens, 12.800 posiciones, stride 4):

| Metrica | Esta build (speed) | MCG3 (no-expertos 16 bits) |
|---|---:|---:|
| KLD medio (nats) | 0,0237 | 0,0229 |
| Acuerdo top-1 | 95,09% | 95,26% |
| Acuerdo top-3 / top-5 | 99,47% / 99,82% | 99,51% / 99,85% |
| PPL (fuente 2,603) | 2,614 | 2,616 |

Velocidad de decodificación (RTX PRO 6000 Blackwell Max-Q, 96 GB, una tarjeta, MTP k=2, mediana de 8 prompts × 384 tokens nuevos):

| Concurrencia | 1 | 2 | 3 | 4 | 8 | 16 |
|---|---:|---:|---:|---:|---:|---:|
| Decode tok/s | 265,4 | 297,6 | 305,7 | 341,3 | 446,3 | 520,9 |

Velocidad de prefill:

| Tokens de prompt | 512 | 2K | 8K | 32K | 64K | 120K |
|---|---:|---:|---:|---:|---:|---:|
| Prefill tok/s | 2.313 | 7.476 | 12.238 | 13.341 | 13.427 | 13.024 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: los shards del modelo ocupan 16,8 GB; la tabla n-gram (41,0 GB) puede mantenerse en RAM de host con `-ngr` o servirse desde GPU con `EXL3_NGRAM_DEVICE=1`. En la configuración medida se usó una única GPU de 96 GB.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) es la tarjeta de referencia de las mediciones. No se dispone de datos para otras GPU.
- Cabe en consumer GPU: no disponible (la build está pensada para una tarjeta profesional de 96 GB; no se documenta comportamiento en RTX 4090 u otras consumer).
- Opciones de despliegue: exllamav3 en la rama `sybil-solutions/exllamav3@ecab0d73` (v1.6.9 más la arquitectura Qwen4-MoE y los kernels de decodificación), con `runtime/serve.py` como servidor OpenAI-compatible. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 265,4 tok/s a concurrencia 1 y 520,9 tok/s a concurrencia 16 en decodificación; prefill de 2.313 a 13.427 tok/s según longitud de prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KLD) | Velocidad decode (c=1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-E3-NE6 (esta build) | 35B totales / 3B activos | 262.144 | 0,0237 nats | 265,4 tok/s | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-EXL3-MCG3 | 35B totales / 3B activos | no disponible | 0,0229 nats | 58,7–68,0 tok/s | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | no disponible | referencia | no disponible | Apache-2.0 | Hugging Face |

La comparación con modelos de otros autores no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce divergencia respecto al BF16: KLD de 0,0237 nats y acuerdo top-1 del 95,09%, lo que implica que aproximadamente un 5% de las predicciones top-1 difieren del modelo fuente.
- El campo `bits: 3.12` de `quantization_config.json` es un promedio del conversor sobre los lineales cuantizados, no la tasa de bits del modelo completo; no debe usarse como referencia de tamaño.
- Requiere una rama específica del motor exllamav3 (`sybil-solutions/exllamav3@ecab0d73`); no funciona con la versión estándar sin esa rama.
- La tabla n-gram de 41,0 GB en BF16 es obligatoria junto con `ngram_aux.safetensors`; sin ella el modelo no funciona correctamente.
- Los switches de motor son opt-in; sin ellos el comportamiento es el de la v1.6.9 estándar, con menor rendimiento.
- Solo se han publicado mediciones en una RTX PRO 6000 Blackwell de 96 GB; el rendimiento en otras GPU no está documentado.
- No se especifican idiomas soportados ni sesgos conocidos en la información disponible.
- Riesgo de alucinación: inherente a los modelos generativos; no se documenta una evaluación específica en esta build.
- Licencia Apache-2.0 permite uso comercial, pero se debe conservar el `LICENSE` original y consultar el `NOTICE` de atribución.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xSero/Qwen4-35B-A3B-EXL3-E3-NE6
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante MCG3 del mismo autor: https://huggingface.co/0xSero/Qwen4-35B-A3B-EXL3-MCG3
- Repositorio exllamav3: https://github.com/turboderp-org/exllamav3
- Rama del motor requerida: https://github.com/sybil-solutions/exllamav3/tree/ecab0d737981d6c10adabde9a2f881a58d4ce81e
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
