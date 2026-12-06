# dealignai/Ergo-UNCENSORED-JANGHT3.0

## Resumen

Ergo-UNCENSORED-JANGHT3.0 es una cuantización mixta de precisión reducida del modelo Amazon-FMR/Ergo, publicada por dealignai. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 1,1 billones de parámetros totales y 55.000 millones activos por token, 64 capas, 256 expertos enrutados con top-8 y función de activación ReLU², y una ventana de contexto de 1.048.576 tokens. Esta versión concreta reduce el peso en disco a 412,66 GB (419,13 GB incluyendo el borrador especulativo), lo que permite ejecutarlo en 4 nodos NVIDIA DGX Spark con 512 GB de memoria unificada.

El interés práctico de esta ficha reside en que demuestra una ruta de despliegue de un MoE de escala billonaria en hardware de sobremesa de gama alta (Blackwell sm_121) mediante cuantización agresiva selectiva: los expertos enrutados se comprimen a 2,820 bits por peso con un suelo estricto de 3 bits en capas sensibles, mientras que el backbone crítico (embeddings, capa densa inicial, capas de atención global NoPE, cabezal de salida, routers y normas) se conserva en BF16/FP32 sin pérdida. Incorpora además un borrador especulativo BF16 (DSpark) de 6,48 GB con paridad greedy exacta frente a decodificación autorregresiva.

La versión es "uncensored": relaja las restricciones de alineación del modelo original manteniendo razonamiento, código, matemáticas, tool calling, fluidez multilingüe y recuperación en contexto largo. Soporta siete idiomas (inglés, chino, japonés, coreano, alemán, francés y español) y se distribuye bajo la licencia de pesos abiertos de Amazon Ergo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 64 capas, 256 expertos enrutados top-8, activación ReLU², atención híbrida SWA + Global NoPE |
| Parámetros totales | 119.105.849.344 (1,1 B nominales según model card; ~119,1 B en safetensors) |
| Parámetros activos | 55 B por token (según model card) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantización | JANGHT mixto: JT2/JT2.5/JT3 (trellis) + JH2/JH3/JH4 (Hadamard) en expertos enrutados a 2,820 bpw; FP8 E4M3 block-128 nativo Blackwell en atención SWA y expertos compartidos; BF16/FP32 en backbone crítico; efectivo global 2,986 bpw |
| Idiomas soportados | en, zh, ja, ko, de, fr, es |
| Licencia | amazon-ergo-open-weights-license (otros) |
| Formato de pesos | safetensors (135 shards) + borrador especulativo BF16 en subdirectorio `dspark/` |

## Arquitectura y entrenamiento

El modelo base Amazon-FMR/Ergo es un transformer MoE de 64 capas con 256 expertos enrutados y enrutamiento top-8, activación ReLU² y 55.000 millones de parámetros activos sobre 1,1 billones totales. La arquitectura combina 47 capas de atención local con ventana deslizante (SWA) y 16 capas de atención global sin codificación posicional (NoPE), distribuidas en las capas 3, 7, ..., 63. Esta combinación de atención local y global es la que habilita la ventana de 1M tokens con coste de memoria controlado. El modelo es solo texto.

Esta versión de dealignai no reentrena el modelo: es una cuantización. Los expertos enrutados (126 unidades de proyección en capas L1–L63) se comprimen con esquemas JANGHT (trellis JT2/JT2.5/JT3 combinados con Hadamard JH2/JH3/JH4) a 2,820 bits por peso, con un suelo de 3 bits en capas sensibles (L1–3, L16, L31, L46, L61–63). Las 47 capas de atención SWA y los 63 expertos compartidos usan FP8 E4M3 block-128 nativo de Blackwell con escalas FP32. Se preservan sin cuantizar los embeddings, la capa densa y de atención L0, las 16 capas de atención global NoPE, el cabezal `lm_head`, todos los routers (`gate_kernel`, `router_bias`) y las normas. El tokenizador, la plantilla de chat y la configuración de generación son idénticos byte a byte a los del modelo original. No se detalla en la información disponible el volumen de tokens de entrenamiento ni la composición del dataset del modelo base.

