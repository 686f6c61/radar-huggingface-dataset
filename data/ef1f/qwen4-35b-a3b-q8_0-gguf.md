# ef1f/Qwen4-35B-A3B-Q8_0-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de arquitectura Mixture of Experts (MoE) desarrollado por Alibaba Qwen. El modelo tiene 56.376.690.560 parámetros totales (56,4B) con aproximadamente 3B parámetros activos por token, lo que lo sitúa en la categoría de modelos MoE de gran tamaño pero bajo coste computacional por inferencia. Está diseñado para conversación, razonamiento y tareas multimodales, ya que incluye un proyector de visión que permite entrada de imágenes.

Esta ficha documenta la cuantización Q8_0 en formato GGUF publicada por el usuario ef1f, que reproduce byte a byte los ficheros de bartowski/Qwen4-35B-A3B-GGUF. El repositorio existe para facilitar el acceso a los ficheros sin la complejidad del GGUF fragmentado. La cuantización Q8_0 conserva prácticamente la calidad del modelo original con un peso de aproximadamente 35 GiB en pesos.

La relevancia de esta ficha radica en que permite ejecutar un MoE de 56B parámetros con solo 3B activos en hardware de consumo de gama alta o en estaciones con memoria unificada grande, manteniendo una ventana de contexto nativa de 1.048.576 tokens y soporte de visión. La licencia Apache-2.0 facilita el uso comercial sin restricciones adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; incluye proyector de visión |
| Parámetros totales | 56.376.690.560 (56,4B) |
| Parámetros activos | ~3B por token |
| Longitud de contexto | 1.048.576 tokens nativos; calidad de atención degradada antes del límite (recomendado 128k–256k) |
| Tipos de cuantización | Q8_0 (esta ficha); el modelo base admite otras cuantizaciones GGUF publicadas por terceros |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos fragmentos Q8_0 + mmproj f16 para visión) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts con 56,4B parámetros totales y aproximadamente 3B activos por token. Esta configuración permite un coste de inferencia cercano al de un modelo denso de 3B mientras se dispone de la capacidad representacional de un modelo mucho mayor. Incluye un proyector de visión (mmproj) que habilita la entrada de imágenes, por lo que el modelo es multimodal en entrada.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en la información proporcionada. La model card de esta cuantización no incluye esos datos y remite al modelo base. La cuantización Q8_0 fue realizada por bartowski e incluye el proyector de visión en f16 (0,90 GB).

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y matemáticas (capacidad inferida del modelo base; no se detallan benchmarks en la información disponible).
- Generación de código (capacidad inferida del modelo base; no se detallan benchmarks).
- Entrada de imágenes mediante el proyector de visión incluido (mmproj f16).
- Soporte multilingüe limitado a inglés, chino y ruso según los metadatos.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con llama.cpp/Ollama.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni modo de razonamiento con etiquetas think.

## Casos de uso

- Asistente conversacional de contexto largo: con 1M tokens nativos y KV cache de ~25 KiB/token, puede mantener conversaciones o documentos de cientos de miles de tokens, aunque se recomienda limitar a 128k–256k para tareas que requieran precisión.
- Análisis de documentos extensos: procesar contratos, informes o bases de código completas en una sola ventana, aprovechando el contexto nativo de 1M tokens.
- Descripción y análisis de imágenes: el proyector de visión permite tareas de image captioning, extracción de información de capturas o análisis de diagramas.
- Despliegue local en estaciones con memoria unificada: con ~38 GiB de VRAM para 128k de contexto, es viable en equipos como Strix Halo (107 GiB UMA) con offload 100% a GPU.
- Generación de código en pipelines locales: al ejecutarse con llama.cpp u Ollama, puede integrarse en flujos de desarrollo sin depender de APIs externas.
- Atención al cliente multilingüe (en/zh/ru): adecuado para mercados de habla inglesa, china y rusa, con conversaciones multi-turno de contexto largo.
- Investigación y experimentación con MoE: útil para estudiar el comportamiento de modelos MoE de gran tamaño con bajo coste de activación en hardware accesible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Rendimiento medido de inferencia (según la model card):

| Métrica | Valor |
|---|---|
| Generación (Radeon 8060S, Strix Halo, 107 GiB UMA) | 40 tok/s |
| Offload a GPU | 100% |
| Pesos en VRAM | ~35 GiB |
| KV cache a 131.072 tokens | 3,2 GiB (~38 GiB total) |
| KV cache a 524.288 tokens | 12,5 GiB (~48 GiB total) |
| KV cache a 1.048.576 tokens | 25,0 GiB (~62 GiB total) |

## Requisitos de hardware

- VRAM estimada: ~35 GiB para pesos; ~38 GiB a 128k de contexto; ~48 GiB a 512k; ~62 GiB a 1M.
- GPU recomendadas: estaciones con memoria unificada grande (Strix Halo con 107 GiB UMA medida a 40 tok/s); GPUs de datacenter con 48–80 GB (A100 80GB, H100) para contexto largo; no cabe en GPUs de consumo de 24 GB en Q8_0.
- ¿Cabe en GPU de consumo? No en Q8_0; sería necesario recurrir a cuantizaciones menores (no incluidas en esta ficha) o a offload parcial a CPU.
- Opciones de despliegue: llama.cpp (llama-server con `-ngl 99`), Ollama (requiere crear el modelo localmente con `ollama create` porque el registro rechaza GGUF fragmentados), y cualquier runtime compatible con GGUF.
- Latencia/throughput: 40 tok/s de generación medidos en Strix Halo con offload total.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones verificadas de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (esta ficha, Q8_0) | 56,4B | ~3B | 1.048.576 | Apache-2.0 | GGUF en HF |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La calidad de atención se degrada bastante antes del límite de 1M tokens; para trabajo crítico se recomienda 128k–256k.
- Idiomas soportados limitados a inglés, chino y ruso según los metadatos; no se garantiza buen rendimiento en castellano.
- Riesgo de alucinación inherente a modelos de lenguaje; no se documentan evaluaciones de fidelidad en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La descarga mediante `ollama pull` falla por el rechazo a GGUF fragmentados; es necesario descargar los fragmentos y crear el modelo localmente listando cada fragmento como una línea `FROM` independiente.
- El repositorio tiene 0 descargas y 0 likes; es una réplica de la cuantización de bartowski, no una cuantización original.
- El uso comercial está permitido por Apache-2.0, pero conviene verificar los términos del modelo base Qwen4-35B-A3B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ef1f/Qwen4-35B-A3B-Q8_0-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización original de bartowski: https://huggingface.co/bartowski/Qwen4-35B-A3B-GGUF
