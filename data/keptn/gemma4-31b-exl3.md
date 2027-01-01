# keptn/gemma4-31b-exl3

## Resumen

`keptn/gemma4-31b-exl3` es un conjunto de contenedores cuantizados en precisión mixta del modelo multimodal `google/gemma-4-31B-it`, publicado por el usuario keptn el 19 de noviembre de 2026. La cuantización emplea el esquema KTQ-v1 (Knapsack Trellis Quant, con pasos fraccionarios de 1/8 bit por peso) en su variante híbrida `cub` + `mad`, y está diseñada específicamente para el runtime Radiance 2.14.0 o superior con el plugin `radiance-ktq` (r0.7.18+), orientado a GPUs AMD con ROCm y arquitectura RDNA 4.

El modelo resuelve el problema de ejecutar un modelo de 31.000 millones de parámetros con torres de visión y vídeo en hardware de consumo y semi-profesional: el repositorio ocupa 479 GB en total porque incluye cinco niveles (tiers) de cuantización que van desde 27,91 GiB hasta 17,40 GiB, permitiendo desplegar el modelo en configuraciones de una o dos tarjetas de 16, 24 o 32 GiB. Cada contenedor conserva las torres de visión y vídeo en BF16 completo, los embeddings de tokens sin pérdida y el cabezal LM en orden natural con `softcap=30.0`.

La relevancia actual reside en que demuestra que es posible mantener una fidelidad casi sin pérdidas (KLD medio de 0,001285 en el tier superior sobre razonamiento nativo, con 0 de 4.586 cambios de alta confianza) mientras se reduce el peso a menos de la mitad del BF16 de referencia (58,47 GiB), con un rendimiento verificado de hasta 2.869 tok/s en prefill de 16K y 491,7 tok/s con concurrencia 8 sobre dos Radeon AI PRO R9700.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4) con torres de visión y vídeo, cabezal LM con softcap=30.0 y borrador especulativo MTP de 4 capas |
| Parametros totales | 31.000 millones (modelo base `google/gemma-4-31B-it`) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (vocabulario completo de 262.144 tokens; verificado con aguja de 114.004 tokens) |
| Tipos de cuantizacion | KTQ-v1 (Knapsack Trellis Quant), precisión mixta con pasos fraccionarios de 1/8 bit por peso; híbrido `mad` a8g128 (INT8 WMMA RDNA 4) en proyecciones FFN y `cub` FP16 (K6.5..K8.0) en atención y cabezal LM; cinco tiers: m658, m575, m487, m425 y m362 |
| Idiomas soportados | No disponible |
| Licencia | Gemma (términos de licencia de Google Gemma) |
| Formato de pesos | Contenedores `.rad` para Radiance (runtime `stilldeadcode/radiance:2.14.0+` con plugin `radiance-ktq` r0.7.18+) |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-31B-it`, un transformer multimodal de 31.000 millones de parámetros con capacidad de entrada imagen-texto y vídeo-texto, además de un borrador especulativo MTP (multi-token prediction) de 4 capas denominado Assistant MTP, que acelera la decodificación. La cuantización KTQ-v1 reparte la precisión de forma no uniforme: las proyecciones FFN se cuantizan a INT8 con grupos de 128 (`a8g128`, entre el 99,4 % y el 100 % de las proyecciones según el tier), lo que aprovecha las instrucciones WMMA de RDNA 4, mientras que las proyecciones de atención y el cabezal LM se mantienen en FP16 con pasos fraccionarios de 1/8 bit por peso (`cub`). Todas las variantes preservan las torres de visión y vídeo en BF16 íntegro, los embeddings de tokens en BF16 sin pérdida y el cabezal LM en orden natural con `softcap=30.0`.

No se dispone de datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) en la información proporcionada. La cuantización sí incluye verificación exhaustiva frente a la referencia BF16 de 58,47 GiB: los cinco tiers superan todas las puertas de completitud en silicio (modo thinking activado y desactivado, llamadas a herramientas estructuradas, aguja de 114.004 tokens, OCR de imágenes PNG con la torre de visión BF16 y paridad del borrador MTP), con cero errores en tiempo de ejecución. En razonamiento nativo (`openthoughts3` + `s1k`, 12.285 posiciones, perplejidad de referencia 4,99), los cinco tiers registran 0 de 4.586 cambios de alta confianza (confianza ≥ 99 %).

## Capacidades

- Generación de texto y razonamiento multi-paso en formato de chat nativo de Gemma 4 (etiquetas de turno `<bos><|turn>...`).
- Comprensión de imágenes (image-text-to-text) con torre de visión en BF16 sin cuantizar, verificada mediante OCR de imágenes PNG.
- Comprensión de vídeo, con torre de vídeo también en BF16.
- Modo de razonamiento explícito (thinking), verificado tanto activado como desactivado.
- Llamadas a herramientas y funciones estructuradas, validadas en el conjunto `hermes-fc`.
- Decodificación especulativa mediante el borrador Assistant MTP de 4 capas incluido en cada contenedor.
- Contexto largo de hasta 262.144 tokens, verificado con una prueba de aguja de 114.004 tokens.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente multimodal automatizada: el modelo acepta texto e imágenes en conversaciones multi-turno con hasta 262.144 tokens de contexto, lo que permite adjuntar capturas, documentos escaneados o fotografías de producto y mantener hilos largos sin truncar el historial.
- Análisis de documentos con OCR: la torre de visión en BF16 íntegro y la prueba de OCR verificada permiten extraer texto de imágenes y PDFs renderizados, integrándose en flujos de digitalización de facturas o formularios.
- Asistente de programación con llamadas a herramientas: el soporte verificado de tool calling estructurado y el modo thinking permiten construir agentes que consulten APIs, ejecuten búsquedas o encadenen pasos de razonamiento en pipelines de CI/CD.
- Procesamiento de vídeo para moderación o indexación: la torre de vídeo BF16 permite describir y clasificar contenido audiovisual, con el tier m425 o m362 como opción en una sola tarjeta de 24-32 GiB.
- Despliegue en estaciones de trabajo AMD con ROCm: el tier m425 (19,53 GiB) cabe en una única tarjeta de 32 GiB con visión en RAM, y el m362 (17,40 GiB) en una de 24 GiB o en dos de 16 GiB, lo que habilita inferencia local de un modelo de 31B en hardware RDNA 4 sin depender de GPUs NVIDIA.
- Servicio de alto rendimiento con concurrencia: el tier m575 sobre dos R9700 alcanza 117,0 tok/s en decodificación ponderada con concurrencia 1 y 510,7 tok/s con concurrencia 8, adecuado para servir a varios usuarios simultáneos con vLLM-style batching gestionado por Radiance TP2.
- Razonamiento con presupuesto de contexto largo: la aguja de 114.004 tokens verificada permite tareas de recuperación de información en corpus extensos, como resúmenes de contratos o búsqueda semántica sobre documentación técnica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de fidelidad de cuantización frente a la referencia BF16 y de throughput:

| Tier | Tamano | KLD razonamiento (`ot+s1k`) | Top-1 razonamiento | KLD chat limpio (35,6K tok) | Top-1 chat limpio |
|---|---:|---:|---:|---:|---:|
| m658 | 27,91 GiB | 0,001285 | 99,22 % | 0,025886 | 98,00 % |
| m575 | 24,87 GiB | 0,001919 | 99,29 % | 0,029691 | 98,13 % |
| m487 | 21,77 GiB | 0,003238 | 99,05 % | 0,037639 | 97,44 % |
| m425 | 19,53 GiB | 0,006173 | 98,40 % | 0,055542 | 96,55 % |
| m362 | 17,40 GiB | 0,011503 | 97,48 % | 0,083414 | 95,19 % |

Rendimiento verificado en BetterBench 26.12.2.2 con TP2 sobre 2x AMD Radeon AI PRO R9700 (`gfx1201`, `tp-wire: exact`, KV en BF16, `spec=0`):

| Tier | Prefill 2K | Prefill 16K | Prefill 64K | Decodificación c=8 | Decodificación c=1 |
|---|---:|---:|---:|---:|---:|
| m658 | 2.784 tok/s | 2.869 tok/s | 2.229 tok/s | 491,7 tok/s | No disponible |
| m575 | No disponible | No disponible | No disponible | 510,7 tok/s | 117,0 tok/s (ponderado) |

Referencia BF16: 58,47 GiB de tamaño. En razonamiento nativo, todos los tiers registran 0 de 4.586 cambios de alta confianza (≥ 99 %). En los seis cortes de chat nativo de baja perplejidad (35.602 posiciones, perplejidad de referencia 8,67), los cambios de alta confianza oscilan entre 13 y 44 sobre 16.839 posiciones según el tier.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 17,40 GiB (m362) y 27,91 GiB (m658) de peso, más el espacio para KV cache en BF16 y los buffers de activación; el tier m425 con visión en RAM requiere 19,53 GiB.
- GPU recomendadas: AMD Radeon AI PRO R9700 (RDNA 4, `gfx1201`), en configuración de una tarjeta de 32 GiB para el tier m425 o dos tarjetas de 16-32 GiB para los tiers superiores; los tiers m658 y m575 están pensados para TP2 en dos R9700 de 32 GiB.
- Cabe en GPU de consumo: el tier m362 (17,40 GiB) cabe en una tarjeta de 24 GiB o en dos de 16 GiB; los tiers m487 (21,77 GiB) y m425 (19,53 GiB) caben en tarjetas de 32 GiB.
- Opciones de despliegue: exclusivamente el runtime Radiance 2.14.0 o superior (`stilldeadcode/radiance:2.14.0`) con el plugin `radiance-ktq` r0.7.18 o superior, con soporte de tensor-parallel TP2; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: en TP2 sobre 2x R9700, el tier m658 alcanza 2.784 tok/s en prefill de 2K, 2.869 tok/s en prefill de 16K, 2.229 tok/s en prefill de 64K y 491,7 tok/s con concurrencia 8; el tier m575 alcanza 117,0 tok/s ponderado con concurrencia 1 y 510,7 tok/s con concurrencia 8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `keptn/gemma4-31b-exl3` | 31.000 M | 262.144 | Contenedores `.rad`, Radiance | Gemma | Hugging Face, 1.339 descargas |
| `google/gemma-4-31B-it` (BF16) | 31.000 M | 262.144 | Safetensors / runtime estándar | Gemma | Hugging Face |
| Otros modelos de 31B con cuantización GGUF/EXL3 | No disponible | No disponible | GGUF, EXL3 | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo está fuertemente ajustado por RL al formato de chat nativo de Gemma 4 (`<bos><|turn>user...<turn|>`); el propio autor advierte que en texto sin formato o fuera de distribución el comportamiento puede degradarse.
- La cuantización conlleva pérdida de calidad no nula: el KLD medio en chat limpio crece de 0,025886 (m658) a 0,083414 (m362), con hasta 44 cambios de alta confianza sobre 16.839 posiciones en el tier más compacto.
- Riesgo de alucinación: no se dispone de evaluaciones específicas de tasas de alucinación; el modelo base es un modelo de lenguaje generativo y está sujeto a errores factuales.
- Restricciones de licencia: la licencia Gemma impone condiciones de uso comercial, política de uso prohibido y obligaciones de atribución; debe revisarse antes de un despliegue en producción.
- Dependencia de un runtime propietario: los contenedores `.rad` solo son compatibles con Radiance 2.14.0+ y el plugin `radiance-ktq` r0.7.18+, orientados a AMD ROCm y RDNA 4; no hay soporte documentado para GPUs NVIDIA ni para otros motores de inferencia.
- Idiomas soportados no disponibles: no se ha publicado la lista de idiomas del modelo base en esta información.
- El repositorio de 479 GB contiene los cinco tiers; descargar el conjunto completo requiere un espacio en disco considerable y conviene seleccionar únicamente el tier necesario.
- Soporte de concurrencia y throughput medidos únicamente en configuración TP2 sobre dos R9700; en hardware inferior el rendimiento puede ser sustancialmente menor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keptn/gemma4-31b-exl3
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Runtime Radiance: https://git.stilldeadco.de/radiance/radiance-ro
- Plugin radiance-ktq: https://git.stilldeadco.de/ktquant/radiance-ktq
- Releases del plugin: https://git.stilldeadco.de/ktquant/radiance-ktq/releases
- Ejemplo de configuración TP2: https://git.stilldeadco.de/ktquant/radiance-ktq/src/branch/main/examples/gemma4-31b-tp2.yaml