El componente DSpark es un borrador de decodificación especulativa en BF16 (gamma=8, taps en capas L1, 16, 31, 46, 61) que acelera la generación manteniendo paridad greedy exacta con la decodificación autorregresiva.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso, con etiquetas think para modos de razonamiento explícito.
- Generación de código y tareas de ciberseguridad (etiqueta `cyber` en la model card).
- Matemáticas y razonamiento lógico.
- Tool calling y function calling, con compatibilidad con APIs de estilo OpenAI Chat, OpenAI Responses y Anthropic Messages en el runtime de DGX Spark.
- Capacidades de agente y razonamiento multi-paso.
- Recuperación en contexto largo: 1M tokens con rendimiento de 11/11 en pruebas NIAH según la model card.
- Multilingüe en siete idiomas: inglés, chino, japonés, coreano, alemán, francés y español.
- Modo "uncensored": menor rechazo ante instrucciones que el modelo base rechazaría por alineación excesiva.
- Decodificación especulativa integrada mediante el borrador DSpark.

## Casos de uso

- Análisis de repositorios completos y documentación técnica extensa: con 1M tokens de contexto se puede cargar un árbol de código o un corpus de documentación entero y hacer preguntas cruzadas sin trocear, aprovechando las capas de atención global NoPE para mantener la coherencia a larga distancia.
- Asistencia de código en producción: el soporte de tool calling permite integrarlo en pipelines de CI/CD como agente que consulta el estado de builds, abre issues o propone parches, con el modo de razonamiento activado para tareas de depuración complejas.
- Auditoría de seguridad y análisis de ciberseguridad: la etiqueta `cyber` y el modo sin censura lo hacen adecuado para revisar código malicioso, analizar CVEs o generar pruebas de concepto defensivas sin los rechazos que otros modelos alineados imponen.
- Atención al cliente multilingüe: cubre conversaciones multi-turno en siete idiomas con contexto largo, útil para hilos de soporte que acumulan historial extenso sin perder información previa.
- Investigación sobre alineación y evaluación de riesgos: al ser una variante deliberadamente descensurada de un modelo abierto, sirve para estudiar diferencias de comportamiento, tasas de rechazo y calidad de razonamiento frente al modelo base.
- Procesamiento de expedientes legales o técnicos largos: contratos, informes o patentes de cientos de miles de tokens se pueden resumir y consultar en una sola pasada, con recuperación fiable gracias al rendimiento NIAH reportado.
- Despliegue en laboratorio con hardware de sobremesa de gama alta: los 4 nodos DGX Spark con 512 GB de memoria unificada permiten servir el modelo con el runtime precompilado y las APIs compatibles, sin depender de clústeres de GPUs de centro de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card solo reporta métricas de rendimiento del runtime en 4× NVIDIA DGX Spark:

| Métrica | Valor | Condiciones |
|---|---|---|
| Carga en frío de pesos | 8,59 s | NVMe, 4 nodos DGX Spark |
| Prefill en frío (2.048 tokens) | 1.568,1 tok/s | Caché al 0 %, 1,31 s |
| Prefill en frío máximo | hasta 1.885 tok/s | Según model card |
| TTFT con caché de prefijo | 61,4 ms | Prefix caching activado |
| Decodificación B=1 (DSpark) | 28,9–52,0 tok/s | Según carga |
| Decodificación sostenida a 1M de contexto | 24,9 tok/s | Contexto completo 1.047K / 1M |
| Throughput agregado B=4 (DSpark) | 70,4 tok/s | Batch de 4 |
| Recuperación NIAH a 1M | 11/11 | Contexto completo |
| Memoria libre por nodo | 4,1–5,6 GiB | Con KV cache de 1M activa |

## Requisitos de hardware

