# JoshMe1/zils-mini-r3

## Resumen

Zils d3-mini r3 es un modelo de lenguaje publicado en Hugging Face por el usuario JoshMe1 bajo el identificador `JoshMe1/zils-mini-r3`. Se trata de un checkpoint derivado de una base interna denominada `zils-ai/z3-mini-weekly@2026-w52`, sobre la que se ha aplicado un adaptador (`s48/ep1.75.pt`) a una escala de 0.60, lo que sugiere un proceso de ajuste fino o fusión de pesos sobre el modelo base. El repositorio ocupa 9,1 GB y los metadatos del Hub indican 4.539.265.536 parámetros totales, lo que lo sitúa en la categoría de modelos de aproximadamente 4,5 mil millones de parámetros, un tamaño manejable en GPUs de consumo con cuantización.

La información pública disponible es muy limitada: la model card apenas incluye métricas internas de entrenamiento (`rel_qwen`, `rel_weekly`, `JSD_bits`, `v4_solo`) sin explicar su significado ni el procedimiento seguido, y no se documentan idiomas, arquitectura, contexto ni benchmarks estándar. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 22 de diciembre de 2026. Su relevancia actual es escasa fuera del contexto del proyecto que lo genera, pero se documenta aquí por su licencia Apache 2.0 permisiva y su tamaño compacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (probable transformer decoder-only por el formato safetensors y el tamaño) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors; no hay GGUF publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo. Los metadatos del Hub y el formato safetensors son compatibles con un transformer decoder-only de aproximadamente 4,5 mil millones de parámetros, pero no se confirma en la model card. Tampoco se detallan la longitud de contexto, el tokenizador ni la composición del dataset de entrenamiento.

La model card indica que el checkpoint se obtiene aplicando un adaptador (`s48/ep1.75.pt`) con escala 0.60 sobre la base `zils-ai/z3-mini-weekly@2026-w52`, e incluye un hash `body_sha256` para verificar la integridad de los pesos base. Las métricas reportadas (`rel_qwen: 0.01982`, `rel_weekly: 0.01133`, `v4_solo: off=62.540, acc=82.58%, T=0.926`, y valores `JSD_bits` frente a `mini_weekly`, `m24` y `m1124a`) parecen corresponder a evaluaciones internas de divergencia respecto a modelos de referencia, pero no se define su metodología ni se aportan resultados en benchmarks públicos. No se menciona RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Generación de texto autoregresiva (inferida por el formato y tamaño; no confirmada explícitamente).
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (los idiomas no están declarados en el Hub).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Prototipado de pipelines de generación de texto en local: por su tamaño de ~4,5 B de parámetros y formato safetensors, puede cargarse en una GPU de consumo con cuantización a 8 o 4 bits para experimentar con prompts y evaluar la calidad antes de adoptar un modelo mayor.
- Investigación sobre fusión de adaptadores: el checkpoint documenta explícitamente un adaptador y una escala de aplicación, por lo que puede servir como caso de estudio reproducible para estudiar el efecto de la escala en la fusión de pesos.
- Evaluación comparativa interna: las métricas `rel_qwen`, `rel_weekly` y `JSD_bits` sugieren que el autor lo usa para medir divergencia frente a modelos de referencia; un investigador podría replicar ese tipo de análisis.
- Fine-tuning posterior: al estar bajo Apache 2.0 y en safetensors, es apto como punto de partida para ajuste supervisado en tareas específicas de dominio.
- Despliegue en entornos con restricciones de memoria: 9,1 GB en fp16/bf16 (o ~2,5-4,5 GB cuantizado) permiten ejecutarlo en GPUs de 8-16 GB.
- Base para experimentos de destilación o poda: su tamaño intermedio lo hace útil como estudiante en pipelines de destilación desde modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo incluye métricas internas del autor sin metodología pública:

| Metrica interna | Valor |
|---|---|
| rel_qwen | 0.01982 |
| rel_weekly | 0.01133 |
| v4_solo (off) | 62.540 |
| v4_solo (acc) | 82.58% |
| v4_solo (T) | 0.926 |
| JSD_bits vs mini_weekly | 0.01747 |
| JSD_bits vs m24 | 0.02456 |
| JSD_bits vs m1124a | 0.02492 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: ~9,1 GB de pesos más overhead de activaciones y KV cache, en torno a 10-12 GB.
- VRAM estimada con cuantización a 8 bits: ~5-6 GB.
- VRAM estimada con cuantización a 4 bits: ~3-4 GB.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 para fp16 sin cuantizar; RTX 3090/4080/4070 Ti para cuantización 8 bits; RTX 3060 12 GB o superior para 4 bits.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090 con cuantización; en fp16 requiere al menos 12 GB.
- Opciones de despliegue: al no haber GGUF publicado, sería necesario convertirlo para llama.cpp u Ollama; vLLM y TGI pueden cargar safetensors si la arquitectura es compatible con sus implementaciones (no confirmado).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento público del modelo, por lo que la comparativa se limita a parámetros, contexto, licencia y disponibilidad. Se compara con alternativas de tamaño similar ampliamente conocidas:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zils d3-mini r3 | 4,54 B | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen2.5-3B | ~3,1 B | 32 768 tokens | Apache 2.0 (salvo variantes) | Hugging Face, ampliamente usado |
| Llama 3.2 3B | ~3,2 B | 128 000 tokens | Llama 3.2 Community | Hugging Face, ampliamente usado |
| Phi-3.5-mini | ~3,8 B | 128 000 tokens | MIT | Hugging Face, ampliamente usado |

La comparativa de rendimiento no está disponible porque el modelo no publica benchmarks estándar. Frente a las alternativas, su principal desventaja es la falta de documentación, contexto declarado e idiomas; su ventaja es la licencia Apache 2.0 sin restricciones adicionales.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no hay documentación sobre datos de entrenamiento ni evaluación de sesgos.
- Riesgo de alucinación: no evaluado; al no haber benchmarks ni contexto declarado, no puede estimarse su fiabilidad.
- Limitaciones de contexto o idioma: se desconocen la longitud de contexto y los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no se identifican restricciones adicionales.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes, la model card es mínima y no se documenta el procedimiento de entrenamiento; no se recomienda su uso en producción sin una evaluación propia exhaustiva.
- El repositorio no incluye archivos GGUF ni cuantizaciones listas para usar, lo que obliga a convertir los pesos antes de desplegarlos en llama.cpp u Ollama.
- Las métricas internas de la model card no tienen metodología pública y no son comparables con benchmarks estándar.

## Enlaces

- Hugging Face: https://huggingface.co/JoshMe1/zils-mini-r3
- Modelo base referenciado: `zils-ai/z3-mini-weekly@2026-w52` (no se proporciona URL directa en la información disponible)
