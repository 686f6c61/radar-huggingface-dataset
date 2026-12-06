# Jakevin/clef-flash-mixed-GGUF

## Resumen

Clef-flash-mixed-GGUF es una cuantización post-entrenamiento no oficial del modelo Cloudflare/clef-flash, publicada por el usuario Jakevin. El modelo base es un transformer de la familia Qwen3.5 (arquitectura `qwen35` según los metadatos GGUF) con 8.953.803.264 parámetros totales y un backbone de texto sin torre de visión. Esta versión comprime el release bf16 original (19,06 GB) hasta 3,300 GB mediante una asignación de tipos ggml por tensor basada en sensibilidad KL medida, combinando IQ2_XXS, IQ2_S, Q2_K, IQ3_XXS, Q3_K, Q4_K y Q8_0.

La relevancia de esta ficha es doble. Por un lado, documenta una técnica de cuantización mixta con medición de KL por tensor y resolución mediante knapsack, que retiene el 99,5% de la precisión del bf16 en la suite decision-v7 y el 98,1% en transfer-v9 según los datos del autor. Por otro, advierte de una limitación crítica: el archivo GGUF contiene únicamente el backbone de texto y no produce decisiones Clef por sí solo, ya que la cabeza de esquema conjunta se ejecuta en Python sobre los estados ocultos finales y las filas de opciones provienen del `lm_head` bf16 original.

El modelo está pensado para clasificación y salida estructurada, no para generación conversacional general, pese a la etiqueta `conversational` del repositorio. La licencia es Apache-2.0, heredada del modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (metadato `general.architecture: qwen35`), backbone de texto sin torre de visión |
| Parámetros totales | 8.953.803.264 |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Mixta por tensor: IQ2_XXS, IQ2_S, Q2_K, IQ3_XXS, Q3_K, Q4_K, Q8_0; BF16 para `ssm_alpha` y `ssm_beta`; F32 para normas, `ssm_conv1d`, `ssm_a` y `ssm_dt` |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo `clef-flash-mkl-3.30GB.gguf`, 3.299.992.800 bytes) |

## Arquitectura y entrenamiento

El modelo base es Cloudflare/clef-flash, revisión `17f0b0ad64efb65d273590632833508766b2aae6`, del que se hereda la arquitectura Qwen3.5. El grafo `clef` de llama.cpp no exporta `t_h_nextn`, el estado oculto que lee esta receta, por lo que el archivo GGUF es el modelo de texto Qwen3.5 y no la arquitectura `clef` completa. La conversión se realizó con `llama-quantize --tensor-type` usando una imatrix generada con 128 registros de calibración de decision-v7 (semilla 1234) y los primeros 32 de ese sorteo (10.383 tokens) para el cálculo de KL por tensor. La asignación final de tipos proviene de un knapsack sobre la sensibilidad KL medida de cada tensor, almacenada en `alloc/selection.json`, con el patrón de tipos en `alloc/tensor-types.txt`.

El archivo contiene 427 tensores distribuidos así: 68 en IQ2_XXS (lineales del cuerpo), 23 en IQ2_S, 35 en IQ3_XXS (lineales y `token_embd`), 16 en Q2_K (15 lineales más `output.weight`), 13 en Q3_K, 36 en Q4_K, 11 en Q8_0, 48 en BF16 (`ssm_alpha` y `ssm_beta`, 24 cada uno) y 177 en F32 (normas, `ssm_conv1d`, `ssm_a`, `ssm_dt`). Las normas, convoluciones y parámetros SSM no se cuantizan. `output.weight` está fijado en Q2_K y no lo lee la cabeza de clasificación. `token_embd` usa IQ3_XXS porque IQ2_XXS exige una imatrix que `llama-quantize` no pasa para el embedding. La suma de KL por tensor usada por el knapsack es 0,009015, un valor que no equivale al KL del modelo completo. No se dispone de información sobre el dataset de preentrenamiento, número de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Clasificación y decisiones estructuradas: el modelo está diseñado para producir decisiones Clef mediante una cabeza de esquema conjunta que se ejecuta en Python sobre los estados ocultos finales del backbone.
- Salida estructurada: las filas de opciones provienen del `lm_head` bf16 original, lo que permite generar opciones dentro de un esquema predefinido.
- Procesamiento de texto: el archivo es únicamente el backbone de texto, sin capacidades de visión.
- Razonamiento y generación de texto: capacidades heredadas del modelo Qwen3.5 subyacente, aunque no documentadas en la información disponible para esta cuantización.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Clasificación de tickets de soporte: el modelo puede asignar categorías y prioridades a tickets entrantes mediante la cabeza de esquema conjunta, ejecutada en Python sobre los estados ocultos del backbone, con un tamaño de 3,3 GB que permite desplegarlo en servidores modestos.
- Enrutamiento de consultas en pipelines RAG: dado un esquema de destinos predefinido, el modelo selecciona la opción adecuada para dirigir cada consulta al índice o servicio correspondiente, aprovechando la retención del 98,1% en transfer-v9.
- Moderación de contenido con etiquetas estructuradas: la salida por esquema permite clasificar textos en categorías de riesgo con umbrales calibrados (ECE de 0,0278 en decision-v7), útil para sistemas de revisión automatizada.
- Extracción de campos en documentos: el modelo puede mapear fragmentos de texto a un esquema de campos predefinido, con la ventaja de que la cabeza de clasificación no depende de `output.weight` y mantiene la precisión del bf16 en las suites medidas.
- Despliegue en entornos con recursos limitados: con 3,3 GB de pesos, cabe en GPUs de consumo y en CPU mediante llama.cpp, lo que permite ejecutar clasificación estructurada en estaciones de trabajo sin aceleradores de datacenter.
- Evaluación comparativa de técnicas de cuantización: el repositorio incluye resultados de retención de precisión y métricas de calibración (Brier, NLL, ECE) que sirven como referencia para investigar cuantización mixta con KL medida por tensor.
- Prototipado de sistemas de decisión con requisitos de calibración: las métricas ECE publicadas (0,0278 y 0,0421) permiten estimar la fiabilidad de las probabilidades en aplicaciones donde la confianza de la decisión importa.