- VRAM/memoria estimada: 419,13 GB combinados (412,66 GB del modelo principal + 6,48 GB del borrador DSpark). Con 512 GB de memoria unificada en 4× DGX Spark quedan 92,9 GB de margen para KV cache y buffers.
- GPU recomendadas: 4× NVIDIA DGX Spark (GB10, 128 GB de memoria unificada cada uno, Blackwell sm_121) es el objetivo de diseño. Las capas FP8 requieren soporte nativo Blackwell.
- No cabe en ninguna GPU de consumo individual: ni una RTX 4090 (24 GB) ni una RTX 5090 (32 GB) pueden alojar el modelo. Se requiere agregación de memoria entre varios nodos.
- Opciones de despliegue: runtime precompilado `./ergospark` (binarios aarch64) del repositorio github.com/jjang-ai/ergo-dealignai-dgx-spark, con APIs compatibles con OpenAI Chat, OpenAI Responses y Anthropic Messages. La model card no menciona soporte para vLLM, llama.cpp, Ollama ni TGI en esta cuantización JANGHT.
- Latencia y throughput: TTFT de 61,4 ms con caché de prefijo; decodificación de 24,9 tok/s sostenidos a 1M de contexto y hasta 52,0 tok/s en B=1; 70,4 tok/s agregados en B=4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Despliegue |
|---|---|---|---|---|---|
| Ergo-UNCENSORED-JANGHT3.0 | 1,1 B totales / 55 B activos | 1M | JANGHT mixto + FP8 + BF16 (419 GB) | amazon-ergo-open-weights-license | 4× DGX Spark |
| Amazon-FMR/Ergo (base) | 1,1 B totales / 55 B activos | 1M | BF16 original | amazon-ergo-open-weights-license | Clúster de GPUs de centro de datos |
| Modelos MoE abiertos de escala comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible no incluye datos de benchmarks que permitan comparar la calidad de esta cuantización frente al modelo base ni frente a alternativas de la misma categoría. La comparación relevante es de huella: esta versión reduce el modelo base a 2,986 bpw efectivos para hacerlo viable en 512 GB de memoria unificada, a costa de una posible degradación de calidad no cuantificada en la model card.

## Limitaciones y advertencias

- La cuantización a 2,820 bpw en los expertos enrutados puede degradar la calidad frente al modelo base BF16; la model card no publica evaluaciones comparativas de calidad.
- El modo "uncensored" relaja las restricciones de alineación: mayor riesgo de generar contenido dañino, instrucciones peligrosas o material ilegal. No es adecuado para aplicaciones de cara al público sin filtros adicionales.
- Riesgo de alucinación inherente a los modelos de lenguaje, no mitigado por la cuantización.
- La licencia amazon-ergo-open-weights-license es de tipo "otros": es imprescindible revisar LICENSE.md antes de cualquier uso comercial, ya que puede imponer restricciones de atribución o de uso.
- El autor solicita crédito a DealignAI y enlace al repositorio al alojar, usar, cuantizar o crear derivados.
- El despliegue está atado al runtime propietario de DGX Spark y a la arquitectura Blackwell sm_121; no hay soporte documentado para ecosistemas estándar como vLLM o llama.cpp.
- El modelo es solo texto: no procesa imágenes ni audio.
- La cobertura multilingüe se limita a siete idiomas; no hay datos sobre calidad relativa por idioma.
- La fecha de creación del repositorio (2026-12-02) y las cifras de parámetros en safetensors (~119 B) frente a las nominales de la model card (1,1 B) deben tratarse con cautela; la discrepancia no se explica en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dealignai/Ergo-UNCENSORED-JANGHT3.0
- Modelo base Amazon-FMR/Ergo: https://huggingface.co/Amazon-FMR/Ergo
- Runtime 4× DGX Spark: https://github.com/jjang-ai/ergo-dealignai-dgx-spark
- Perfil de DealignAI en Hugging Face: https://huggingface.co/dealignai
- Cuenta de DealignAI en X: https://x.com/dealignai
