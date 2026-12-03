# gxunda/Whittle-Next-26B-A3B-MTP

## Resumen

Whittle-Next-26B-A3B-MTP es una variante mejorada del modelo Whittle-Next-26B-A3B, un transformer de tipo Mixture of Experts (MoE) con 27.158 millones de parámetros totales y aproximadamente 3.000 millones activos por token, construido sobre una arquitectura híbrida que combina capas GatedDeltaNet (atención lineal con puerta sigmoide) y capas de atención completa GQA con indexación dispersa. Lo desarrolla el usuario independiente gxunda y deriva a su vez del modelo base Qwen/Qwen3.6-35B-A3B, del que hereda parte de su inicialización.

La contribución principal de esta versión es doble: por un lado, incorpora un cabezal de predicción multi-token (MTP) entrenado con 180 expertos para decodificación especulativa, lo que acelera la generación entre 1,9 y 2,2 veces según el régimen de muestreo; por otro, entrena el indexador de atención dispersa QSA (Qwen Sparse Attention), que en el modelo original era un marcador de posición con todos los pesos a cero. Con el indexador entrenado y un presupuesto de 2048 tokens, el modelo mantiene una calidad de atención casi idéntica a la atención completa con una fracción del coste de KV.

El modelo es relevante ahora porque demuestra que es posible aplicar decodificación especulativa y atención dispersa entrenada sobre un tronco completamente congelado, sin degradar la calidad y con ganancias medibles de latencia y contexto largo. La licencia Apache 2.0 y la compatibilidad con transformers, llama.cpp y vLLM lo hacen directamente desplegable en producción. El repositorio ocupa 100,3 GB en BF16 y acumula 223 descargas en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 30 capas GatedDeltaNet con puerta sigmoide, 10 capas de atención completa GQA con indexador QSA disperso, MoE disperso de 180 expertos, Hyper-Connections de 4 flujos, PLE hashed n-gram de capa 2 con 1B de parámetros |
| Parámetros totales | 27.158.791.827 |
| Parámetros activos | Aproximadamente 3.000 millones (indicado en el nombre A3B) |
| Longitud de contexto | Hasta 262.144 tokens con atención completa; 2.048 tokens de presupuesto de indexación en modo QSA (ratio de compresión 4) |
| Tipos de cuantización | BF16 en el repositorio; no se documentan otras cuantizaciones oficiales |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (14 shards BF16, más mtp_only.safetensors y qsa_indexer_only.safetensors) |

## Arquitectura y entrenamiento

El tronco del modelo combina dos mecanismos de atención: 30 capas de GatedDeltaNet, una forma de atención lineal con compuerta sigmoide que reduce el coste cuadrático en secuencias largas, y 10 capas de atención completa GQA (en las capas 3, 7, 11, ..., 39) que aportan capacidad de recuperación exacta. Sobre esta base se añade un MoE disperso de 180 expertos con enrutamiento por puerta, Hyper-Connections de 4 flujos para mejorar el flujo de información entre capas y una capa PLE (Hashed N-Gram) de 1B de parámetros. Los 945 tensores del tronco no pertenecientes al indexador permanecen congelados y son idénticos bit a bit al modelo Whittle-Next-26B-A3B original.

El entrenamiento se centra en dos módulos. El indexador QSA (13,11 millones de parámetros por capa, 25 MiB en BF16) se destiló con alineamiento Lightning-Indexer en dos fases, usando la fórmula sum_h ReLU(q_h @ k_block^T) / sqrt(128) compatible con transformers y con la implementación qwen4exp.cpp de llama.cpp. El cabezal MTP, inicializado a partir del MTP de 256 expertos de Qwen3.6-35B-A3B y podado a 180 expertos mediante REAP con retención del 98,38% de la masa activada, se entrenó con autodestilación en línea desenrollada en 4 pasos (k = 1..4). El resultado es una decodificación especulativa sin pérdida de calidad, con aceptación media de 3,36 tokens por paso a temperatura 0,7 y 3,82 en modo greedy.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat y modo thinking opcional (etiquetas think).
- Razonamiento matemático: 88,0% en GSM8K con 50 problemas en decodificación especulativa sin pérdida.
- Razonamiento algorítmico y derivación de complejidad (el ejemplo de la model card pide derivar la complejidad de construir un montículo binario en O(N)).
- Decodificación especulativa integrada mediante el método speculative_generate, con profundidad de borrador configurable.
- Atención dispersa QSA entrenada para contexto largo, con recuperación de aguja (passkey) del 100% a 4K, 8K y 12K tokens.
- Tool calling y function calling: no documentado explícitamente en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente.
- Capacidades multilingües: no disponibles.
- Compatibilidad con runtimes qwen4_exp (llama.cpp y vLLM) además de transformers con trust_remote_code.

## Casos de uso

- Generación de código y explicaciones técnicas en asistentes de desarrollo: el modelo puede integrarse en un IDE o chatbot de documentación, aprovechando la decodificación especulativa para reducir la latencia por token de 36 ms a 17-19 ms y mantener respuestas fluidas en sesiones interactivas.
- Razonamiento matemático en producción: con un 88% en GSM8K en modo especulativo sin pérdida, es adecuado para tutores automáticos, verificación de cálculos y generación de problemas resueltos con pasos intermedios.
- Procesamiento de documentos largos: gracias al indexador QSA con presupuesto de 2048 tokens y recuperación del 96,98% de la masa de atención a 8K, puede resumir contratos, informes o artículos extensos con un coste de KV muy reducido frente a atención completa.
- Recuperación de información en contexto largo (RAG de gran ventana): la prueba de passkey con 12/12 aciertos a 4K, 8K y 12K tokens lo hace apto para responder preguntas sobre corpus extensos insertados en el prompt.
- Despliegue en infraestructura limitada: con 27.000 millones de parámetros totales y unos 3.000 millones activos, el modelo puede servirse con offload parcial de capas a CPU; la model card reporta ejecución en una A100 de 40 GB con offload de 26 capas.
- Aceleración de pipelines de inferencia existentes: los artefactos mtp_only.safetensors (1,13 GiB) y qsa_indexer_only.safetensors (25 MiB) permiten aplicar las mejoras como parches sobre Whittle-Next-26B-A3B sin reentrenar el tronco.
- Servicio de chat con throughput alto: la ganancia de 1,898× en muestreo con temperatura y 2,155× en greedy permite aumentar peticiones por segundo en un servidor vLLM sin cambiar el modelo base.

## Benchmarks y rendimiento

Resultados reportados en la model card del autor:

| Métrica | Atención completa (budget=262144) | Indexador sin entrenar (budget=2048) | Indexador QSA entrenado (budget=2048, ratio=4) |
|---|---|---|---|
| CE en contexto largo 8K (2K..8K, 25% KV) | 0,90168 | 2,00866 | 0,90162 |
| CE en contexto largo 16K (2K..16K, 12,5% KV) | 0,59559 | 1,52183 | 0,5945 |
| Recuperación de masa de atención @ budget=2048 (8K / 16K) | 100,0% | ~25% / ~12,5% | 96,98% / 93,77% |
| Passkey (4K / 8K / 12K) | 12/12 | 4/12 | 12/12 |

| Benchmark MTP | Aceptación / precisión | Tokens aceptados medios por paso | Aceleración |
|---|---|---|---|
| Muestreo sin pérdida (T=0,7, top_p=0,8, top_k=20) | k=1..4: 82,3% / 63,9% / 51,3% / 38,3% | 3,3587 | 1,898× (36,19 → 19,06 ms/token) |
| Decodificación especulativa greedy (T=0,0) | k=1..4: 89,8% / 77,3% / 63,9% / 51,0% | 3,8196 | 2,155× (36,12 → 16,76 ms/token) |
| Contexto largo (>3866 tokens, QSA budget=2048) | Greedy / T=0,7 | 3,2437 / 3,3478 | Sin pérdida verificada |
| GSM8K (50 problemas, T=0,7) | 88,0% (12/12 en sonda EOS) | 4,0917 | 65,46 tokens/s en un solo stream |

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 54 GB solo para pesos (27.158 millones de parámetros × 2 bytes), más overhead de KV y activaciones; el repositorio completo ocupa 100,3 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para BF16 completo sin offload. La model card reporta ejecución en una A100 de 40 GB con offload de 26 capas a CPU.
- GPU de consumo: no cabe en BF16 en tarjetas de 24 GB; sería necesaria cuantización (no documentada oficialmente) o offload intensivo.
- Opciones de despliegue: transformers con trust_remote_code y dtype=torch.bfloat16, llama.cpp (implementación qwen4exp.cpp) y vLLM.
- Latencia y throughput: 36,19 ms por token en decodificación estándar y 19,06 ms con MTP a T=0,7; 16,76 ms en greedy con MTP. En GSM8K se midieron 65,46 tokens/s en un solo stream.
- El método speculative_generate acepta draft_depth configurable (4 en los ejemplos) y devuelve estadísticas de aceptación.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Whittle-Next-26B-A3B-MTP (este) | 27,16B / ~3B | 262.144 tokens (QSA 2.048) | Apache 2.0 | MTP entrenado + indexador QSA entrenado; aceleración 1,9-2,2× |
| Whittle-Next-26B-A3B | 27,16B / ~3B | 262.144 tokens | Apache 2.0 | Tronco original con indexador a cero y sin MTP entrenado |
| Qwen3.6-35B-A3B | 35B / ~3B | No disponible | No disponible | Modelo base del que se hereda la inicialización del MTP |

## Limitaciones y advertencias

- El tronco está congelado: las mejoras se limitan al indexador QSA y al cabezal MTP; no hay ajuste fino del resto del modelo en esta versión.
- El modo QSA con budget=2048 limita la atención efectiva a 2.048 tokens indexados; para contextos superiores se depende de la compresión con ratio 4 y de la calidad del indexador, con recuperación del 93,77% a 16K (no del 100%).
- Los idiomas soportados no están documentados; no se garantiza un rendimiento multilingüe equilibrado.
- No se documentan capacidades de tool calling, agentes ni visión; no deben asumirse en producción.
- Riesgo de alucinación inherente a los modelos generativos; no se reportan evaluaciones de sesgo ni de robustez adversarial.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen3.6-35B-A3B, cuyas condiciones de licencia deben verificarse por separado.
- Requiere trust_remote_code=True, lo que implica ejecutar código del autor del repositorio; conviene auditar el código personalizado antes de desplegar.
- El rendimiento medido en la model card procede de una A100 de 40 GB con offload de 26 capas; los números pueden variar en otros entornos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gxunda/Whittle-Next-26B-A3B-MTP
- Modelo base Whittle-Next-26B-A3B: https://huggingface.co/whittleOrg/Whittle-Next-26B-A3B
- Modelo base Qwen3.6-35B-A3B: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio llama.cpp (implementación qwen4exp.cpp): no disponible como enlace directo en la información proporcionada
- Paper o blog técnico del autor: no disponible en la información proporcionada
