# MairuFrost/Qwen4-35B-A3B-Heretic-v3-GSQ-RCO-IQ3XXS-RTN-int4

## Resumen

Qwen4-35B-A3B-Heretic-v3-GSQ-RCO-IQ3XXS-RTN-int4 es una conversión de formato publicada por MairuFrost que transforma el checkpoint GGUF GSQ-RCO IQ3_XXS de la variante "Heretic v3" (abliterada) de Qwen4-35B-A3B en un checkpoint safetensors cuantizado a int4 mediante round-to-nearest (RTN) con grupo de 128 y disposición GPTQ. No es un modelo nuevo ni un reentrenamiento: los pesos provienen del GGUF original y la conversión existe porque el cargador GGUF del fork de vLLM utilizado (1Cat vLLM) rechaza la disposición de retícula GSQ, de modo que esta build permite ejecutar los mismos pesos en la ruta vLLM.

El modelo subyacente es un MoE de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos, 40 capas más un bloque MTP (nextn), 256 expertos enrutados por capa y una ventana de contexto nativa de 1.048.576 tokens. Es un modelo solo de texto: la configuración fija `language_model_only: true` y el checkpoint no incluye torre de visión. La licencia es Apache 2.0 y los idiomas declarados son inglés y japonés.

Su relevancia práctica reside en que habilita inferencia de largo contexto (verificado con recuperación tipo "needle" a 437.628 tokens) sobre hardware antiguo como dos Tesla V100 de 16 GB en paralelo tensorial, con la tabla de embeddings PLE en FP8 servida desde disco en lugar de residente en VRAM.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), 40 capas + bloque MTP (nextn), 256 expertos enrutados por capa |
| Parámetros totales | 35B (según model card; recuento de parámetros del repo sin verificar) |
| Parámetros activos | ~3B |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantización | int4 RTN (grupo 128, simétrico, escalas max-abs por grupo, layout GPTQ/auto_gptq); PLE en FP8 E4M3; tensores `fc_embedding` y `fc_hidden` del bloque MTP en BF16 |
| Idiomas soportados | en, ja |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (95.812 tensores, 40.651.885.594 bytes / 37,86 GiB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos (MoE) con 35B parámetros totales y ~3B activos, 40 capas más un bloque MTP (multi-token prediction, nextn) y 256 expertos enrutados por capa. El checkpoint incluye una tabla de embeddings per-layer (PLE) en FP8 E4M3 de 20,48 GB, dividida en 128 shards (160.003.584 filas en total), que los cargadores pueden servir desde disco en vez de mantener en VRAM. El tronco del modelo ocupa aproximadamente 19-20 GB del total de 37,86 GiB.

No se dispone de datos sobre el entrenamiento del modelo base Qwen4-35B-A3B (número de tokens, composición del dataset, uso de RLHF/DPO) en la información proporcionada. La variante "Heretic v3" es una abliteración realizada por OS-Software sobre el modelo base, y la cuantización GSQ-RCO (asignación de bits por tensor) es trabajo de ISTA-DASLab. La conversión de MairuFrost consistió en: dequantizar el GGUF con gguf-py (exacto respecto a los valores codificados), recuantizar a int4 con RTN, convertir la tabla PLE de IQ4_NL a FP8 E4M3, mantener el bloque MTP en BF16 y resolver diferencias de nomenclatura GGUF/HF mediante coincidencia de valores contra un checkpoint de referencia (incluyendo de-interleaving de cabezas GDN, offset de almacenamiento RMSNorm (1 + w) y convención de signo de `ssm_a`). La verificación reporta correlación 0,987-0,995 en tensores cuantizados muestreados frente a la fuente, con control de filas barajadas en 0,005.

## Capacidades

- Generación de texto en inglés y japonés.
- Razonamiento y respuesta a preguntas factuales (48/48 en el conjunto de prueba factual del autor, temperatura 0).
- Recuperación de información en contexto muy largo: 5 de 5 códigos plantados recuperados en orden con prompts de 126.513 y 437.628 tokens.
- Capacidad de predicción multi-token mediante el bloque MTP (nextn).
- No incluye visión: el checkpoint es solo texto (`language_model_only: true`, sin torre de visión).
- No se documenta en la información disponible soporte de tool calling, function calling, modo agente ni modo "thinking".

## Casos de uso

- Análisis de documentos extensos: con 1.048.576 tokens de contexto nativo y recuperación verificada a 437.628 tokens, el modelo puede procesar libros completos, expedientes o bases de código extensas en una sola pasada sin troceado.
- Búsqueda y extracción sobre corpus largos: la recuperación tipo "needle" 5/5 en orden a >400K tokens lo hace adecuado para localizar datos concretos dentro de repositorios documentales.
- Despliegue en hardware legacy: al caber en 9,1 GiB de pesos por worker con TP2, puede servirse en dos Tesla V100 de 16 GB, lo que permite reutilizar GPUs de datacenter antiguas para inferencia de un MoE de 35B.
- Atención al cliente o asistentes multi-turno en inglés y japonés: el modelo cubre ambos idiomas declarados y mantiene contexto largo para conversaciones con historial extenso.
- Generación de texto sin filtros de contenido: al ser una build abliterada ("Heretic v3"), se orienta a aplicaciones donde se requiere menor rechazo de peticiones, como investigación de seguridad o generación creativa sin restricciones.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir el impacto de la doble cuantización (GGUF IQ3_XXS a int4 RTN) frente al GGUF original, con divergencia KL de ~0,50 en inglés y ~0,48 en japonés.
- Inferencia con vLLM: al estar en safetensors con declaración `auto_round:auto_gptq`, se integra en cargadores compatibles con vLLM que no aceptan el layout GSQ de GGUF.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre el checkpoint convertido, servido con 1Cat-vLLM 1.6.1 (fork SM70) con códec KV NVFP4, en dos Tesla V100 de 16 GB a 100 W, tensor parallel 2:

| Prueba | Resultado |
|---|---|
| Pesos por worker (TP2) | 9,1 GiB |
| Pool de KV cache en arranque de prueba (longitud máx. 500.000) | 1.056.818 tokens |
| Recuperación needle, 5 códigos, prompt de 126.513 tokens | 5 de 5, en orden |
| Recuperación needle, 5 códigos, prompt de 437.628 tokens | 5 de 5, en orden |
| Velocidad, 1 usuario concurrente | 29,5 tok/s por usuario |
| Velocidad, 4 usuarios concurrentes | 23,0 tok/s por usuario |
| Velocidad, 8 usuarios concurrentes | 16,7 tok/s por usuario |
| Conjunto factual, 48 preguntas, temperatura 0 | 48/48 (igual que el GGUF original) |
| Divergencia KL vs GGUF original, inglés | ~0,50 |
| Divergencia KL vs GGUF original, japonés | ~0,48 |
| MMLU, conjunto completo de 14.042 preguntas | 78,63% (0-shot, argmax de token de letra) |

Referencia comparativa del autor: MMLU de la ficha de origen (Heretic v3) es 81,51%, medido con loglikelihood; la diferencia se atribuye al método de evaluación y a la cuantización. Como referencia de contexto, llama.cpp con el GGUF original obtuvo needle 5/5 en orden a 129.580 tokens.

## Requisitos de hardware

- VRAM estimada: 9,1 GiB de pesos por worker con tensor parallel 2 en el despliegue medido; el tronco completo ronda 19-20 GB y la tabla PLE (20,48 GB) puede servirse desde disco.
- GPU recomendadas: el autor midió sobre dos Tesla V100 de 16 GB (SM70) con TP2; no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: no hay datos publicados en la información disponible sobre ejecución en GPUs consumer; el despliegue verificado requiere dos V100 de 16 GB.
- Opciones de despliegue: 1Cat-vLLM 1.6.1 (fork SM70) con códec KV NVFP4; el GGUF original funciona en motores de la familia llama.cpp; el formato safetensors con declaración `auto_round:auto_gptq` apunta a cargadores tipo vLLM.
- Latencia y throughput: 29,5 tok/s por usuario con 1 usuario concurrente, 23,0 tok/s con 4 y 16,7 tok/s con 8 (prompts de 353 tokens de entrada, 512 de salida, temperatura 0).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Este checkpoint (Qwen4-35B-A3B Heretic v3 int4 RTN) | 35B totales / ~3B activos | 1.048.576 | 78,63% (0-shot argmax) | Apache 2.0 | safetensors int4 | Hugging Face (MairuFrost) |
| Qwen4-35B-A3B Heretic v3 GGUF (OS-Software) | 35B totales / ~3B activos | 1.048.576 | 81,51% (loglikelihood, según ficha de origen) | Apache 2.0 | GGUF GSQ-RCO IQ3_XXS | Hugging Face (OS-Software) |
| Qwen4-35B-A3B (Qwen, base) | 35B totales / ~3B activos | 1.048.576 | no disponible | Apache 2.0 | safetensors | Hugging Face (Qwen) |

## Limitaciones y advertencias

- Es una conversión de formato con doble cuantización: el GGUF IQ3_XXS se dequantizó y recuantizó a int4 RTN, lo que introduce ruido de doble cuantización (correlación 0,987-0,995 frente a la fuente) y un desplazamiento distribucional medido en KL ~0,50 (inglés) y ~0,48 (japonés).
- El MMLU medido (78,63%) es inferior al de la ficha de origen (81,51%), aunque el autor atribuye la diferencia al método de evaluación (0-shot argmax frente a loglikelihood) además de a la cuantización.
- Es un modelo solo de texto: no hay torre de visión pese a que la etiqueta del repo incluya `image-text-to-text`.
- La variante "Heretic v3" es una abliteración que reduce los rechazos del modelo; esto implica menor alineación de seguridad y mayor riesgo de generar contenido inapropiado en producción.
- Idiomas limitados a inglés y japonés según la ficha; no se declara soporte de español.
- El recuento de parámetros del repo está sin verificar según la propia plataforma; los datos de arquitectura provienen de la model card del autor.
- El despliegue verificado depende de un fork específico de vLLM (1Cat-vLLM 1.6.1, SM70) y de un códec KV NVFP4; la compatibilidad con vLLM estándar no está confirmada en la información disponible.
- Riesgo de alucinación: no se publican evaluaciones específicas de veracidad o calibración más allá del conjunto factual de 48 preguntas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base abliterado puede requerir revisión legal y de política de contenido según el caso de uso.

## Enlaces

- Hugging Face: https://huggingface.co/MairuFrost/Qwen4-35B-A3B-Heretic-v3-GSQ-RCO-IQ3XXS-RTN-int4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Heretic v3 (OS-Software): https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF
