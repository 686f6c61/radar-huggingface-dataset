# Morrowmake/Qwen4-35B-A3B-FITQ-3.20bpw-Morrowmake

## Resumen

Qwen4-35B-A3B-FITQ-3.20bpw-Morrowmake es una cuantización de precisión mixta del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario independiente Morrowmake bajo el formato propietario FITQ 1.0. El modelo base es un transformer híbrido multimodal con mezcla de expertos (MoE) de 40 capas que combina 30 capas de Gated DeltaNet (atención lineal recurrente) con 10 capas de atención completa, 256 expertos enrutados por capa con top-8 activos más un experto compartido, y una torre de visión de 27 capas. El checkpoint pesa 36,23 GB en disco, pero solo 13,93 GiB corresponden a pesos de texto que residen en la GPU; el resto es una tabla n-gram PLE de 20,48B parámetros que se transmite desde la RAM del host.

La relevancia de esta ficha radica en que demuestra una estrategia de compresión agresiva orientada a ejecutar un MoE multimodal de gran tamaño en una única GPU de consumo de 24 GB (RTX 3090 o RTX 4090), incluyendo la caché KV completa de 256K tokens en int8 y un drafter de decodificación especulativa DFlash2 de 455,7 MB. La asignación de bits por experto se guía por sensibilidad KL medida, con anchos que van de 2 a 6 bits por peso según la capa y el experto.

