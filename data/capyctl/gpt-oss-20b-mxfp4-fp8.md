# capyctl/gpt-oss-20b-MXFP4-FP8

## Resumen

`capyctl/gpt-oss-20b-MXFP4-FP8` es una cuantización híbrida del modelo `openai/gpt-oss-20b` publicada por el usuario capyctl, construida sobre el trabajo de conversión de Keystone (shardiolabs). El checkpoint mantiene los pesos expertos originales en MXFP4 (grupo 32, escalas E8M0), convierte las 96 matrices de atención Q/K/V/O a FP8 E4M3 con escalas multiplicativas FP32 por canal de salida, y conserva en BF16 la cabeza de salida, el embedding de entrada, los routers, las normas y los sesgos. El resultado reduce el payload de tensores de 13,76 GB a 13,13 GB y las lecturas estimadas de pesos por token en batch uno de 3,708 GB a 3,072 GB (un 17,2 % menos).

El modelo base es un transformer con mezcla de expertos (MoE) de OpenAI, con 11.359.608.384 parámetros totales según los metadatos del Hub y una ventana de contexto de 131.072 tokens, orientado a generación de texto, razonamiento y uso de herramientas. Esta variante está pensada para servirse en vLLM 0.32.0 sobre hardware NVIDIA GB10 (por ejemplo, DGX Spark), con cuantización FP8 de la caché KV y sin modelo borrador de decodificación especulativa.

La relevancia de esta ficha radica en que el autor publica mediciones reproducibles frente al checkpoint original de OpenAI, al checkpoint BF16 de LMSYS, a ggml-org en llama.cpp y a otras cuantizaciones NVFP4 de la comunidad, además de una auditoría de 459 tensores fuente y 5.019 tensores candidatos. No obstante, se trata de un artefacto de la comunidad con 76 descargas y 0 likes en el momento de la consulta, por lo que su adopción en producción debe evaluarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), derivada de `openai/gpt-oss-20b` |
| Parametros totales | 11.359.608.384 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (configuración de servicio medida) |
| Tipos de cuantizacion | MXFP4 (expertos, grupo 32, escalas E8M0), FP8 E4M3 (atención Q/K/V/O, escalas FP32 por canal de salida), BF16 (cabeza de salida, embedding, routers, normas y sesgos), FP8 E4M3 para KV cache en la configuración medida |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería declarada: vllm) |
| Tamano del repositorio | 13,2 GB |
| Payload de tensores | 13.125.022.848 bytes (frente a 13.761.264.768 bytes del checkpoint de OpenAI) |
| Lecturas estimadas de pesos por token (batch 1) | 3,072 GB/token (frente a 3,708 GB/token del original) |
| Modelo base | openai/gpt-oss-20b (revisión `6cee5e81ee83917806bbde320786a8fb61efebee`) |

## Arquitectura y entrenamiento

El checkpoint hereda íntegramente la arquitectura y el entrenamiento de `openai/gpt-oss-20b`: no se ha reentrenado ni ajustado con datos adicionales. La conversión afecta únicamente a la representación numérica de los pesos. Los bancos de expertos se serializan por experto en formato Quark reversible, manteniendo el empaquetado MXFP4 original con grupo 32 y escalas E8M0; los sesgos de experto permanecen en BF16 byte a byte idénticos. Las 96 matrices de atención Q/K/V/O se convierten a FP8 E4M3 con escalas multiplicativas FP32 por canal de salida, y en tiempo de ejecución se aplica cuantización dinámica FP8 por token a la entrada. La cabeza de salida y el embedding de entrada siguen sin atar (untied) y en BF16, porque la implementación instalada de GPT-OSS en vLLM no propaga la configuración de cuantización a la cabeza.

La auditoría publicada cubre 459 tensores fuente y 5.019 tensores candidatos: los 144 tensores empaquetados de pesos, escalas y sesgos de experto se reconstruyen byte a byte, los 96 pares de peso y escala de atención cumplen la regla de conversión y el resto de tensores queda sin cambios. El autor no documenta datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO, ya que todo ello corresponde al modelo base y no se detalla en la información disponible. Tampoco se documentan innovaciones de decodificación especulativa: las mediciones se realizan sin modelo borrador.

## Capacidades

