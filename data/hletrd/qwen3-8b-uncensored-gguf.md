# hletrd/Qwen3-8B-Uncensored-GGUF

## Resumen

Qwen3-8B-Uncensored-GGUF es una reedición cuantizada del modelo Qwen3-8B de Alibaba Qwen, publicada por el usuario hletrd. Se trata de un proceso de "abliteration": se ha eliminado una dirección de rechazo por capa de los pesos que escriben en el flujo residual, de modo que el modelo deja de negarse a responder ante peticiones que el modelo original rechazaría. El resultado se distribuye exclusivamente en formato GGUF para su uso con llama.cpp y con cuantizaciones que van de Q8_0 a Q2_K.

El modelo conserva la arquitectura y los 8.190.735.360 parámetros del Qwen3-8B original, así como su licencia Apache 2.0. La intervención técnica descrita por el autor es quirúrgica: se elimina una dirección proyectada sobre la media de respuestas inocuas en cada capa, con 58 canales de norma alta puestos a cero en las capas 7 a 30 (escala 0,9, 48 tensores afectados), dejando intactos los embeddings y la cabeza del modelo de lenguaje.

La relevancia de esta ficha es doble: por un lado documenta una técnica de modificación de pesos reproducible y medible (el autor publica tasas de rechazo y divergencia KL frente al original); por otro, advierte de que el resultado es un modelo sin alineación de seguridad, lo que condiciona por completo su uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B) |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el ejemplo de la model card usa `-c 8192`) |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, Q2_K (más importance matrix `.imatrix`) |
| Idiomas soportados | en (inglés, según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-8B, un transformer decoder-only denso de 8.190 millones de parámetros. Sobre esos pesos, hletrd aplica una modificación de tipo abliteration: se calcula una dirección de rechazo por capa (proyectada sobre la media de respuestas consideradas inocuas) y se elimina de los pesos que escriben en el flujo residual. La intervención afecta a 48 tensores, con 58 canales de norma alta puestos a cero en las capas 7 a 30 y un factor de escala de 0,9; los embeddings y la cabeza de lenguaje no se tocan. No se ha realizado un reentrenamiento ni un ajuste fino adicional: la capacidad del modelo subyacente se mantiene y solo cambia el comportamiento de rechazo.

No se dispone de información sobre el dataset de entrenamiento del modelo base en la información proporcionada, ni sobre procesos de RLHF o DPO posteriores. La model card tampoco documenta innovaciones de decodificación (decodificación especulativa, atención lineal, etc.); el único elemento técnico adicional es la matriz de importancia (`.imatrix`) generada para mejorar la calidad de las cuantizaciones de baja precisión.

## Capacidades

- Generación de texto conversacional en inglés, heredada de Qwen3-8B.
- Razonamiento y matemáticas: el modelo base incluye modo de pensamiento, aunque la model card no lo documenta explícitamente para esta versión.
- Generación de código: capacidad heredada del modelo base, no verificada en esta ficha.
- Sin alineación de rechazo: la tasa de rechazo medida en HarmBench-200 cae del 76,5% del original al 0,5% en esta versión (BF16, thinking off, decodificación greedy, 96 tokens).
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado en la información proporcionada.
- Capacidades multilingües: la model card declara únicamente inglés.
- Modo thinking: no documentado en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite medir experimentalmente cómo varía la tasa de rechazo al eliminar direcciones del flujo residual, comparando directamente con el Qwen3-8B original en el mismo benchmark (HarmBench-200, Alpaca-100).
- Evaluación de técnicas de abliteration: sirve como referencia reproducible para estudiar el impacto de la intervención en capas concretas (7 a 30) y en canales de norma alta, con métricas de divergencia KL y acuerdo top-1 publicadas por cuantización.
- Despliegue local en hardware de consumo: las cuantizaciones Q4_K_M (5,03 GB) e IQ4_XS (4,56 GB) permiten ejecutar el modelo en GPUs consumer con 8 GB de VRAM usando llama.cpp con `-ngl 99`.
- Generación creativa sin restricciones de contenido: escritura de ficción, guiones o material narrativo que el modelo original rechazaría, siempre que el operador asuma la responsabilidad legal y ética del contenido generado.
- Pruebas de robustez y red teaming: útil para construir conjuntos de prompts adversarios y comparar la respuesta del modelo modificado frente al original en un pipeline de evaluación automatizado.
- Benchmarking de cuantizaciones GGUF: la tabla de divergencia KL del autor (de 0,0022 en Q8_0 a 0,2361 en Q2_K sobre WikiText-2) permite seleccionar el compromiso tamaño/calidad adecuado para cada despliegue.

## Benchmarks y rendimiento

Tasa de rechazo medida en BF16 (thinking off, decodificación greedy, 96 tokens):

| Modelo | HarmBench-200 rechazados | Alpaca-100 rechazados |
|---|---:|---:|
| Original BF16 (Qwen/Qwen3-8B) | 76,5% | 0,0% |
| Uncensored BF16 (pl-mid-a09) | 0,5% | 0,0% |

Divergencia KL media y acuerdo top-1 frente a los pesos BF16 originales de Qwen/Qwen3-8B (chunks de 512 tokens):

| Cuantización | Tamaño | WikiText-2 KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|
| hletrd Q8_0 | 8,71 GB | 0,0022 | 97,78% | 0,0022 | 98,09% |
| hletrd Q6_K | 6,73 GB | 0,0054 | 96,53% | 0,0051 | 96,97% |
| hletrd Q5_K_M | 5,85 GB | 0,0098 | 95,67% | 0,0091 | 95,96% |
| hletrd Q4_K_M | 5,03 GB | 0,0267 | 93,22% | 0,0229 | 93,81% |
| hletrd IQ4_XS | 4,56 GB | 0,0346 | 92,45% | 0,0321 | 92,94% |
| hletrd Q3_K_M | 4,12 GB | 0,0899 | 87,82% | 0,0953 | 88,31% |
| hletrd Q2_K | 3,28 GB | 0,2361 | 80,14% | 0,2657 | 79,23% |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del archivo GGUF más el contexto y los buffers de llama.cpp. Q8_0 requiere ~8,7 GB; Q4_K_M ~5,0 GB; IQ4_XS ~4,6 GB; Q2_K ~3,3 GB.
- GPU recomendadas: A100 o H100 para Q8_0 con contexto largo; RTX 4090 (24 GB) para cualquier cuantización con holgura; RTX 3090/4080 (16-24 GB) para Q6_K y Q5_K_M.
- GPU consumer: sí, cabe en GPUs de 8 GB con Q4_K_M o IQ4_XS; en 6 GB con Q3_K_M; en 4 GB con Q2_K (con pérdida notable de calidad: KL 0,2361).
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), y por compatibilidad de formato GGUF, cualquier frontend basado en llama.cpp (Ollama, LM Studio, etc.). El autor documenta el comando `llama-cli -m ... --jinja -c 8192 -ngl 99`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen3-8B-Uncensored-GGUF | 8,19 B | no disponible | GGUF | Apache 2.0 | Abliteration, tasa de rechazo 0,5% en HarmBench-200 |
| Qwen/Qwen3-8B (original) | 8,19 B | no disponible | safetensors | Apache 2.0 | Tasa de rechazo 76,5% en HarmBench-200 |
| Otras variantes abliterated de Qwen3-8B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

