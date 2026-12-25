# 1bit-MONSTER/Uni-Merge-Qwen3.5-9B-General-10in1-GGUF

## Resumen

Uni-Merge-Qwen3.5-9B-General-10in1-GGUF es la conversión a formato GGUF del checkpoint fusionado `inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1`, un modelo denso de 9.197 millones de parámetros construido sobre Qwen/Qwen3.5-9B mediante la fusión de diez checkpoints comunitarios con la técnica CADS-Flow. El repositorio lo publica el usuario 1bit-MONSTER y ofrece dos cuantizaciones: Q8_0 (la cuantización anunciada como pico de calidad) y Q4_K_M (ofrecida como alternativa de menor tamaño, pero con una advertencia explícita de calidad inferior al umbral del 95 % del autor).

La relevancia de esta ficha reside en que documenta una arquitectura híbrida poco frecuente —atención lineal gated delta-net combinada con atención completa— con una ventana de contexto de 262.144 tokens y un vocabulario de 248.320 tokens, todo bajo licencia Apache-2.0. El modelo es solo de texto: la torre de visión multimodal queda excluida en la conversión GGUF, aunque el bloque MTP base sí está presente en el archivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (qwen35), densa híbrida: gated delta-net linear attention + full attention |
| Parametros totales | 9.197.093.888 (9,2B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q8_0 (anunciada, pico de calidad) y Q4_K_M (con advertencia de calidad inferior) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (sujeta a las licencias upstream de los checkpoints fusionados) |
| Formato de pesos | GGUF (convertido desde safetensors BF16) |

Detalles adicionales de arquitectura: 32 capas, dimensión oculta 4096, 16 cabezas de atención con 4 cabezas KV y 32 cabezas de valor en la atención lineal. Vocabulario de 248.320 tokens. Plantilla y tokenizador idénticos a los del modelo base Qwen3.5 en la revisión de origen.

## Arquitectura y entrenamiento

El modelo es un transformer denso híbrido que combina atención lineal gated delta-net con atención completa, una elección que reduce el coste computacional del contexto largo frente a la atención cuadrática pura. Procede de Qwen/Qwen3.5-9B y se ha obtenido fusionando diez checkpoints comunitarios mediante CADS-Flow, una técnica de model merging. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La conversión a GGUF se realizó con `convert_hf_to_gguf.py` de llama.cpp (commit `ba8cc9a5a2155a051af9c2b2cec977bc6ffd44df`) en modo `--outtype bf16`, seguida de `llama-quantize` para generar Q8_0 y Q4_K_M. El checkpoint fuente se fijó en la revisión `334aaf3b5d916b08c975b7cb8792aa9715b724d5` (19.306.303.880 bytes de safetensors en 5 shards). El GGUF de referencia en BF16 ocupa 18.407.321.376 bytes.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y matemáticas: el checkpoint base deriva de Qwen3.5, pero no se detallan capacidades específicas en la información disponible.
- Generación de código: no confirmado explícitamente en la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Modo de pensamiento: el checkpoint fusionado incluye un derivado de GRPO con etiquetas think (`ConnorYU/Qwen3.5-9B-GRPO-ifeval-v0-think-step200`), pero la model card no detalla el comportamiento del modo thinking en el modelo final.
- Visión: no soportada en esta conversión GGUF (torre multimodal excluida).
- Contexto largo: hasta 262.144 tokens gracias a la atención lineal híbrida.

## Casos de uso

- Procesamiento de documentos extensos: la ventana de 262.144 tokens permite analizar contratos, informes o libros completos en una sola pasada sin troceado, aprovechando la atención lineal para mantener el coste manejable.
- Asistentes conversacionales de contexto largo: el modelo mantiene conversaciones multi-turno con memoria extensa, adecuado para atención al cliente donde el historial completo debe permanecer accesible.
- Ejecución local en hardware de consumo: las cuantizaciones Q8_0 (9,3 GiB) y Q4_K_M (5,6 GiB) permiten desplegar el modelo en GPUs consumer con 12-16 GB de VRAM mediante llama.cpp u Ollama.
- Generación de texto en servidores sin GPU dedicada: la conversión GGUF funciona en CPU con llama.cpp, útil para prototipos y despliegues de bajo coste.
- Fine-tuning y experimentación con model merging: al ser un checkpoint fusionado con licencia Apache-2.0, sirve como base para nuevas fusiones o ajustes en investigación.
- Evaluación comparativa de cuantizaciones: el repositorio publica métricas de same top-1 frente a BF16, lo que permite estudiar el impacto de la cuantización en calidad de forma reproducible.
- Integración en pipelines de generación de texto con plantilla Qwen: al conservar tokenizador y plantilla del base Qwen3.5, se integra sin cambios en infraestructuras ya adaptadas a esa familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de fidelidad de cuantización medidas con `llama-perplexity --kl-divergence` sobre wikitext-2 (8 chunks de 512 tokens, 2.040 tokens puntuados, CPU, 4 hilos), comparando same top-1 frente a su conversión BF16 de referencia:

| Cuantizacion | Tamano (bytes) | Same top-1 vs BF16 | Peor de 8 chunks | Veredicto |
|---|---:|---|---:|---|
| Q8_0 | 9.786.060.576 | 98,333 ± 0,284 % | 97,647 % | PASS (pico anunciado) |
| Q4_K_M | 5.831.995.168 | 90,294 ± 0,656 % | 90,294 % | FAIL (<95 % de umbral) |

El umbral del autor para anunciar una cuantización es del 95 % de same top-1. También se midió una ruta local Loom sobre Q4_K_M (24 prompts × 24 tokens, greedy, thinking off): 94,39 % (505/535) de same top-1 por posición, por debajo del umbral y no anunciada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9,5-10 GB para Q8_0 (archivo de 9,33 GiB más overhead de contexto KV) y 6-6,5 GB para Q4_K_M (archivo de 5,56 GiB más overhead).
- GPU recomendadas: para Q8_0, GPUs con 12 GB o más (RTX 3060 12GB, RTX 4070 Ti, RTX 4080, RTX 4090, A100, H100). Para Q4_K_M, GPUs con 8 GB o más (RTX 3070, RTX 4060 Ti 8GB).
- Cabe en GPU consumer: sí, en ambas cuantizaciones con VRAM suficiente; Q4_K_M entra en tarjetas de 8 GB.
- Opciones de despliegue: llama.cpp (`llama-server -m ... -c 4096`), Ollama, y el motor propio `1bit serve -m ... --device hrx`. También compatible con endpoints por la etiqueta `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles. Las mediciones de calidad se hicieron en CPU con 4 hilos, pero no se reportan tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-9B-General-10in1-GGUF | 9,2B denso | 262.144 | Apache-2.0 | GGUF | Fusión de 10 checkpoints; Q8_0 como pico de calidad |
| Qwen/Qwen3.5-9B (base) | ~9B denso | 262.144 | Apache-2.0 | safetensors, GGUF | Modelo original sin fusionar; arquitectura idéntica |
| inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1 | 9,2B denso | 262.144 | Apache-2.0 | safetensors BF16 | Checkpoint fuente en BF16 (18,4 GB) |
| ornith-ai/Ornith-1.5-9B | no disponible | no disponible | MIT | no disponible | Uno de los diez checkpoints fusionados |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La cuantización Q4_K_M no alcanza el umbral de calidad del 95 % del autor (90,294 % same top-1); solo debe usarse cuando el ahorro de espacio prime sobre la fidelidad.
- La ruta local Loom sobre Q4_K_M también queda por debajo del umbral (94,39 %) y no está anunciada.
- El modelo es solo de texto: la torre de visión multimodal del checkpoint base está excluida en esta conversión GGUF.
- Riesgo de alucinación: no cuantificado en la información disponible; como modelo de 9B sin datos de benchmarks publicados, conviene validar en el dominio de uso.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no declarados; no se garantiza cobertura multilingüe más allá del comportamiento del base Qwen3.5.
- Restricciones de licencia: Apache-2.0 en el modelo, pero sujeta a las licencias upstream de los diez checkpoints fusionados, incluidas MIT (Ornith-1.5-9B, Sico-GUI-9B). Dos checkpoints (`inclusionAI/ZoomGain-9B` y `ConnorYU/Qwen3.5-9B-GRPO-ifeval-v0-think-step200`) no declaran licencia explícita, lo que introduce incertidumbre legal para uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en producción.
- La model card no documenta soporte de tool calling, agentes ni cuantizaciones distintas de Q8_0 y Q4_K_M.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Uni-Merge-Qwen3.5-9B-General-10in1-GGUF
- Checkpoint fuente: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1
- Perfil del cuantizador: https://huggingface.co/1bit-MONSTER
- Repositorio del autor de la herramienta: https://github.com/1bit-MONSTER
- Checkpoint fusionado con licencia MIT: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Checkpoint fusionado con licencia MIT: https://huggingface.co/microsoft/Sico-GUI-9B
- Checkpoint sin licencia declarada: https://huggingface.co/inclusionAI/ZoomGain-9B
- Checkpoint sin licencia declarada: https://huggingface.co/ConnorYU/Qwen3.5-9B-GRPO-ifeval-v0-think-step200