- Generación de texto conversacional en inglés y otros idiomas (los idiomas concretos no están listados en la ficha del repositorio).
- Razonamiento con modo de esfuerzo configurable (las mediciones usan "reasoning effort low").
- Resolución de problemas matemáticos: 237/250 en GSM8K con un límite de 8.192 tokens totales, sin errores HTTP ni truncamientos por precisión.
- Uso de herramientas y function calling: 30/30 en la batería de herramientas del autor.
- Recuperación en contexto largo: 48/48 observaciones correctas en documentos de 32k, 64k, 96k y 111k tokens, con las tres claves presentes y en orden exacto.
- Servido con vLLM 0.32.0 y caché KV en FP8 E4M3; compatible con despliegue mediante Keystone 0.1.12 (TP1).
- Capacidades multimodales, de audio o de visión: no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo soporta conversaciones multi-turno con hasta 131.072 tokens de contexto, lo que permite mantener el historial completo de un cliente y documentación de producto en la misma ventana sin truncar. Las mediciones de recuperación a 96k y 111k tokens (48/48 correctas) respaldan este escenario.
- Generación y revisión de código en pipelines de CI/CD: el modelo pasa 30/30 en la batería de herramientas, por lo que puede integrarse como agente que invoca funciones de compilación, ejecución de tests o consulta de repositorios. En un GB10 rinde 57,77 tokens/s en un flujo y 196,71 tokens/s agregados en ocho flujos, suficiente para tareas de revisión por lotes.
- Análisis de documentos largos: con 131.072 tokens de contexto y decodificación sostenida de 42,54 tokens/s a 110.000 tokens de entrada, es adecuado para resumir contratos, informes técnicos o expedientes que no caben en modelos de contexto corto.
- Asistente de razonamiento matemático y tutoría: el resultado de 237/250 en GSM8K con límite de 8.192 tokens permite usarlo en problemas de aritmética de varios pasos, con la cautela de que una diferencia de una respuesta no establece ventaja de precisión frente al original.
- Servicio de inferencia en hardware de un solo nodo: la reducción del 17,2 % en lecturas de pesos por token y el rendimiento medido en un GB10 lo hacen apto para despliegues on-premise donde no hay acceso a GPU de datacenter, con vLLM y sin drafter.
- Evaluación comparativa de cuantizaciones: el repositorio incluye auditoría tensor a tensor y mediciones frente a OpenAI, LMSYS BF16, ggml-org en llama.cpp y dos checkpoints NVFP4, lo que lo convierte en referencia para equipos que comparan estrategias de cuantización MXFP4/FP8 en modelos MoE.
- Procesamiento por lotes con alto rendimiento agregado: los 196,71 tokens/s agregados en ocho flujos permiten servir varias peticiones concurrentes en un único GB10 con caché KV FP8 y LMCache desactivado.

## Benchmarks y rendimiento

Mediciones del autor en un NVIDIA GB10, vLLM 0.32.0, TP1, contexto de 131.072 tokens, KV en FP8 E4M3, LMCache desactivado, temperatura cero, esfuerzo de razonamiento bajo, ocho prompts fijos de chat y código, un calentamiento y tres rondas medidas, límite de 512 tokens totales de finalización incluyendo razonamiento.

| Checkpoint y configuración | 1 flujo (tokens/s) | 8 flujos agregado (tokens/s) | TTFT 24k, 1/4 flujos (s) | GSM8K | Herramientas |
|---|---:|---:|---|---:|---:|
| Este checkpoint, vLLM 0.32.0, sin drafter | 57,77 | 196,71 | 3,543 / 9,601 | 237/250 | 30/30 |
| OpenAI, mismo vLLM 0.32.0 | 45,81 | 184,07 | 3,760 / 10,141 | 236/250 | 30/30 |
| OpenAI en SGLang 0.5.22, ajustes de 131k, sin drafter | 44,85 | 178,67 | 3,180 / 12,236 | 232/250 | 30/30 |
| LMSYS `gpt-oss-20b-bf16`, mismo vLLM, MoE en BF16 | 28,22 | 70,14 | no medido | 237/250 | 30/30 |
| ggml-org MXFP4/Q8_0, llama.cpp b12242, sin drafter | 76,16 | 145,87 | 6,092 / 18,688 | 237/250 (un tope alcanzado) | 30/30 |

Según el autor, este checkpoint es un 26,1 % más rápido en un flujo y un 6,9 % más en ocho flujos que el checkpoint de OpenAI en el mismo vLLM. llama.cpp lidera la decodificación en un solo flujo, pero su resultado de GSM8K incluye un truncamiento por límite de tokens con espacios Unicode repetidos, por lo que no es una pasada limpia de revisión de salida.

Decodificación en contexto largo (tres rondas por documento fijo, límite de 512 tokens totales, decodificación sin TTFT, caché de prefijos desactivada):