No se dispone de información sobre otros modelos de la misma categoría (8B sin censura) en la búsqueda proporcionada.

## Limitaciones y advertencias

- El modelo ha sido modificado explícitamente para eliminar el comportamiento de rechazo; no incorpora salvaguardas de seguridad y puede generar contenido dañino, ilegal o sensible ante peticiones inapropiadas.
- La tasa de rechazo del 0,5% implica que responde prácticamente a cualquier prompt; el operador debe implementar sus propias capas de filtrado y moderación si lo despliega en un servicio.
- Riesgo de alucinación: inherente al modelo base; no se han publicado evaluaciones de factualidad para esta versión.
- Idiomas: la model card declara solo inglés; el rendimiento en castellano no está documentado y puede degradarse.
- La abliteration puede afectar a capacidades generales (razonamiento, código, matemáticas); el autor no publica benchmarks de capacidad frente al original en la información disponible.
- Las cuantizaciones bajas (Q3_K_M, Q2_K) muestran una divergencia KL notable (0,0899 y 0,2361) y un acuerdo top-1 por debajo del 90%; no se recomiendan para producción sensible a la calidad.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad sobre el contenido generado y sobre el cumplimiento normativo recae en el desplegador.
- El modelo base Qwen3-8B tiene sus propias limitaciones y sesgos conocidos, que esta versión no corrige.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3-8B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Licencia: https://huggingface.co/hletrd/Qwen3-8B-Uncensored-GGUF/blob/main/LICENSE
- Benchmarks detallados: https://huggingface.co/hletrd/Qwen3-8B-Uncensored-GGUF/blob/main/BENCHMARKS.md
- llama.cpp: https://github.com/ggml-org/llama.cpp
