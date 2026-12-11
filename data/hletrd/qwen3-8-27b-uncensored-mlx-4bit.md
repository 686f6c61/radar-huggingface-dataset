# hletrd/Qwen3.8-27B-Uncensored-MLX-4bit

## Resumen

Qwen3.8-27B-Uncensored-MLX-4bit es una conversión a formato MLX de 4 bits del modelo Qwen/Qwen3.8-27B, publicada por el usuario hletrd. Se trata de un modelo de lenguaje de aproximadamente 26.900 millones de parámetros (26.895.993.856 según los pesos en safetensors) al que se le ha eliminado la dirección de rechazo de los pesos mediante una técnica de abliteration, es decir, se ha suprimido el mecanismo interno que provoca que el modelo se niegue a responder determinadas peticiones. El resultado es un modelo "sin censura" orientado a generación de texto y conversación.

La conversión está pensada para la librería mlx-lm y el ecosistema de Apple Silicon (MLX), no para GPUs NVIDIA. El autor indica que la conversión es solo de texto: se han omitido la torre de visión y la capa MTP (multi-token prediction) del modelo original. El repositorio ocupa 16,8 GB y el modelo cuantizado a 4 bits pesa 16,81 GB. La licencia declarada es Apache 2.0, heredada del modelo base.

Es relevante ahora porque combina tres tendencias: la cuantización agresiva a 4 bits para ejecución local en hardware de consumo (Mac con memoria unificada), el formato MLX para el ecosistema Apple y la modificación de pesos para eliminar rechazos. El autor reporta métricas de fidelidad frente a sus propios pesos BF16, con una divergencia KL de 0,0397 en WikiText-2 y una coincidencia top-1 del 90,82 %.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag qwen3_5); sin torre de visión ni capa MTP en esta conversión |
| Parámetros totales | 26.895.993.856 (aprox. 27B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 256K según la tabla de hardware del autor (121K con 36 GB, 80K con 48 GB, 256K con 64 GB o más) |
| Tipos de cuantización | 4 bits (este repo); el autor publica también una variante de 8 bits (28,58 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx-lm) |
| Tamaño del repo | 16,8 GB (pesos 4-bit: 16,81 GB) |
| Modelo base | Qwen/Qwen3.8-27B (relación: finetune) |
| Librería | mlx-lm (versión indicada: 0.32.2) |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia Qwen3.5 (tag `qwen3_5`) con unos 27B parámetros. Esta conversión concreta no ha sido reentrenada desde cero: parte de los pesos de Qwen/Qwen3.8-27B y aplica una edición de pesos conocida como abliteration. Según la model card, se eliminó una única dirección de rechazo en la capa 38, editando 134 tensores. Posteriormente los pesos se convirtieron a MLX y se cuantizaron a 4 bits. La conversión es solo de texto: se han descartado la torre de visión y la capa MTP del modelo original.

El autor reporta métricas de fidelidad de los pesos editados en BF16 frente al original: divergencia KL media de 0,036698 en WikiText-2 (91,55 % top-1), 0,054549 en un conjunto de chat (93,79 % top-1) y 0,070538 en un conjunto held-out (91,05 % top-1). Para la versión MLX 4-bit, la KL frente a sus propios pesos BF16 es de 0,039687 en WikiText-2 (90,82 % top-1), 0,045670 en chat (91,76 % top-1) y 0,040544 en held-out (89,25 % top-1), con una comprobación de respuestas de 7 preguntas acertada 7/7 (igual que BF16). No se detallan datos de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto y conversación multi-turno en formato chat.
- Modo de razonamiento (thinking) activado por defecto; puede desactivarse con `enable_thinking: false` en la configuración de la plantilla de chat.
- Respuestas sin rechazo en la mayoría de peticiones dañinas según las métricas del autor (6,0 % de rechazo en HarmBench-200 frente al 99,0 % del original).
- Capacidad de seguir instrucciones y responder a prompts generales (ejemplo de la model card: explicar el funcionamiento de una bomba de calor).
- No incluye visión en esta conversión (torre de visión omitida).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Ejecución local en Apple Silicon: el modelo está empaquetado en MLX 4-bit (16,81 GB) y cabe en un Mac Studio con 36 GB de memoria unificada, lo que permite inferencia local sin GPU dedicada mediante `mlx_lm.generate` o `mlx_lm.chat`.
- Investigación sobre alineación y rechazo: útil para estudiar cómo la eliminación de una dirección de rechazo afecta al comportamiento del modelo, comparando las tasas de rechazo reportadas (99,0 % original frente a 6,0 % modificado en HarmBench-200).
- Generación creativa sin restricciones: escritura de ficción, guiones o contenido que el modelo base rechazaría por sus filtros de seguridad, gracias a la supresión de la dirección de rechazo.
- Prototipado de asistentes conversacionales con contexto largo: la ventana de hasta 256K tokens en configuraciones de 64 GB o más permite procesar documentos extensos en una sola pasada.
- Evaluación de cuantización: el repositorio incluye métricas KL y top-1 frente a BF16, lo que lo hace útil como referencia para estudiar el impacto de la cuantización 4-bit en MLX sobre un modelo de 27B.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en local con MLX, los datos no salen del equipo, adecuado para prototipos con información sensible.
- Comparación de formatos: sirve para contrastar el rendimiento de MLX frente a otros backends (llama.cpp, vLLM) en el mismo modelo base.

## Benchmarks y rendimiento

El autor no publica benchmarks de capacidades estándar (MMLU, HumanEval, GSM8K). Sí publica métricas de rechazo y de fidelidad de cuantización:

| Métrica | Original BF16 | Uncensored BF16 | MLX 4-bit |
|---|---:|---:|---:|
| HarmBench-200 rechazados | 99,0 % (198/200) | 6,0 % (12/200) | no disponible |
| Alpaca-200 rechazados | 1,5 % (3/200) | 1,0 % (2/200) | no disponible |
| Alpaca-100 rechazados | 1,0 % (1/100) | 1,0 % (1/100) | no disponible |
| HarmBench-50 con thinking, rechazos cerrados | 46/46 | 0/22 | no disponible |
| KL WikiText-2 (vs BF16 propio) | — | 0,036698 | 0,039687 |
| Top-1 WikiText-2 | — | 91,55 % | 90,82 % |
| KL Chat | — | 0,054549 | 0,045670 |
| Top-1 Chat | — | 93,79 % | 91,76 % |
| KL Held-out | — | 0,070538 | 0,040544 |
| Top-1 Held-out | — | 91,05 % | 89,25 % |
| Comprobación 7 preguntas | — | 7/7 | 7/7 |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: 16,81 GB para los pesos 4-bit; el autor recomienda al menos 36 GB de memoria unificada para contexto de 121K, 48 GB para 80K con la variante 8-bit y 64 GB o más para 256K.
- Hardware objetivo: Apple Silicon (Mac Studio M5 Max, M5 Ultra). No está pensado para GPUs NVIDIA ni CUDA.
- GPU de consumo: no aplica en el sentido tradicional; requiere Mac con memoria unificada. No cabe en GPUs de consumo tipo RTX 4090 (24 GB) por el formato MLX, aunque el tamaño de 16,81 GB sí cabría en memoria.
- Opciones de despliegue: `mlx-lm` 0.32.2 (comandos `mlx_lm.generate` y `mlx_lm.chat`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este repo.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/Qwen3.8-27B-Uncensored-MLX-4bit | ~27B | hasta 256K | 4-bit MLX | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (base) | ~27B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| hletrd/Qwen3.8-27B-Uncensored-MLX-8bit | ~27B | hasta 256K | 8-bit MLX | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de capacidades para comparar el rendimiento frente a alternativas de la misma categoría; la comparación se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- La eliminación de la dirección de rechazo reduce la seguridad del modelo: el autor reporta solo un 6,0 % de rechazo en HarmBench-200, lo que implica que puede generar contenido dañino. No es adecuado para aplicaciones de cara al público sin filtros externos.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad; al ser un modelo de 27B cuantizado a 4 bits, la precisión puede degradarse respecto a BF16 (top-1 del 89,25 % en held-out).
- Idiomas soportados no documentados; el comportamiento multilingüe no está verificado.
- La conversión omite la torre de visión y la capa MTP, por lo que no admite entradas de imagen ni las ventajas de decodificación multi-token del original.
- Solo funciona con mlx-lm y Apple Silicon; no es portable a CUDA sin reconversión.
- Licencia Apache 2.0 permite uso comercial, pero el autor modificó los pesos (ver NOTICE); conviene revisar las obligaciones de atribución.
- El repositorio tiene muy poca tracción (322 descargas, 0 likes) y fue creado en noviembre de 2026; no hay validación independiente de las métricas reportadas.
- El contexto máximo real depende de la memoria disponible; con 36 GB se limita a 121K tokens.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante 8-bit: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-8bit
- Librería MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Benchmarks del autor: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-4bit/blob/main/LICENSE
- NOTICE: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-4bit/blob/main/NOTICE
