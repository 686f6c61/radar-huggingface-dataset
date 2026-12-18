# eniga/deepseek-v4.1-flash-1214-iq2r-dyn

## Resumen

DeepSeek-V4.1-Flash-1214 IQ2R dynamic es una cuantización de terceros del modelo DeepSeek-V4.1-Flash-1214, publicada por el usuario eniga. Se trata de un contenedor nativo del servidor de inferencia Radiance para GPU AMD, en el que todos los expertos enrutados del modelo MoE se han comprimido a códigos trellis IQR de 2 bits calibrados con GPTQ, mientras que el tronco (atención, expertos compartidos y proyecciones Engram) permanece en la precisión original del lanzamiento. El objetivo es reducir el peso de 482 GiB del repack exacto a 362,9 GB para que quepa en dos tarjetas de 32 GB más memoria de host.

El modelo base es un transformer MoE con 40 capas de tronco, 3 capas de drafter DSpark, 384 expertos enrutados (6 activos por token) más un experto compartido, tamaño oculto de 5120, tabla n-gram Engram y torre de visión. El contexto original es de 1.048.576 tokens, aunque esta cuantización sirve 131.072. Es relevante porque demuestra una vía práctica de servir un MoE de gran escala en hardware AMD de consumo profesional, a costa de una pérdida medible de calidad en código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 40 capas de tronco, 3 capas drafter DSpark, 384 expertos enrutados (6 activos por token), 1 experto compartido, tabla n-gram Engram y torre de visión |
| Parametros totales | no disponible |
| Parametros activos | 6 expertos enrutados + 1 compartido por token (cifra total no disponible) |
| Longitud de contexto | 1.048.576 tokens en el lanzamiento; 131.072 servidos en esta cuantización |
| Tipos de cuantizacion | Expertos enrutados: IQR-V4 trellis 2 bits (`u2`, `tcq=15`, ganancia 1.04, codebook `mad`) tras rotación Walsh-Hadamard de 128 puntos; tronco en bf16/f32; tabla Engram en FP8 |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | Contenedor Radiance (`.rad`); no compatible con safetensors, GGUF ni llama.cpp |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE de DeepSeek con 40 capas de tronco y 3 capas de drafter DSpark para decodificación especulativa por bloques (5 tokens). Cada capa de tronco contiene 384 expertos enrutados, de los que se activan 6 por token, más un experto compartido. El tamaño oculto es 5120. El modelo incorpora una tabla n-gram Engram y una torre de visión, y su pipeline declarado es image-text-to-text.

La cuantización se realizó con GPTQ usando Hessianas grabadas sobre el propio modelo: Hessianas descendentes por experto y Hessianas gate_up agrupadas, con 7.511 expertos raramente enrutados cayendo a la Hessiana de capa. La calibración usó una mezcla de 876.528 tokens de chat, código, GSM8K-train, tool-calling y documentos largos, separada de todos los conjuntos de evaluación. Las Hessianas se registraron a través de los expertos MXFP4 originales servidos de forma exacta. Los expertos del drafter usan los mismos códigos u2 pero con redondeo al más cercano, sin Hessianas. El tronco conserva la atención, el experto compartido y las proyecciones Engram en FP8 ensanchadas a bf16 de forma exacta; normas, router y mezcladores de hiperconexión quedan en f32.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento con modo thinking activado por defecto (se desactiva con `chat_template_kwargs: {"enable_thinking": false}`).
- Generación de código: HumanEval+ pass@1 de 148/164 (90,2 %) en modo greedy sin thinking.
- Tool calling y function calling verificados por el autor, con thinking activado y desactivado.
- Recuperación de contexto largo: needle in a haystack de 3/3 con prompt de 62k tokens.
- Decodificación especulativa DSpark por bloques de 5 tokens.
- Torre de visión presente en la arquitectura, pero la entrada de imagen no ha sido probada en este archivo según el autor.

## Casos de uso

- Servicio de chat multi-turno en inglés o chino: el modelo soporta 131.072 tokens de contexto servido, suficiente para conversaciones largas con historial extenso y documentos adjuntos de texto.
- Asistente de programación con tool calling: la puntuación de HumanEval+ del 90,2 % y el soporte verificado de function calling permiten integrarlo en pipelines de generación de código con llamadas a herramientas.
- Procesamiento de documentos largos: la ventana de 131k tokens y el resultado 3/3 en needle in a haystack lo hacen apto para resumen y extracción sobre contratos, informes o bases de código extensas.
- Razonamiento multi-paso con modo thinking: útil en tareas de análisis que requieren cadena de razonamiento explícita, activable o desactivable por petición.
- Despliegue en hardware AMD de gama profesional: con dos Radeon AI PRO R9700 de 32 GB se obtienen 45 t/s de decode agregado, lo que permite servir a varios usuarios concurrentes (hasta 8 secuencias) en entornos sin GPU NVIDIA.
- Evaluación e investigación de cuantización extrema: el archivo incluye métricas KL frente al repack exacto (0,0595 de media en una vista de 3 capas), lo que lo convierte en una referencia para estudiar el impacto de expertos a 2 bits.
- Prototipado de agentes con contexto largo: la combinación de tool calling, thinking y 131k de contexto permite construir agentes que encadenan llamadas a herramientas sobre documentos extensos.

## Benchmarks y rendimiento

