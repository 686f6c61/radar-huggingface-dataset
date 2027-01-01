# B-ostrov/PreCogKV-Qwen4-35B-A3B-Decider-Flash-1.3

## Resumen

PreCogKV-Qwen4-35B-A3B-Decider-Flash-1.3 no es un modelo de lenguaje independiente, sino un conjunto de pesos complementarios (un "KV Mapper" de 328 MB, un "Steering Projector" de 436 MB y constantes de normalización de 90 KB) que se ejecutan junto a los modelos congelados Qwen/Qwen4-35B-A3B y perplexity-ai/pplx-decider-flash-v1.3. Lo publica el usuario B-ostrov bajo licencia Apache 2.0 y la librería safetensors.

Su función es acelerar la inferencia mediante teletransporte de caché KV entre modelos ("cache-to-cache" o kv-transfer) y enrutamiento de herramientas sin fugas semánticas, con lo que logra una mejora declarada de 1,94x de media (hasta 3,1x en documentos de contexto largo) y una precisión de recuperación ciega de 114/120 (95,0%) en cuantización Q8_0 con Hadamard en llama.cpp y 113/120 (94,2%) en BF16 nativo con TensorFold.

La relevancia del paquete reside en que consigue ese rendimiento sin reentrenar el modelo principal, con el Decider completo de 32 capas ejecutable en el Motor Neuronal de Apple Silicon (0 operaciones de GPU, 0,74-0,88 ms de puerta de override) y con una regla estricta de emparejamiento: solo es compatible con el Decider v1.3, nunca con v1.2.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador de acoplamiento sobre Qwen/Qwen4-35B-A3B (MoE con capa de embeddings PLE/N-gram); NativeMapperV3-8L + EmbConv con convolución trigram depthwise |
| Parámetros totales | 171,89 M en el mapeador (328,1 MiB en BF16) + 436 MB de Steering Projector; el modelo base Qwen4-35B-A3B no está incluido |
| Parámetros activos | 3B en el modelo base (denominación A3B); no disponible para el adaptador |
| Longitud de contexto | No disponible (depende del modelo base Qwen4-35B-A3B) |
| Tipos de cuantización | BF16 nativo (TensorFold), Q8_0 con transformada de Hadamard (llama.cpp); F16 para la extracción de token_embd.weight |
| Idiomas soportados | No disponible (la model card declara en y ru en los metadatos; el campo language de Hugging Face figura como no disponible) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (0,8 GB de repositorio); runtime TensorFold y llama.cpp |

## Arquitectura y entrenamiento

El paquete implementa un mecanismo de teletransporte KV entre modelos: el Decider de 4B (pplx-decider-flash-v1.3) codifica el documento, el NativeMapperV3-8L de 8 capas con EmbConv trigram depthwise proyecta esa caché de un espacio a otro y un Steering Projector de 32 capas ejecuta la puerta de enrutamiento de herramientas y los overrides contrafactuales. La EmbConv está adaptada específicamente a la capa de embeddings PLE/N-gram de Qwen4. El repositorio incluye además constantes de normalización de 90 KB y una extracción puntual de token_embd.weight del GGUF del modelo principal.

No se publica información sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO para estos adaptadores. La innovación técnica destacada es triple: decodificación especulativa orientada a prefilling (speculative-prefill), transferencia directa de caché KV sin reentrenar el modelo principal, y un modo de ejecución exclusivamente en Apple Neural Engine con 0 operaciones en GPU y una contención de Metal del 0,34% (242-273 ms por pasada completa de 32 capas). La evaluación se realizó en modo estrictamente doc-only (PRECOG_EXACT_ID_GUARD=0), de modo que el receptor nunca lee los tokens del cuerpo mapeado.

## Capacidades

- Aceleración de inferencia mediante teletransporte de caché KV entre un modelo emisor (Decider 4B) y un modelo receptor (Qwen4-35B-A3B), con mejora media de 1,94x en 44 tareas en vivo y hasta 3,1x en documentos de contexto largo.
- Recuperación ciega de información en caché KV con 114/120 (95,0%) en Q8_0 Hadamard y 113/120 (94,2%) en BF16; 23/24 en tablas densas.
- Enrutamiento de herramientas sin fuga léxica (zero-leak): 72/72 (100%) en herramientas fuera de distribución (OOD), 24/24 overrides contrafactuales con cf_nll = 0,0020 y 16/16 herramientas no vistas en zero-shot con 0 fugas léxicas.
- Reducción del gasto de razonamiento: -92% en tokens de "thinking" en flujos MCP en vivo sobre un solo Mac (110,9 s → 45,8 s).
- Compatibilidad con inferencia agéntica y tool calling a través de un proxy compatible con la API de OpenAI (puerto 18097).
- Ejecución en Apple Neural Engine en modo Gatekeeper único para el flujo completo de 32 capas, y despliegue en dos cajas (CUDA Mapper + TensorFold BF16 Metal splice).
- Soporte declarado en los metadatos para inglés y ruso; el resto de idiomas no está disponible.
- No es un modelo generativo autónomo: no realiza generación de texto por sí mismo sin el modelo base y el Decider emparejados.

## Casos de uso

- Atención al cliente con documentos largos: situar el Decider 4B como emisor de caché y Qwen4-35B-A3B como receptor permite procesar manuales o historiales extensos con hasta 3,1x de velocidad frente al modelo nativo, sin reentrenar nada.
- Pipelines agénticos de múltiples pasos: el sistema de tool calling sin fuga léxica (72/72 OOD) posibilita encadenar herramientas con baja tasa de alucinación en nombres o argumentos, reduciendo el coste de corrección posterior.
- Despliegue en portátiles Apple Silicon: el modo ANE con 0 operaciones de GPU permite servir el flujo completo de 32 capas con 0,74-0,88 ms de puerta de override y contención de Metal del 0,34%, útil para asistencia local con privacidad de datos.
- Recuperación aumentada sobre tablas densas: los 23/24 en tablas densas en BF16 lo hacen adecuado para extracción estructurada en informes financieros o fichas técnicas donde el texto plano no basta.
- Servidores con proxy compatible con OpenAI: el comando `precog-kv serve` expone el sistema en el puerto 18097 con `llama.cpp` como backend, de modo que aplicaciones que ya consumen la API de chat de OpenAI pueden apuntar al proxy sin cambios de código.
- Reducción de costes de razonamiento en flujos MCP: la reducción del 92% en tokens de "thinking" baja el gasto por petición en agentes que repiten el mismo contexto; el sistema reutiliza la caché transferida en lugar de recomputar.
- Inferencia en dos máquinas (CUDA Mapper + TensorFold BF16 Metal/splice): útil para equipos con un servidor CUDA y un Mac en la misma red que quieran separar carga de cálculo y de enrutamiento.

## Benchmarks y rendimiento