Es importante señalar que el modelo base Qwen4-35B-A3B y el formato FITQ no aparecen documentados en fuentes públicas verificables más allá de la propia model card y el repositorio del autor; los datos de arquitectura y evaluación proceden exclusivamente de esa documentación y no han podido contrastarse de forma independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido multimodal MoE: 40 capas (30 Gated DeltaNet + 10 full-attention), 256 expertos enrutados por capa con top-8 activo, experto compartido, mixers de hiperconexión de 4 flujos, torre de visión de 27 capas |
| Parámetros totales | No disponible de forma explícita; el nombre indica 35B en el modelo base, más una tabla n-gram PLE de 20,48B parámetros |
| Parámetros activos | No disponible (top-8 de 256 expertos por capa más experto compartido) |
| Longitud de contexto | 256K tokens (caché KV int8 completa incluida en el presupuesto de VRAM) |
| Tipos de cuantización | FITQ 1.0 trellis de precisión mixta: expertos enrutados 2–6 bpw, atención/DeltaNet/mixers/lm_head en plain8 (8 bpw), expertos compartidos/normas/routers exactos, embeddings y tabla n-gram en int8row; media global 3,20 bpw |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.fitq` (archivo único de 36.226.186.624 bytes, 32.357 tensores); decodifica directamente a INT8 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que alterna capas de Gated DeltaNet —un mecanismo de atención lineal recurrente con estado— con capas de atención completa, lo que reduce el coste de la caché KV en secuencias largas. La componente MoE consta de 256 expertos enrutados por capa con activación top-8 y un experto compartido siempre activo, además de mixers de hiperconexión de 4 flujos. Incluye una tabla n-gram PLE (probablemente un mecanismo de embedding de n-gramas) de 20,48B parámetros que se mantiene en RAM del host, y una torre de visión de 27 capas que habilita la entrada image-text-to-text.

La cuantización FITQ 1.0 asigna anchos de bits por capa y por experto enrutado a partir de la sensibilidad KL medida sobre seis dominios equilibrados (chat, código, matemáticas, multilingüe, salida estructurada y uso de herramientas), bajo un objetivo global de 3,20 bpw. La calibración Hessiana se realizó de forma secuencial sobre 640 ejemplos de 2.048 tokens generados por el modelo BF16, sin solapamiento con los conjuntos de evaluación. No se aplicó ajuste fino posterior a la cuantización: ni pesos, ni escalas, ni normas fueron reentrenados. Las capas de MTP (multi-token prediction) integradas en el modelo base se omiten en este checkpoint; en su lugar se ofrece compatibilidad con un drafter DFlash2 independiente para decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de contexto de hasta 256K tokens.
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text, torre de visión de 27 capas).
- Generación de código y matemáticas, con rendimiento declarado del 94%–97% de top-1 frente al modelo BF16 en estos dominios.
- Soporte de tool calling y function calling, con énfasis en salida estructurada (99,8%–99,97% de top-5 según la model card).
- Capacidades multilingües heredadas del modelo base, aunque la lista concreta de idiomas no está disponible.
- Decodificación especulativa mediante el drafter DFlash2 externo (455,7 MB), que acelera la generación.
- Ejecución nativa en tensor cores INT8 sin tablas de búsqueda, gracias a la decodificación directa a INT8 del formato trellis.
- Compatibilidad con tensor parallelism TP=1 y TP=2 (`--tp-safe 2`).

## Casos de uso

- Despliegue en estación de trabajo con una sola RTX 4090 o RTX 3090: el checkpoint ocupa 13,93 GiB de VRAM en pesos de texto, dejando espacio para la caché KV int8 de 256K (~3,38 GiB en las 10 capas de atención completa) y el drafter, lo que permite servir un MoE multimodal de 35B en hardware de consumo.
- Asistente de código en local: la fidelidad declarada del 94%–97% de top-1 en código y salida estructurada, junto con el soporte de tool calling, lo hace apto para autocompletado, refactorización y generación de parches en entornos sin conexión.
- Análisis de documentos largos con imágenes: la ventana de 256K tokens y la torre de visión permiten procesar informes, contratos o artículos con figuras en una sola pasada sin truncar.
- Agentes multi-paso con uso de herramientas: la combinación de salida estructurada fiable y contexto largo facilita pipelines de agentes que encadenan llamadas a APIs y razonamiento intermedio.
- Atención al cliente automatizada: conversaciones multi-turno extensas gracias a la caché KV de 256K, con la ventaja de ejecución local que evita enviar datos sensibles a la nube.
- Prototipado e investigación en cuantización: el formato FITQ, con su convertidor y decodificador de referencia en C99, sirve como banco de pruebas para estudiar el impacto de la asignación de bits por experto en modelos MoE.
- Evaluación de modelos multimodales en laboratorios con presupuesto de GPU limitado: permite reproducir experimentos de image-text-to-text sin acceso a clústeres de A100/H100.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). En su lugar reporta métricas de fidelidad frente al modelo BF16 de referencia, medidas con `fitq eval` sobre dos conjuntos de test retenidos (48 conversaciones autogeneradas de 41.389 tokens y 48 documentos de terceros de 32.102 tokens):

| Métrica | Resultado declarado |
|---|---|
| Top-1 en salida estructurada, tool calling, matemáticas y código | 94%–97% |
| Top-5 en esos mismos dominios | 99,8%–99,97% |
| Desviación KL frente a BF16 (global) | 5,2×–6,3× el ruido propio de BF16 |
| Desviación KL en la cola (p95/p99) | 5,5×–6,9× el ruido propio de BF16 |
| Ruido propio de BF16 (batch 1 vs. 16) | KL 0,0151–0,0225 de media; 0,0595–0,0984 en p95; 0,1735–0,3212 en p99 |

No se han publicado resultados de benchmarks estándar en la información disponible. Las cifras anteriores son autoinformadas por el autor y no han sido verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada: 13,93 GiB de pesos de texto en GPU; la tabla n-gram PLE de 20,48B parámetros (~20,5 GB del archivo) permanece en RAM del host y no consume VRAM.
- Caché KV: ~3,38 GiB para 256K tokens en int8 repartidos entre las 10 capas de atención completa.
- Drafter DFlash2: 455,7 MB adicionales.
- GPU objetivo: una única RTX 3090 o RTX 4090 de 24 GB; con `--tp 2` se reparte a ~7,1 GiB por tarjeta.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 de 24 GB; no se documenta viabilidad en tarjetas de 16 GB o menos.
- Opciones de despliegue: el formato `.fitq` requiere el motor compatible con FITQ del autor (decodificación nativa a INT8); no se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; la decodificación especulativa con DFlash2 y la ejecución en tensor cores INT8 están orientadas a mejorar el throughput, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FITQ-3.20bpw (este) | 35B MoE + 20,48B PLE | 256K | `.fitq`, 36,23 GB | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen4-35B-A3B-FITQ-5.00bpw | 35B MoE + 20,48B PLE | 256K | `.fitq`, 44,19 GB | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (BF16) | 35B MoE + 20,48B PLE | 256K | safetensors (presumible) | Apache 2.0 | Hugging Face |

La única comparación documentada es interna a la familia FITQ: la variante de 5,00 bpw ofrece fidelidad casi sin pérdidas (1,7× el ruido propio de BF16) a costa de 21,35 GiB de pesos en GPU, mientras que la de 3,20 bpw sacrifica precisión en prosa de chat y multilingüe de alta entropía a cambio de caber en 24 GB. No se dispone de datos para comparar con modelos de otros fabricantes de tamaño o tarea similares.

## Limitaciones y advertencias

- La mayor pérdida de fidelidad se concentra en chat de alta entropía y prosa multilingüe (5,2×–6,9× el ruido propio de BF16), por lo que no es la opción adecuada si se prioriza calidad de redacción multilingüe.
- Riesgo de alucinación inherente al modelo base, no cuantificado en la información disponible.
- Sesgos conocidos del modelo base: no documentados en la información proporcionada.
- La lista de idiomas soportados no está disponible; el rendimiento multilingüe es precisamente el dominio más degradado por la cuantización.
- El formato `.fitq` es propietario y requiere el motor del autor; no hay evidencia de soporte en ecosistemas estándar como llama.cpp, vLLM u Ollama, lo que limita la portabilidad.
- El checkpoint omite las capas MTP integradas; la decodificación especulativa depende de descargar el drafter DFlash2 por separado.
- El modelo base Qwen4-35B-A3B y el formato FITQ no han podido verificarse en fuentes públicas independientes; todas las cifras de arquitectura y fidelidad proceden de la model card del autor.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base y del formato FITQ en el repositorio del autor.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Morrowmake/Qwen4-35B-A3B-FITQ-3.20bpw-Morrowmake
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante de 5,00 bpw: https://huggingface.co/Morrowmake/Qwen4-35B-A3B-FITQ-5.00bpw-Morrowmake
- Drafter DFlash2: https://huggingface.co/Morrowmake/Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw-Morrowmake
- Repositorio del formato FITQ (especificación, convertidor y decodificador C99): https://github.com/Morrowmake/fitq