| Metrica | Este archivo | Repack exacto (MXFP4, 482 GiB) |
|---|---:|---:|
| HumanEval+ pass@1, greedy, thinking off | 148/164 (90,2 %) | 154/164 (93,9 %) |
| Needle in a haystack, prompt 62k, 3 agujas | 3/3 | no disponible |

Divergencia KL frente al repack exacto, medida en una vista de 3 capas (corpus held-out, teacher-forced, vocabulario completo):

| Expertos en las 3 capas | KL media | Acuerdo top-1 |
|---|---:|---:|
| u4 IQR | 0,0245 | 86,9 % |
| u2 IQR, calibración completa (esta receta) | 0,0595 | 78,2 % |
| u2 IQR, calibración de 66k tokens | 0,0903 | 74,2 % |

Rendimiento medido en 2x AMD Radeon AI PRO R9700 (gfx1201, 32 GB cada una, PCIe 5.0 x8, sin peer-to-peer), límite de 210 W, Intel Core Ultra 7 270K Plus, 128 GB DDR5, Radiance 2.10.1 con PR #1383, TP2, KV cache fp8, especulación DSpark de 5 tokens, suite por defecto de BetterBench con 8 secuencias:

| Peticiones concurrentes | Decode agregado (t/s) | Decode por petición, mediana (t/s) | TTFT p50 |
|---:|---:|---:|---:|
| 1 | 39,1 | 44,5 | 806 ms |
| 2 | 42,5 | 24,5 | 958 ms |
| 4 | 44,6 | 12,9 | 1.135 ms |
| 8 | 41,3 | 6,3 | 1.995 ms |

Decode combinado de 45,0 t/s. Prefill de 680 t/s a 1,5k tokens, subiendo a 960 t/s a 47k tokens. El repack exacto no cabe en esta memoria y transmite expertos desde disco a 3,8 t/s.

## Requisitos de hardware

- VRAM: dos tarjetas de 32 GB (configuración probada con `gpu-memory-mib: 31232` por GPU).
- RAM de host: aproximadamente 100 GiB libres para el pool fijado en memoria (`host-pool-mib: 102400` total entre ambas tarjetas).
- GPU recomendadas: 2x AMD Radeon AI PRO R9700 (gfx1201). El servidor Radiance es exclusivo para GPU AMD; no hay soporte para NVIDIA en este formato.
- No cabe en GPU de consumo convencional: el contenedor pesa 362,9 GB y requiere el reparto entre VRAM y RAM de host descrito.
- Despliegue: exclusivamente Radiance (servidor de inferencia para AMD). No carga en transformers, vLLM ni llama.cpp. Requiere la rama `ds41-2101` de eniga/radiance o una versión posterior que incluya el PR #1383.
- Almacenamiento: el archivo `.rad` ocupa 362,9 GB; la tabla Engram se lee de disco (`ngram-placement: disk`).
- Latencia y throughput: 45,0 t/s de decode agregado y TTFT p50 de 806 ms con una petición; prefill de 680 a 960 t/s según longitud.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval+ pass@1 | Licencia | Formato / disponibilidad |
|---|---|---|---|---:|---|
| Este archivo (IQ2R dynamic) | MoE 384 expertos, 6 activos; total no disponible | 131.072 servido (1.048.576 original) | 90,2 % | MIT | Radiance `.rad`, 362,9 GB |
| Repack exacto MXFP4 de DeepSeek-V4.1-Flash-1214 | mismos que el base | 1.048.576 | 93,9 % | MIT | MXFP4, 482 GiB; no cabe en 2x32 GB |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (original) | mismos que el base | 1.048.576 | no disponible | MIT | Pesos originales del lanzamiento |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Los expertos a 2 bits implican una pérdida de calidad medible: 4 puntos porcentuales menos en HumanEval+ frente al repack exacto y un acuerdo top-1 del 78,2 % en la vista de 3 capas.
- Las cifras KL de 3 capas no representan la divergencia del modelo completo de 43 capas.
- La entrada de imagen no ha sido probada en este archivo, pese a que el pipeline declarado es image-text-to-text y la torre de visión está presente.
- No funciona en Radiance 2.10.1 estándar: rechaza el archivo por los códigos E4M3 declarados para el brazo enrutado. Es obligatorio compilar desde la rama `ds41-2101` o usar una versión con el PR #1383.
- No es compatible con transformers, vLLM, llama.cpp ni Ollama; el ecosistema de despliegue queda restringido a Radiance sobre GPU AMD.
- Requiere aproximadamente 100 GiB de RAM de host libre además de las dos GPU de 32 GB.
- El modo thinking está activado por defecto; en producción conviene desactivarlo explícitamente si no se necesita para reducir latencia y consumo de tokens.
- Idiomas limitados a inglés y chino; no hay soporte declarado de español.
- Licencia MIT: permisiva para uso comercial, pero el modelo base y la herramienta de inferencia tienen sus propias condiciones que deben revisarse.
- Riesgo de alucinación no cuantificado en la información disponible; el autor no publica evaluaciones de factualidad.

## Enlaces

- Hugging Face: https://huggingface.co/eniga/deepseek-v4.1-flash-1214-iq2r-dyn
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Radiance (repositorio): https://codeberg.org/StillDeadcode/radiance
- Pull request #1383: https://codeberg.org/StillDeadcode/radiance/pulls/1383
- Pull request #1382: https://codeberg.org/StillDeadcode/radiance/pulls/1382
- Rama de compilación: https://codeberg.org/eniga/radiance/src/branch/ds41-2101
- BetterBench: https://pypi.org/project/betterbench/
