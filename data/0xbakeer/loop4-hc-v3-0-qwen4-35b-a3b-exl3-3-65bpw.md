# 0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B-EXL3-3.65bpw

## Resumen

Loop4-HC v3.0 es un bundle de cuantización EXL3 de 3,65 bits por peso construido sobre Qwen4-35B-A3B, un modelo MoE multimodal de Qwen (pipeline image-text-to-text). El autor, 0xBakeer, combina los pesos EXL3 ya cuantizados por turboderp con un sidecar propio de 76 tensores denominado Depth-AttnRes, que introduce recurrencia de profundidad sobre un núcleo de transformer con "looped transformer" en el rango de capas L12..27. El resultado se distribuye como un paquete listo para usar con un runner propio sobre ExLlamaV3.

La propuesta técnica es un transformer recurrente en profundidad: en lugar de ejecutar cada capa una sola vez, el modelo puede aplicar el núcleo varias pasadas (T=1, T=2, T=3) sobre el mismo estado residual, manteniendo memorias recurrentes separadas por pasada (QSA KV+indexer y GDN). El sidecar no se fusiona ni se cuantiza: permanece en BF16 o FP32 sobre el highway residual de cuatro flujos nativo de ExLlamaV3, mientras los shards base se preservan bit a bit.

El modelo es relevante ahora por dos motivos: demuestra una vía práctica para añadir cómputo en inferencia (más pasadas) sin reentrenar los pesos base, y publica métricas de eficiencia de razonamiento (menos tokens de thinking con mayor precisión frente a Qwen4-35B-A3B FP8 en vLLM). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el dato real de safetensors reporta 8.951.133.824 parámetros, muy por debajo de los 35B que sugiere el nombre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con recurrencia de profundidad (looped transformer, Depth-AttnRes) sobre Qwen4-35B-A3B |
| Parametros totales | 8.951.133.824 según safetensors del repo; el nombre indica 35B-A3B (no disponible la discrepancia) |
| Parametros activos | 3B según el nombre del modelo (A3B); no confirmado en la información disponible |
| Longitud de contexto | no disponible (el runner usa max_num_tokens=8192 por defecto) |
| Tipos de cuantizacion | EXL3 3,65 bpw (shards base); sidecar en BF16 y FP32 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3) + sidecar safetensors BF16/FP32 |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un MoE multimodal de Qwen, cuantizado a EXL3 3,65 bpw por turboderp (variante 3.65bpw_h5_ng8). Sobre esa base, el autor añade un sidecar Loop4-HC v3.0 de 76 tensores (34,82 MB en BF16, 69,64 MB en FP32) que implementa un puente Depth-AttnRes: una recurrencia de profundidad sobre el núcleo de capas L12..27, con memorias recurrentes aisladas por pasada (QSA KV+indexer y GDN) y un highway residual de cuatro flujos en FP32 con forma (B, S, 4, 2048).

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El sidecar se describe como "zero LoRA" (sin adaptadores de bajo rango entrenados de forma convencional) y no se fusiona ni se cuantiza: los shards EXL3 base se conservan bit a bit. La innovación destacable es la posibilidad de ejecutar el núcleo con T=1 (paridad exacta con ExLlamaV3 stock, con diferencia máxima de logits de 0,000000 a T=1), T=2 o T=3 pasadas, y un modo Prompt-Split (prefill a T=1, decode a T=3). El runner incluido, loop4hc-exl3, requiere ExLlamaV3 v1.7.0 o superior y fue verificado en Blackwell (RTX PRO 6000).

## Capacidades

- Generación de texto conversacional con formato de chat (etiquetas im_start/im_end).
- Razonamiento multi-paso mediante pasadas recurrentes de profundidad (T=2, T=3).
- Modo thinking con etiquetas think, con presupuesto de razonamiento configurable.
- Razonamiento matemático y resolución de ecuaciones (ejemplos de la model card: 17*23+19, 3x-7=2x+11).
- Capacidades multimodales image-text-to-text (pipeline declarado), aunque no se detallan en la información disponible.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Razonamiento matemático con presupuesto controlado: ejecutar el modelo con T=3 pasadas para problemas de álgebra y aritmética, aprovechando la recurrencia de profundidad para mejorar la precisión con menos tokens de thinking.
- Inferencia eficiente en GPUs de gama alta: el bundle EXL3 de 3,65 bpw reduce el peso de los shards base, lo que permite desplegar un modelo de la familia 35B-A3B en una sola GPU profesional (verificado en RTX PRO 6000) con el runner loop4hc-exl3.
- Evaluación de investigación sobre transformers recurrentes: comparar T=1, T=2 y T=3 sobre el mismo checkpoint para medir el efecto del cómputo en inferencia sin reentrenar.
- Prototipado de asistentes conversacionales multimodales: el pipeline image-text-to-text permite procesar entradas de imagen y texto en un chat multi-turno, sujeto a validación de las capacidades reales del base.
- Despliegue con ExLlamaV3 en producción: integración mediante la API Python Loop4HCExl3Runner con max_num_tokens configurable (8192 por defecto) para controlar memoria y latencia.
- Reproducibilidad y auditoría de cuantizaciones: los checksums SHA256 del sidecar y la preservación bit a bit de los shards permiten verificar la integridad del bundle en pipelines de CI.

## Benchmarks y rendimiento

La model card referencia cuatro gráficas de evaluación (benchmark_grid_t1_t2_t3.png, vllm_fp8_8suite_grid.png, vllm_fp8_thinking_efficiency.png y less_thinking_proof.png) que comparan Loop4-HC v3.0 con Qwen4-35B-A3B FP8 en vLLM sobre ocho suites, pero no se incluyen los valores numéricos en la información disponible.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ocupa 38,9 GB en disco (shards EXL3 3,65 bpw más sidecar), por lo que se requiere al menos esa magnitud de memoria para cargar los pesos, más overhead de KV cache y estado recurrente.
- GPU verificada: RTX PRO 6000 (Blackwell) según la model card.
- GPU recomendadas: no disponible; por tamaño, cabría esperar A100/H100 de 80 GB o RTX PRO 6000, pero no se confirma en la información.
- ¿Cabe en GPU consumer? no disponible; los 38,9 GB del repo superan la VRAM de la mayoría de GPUs consumer de 24 GB.
- Opciones de despliegue: ExLlamaV3 v1.7.0+ con el runner loop4hc-exl3 incluido (Uniform T=3 o Prompt-Split T=3). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este bundle.
- Latencia y throughput: no disponibles; el coste escala con el número de pasadas (T=3 implica aproximadamente el triple de cómputo del núcleo recurrente frente a T=1).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Loop4-HC v3.0 Qwen4-35B-A3B EXL3 3.65bpw | 8,95B (safetensors) / 35B-A3B (nombre) | no disponible | EXL3 3,65 bpw | Apache-2.0 | Recurrencia de profundidad, runner propio |
| turboderp/Qwen4-35B-A3B-exl3 | 35B-A3B (nombre) | no disponible | EXL3 3,65 bpw | Apache-2.0 | Base sin sidecar; T=1 equivalente |
| Qwen/Qwen4-35B-A3B | 35B-A3B (nombre) | no disponible | BF16 (original) | Apache-2.0 | Modelo base sin cuantizar |
| Qwen4-35B-A3B FP8 (vLLM) | 35B-A3B (nombre) | no disponible | FP8 | Apache-2.0 | Referencia de comparación en la model card |

## Limitaciones y advertencias

- Discrepancia de tamaño: safetensors reporta 8.951.133.824 parámetros frente a los 35B-A3B del nombre; conviene verificar el conteo real antes de planificar el despliegue.
- El bundle depende de ExLlamaV3 v1.7.0+ y del runner loop4hc-exl3; no es compatible con otros motores de inferencia según la información disponible.
- Solo se ha verificado en Blackwell (RTX PRO 6000); el comportamiento en otras arquitecturas de GPU no está documentado.
- El sidecar no está cuantizado (BF16/FP32), lo que añade memoria y cómputo no cubiertos por la cuantización EXL3.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; el soporte multilingüe no está confirmado.
- Los benchmarks se presentan solo como imágenes sin valores numéricos, lo que impide verificar las afirmaciones de eficiencia.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni evidencia de uso en producción.
- Licencia Apache-2.0 permite uso comercial, pero debe respetarse la atribución a turboderp y Qwen.

## Enlaces

- Hugging Face: https://huggingface.co/0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B-EXL3-3.65bpw
- Modelo base cuantizado: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3/tree/3.65bpw_h5_ng8
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo intermedio del autor: https://huggingface.co/0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B
- Repositorio ExLlamaV3: no disponible en la información proporcionada
