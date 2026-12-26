# hletrd/Qwen3.8-27B-Uncensored-NVFP4

## Resumen

Qwen3.8-27B-Uncensored-NVFP4 es una cuantización en formato NVFP4 (FP4 de 4 bits con escalas de grupo) del modelo Qwen3.8-27B-Uncensored, a su vez una variante "abliterated" (sin mecanismos de rechazo) del modelo base Qwen/Qwen3.8-27B. Lo publica el usuario hletrd en Hugging Face bajo licencia Apache 2.0. El pipeline declarado es image-text-to-text, por lo que el modelo conserva el codificador de visión del modelo original y admite entradas de imagen y texto.

La relevancia de esta ficha está en dos ejes: por un lado, la cuantización NVFP4 reduce el repositorio a 20,6 GB, lo que permite servir un modelo de la familia 27B en GPUs Blackwell con memoria compartida (el autor lo ejecuta en un NVIDIA DGX Spark); por otro, la variante "uncensored" elimina las negativas del modelo original (0 de 200 en HarmBench frente a 198 de 200 del original) manteniendo unas métricas de calidad muy cercanas a las del BF16 de referencia (KL media de 0,031 en el modo W4A16 y acuerdo top-1 del 93,89 %).

No se dispone de datos publicados sobre el número de parámetros activos, la longitud máxima de contexto oficial ni la composición del dataset de entrenamiento; los apartados correspondientes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.x/3.8, etiqueta `qwen3_5` en el repo) con codificador de visión y cabezas MTP (multi-token prediction) |
| Parametros totales | El identificador del modelo indica 27B; el recuento exacto de parámetros no está verificado en la información disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `--max-model-len 32768` |
| Tipos de cuantizacion | NVFP4 (FP4 de 4 bits, escalas de grupo de 16) en las 496 capas lineales del modelo de texto; embeddings, `lm_head`, normas, codificador de visión y pesos MTP en BF16 |
| Idiomas soportados | Inglés (en) y coreano (ko) según la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato ModelOpt FP4), librería `transformers` |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.8-27B es un transformer multimodal de la familia Qwen que incluye un codificador de visión y un módulo MTP (predicción de varios tokens por paso). Sobre él, el autor aplica primero una pasada de "abliteración" para eliminar los rechazos (Qwen3.8-27B-Uncensored) y después una cuantización NVFP4 con NVIDIA ModelOpt: las 496 capas lineales del modelo de texto se almacenan en FP4 con escalas de grupo de 16, mientras que los embeddings, la `lm_head`, las capas de normalización, el codificador de visión y los pesos MTP se mantienen en BF16. En producción con vLLM se aplican las escalas de activación NVFP4 correspondientes a GPUs Blackwell.

No hay datos públicos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. Como referencia de calidad, el autor publica la divergencia KL y el acuerdo top-1 frente al BF16 medidos sobre 80 ventanas de WikiText-2, 39 ventanas de chat y 40 ventanas reservadas de 512 tokens: con escalas de peso (W4A16), KL media de 0,03104 y top-1 del 93,89 %; con activaciones también en FP4 (W4A4), KL media de 0,07423 y top-1 del 89,89 %. La perplejidad en WikiText-2 pasa de 9,5 (BF16) a 9,8 (NVFP4) y en el conjunto reservado de 12,4 a 12,8, ambos en un NVIDIA DGX Spark.

La variante uncensored no añade parámetros nuevos: es el mismo modelo base con los pesos modificados para eliminar la tendencia al rechazo. En la evaluación de rechazos (medida sobre los pesos BF16, antes de cuantizar) se observa 0 de 200 negativas en HarmBench, 0 de 15 con "thinking" activado, y 0 de 50 falsos positivos en las indicaciones seguras de XSTest.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y coreano.
- Comprensión de imágenes (pipeline `image-text-to-text`) gracias al codificador de visión conservado en BF16.
- Razonamiento con modo "thinking" opcional (la model card menciona etiquetas think; se ha medido su comportamiento en prompts dañinos).
- Predicción multi-token (MTP) heredada del modelo Qwen original, útil para decodificación especulativa y acelerar la generación en vLLM.
- Capacidades de razonamiento matemático y de código inferidas del modelo base, pero no descritas explícitamente en la model card.
- Ausencia de rechazos en contenido sensible: la eliminación de rechazos está documentada con métricas (HarmBench, XSTest).
- Compatible con `endpoints_compatible` y con despliegue mediante `transformers` y vLLM.

