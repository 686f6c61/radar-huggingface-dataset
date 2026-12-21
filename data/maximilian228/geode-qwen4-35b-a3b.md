# Maximilian228/Geode-Qwen4-35B-A3B

## Resumen

Geode-Qwen4-35B-A3B es un paquete de pesos cuantizados del modelo Qwen4-35B-A3B, publicado por el usuario Maximilian228, diseñado específicamente para la aplicación Android Geode, que ejecuta modelos de lenguaje completamente en el dispositivo (on-device), sin nube ni cuenta de usuario. El modelo base es un mixture of experts (MoE) de 35.000 millones de parámetros totales con 3.000 millones activos por token, desarrollado por el equipo de Qwen como primer modelo abierto de la serie Qwen4, e incluye una tabla de embeddings n-gram de 20.000 millones de parámetros.

El paquete se distribuye en cuatro variantes (Q4, Q2, NPU y NPU4) con cuantizaciones de 4 y 2 bits generadas mediante GPTQ desde el checkpoint BF16 original, orientadas a teléfonos con Snapdragon de 12 GB de RAM o más. Su relevancia radica en que demuestra la viabilidad de ejecutar un MoE de 35B con contexto de hasta 131.072 tokens en hardware móvil, combinando cuantización agresiva, lectura desde flash de solo los expertos activos y decodificación especulativa mediante una capa MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) híbrida: 40 capas (30 Gated DeltaNet + 10 atención dispersa con indexador), 4 flujos residuales con compuerta, 256 expertos (8 activos + 1 compartido por token), más tabla de embeddings n-gram de 20B |
| Parametros totales | 35.000 millones (35B) en el modelo base; la tabla n-gram añade 20B |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | 1.048.576 tokens en entrenamiento; la app Geode ofrece hasta 131.072 tokens |
| Tipos de cuantizacion | q4i (4-bit entero con escala FP8 por grupo de 16 y escala por matriz, GPTQ), q2i (2-bit con escala y punto cero por grupo, GPTQ), q8 (embedding y encoder de visión), FP8 (tabla n-gram), bf16/f32 (routers, residuales con compuerta, indexador, proyecciones n-gram) |
| Idiomas soportados | No disponible (la evaluación de cuantización incluyó inglés, ucraniano, alemán, polaco y código) |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propio de Geode (`geode.v3.json` / `geode.v2.json`), no GGUF; no carga en otros runtimes |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 40 capas que combina 30 capas Gated DeltaNet (atención lineal con estado recurrente) y 10 capas de atención dispersa con indexador. Cada capa dispone de 256 expertos enrutados, de los que 8 responden a cada token junto a un experto compartido, y cuatro flujos residuales con compuerta. El modelo incorpora además una tabla de embeddings n-gram de 20.000 millones de parámetros y una capa MTP (multi-token prediction) que actúa como borrador para decodificación especulativa. El modelo base entiende imágenes mediante un encoder de visión.

Los paquetes Geode se generan cuantizando el checkpoint BF16 de Qwen mediante GPTQ: los expertos enrutados y las matrices densas de atención, DeltaNet, experto compartido y `lm_head` pasan a 4 bits (q4i) o 2 bits (q2i) según la variante; el embedding a 8 bits; y routers, residuales con compuerta, indexador y proyecciones n-gram permanecen en bf16. Los expertos de la capa MTP se cuantizaron con GPTQ sobre los propios estados ocultos del modelo, con una concordancia del 97,9% en posiciones de validación frente a la capa MTP BF16. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento, con modo de razonamiento activable y desactivable.
- Comprensión de imágenes mediante el encoder de visión incluido como complemento (`vision.bin`, 486 MB en q8 GPTQ).
- Llamada a herramientas (tool calling) y function calling, evaluados en el conjunto de calibración de cuantización.
- Generación de código y matemáticas.
- Capacidades multilingües (evaluación de cuantización sobre inglés, ucraniano, alemán y polaco; lista completa de idiomas no disponible).
- Decodificación especulativa mediante capa MTP: los borradores siempre se verifican con el modelo principal, por lo que afectan a la velocidad y no a la respuesta.
- Ejecución on-device en Android: lectura desde flash de solo los expertos activos por token, con una fracción pequeña del paquete residente en RAM.
- Aceleración en NPU Hexagon de Snapdragon (variantes NPU y NPU4).
- Complemento "Fewer refusals" propio del paquete Q2, medido sobre los pesos de 2 bits.

## Casos de uso

- Asistente personal sin conexión en Android: el paquete Q4 o Q2 permite conversaciones multi-turno con hasta 131.072 tokens de contexto en un teléfono de 12 GB de RAM, sin enviar datos a la nube, adecuado para entornos con requisitos de privacidad.
- Generación de código en movilidad: la variante NPU4 con expertos de 4 bits es la recomendada por el autor para código y agentes, y puede integrarse en editores o terminales móviles con tool calling.
- Agentes multi-paso en el dispositivo: la combinación de tool calling, capa MTP para acelerar la generación y contexto largo permite ejecutar flujos de razonamiento encadenado localmente.
- Descripción y análisis de imágenes: con el encoder de visión (`vision.bin`) se pueden procesar capturas, documentos o fotos en el teléfono, útil para accesibilidad o extracción de información.
- Traducción y procesamiento multilingüe local: el modelo cubre varios idiomas europeos en la evaluación de cuantización, por lo que es viable para traducción y resumen en dispositivos sin conectividad.
- Prototipado de investigación sobre cuantización extrema: los paquetes Q4 y Q2 documentan métricas KL frente al modelo BF16 (0,0800 y 0,41 respectivamente), lo que permite estudiar el impacto de 4 y 2 bits en un MoE de 35B.
- Despliegue en hardware de borde con Snapdragon 8 Gen 2 o superior: las variantes NPU y NPU4 ejecutan el modelo en el Hexagon NPU con 12 GB de RAM o más, útil para aplicaciones industriales o de campo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí reporta métricas de fidelidad de cuantización frente al modelo BF16, evaluadas sobre 4.472 tokens de inglés, ucraniano, alemán, polaco, código y tool calls, con razonamiento activado y desactivado:

| Metrica | Q4 (tabla FP8) | Q4 (tabla q4) | Q2 (tabla FP8) |
|---|---|---|---|
| KL frente a BF16 | 0,0800 | 0,0802 | 0,41 |
| Mismo token top-1 | 93,5% | 93,4% | 85,1% |
| Tamano del paquete | 41,7 GB | 32,7 GB | 33,5 GB (FP8) / 24,5 GB (q4) |
| Concordancia MTP con BF16 | 97,9% | 97,9% | No disponible |

En velocidad, medido en un Snapdragon 8 Elite con 16 GB de RAM (10 GB asignados al modelo, pantalla apagada), el paquete Q2 lee los prompts entre 1,4 y 1,8 veces más rápido que el Q4, y genera respuestas entre la misma velocidad y 1,4 veces más rápido según el modo de ejecución. El autor indica que en benchmarks el modelo base queda algo por debajo de Qwen3.8-Flash-Next con un tercio del tamaño de ese paquete.

## Requisitos de hardware

- VRAM/RAM: los paquetes requieren 12 GB de RAM o más en teléfonos de 64 bits (16 GB recomendado); el almacenamiento libre necesario es de 41,7 GB (Q4 con tabla FP8), 32,7 GB (Q4 con tabla q4), 33,5 GB (Q2 con FP8) o 24,5 GB (Q2 con q4).
- GPU/NPU recomendadas: Snapdragon 8 Gen 2 o superior para las variantes NPU y NPU4; Snapdragon 8 Elite medido para las cifras de velocidad. No se mencionan GPU de escritorio: el formato es exclusivo de Geode y no carga en otros runtimes.
- Cabe en GPU de consumo: no aplica; el paquete está diseñado para ejecución móvil con lectura desde flash, no para VRAM de escritorio.
- Opciones de despliegue: únicamente la aplicación Geode (versión 0.10.35 o superior para Q2; 0.10.37 o superior para NPU; 0.10.31 o superior para `dense.bin` v3). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican tokens por segundo absolutos; solo las ratios relativas Q2 frente a Q4 indicadas en la sección de benchmarks. La caché KV consume 11,4 KB por token más 1,4 KB del indexador, lo que limita el contexto práctico a 131.072 tokens en la app.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Geode-Qwen4-35B-A3B (Q4/Q2/NPU) | 35B totales, 3B activos + tabla n-gram 20B | 131.072 en app (1.048.576 en entrenamiento) | Apache 2.0 | Solo app Geode en Android |
| Qwen4-35B-A3B (base) | 35B totales, 3B activos + tabla n-gram 20B | 1.048.576 | Apache 2.0 | Hugging Face, checkpoint BF16 |
| Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | Referenciado por el autor; el modelo base queda algo por debajo con un tercio del tamaño del paquete |

No se dispone de datos suficientes para comparar con otras alternativas on-device (por ejemplo, modelos GGUF de 7B-14B para llama.cpp), ya que el formato Geode no es interoperable.

## Limitaciones y advertencias

- El paquete usa un formato propietario de Geode (`geode.v3.json` / `geode.v2.json`): no es GGUF y no carga en llama.cpp, Ollama, vLLM ni TGI. La portabilidad está limitada a la app Geode.
- La cuantización Q2 reduce notablemente la fidelidad: KL de 0,41 frente a 0,0800 del Q4, con solo un 85,1% de coincidencia en el token top-1. El autor recomienda Q4/NPU4 para código y agentes.
- Las variantes NPU y NPU4 requieren Snapdragon 8 Gen 2 o superior y Geode 0.10.37 o más; Q2 requiere Geode 0.10.35 o más.
- El contexto práctico está limitado a 131.072 tokens por la memoria de la caché (11,4 KB/token más 1,4 KB del indexador), muy por debajo de los 1.048.576 tokens de entrenamiento.
- No se dispone de información sobre sesgos, tasas de alucinación ni evaluación de seguridad del modelo base.
- La lista completa de idiomas soportados no está disponible; la evaluación de cuantización solo cubre inglés, ucraniano, alemán y polaco.
- El paquete Q2 incluye un complemento "Fewer refusals" que modifica el comportamiento de rechazo del modelo; debe revisarse antes de usarlo en producción.
- La licencia Apache 2.0 del paquete es la del modelo base; el uso comercial está permitido, pero el formato y la app Geode son de terceros y conviene verificar sus condiciones.
- El recuento de parámetros del repositorio no está verificado; el tamaño del repo es de 132,3 GB.

## Enlaces

- [Hugging Face: Maximilian228/Geode-Qwen4-35B-A3B](https://huggingface.co/Maximilian228/Geode-Qwen4-35B-A3B)
- [Modelo base: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Aplicación Geode](https://geode.tifu.xyz)