| Tokens de entrada exactos | Este checkpoint (tokens/s) | OpenAI, mismo vLLM (tokens/s) | Referencia (tokens/s) |
|---:|---:|---:|---:|
| 8.000 | 56,35 | 44,85 | 43,67 |
| 32.000 | 52,23 | 42,18 | 40,32 |
| 64.000 | 47,57 | 39,17 | 36,71 |
| 110.000 | 42,54 | 35,50 | 32,48 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 13,2 GB y el payload de tensores es de 13,13 GB, por lo que el peso en memoria ronda esa cifra más el estado de KV y las activaciones.
- GPU recomendadas: NVIDIA GB10 es el hardware validado por el autor (vLLM 0.32.0, TP1). El soporte de MXFP4 y FP8 E4M3 en otras GPU depende de la implementación de kernels de vLLM y no está documentado en la información disponible.
- Cabe en GPU de consumo: no disponible; no se documenta compatibilidad con RTX 4090 u otras GPU consumer.
- Opciones de despliegue: vLLM 0.32.0 (validado), Keystone 0.1.12 como capa de servicio, y SGLang 0.5.22 como referencia comparativa sobre el checkpoint de OpenAI. llama.cpp se menciona únicamente para el checkpoint de ggml-org, no para este.
- Latencia y throughput: 57,77 tokens/s en un flujo y 196,71 tokens/s agregados en ocho flujos; TTFT de 3,543 s (un flujo) y 9,601 s (cuatro flujos) con 24k tokens de entrada; decodificación de 56,35 a 42,54 tokens/s entre 8.000 y 110.000 tokens de entrada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `capyctl/gpt-oss-20b-MXFP4-FP8` | 11.359.608.384 | 131.072 | 57,77 tok/s (1 flujo), 196,71 tok/s (8 flujos), GSM8K 237/250 | Apache 2.0 | 76 descargas, 0 likes |
| `openai/gpt-oss-20b` | no disponible en la información | 131.072 (configuración medida) | 45,81 tok/s (1 flujo), 184,07 tok/s (8 flujos), GSM8K 236/250 | Apache 2.0 | Checkpoint oficial |
| `lmsys/gpt-oss-20b-bf16` | no disponible | no disponible | 28,22 tok/s (1 flujo), 70,14 tok/s (8 flujos), GSM8K 237/250 | no disponible | Público en Hugging Face |
| `shanjiaz/gpt-oss-20b-nvfp4-modelopt` | no disponible | no disponible | Falla al cargar en vLLM 0.32.0 (`KeyError: layers.0.mlp.experts.w2_bias`) | no disponible | Público en Hugging Face |
| `mmangkad/gpt-oss-20b-nvfp4` | no disponible | no disponible | Mismo fallo de carga de sesgos de experto | no disponible | Público en Hugging Face |
| `RedHatAI/gpt-oss-20b` | no disponible | no disponible | Los tres shards raíz coinciden byte a byte con OpenAI; sin benchmark duplicado | no disponible | Público en Hugging Face |

## Limitaciones y advertencias

- Artefacto de la comunidad: 76 descargas y 0 likes; no es una publicación oficial de OpenAI ni de shardiolabs, aunque la conversión siga el recetario de Keystone.
- Solo se ha validado en vLLM 0.32.0 sobre un único NVIDIA GB10 con TP1; no hay datos de escalado a múltiples GPU ni de otras arquitecturas.
- La cabeza de salida permanece en BF16 porque la implementación instalada de GPT-OSS en vLLM no propaga la configuración de cuantización a la cabeza; no existe una declaración en el checkpoint que habilite una cabeza FP8 en esa implementación.
- Las lecturas de pesos por token (3,072 GB/token) son aritmética de payload, no ancho de banda observado; excluyen tráfico de KV, activaciones, espacio de trabajo y reutilización de caché.
- Las mediciones de velocidad usan ocho prompts fijos, temperatura cero y un límite de 512 tokens totales; no representan cargas de producción diversas.
- La diferencia de una respuesta en GSM8K (237 frente a 236) no establece ventaja de precisión frente al checkpoint de OpenAI.
- El resultado de llama.cpp en GSM8K incluye un truncamiento por límite de tokens con espacios Unicode repetidos, por lo que no es una pasada limpia de revisión.
- Los checkpoints NVFP4 comparados fallan al cargar en el entorno de evaluación por un problema del cargador (no se asignan los sesgos de experto solicitados); no es evidencia de que sus archivos omitan los sesgos.
- Riesgo de alucinación, sesgos conocidos e idiomas soportados: no disponibles en la información proporcionada; deben evaluarse en el modelo base `openai/gpt-oss-20b`.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de cambios, pero conviene verificar las condiciones del modelo base y de las herramientas de conversión (Keystone, Quark) antes de desplegar.
- La cuantización FP8 de atención y KV puede degradar la precisión en tareas sensibles; el autor no publica una comparativa de precisión frente al original más allá de GSM8K y la batería de herramientas.

## Enlaces

- Repositorio del modelo: https://huggingface.co/capyctl/gpt-oss-20b-MXFP4-FP8
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Auditoría del checkpoint: https://github.com/shardiolabs/recipes/blob/main/vllm/gpt-oss-20b-shardiolabs-gb10/convert/checkpoint-audit.json
- Keystone: https://github.com/shardiolabs/keystone
- Checkpoint BF16 de LMSYS: https://huggingface.co/lmsys/gpt-oss-20b-bf16
- NVFP4 de shanjiaz: https://huggingface.co/shanjiaz/gpt-oss-20b-nvfp4-modelopt
- NVFP4 de mmangkad: https://huggingface.co/mmangkad/gpt-oss-20b-nvfp4
- Checkpoint de RedHatAI: https://huggingface.co/RedHatAI/gpt-oss-20b
