# gostar77/spark-x2.6-4b-radiance

## Resumen

Spark X2.6 4B Radiance es una colección de contenedores cuantizados en formato `.rad` del modelo base XHToken/Spark-X2.6-4B, publicada por el usuario gostar77 para el runtime Radiance. No se trata de un modelo nuevo, sino de conversiones optimizadas del checkpoint original (arquitectura `Spark2_5ForCausalLM`, 36 capas, dimensión oculta 2560, 4 cabezas KV y vocabulario de 131.072 entradas) destinadas a reducir el espacio en disco y el coste de inferencia manteniendo una paridad numérica muy alta con la referencia BF16.

La relevancia de esta publicación es doble. Por un lado, ofrece una alternativa práctica a la cuantización FP8 del autor original mediante un esquema propio denominado IQ8R, basado en una rejilla int8 rotada con transformada FWHT de 128 puntos y calibración GPTQ. Por otro, documenta de forma inusualmente rigurosa las métricas de divergencia (KL, acuerdo top-1, ratio de perplejidad) frente al contenedor BF16, algo poco habitual en publicaciones de cuantizaciones comunitarias.

El modelo base tiene un límite de posiciones de 1.048.576, aunque los ejemplos de despliegue del autor usan ventanas de 8192 tokens. La licencia es "other", lo que obliga a revisar los términos del modelo original antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`Spark2_5ForCausalLM`), 36 capas, hidden 2560, 4 cabezas KV |
| Parametros totales | 4B (aproximado, según nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Límite de 1.048.576 posiciones en el modelo base; despliegue de referencia con 8192 |
| Tipos de cuantizacion | BF16 (trunk BF16, normas FP32); IQ8R (int8 rotado FWHT-128 con GPTQ); IQ8R con cabeza de salida BF16; IQ8R con 12 primeras capas en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Other |
| Formato de pesos | `.rad` (runtime Radiance); requiere Radiance 1.17.0 o superior |
| Vocabulario | 131.072 entradas |
| Tamano de los contenedores | BF16: 8,29 GiB; IQ8R: 4,52 GiB; IQ8R con cabeza BF16: 4,83 GiB; IQ8R keep12: 5,67 GiB |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only con 36 capas, dimensión oculta de 2560 y 4 cabezas KV, lo que sugiere una configuración de atención agrupada (GQA) con compartición de claves y valores. El vocabulario de 131.072 entradas y el límite de 1.048.576 posiciones apuntan a un modelo diseñado para contextos largos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

La aportación técnica de esta publicación no está en el entrenamiento, sino en la cuantización. El esquema IQ8R aplica una rotación FWHT de 128 puntos antes de cuantizar a int8 seis proyecciones por capa, y calcula los parámetros de GPTQ con un corpus de calibración diverso compuesto por 216 ficheros `RADGRAM2` acumulados a partir de 65.660 tokens. La variante con cabeza de salida BF16 mantiene la cabeza atada (tied output head) en precisión completa, mientras que la variante keep12 retiene las capas 0 a 11 en BF16. El particionado tensorial (TP) admite 1, 2, 4 y 8, pero rechaza TP 3 porque los fragmentos IQ8R deben alinearse con grupos de escala completos de 128 columnas. El modo de razonamiento está activado por defecto y se entrega como `reasoning_content` junto a `content`; se desactiva mediante `{"chat_template_kwargs": {"enable_thinking": false}}`.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de plantilla de chat.
- Modo de razonamiento (thinking) activado por defecto, con etiquetas think separadas del contenido final.
- Llamada a herramientas (tool calling) con argumentos tipados y round-trip de resultados de herramientas.
- Razonamiento multi-paso orientado a agentes, según los casos de evaluación empleados por el autor (chat, matemáticas, código y tool calls).
- Generación de código y matemáticas, incluida en el conjunto de evaluación de paridad.
- Contexto largo: el modelo base admite hasta 1.048.576 posiciones, aunque el despliegue documentado usa 8192.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente conversacional con contexto largo: el modelo puede mantener conversaciones multi-turno con ventanas de hasta 8192 tokens en el despliegue de referencia, y el modelo base declara un límite de 1.048.576 posiciones, adecuado para documentos extensos o historiales largos.
- Agentes con tool calling: la conservación de argumentos tipados y el round-trip de resultados permite integrar el modelo en pipelines de agentes que consultan APIs, bases de datos o servicios externos.
- Generación de código en producción: el contenedor IQ8R reduce el peso a 4,52 GiB, lo que facilita su despliegue en entornos con VRAM limitada manteniendo un acuerdo top-1 del 98,684% con la referencia BF16.
- Razonamiento matemático asistido: el modo thinking permite obtener trazas de razonamiento separadas del resultado final, útiles para auditoría o para pipelines que necesitan verificar el proceso.
- Despliegue en hardware de consumo: las variantes IQ8R caben en GPUs consumer con 8-12 GB de VRAM, lo que permite ejecutar un modelo de 4B con contexto de 8192 tokens en estaciones de trabajo locales.
- Evaluación de cuantizaciones: la publicación incluye métricas de divergencia (KL, acuerdo top-1, ratio de perplejidad) y gramáticas de calibración publicadas aparte, lo que la convierte en un banco de pruebas para comparar esquemas de cuantización sobre el mismo checkpoint.
- Servicio con paralelismo tensorial: el soporte de TP 1, 2, 4 y 8 permite escalar la inferencia en nodos multi-GPU alineados con grupos de escala de 128 columnas.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks de tarea (MMLU, GSM8K, HumanEval). En su lugar, reporta métricas de paridad frente al contenedor BF16 sobre un conjunto de evaluación independiente de 32 documentos disjuntos (31.391 posiciones puntuadas; chat, matemáticas, código y tool calls; decodificación greedy; estimación KL top-128 más cola):

| Variante | Acuerdo top-1 | KL medio | KL mediana | KL p99 | KL p99.9 | KL máximo | Ratio de perplejidad vs BF16 |
|---|---:|---:|---:|---:|---:|---:|---:|
| IQ8R, cabeza cuantizada | 98,684% | 0,003738 | 6,55e-5 | 0,04956 | 0,33897 | 13,7988 | 1,00392 |
| IQ8R, cabeza BF16 | 98,751% | 0,003178 | 6,30e-5 | 0,02942 | 0,30051 | 14,4245 | 1,00331 |
| IQ8R keep12 | 99,114% | 0,000667 | 3,45e-5 | 0,00899 | 0,03323 | 0,9031 | 1,00204 |

Rendimiento medido en una R9700 (gfx1201) para IQ8R completo: prefill de 11,8k / 11,8k / 11,3k tok/s con prompts de 1,1k / 4,4k / 9,9k tokens; decodificación de 93,7 tok/s desde prompt corto y 88,9 tok/s con contexto de 4,4k tokens. La variante keep12 cuesta aproximadamente un 12% de prefill y un 17% de decodificación. La variante con cabeza BF16 no ha sido medida en throughput.

## Requisitos de hardware

- VRAM estimada: BF16 requiere al menos 8,29 GiB solo para pesos, más caché KV y activaciones; IQ8R completo parte de 4,52 GiB, la variante con cabeza BF16 de 4,83 GiB y keep12 de 5,67 GiB.
- GPU recomendadas: el autor ha medido en una Radeon R9700 (gfx1201). Para BF16 se recomienda A100, H100 o GPUs consumer de 16 GB o más; para IQ8R, GPUs de 8-12 GB son suficientes para pesos, con margen adicional para contexto.
- GPU consumer: sí, las variantes IQ8R caben en tarjetas de 8 GB o más, siempre que se ajuste la ventana de contexto y el tamaño de lote.
- Opciones de despliegue: exclusivamente el runtime Radiance 1.17.0 o superior, con los kernels `libr4d`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.rad` es específico.
- Latencia y throughput: prefill de hasta 11,8k tok/s y decodificación de 88,9-93,7 tok/s en R9700 con IQ8R completo; keep12 reduce aproximadamente un 12% el prefill y un 17% la decodificación.
- Paralelismo tensorial: TP 1, 2, 4 y 8; TP 3 rechazado por desalineación del shard FFN-down con los grupos de escala de 128 columnas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spark X2.6 4B Radiance (esta ficha) | 4B | 1.048.576 (base); 8192 en despliegue de referencia | BF16, IQ8R, IQ8R cabeza BF16, IQ8R keep12 | Other | Hugging Face, runtime Radiance |
| XHToken/Spark-X2.6-4B (original) | 4B | 1.048.576 | BF16, FP8 (checkpoint del autor) | No disponible | Hugging Face |
| Alternativas de 4B con contexto largo | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de tarea ni de modelos comparables de la misma categoría en la información proporcionada, por lo que la comparación se limita al modelo base y sus variantes de cuantización.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks de tarea (MMLU, GSM8K, HumanEval); las métricas reportadas son de paridad numérica frente al BF16, no de calidad absoluta.
- Persisten outliers severos de KL en las variantes IQ8R completo y con cabeza BF16 (máximo 13,7988 y 14,4245 respectivamente); la variante keep12 reduce el máximo observado a 0,9031.
- La variante con cabeza BF16 no ha sido evaluada en throughput, por lo que se desconoce su coste real de inferencia.
- El formato `.rad` solo es compatible con el runtime Radiance 1.17.0 o superior; no hay soporte documentado para otras herramientas de inferencia.
- El particionado tensorial TP 3 no está soportado para el shard FFN-down.
- La licencia "other" exige revisar los términos del modelo base XHToken/Spark-X2.6-4B antes de cualquier uso comercial; no se especifican restricciones concretas en la información disponible.
- No se dispone de información sobre sesgos, idiomas soportados ni calidad multilingüe.
- El modo thinking está activado por defecto y debe desactivarse explícitamente si no se desea la traza de razonamiento.
- Riesgo de alucinación: no cuantificado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gostar77/spark-x2.6-4b-radiance
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Dataset de calibración: https://huggingface.co/datasets/gostar77/spark-x2.6-4b-iq8r-calibration
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Pull request de soporte BF16/IQ8R: https://codeberg.org/StillDeadcode/radiance/pulls/359
- Pull request adicional: https://codeberg.org/StillDeadcode/radiance/pulls/362
- Pull request adicional: https://codeberg.org/StillDeadcode/radiance/pulls/363