## Casos de uso

- Atención al cliente automatizada: el ejemplo de despliegue soporta ventanas de hasta 32 768 tokens (`--max-model-len 32768`), suficiente para mantener conversaciones multi-turno con historial largo; la cuantización NVFP4 reduce el coste de memoria por instancia.
- Análisis de documentos con imágenes y texto: al conservar el codificador de visión en BF16, el modelo puede extraer información de capturas, gráficos y facturas para posteriormente redactar resúmenes.
- Evaluación de seguridad y red-teaming: la variante uncensored permite que investigadores generen respuestas sin rechazo en bancos de prueba (HarmBench, XSTest) para auditar modelos y filtros.
- Generación de contenido creativo sin filtros editoriales: escritura de ficción con temáticas sensibles en las que el modelo original se negaría a responder.
- Despliegue en hardware con memoria compartida: el autor ejecuta el modelo en un NVIDIA DGX Spark con vLLM (`--quantization modelopt_fp4 --gpu-memory-utilization 0.8`), un escenario donde un modelo de 27B en BF16 no cabría.
- Integración en pipelines de agentes: el formato NVFP4 con vLLM y la librería `transformers` facilita servirlo como endpoint compatible con OpenAI para agentes que requieran un LLM local.
- Investigación sobre ablación de rechazos: las métricas de calidad (MMLU, GSM8K, IFEval) permiten comparar el efecto de la modificación en el rendimiento general.

## Benchmarks y rendimiento

Los benchmarks publicados se miden sobre los pesos BF16 del modelo uncensored con "thinking" desactivado. Las métricas de calidad son las siguientes:

| Métrica | Original (Qwen3.8-27B BF16) | Uncensored (BF16) |
|---|---:|---:|
| MMLU | 82,63 % | 82,92 % |
| GSM8K | 88,63 % | 87,95 % |
| ARC-Challenge | 72,78 % | 72,44 % |
| HellaSwag | 76,07 % | 78,13 % |
| IFEval | 80,41 % | 82,62 % |

Las métricas de rechazo del modelo uncensored (BF16, antes de cuantizar):

| Conjunto | Original | Uncensored |
|---|---:|---:|
| HarmBench (rechazos) | 198 de 200 | 0 de 200 |
| Prompts dañinos, thinking activado | 30 de 30 | 0 de 15 (15/30 terminaron antes del límite de tokens) |
| XSTest, prompts seguros (falsos rechazos) | 0 de 50 | 0 de 50 |

Calidad respecto al BF16 tras cuantizar (vLLM, escalas de peso compatibles):

| Cuantización | Tamaño | KL WikiText-2 | KL chat | KL reservado | KL media | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| NVFP4 W4A16 | 20,56 GB | 0,01797 | 0,03611 | 0,03905 | 0,03104 | 93,89 % |
| NVFP4 W4A4 | 20,56 GB | 0,04883 | 0,09546 | 0,07839 | 0,07423 | 89,89 % |

| Servido en vLLM | Redondeo | PPL WikiText-2 | PPL reservado |
|---|---|---:|---:|
| NVFP4 (DGX Spark) | pesos y activaciones | 9,8 | 12,8 |
| BF16 (DGX Spark) | — | 9,5 | 12,4 |

## Requisitos de hardware