## Benchmarks y rendimiento

Los datos provienen de las divisiones privadas congeladas del autor (kev), con una sola semilla y sin intervalos de confianza.

| Suite | n (clean) | bf16 acc | Este modelo | Retención |
|---|---:|---:|---:|---:|
| decision-v7 | 1264 | 0,8861 | 0,8813 | 99,5% |
| transfer-v9 | 1046 | 0,8011 | 0,7859 | 98,1% |

| Suite | Brier | NLL | ECE |
|---|---:|---:|---:|
| decision-v7 | 0,1755 | 0,3382 | 0,0278 |
| transfer-v9 | 0,3061 | 0,6042 | 0,0421 |

El autor advierte que decision-v7 puede ser optimista porque tanto la imatrix como la asignación KL usaron registros de esa suite (128 registros de calibración y los primeros 32 para el KL por tensor). transfer-v9 no se usó para calibración. Estas cifras no son el Decision Index público ni los números de Typesafe.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,3 GB para los pesos del backbone, más el espacio del contexto y de la cabeza de clasificación en Python; el `lm_head` bf16 original (0,24 GB) debe cargarse por separado.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para el backbone y el contexto; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas, aunque el modelo no aprovecha las GPU de datacenter por su tamaño reducido.
- Cabe en GPU de consumo: sí, en modelos con 6 GB o más de VRAM, y también en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp para el backbone; la cabeza de clasificación conjunta requiere Python y el `lm_head` bf16 original. No se documenta soporte para vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño | decision-v7 acc (retención) | transfer-v9 acc (retención) | Licencia |
|---|---|---:|---|---|---|
| Cloudflare/clef-flash bf16 (referencia) | safetensors bf16 | 17,90 GB texto | 0,8861 (100%) | 0,8011 (100%) | Apache-2.0 |
| Este repo, v1.0 | GGUF mixto con KL medida | 3,300 GB | 0,8813 (99,5%) | 0,7859 (98,1%) | Apache-2.0 |
| Jakevin/clef-flash-ternary-mlx v2.0 (b31) | MLX packed mixed-bit GPTQ | 3,13 GB | 0,8766 (98,9%) | 0,7361 (91,9%) | Apache-2.0 |
| Jakevin/clef-flash-ternary-mlx v1.0 (T-cloq16) | MLX ternary + CLoQ | 3,13 GB | 0,8497 (95,9%) | 0,6788 (84,7%) | Apache-2.0 |
| bartowski/Cloudflare_clef-flash-GGUF Q2_K | GGUF estático Q2_K | 4,19 GB | no medido | no medido | Apache-2.0 |

Los tamaños excluyen la cabeza conjunta de 0,24 GB, que cada variante necesita por separado. Las builds MLX usan una calibración y un formato empaquetado distintos de este GGUF. Cada cifra es una sola ejecución con una semilla y sin intervalos de confianza. El KL(bf16‖modelo) solo se midió para las builds MLX; para este GGUF no se midió.

## Limitaciones y advertencias

- No es un release oficial de Cloudflare ni está respaldado por Cloudflare o el equipo de Qwen; es una cuantización no oficial publicada por un tercero.
- El archivo GGUF contiene solo el backbone de texto: llama.cpp por sí solo no produce decisiones Clef. La cabeza de esquema conjunta se ejecuta en Python sobre los estados ocultos finales y las filas de opciones provienen del `lm_head` bf16 original.
- El metadato `general.architecture` es `qwen35`, no `clef`, porque el grafo `clef` de llama.cpp no exporta `t_h_nextn`. El archivo es el modelo de texto Qwen3.5, no la arquitectura Clef completa.
- `general.name` aparece como `Snap Text` por el nombre del directorio de conversión, lo que puede confundir en herramientas que lean los metadatos.
- El repositorio se renombró desde `Jakevin/clef-flash-ternary-GGUF` el 2026-10-09; la URL antigua redirige y la etiqueta `v1.0` no cambió. No usa formato ternario (TQ1_0/TQ2_0).
- decision-v7 puede ser optimista porque la imatrix y la asignación KL usaron registros de esa suite; transfer-v9 no se usó para calibración.
- Los resultados son de una sola semilla y sin intervalos de confianza; no se ha probado la diferencia entre este GGUF y las builds MLX.
- El KL(bf16‖modelo) del modelo completo no se midió para este GGUF; el valor 0,009015 es una suma de KL por tensor contra una referencia Q8_0, no un KL del modelo.
- No hay información sobre sesgos, riesgo de alucinación, limitaciones de contexto o idioma, ni restricciones adicionales de licencia más allá de Apache-2.0.
- La etiqueta `conversational` del repositorio no está respaldada por una evaluación de generación conversacional en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jakevin/clef-flash-mixed-GGUF
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
- Cuantización MLX v2.0 (b31): https://huggingface.co/Jakevin/clef-flash-ternary-mlx
- Cuantización GGUF de bartowski: https://huggingface.co/bartowski/Cloudflare_clef-flash-GGUF