| Evaluación | Resultado | Contexto |
|---|---|---|
| Recuperación ciega (Q8_0 Hadamard, llama.cpp) | 114/120 (95,0%) | Literal: 115/120 |
| Recuperación ciega (BF16 nativo, TensorFold) | 113/120 (94,2%) | 23/24 en tablas densas |
| Enrutamiento de herramientas OOD | 72/72 (100%) | 0 fugas léxicas |
| Overrides contrafactuales | 24/24 | cf_nll = 0,0020 |
| Herramientas no vistas (zero-shot) | 16/16 | 0 fugas léxicas |
| Aceleración media en 44 tareas en vivo | 1,94x | Hasta 3,1x en contexto largo |
| Aceleración en flujos MCP en un solo Mac | 2,42x | 110,9 s → 45,8 s; -92% tokens de "thinking" |
| Puerta de override en Apple Neural Engine | 0,74-0,88 ms | Contención de Metal 0,34% |
| Pasada completa de 32 capas en ANE | 242-273 ms | 0 operaciones en GPU |
| Paquete hermano PreCogKV-Qwen3.8 v3 | 41/44 (93,2%) | Frente a 52,3% nativo; 2,67x (3,44x en 100GbE) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para el mapeador y el proyector: 328,1 MiB (mapeador BF16) + 436 MB (Steering Projector) + 90 KB de constantes; suma aproximada de 0,75 GB sin contar el modelo base Qwen4-35B-A3B.
- VRAM del modelo base: no disponible; Qwen4-35B-A3B es un MoE de 35B totales y 3B activos, requiriendo pesos completos o cuantizados a GGUF.
- GPU recomendadas: el modo CUDA Mapper está pensado para servidores con GPU CUDA; Apple Neural Engine y Metal se ejecutan en Apple Silicon. La model card cita DGX Spark para el Decider en modo spark. No se especifican modelos concretos como A100 o H100.
- GPU de consumidor: el mapeador y el proyector caben en cualquier GPU de consumo; el modelo base en cuantización GGUF puede caber en tarjetas de 24 GB o menos con cuantizaciones agresivas, pero no hay datos oficiales confirmados.
- Despliegue: llama.cpp (proxy SWAT en el puerto 18097), TensorFold (modo BF16 PCKV v1 y modo ANE), servidores OpenAI-compatibles en los puertos 18092, 18095, 18098 y 18099 según el modo.
- Latencia y throughput: puerta de override 0,74-0,88 ms, pasada completa de 32 capas 242-273 ms en ANE, throughput no publicado; la mejora de extremo a extremo es de 1,94x de promedio y hasta 3,1x en documentos largos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PreCogKV-Qwen4-35B-A3B-Decider-Flash-1.3 (este) | Mapeador 171,89 M + Proyector 436 MB (base 35B A3B) | No disponible | 114/120 (95,0%) recuperación ciega; 1,94x-3,1x | Apache 2.0 | Repositorio HF con 106 descargas y 3 likes |
| PreCogKV-Qwen3.8-Next-Flash-Decider-Flash-1.2 | Mapeador 316,7 MB (base 122B) | No disponible | 41/44 (93,2%) vs 52,3% nativo; 2,67x (3,44x en 100GbE) | Apache 2.0 (probable) | Repositorio HF hermano |
| Mecanismos de KV-cache reutilizable en servidores de inferencia estándar (p. ej. vLLM prefix caching) | No aplica | Depende del modelo servido | Sin cifras publicadas para la misma tarea | Varía | Ampliamente disponible |

No se dispone de datos de benchmarks comparativos frente a otros adaptadores de transferencia KV o frente a técnicas de prefix caching de propósito general en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo independiente: requiere obligatoriamente Qwen/Qwen4-35B-A3B y perplexity-ai/pplx-decider-flash-v1.3 descargados y emparejados con la regla estricta de versión (solo Decider v1.3, nunca v1.2).
- Riesgo de alucinación: no hay evaluación adversarial propia en la información; los 95,0% de recuperación ciega implican 6 respuestas fallidas de cada 120.
- Sesgos: no se publica análisis de sesgos, seguridad ni toxicidad.
- Idiomas: los metadatos del repositorio declaran sólo inglés y ruso; el campo de idiomas de Hugging Face aparece como no disponible, por lo que el soporte multilingüe real no está verificado.
- Licencia: Apache 2.0 permite uso comercial, pero debe respetarse la licencia y condiciones de los modelos base y del Decider, que no se especifican en esta ficha.
- Operación en producción: el modo "doc-only" de evaluación obliga a PRECOG_EXACT_ID_GUARD=0; pasar a otros regímenes de evaluación puede alterar la precisión declarada.
- Repositorio pequeño (0,8 GB) y joven (creado y actualizado el 29 de diciembre de 2026): 106 descargas y 3 likes; no hay evidencia de madurez industrial.
- Los tiempos en ANE y las cifras de contención de Metal son declaraciones del autor, no reproducidas de forma independiente.
- La versión de llama.cpp y TensorFold necesarias no están fijadas en la información disponible; posibles incompatibilidades futuras.

## Enlaces

- Hugging Face: https://huggingface.co/B-ostrov/PreCogKV-Qwen4-35B-A3B-Decider-Flash-1.3
- Git del proyecto: https://github.com/b-ostrov/PreCog-kv
- Modelo base principal: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo emisor (Decider): https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3
- Paquete hermano: https://huggingface.co/B-ostrov/PreCogKV-Qwen3.8-Next-Flash-Decider-Flash-1.2
- Artículos citados en los tags: arxiv:2510.03215, arxiv:2610.15095, arxiv:2606.13594, arxiv:2609.00891
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