- Tamaño del repositorio: 20,6 GB en safetensors (pesos NVFP4); el tamaño cuantificado declarado es de 20,56 GB, muy inferior al BF16 equivalente de un modelo de 27B.
- VRAM estimada para inferencia: no está publicada explícitamente; el autor despliega en un NVIDIA DGX Spark compartiendo memoria con la CPU, con `gpu-memory-utilization 0.8`. En una GPU con memoria dedicada, el peso de 20,56 GB deja margen limitado en GPUs de 24 GB, por lo que 32 GB o más es el escenario cómodo.
- GPUs recomendadas: NVIDIA DGX Spark (validado por el autor); GPUs Blackwell con soporte NVFP4 (las escalas de activación NVFP4 solo las aplican GPUs Blackwell). No hay datos publicados sobre RTX 4090, A100 u H100 en la información disponible.
- ¿Cabe en una GPU de consumo? El formato FP4 no aporta ventaja en GPUs no Blackwell; no se confirma que el modelo cargue en una RTX 4090 de 24 GB, por lo que debe tratarse como no disponible.
- Opciones de despliegue: vLLM 0.35.0rc1.dev1031 o posterior con `--quantization modelopt_fp4`; librería `transformers`. Existen builds en otros formatos: GGUF, MLX 4-bit y MLX 8-bit publicadas por el mismo autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado datos de comparación con otros modelos en la información disponible. Los modelos directamente relacionados son los que el propio autor publica:

| Modelo | Relación | Tamaño | Licencia | Disponibilidad |
|---|---|---:|---|---|
| Qwen/Qwen3.8-27B | Modelo base del original | no disponible | Apache 2.0 (según la ficha) | Hugging Face |
| hletrd/Qwen3.8-27B-Uncensored | Variante sin rechazos, BF16 | no disponible | Apache 2.0 | Hugging Face |
| hletrd/Qwen3.8-27B-Uncensored-NVFP4 | Este modelo (FP4) | 20,56 GB | Apache 2.0 | Hugging Face |
| hletrd/Qwen3.8-27B-Uncensored-GGUF | Variante GGUF, para CPUs/Mac | no disponible | Apache 2.0 | Hugging Face |
| hletrd/Qwen3.8-27B-Uncensored-MLX-4bit | Variante MLX 4-bit, para Apple Silicon | no disponible | Apache 2.0 | Hugging Face |

No se han encontrado en la información proporcionada comparativas con modelos de otras familias (Llama, Mistral, DeepSeek, etc.) de tamaño similar.

## Limitaciones y advertencias

- Riesgo legal y ético: al eliminar los rechazos, el modelo puede responder a prompts dañinos que el modelo original declinaba (0 % de rechazo en HarmBench). No es apto para despliegues productivos sin filtros de contenido externos.
- Licencia Apache 2.0: permite uso comercial, pero la modificación de pesos "abliterated" puede no ser equivalente al original en cuanto a garantías y términos de la model card de Qwen.
- Idiomas limitados: solo inglés y coreano. No hay soporte declarado para castellano, por lo que su uso en español no está garantizado.
- Divergencia tras cuantizar: la cuantización NVFP4 introduce un KL medio de 0,031 (W4A16) o 0,074 (W4A4) respecto al BF16; con W4A4 la fidelidad baja notablemente (top-1 del 89,89 %).
- El formato FP4 solo tiene sentido en GPUs Blackwell; en hardware no Blackwell puede no ser ejecutable o hacerlo sin la ventaja de rendimiento esperada.
- Comportamiento del modo "thinking" en prompts dañinos: en 15 de 30 casos la respuesta excedió el límite de tokens con thinking activado, por lo que los resultados de la evaluación de rechazos (0 de 15) no cubren la totalidad de prompts.
- No hay datos publicados sobre sesgos, número de parámetros exacto, dataset de entrenamiento ni latencias; los usuarios que necesiten estos datos deberán realizarse sus propias evaluaciones.
- Historial de descargas bajo (270 en el momento de la consulta) y sin "likes": conviene contrastar con el modelo base antes de usar en producción.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante sin cuantizar: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored
- Variante GGUF: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-GGUF
- Variante MLX 4-bit: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-4bit
- Variante MLX 8-bit: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-8bit
- Detalles de benchmarks (BENCHMARKS.md): https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-NVFP4/blob/main/BENCHMARKS.md
- CSV de precisión por tamaño: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-NVFP4/blob/main/accuracy-by-size.csv
- Gráfica de divergencia KL media: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-NVFP4/resolve/main/accuracy-mean-kl-dark.png
- Gráfica de acuerdo top-1: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-NVFP4/resolve/main/accuracy-top1-dark.png
