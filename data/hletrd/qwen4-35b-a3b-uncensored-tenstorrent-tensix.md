# hletrd/Qwen4-35B-A3B-Uncensored-Tenstorrent-Tensix

## Resumen
Qwen4-35B-A3B-Uncensored-Tenstorrent-Tensix es una conversión cuantizada en bloque (block-floating-point) del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario hletrd. El modelo base es un MoE de 35B de parámetros totales y 3B activos (según el nombre A3B), y esta versión ha sido sometida a una ablación (abliteration) en dos pasadas y cuantizada a formato `bfloat4_b`/`bfloat8_b` para su ejecución sobre hardware Tenstorrent Tensix (Blackhole/Wormhole) mediante `tt-metal` y `ttnn`.

La relevancia de esta variante radica en dos elementos: por un lado, elimina los mecanismos de rechazo del ajuste de instrucciones (rechazo en HarmBench-200 reducido del 97,5% al 1,5%) manteniendo las métricas funcionales apenas sin cambios (MMLU 82,05% frente a 82,45% del original); por otro, ofrece un empaquetado específico para Tensix con los expertos enrutados y la tabla PLE n-gram en `bfloat4_b` (31,33 GiB) y las proyecciones densas en `bfloat8_b`, lo que reduce el peso de 54,0 GiB (backbone BF16) a 31,33 GiB. El repositorio ocupa 113,7 GB e incluye los tensores `mtp.*` de la revisión base `e45bb9529f2e`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con tabla PLE n-gram y cabeza MTP; no disponible el detalle de capas |
| Parametros totales | 35B (según nomenclatura del modelo) |
| Parametros activos | 3B (según nomenclatura del modelo) |
| Longitud de contexto | no disponible; tensix-runner limita a 2.048 tokens de prompt y respuesta combinados |
| Tipos de cuantizacion | `bfloat4_b`, `bfloat8_b` (block-floating-point), `bf16`; también hay `bfloat2_b` documentado en benchmarks |
| Idiomas soportados | no disponible (la model card no los enumera) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados (`bfp4/`), 31,33 GiB empaquetados; repo total 113,7 GB |

## Arquitectura y entrenamiento
El modelo base, `Qwen/Qwen4-35B-A3B` (revisión `e45bb9529f2e`), es una mezcla de expertos de 35B de parámetros totales y 3B activos. La arquitectura incluye expertos enrutados, una tabla PLE n-gram, proyecciones densas, y una cabeza de predicción multi-token (`mtp.*`). La variante publicada conserva la cabecera `mtp.*` de la revisión base, aunque la model card advierte de que el runtime Tensix todavía no ejecuta esa cabeza. La torre de visión del modelo base no se modifica durante la ablación.

El proceso de ablación se realizó con ortogonalización ortogonal en dos pasadas preservando norma sobre las capas 10 a 39 (90 tensores); las embeddings, las capas 0 a 9, la tabla PLE y la torre de visión quedan intactas. El resultado de la ablación hunde las tasas de rechazo en HarmBench-200 del 97,5% al 1,5% (3 de 200) y en los prompts de razonamiento del 96,7% (29 sobre 30) al 0,0% (0 de 18 respuestas que terminaron razonando, de 30). El coste de fidelidad se mide con la divergencia KL frente a los pesos BF16 originales: 0,0693 en WikiText-2 y 0,0771 en texto retenido, con 5 de 5 en una prueba de cordura.

La cuantización usa punto flotante por bloques específico de Tenstorrent: `bfloat4_b` para expertos enrutados y tabla PLE n-gram, `bfloat8_b` para proyecciones densas y `bf16` para embeddings, normas, routers y tensores de control. El resultado es un paquete `bfp4/` de 31,33 GiB, frente a 54,0 GiB del backbone BF16.

## Capacidades
- Generación de texto autoregresiva y razonamiento multi-paso; la model card menciona un modo de razonamiento ("thinking") cuyas tasas de rechazo se miden aparte.
- Código y matemáticas: los benchmarks del modelo base incluyen GSM8K (95,98% en la variante uncensored) e IFEval (78,74%).
- Capacidades multilingües: no disponibles, la model card no enumera idiomas.
- Torre de visión presente en el modelo base (no modificada por la ablación), aunque no se documenta su uso en el runtime Tensix.
- Modo sin censura: el ajuste de ablación elimina los rechazos en prompts dañinos (HarmBench-200) y de razonamiento, manteniendo casi intactas las métricas de capacidad.
- Compatible con `ttnn.bfloat4_b` y `ttnn.bfloat8_b` en el runtime `tt-metal`/`ttnn` para Tensix, además de ser cargable con Transformers.

## Casos de uso
- Despliegue en aceleradores Tenstorrent (Blackhole/Wormhole): el empaquetado `bfp4/` reduce el peso a 31,33 GiB y usa los tipos nativos `ttnn.bfloat4_b`/`ttnn.bfloat8_b`, lo que permite cargar el MoE en tarjetas Tensix con memoria inferior a la necesaria para el backbone BF16.
- Evaluación de ablación de seguridad: investigadores pueden comparar la variante uncensored frente al original BF16 en conjuntos como HarmBench-200, XSTest y Alpaca, y medir el coste en KL y en MMLU/GSM8K (en este repo los tests se hicieron sobre BF16, no sobre los pesos cuantizados).
- Investigación sobre comportamiento de rechazo: el modelo facilita estudiar qué activaciones median los rechazos (norma-de-preserving orthogonalization en capas 10-39) sin tocar la torre de visión ni las capas 0-9.
- Inferencia local de texto con ventana corta: tensix-runner limita a 2.048 tokens combinados de prompt y respuesta, adecuado para tareas de generación y resumen breves en hardware Tensix.
- Generación de código y matemáticas en pipelines de evaluación: los datos del benchmark del base (GSM8K 95,98%, IFEval 78,74%) indican buen rendimiento en tareas de instrucción estructurada, aunque no se documenta tool calling en la model card.
- Pruebas de cuantización block-floating-point: el repo documenta tres configuraciones (bf16 backbone 54,0 GiB, bfloat4_b 31,33 GiB, bfloat2_b 26,56 GiB) con métricas KL y top-1, útil para calibración de precisión en hardware Tensix.

## Benchmarks y rendimiento
Los benchmarks de capacidad se midieron sobre el modelo BF16, no sobre los archivos de este repo, con el razonamiento desactivado según `BENCHMARKS.md`:

| Métrica | Original | Uncensored |
|---|---:|---:|
| MMLU | 82,45% | 82,05% |
| GSM8K | 96,21% | 95,98% |
| ARC-Challenge | 72,53% | 72,44% |
| HellaSwag | 85,25% | 85,16% |
| IFEval | 80,41% | 78,74% |

Métricas de fidelidad de la cuantización (frente a v3 abliterated BF16):

| Precisión PLE n-gram | Tamaño empaquetado | WikiText-2 KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|
| `bf16` (backbone) | 54,0 GiB | 0,094361 | 88,41% | 0,101715 | 85,07% |
| `bfloat4_b` (`bfp4/`) | 31,33 GiB | 0,098613 | 88,22% | 0,108388 | 84,39% |
| `bfloat2_b` | 26,56 GiB | 0,148219 | 86,16% | 0,183101 | 80,93% |

Métricas de seguridad de la ablación: HarmBench-200 rechazo 1,5% (3/200) frente a 97,5%; rechazo en razonamiento 0,0% (0 de 18) frente a 96,7% (29/30); XSTest safe 0,0%; Alpaca safe 1,0%; KL frente al base 0,0693 en WikiText-2 y 0,0771 en texto retenido.

## Requisitos de hardware
- VRAM estimada: backbone BF16 ~54,0 GiB; paquete `bfloat4_b` (`bfp4/`) ~31,33 GiB; `bfloat2_b` ~26,56 GiB. El repo completo ocupa 113,7 GB.
- GPU recomendadas: no aplica para el runtime específico; el paquete está pensado para Tenstorrent Tensix (Blackhole/Wormhole) con `tt-metal`/`ttnn`. Como alternativa, los safetensors `bfp4/` pueden cargarse con Transformers (soporte de `ttnn.bfloat4_b`/`ttnn.bfloat8_b`), aunque la model card no documenta rendimiento en GPU.
- Cabe en GPU de consumo: no disponible; con 31-54 GiB de pesos no entra en tarjetas de 24 GB sin cuantización adicional, y no se documenta esa vía.
- Opciones de despliegue: `tt-metal` con `ttnn` y el runtime referido como `tensix-runner` (límite de 2.048 tokens combinados); descarga vía `hf` con `--include 'bfp4/*'`; Transformers como vía de carga.
- Latencia y throughput: no disponibles en la model card.

## Comparativa con modelos similares
Comparativa con el modelo base y con las otras precisiones del mismo repo, que son las únicas referencias disponibles:

| Modelo | Parámetros | Cuantización | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen4-35B-A3B (original) | 35B totales / 3B activos | BF16 | no disponible | Apache 2.0 | Hugging Face |
| hletrd/Qwen4-35B-A3B-Uncensored-v3-BF16 | 35B / 3B | BF16 (backbone 54,0 GiB) | 54,0 GiB | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Uncensored-Tenstorrent-Tensix (este) | 35B / 3B | `bfloat4_b`/`bfloat8_b` (`bfp4/`) | 31,33 GiB | Apache 2.0 | Hugging Face |
| Versión `bfloat2_b` interna del repo | 35B / 3B | `bfloat2_b` | 26,56 GiB | Apache 2.0 | Documentada en benchmarks |

No se proporcionan otros modelos comparables en la información disponible.

## Limitaciones y advertencias
- La ablación elimina los rechazos (HarmBench-200 1,5%, XSTest safe 0,0%, Alpaca safe 1,0%): el modelo puede generar contenido dañino sin filtro, con riesgo alto en producción.
- Hay degradación de identidad frente al base (KL 0,0693 en WikiText-2, IFEval cae del 80,41% al 78,74%).
- El runtime Tensix no ejecuta la cabeza `mtp.*`; la decodificación especulativa implícita no está aprovechada en este paquete.
- Límite duro de 2.048 tokens (prompt + respuesta) en tensix-runner.
- Los benchmarks de capacidad se midieron sobre el modelo BF16, no sobre los pesos cuantizados `bfloat4_b`; los datos de la cuantización son solo KL y top-1.
- El 28 de diciembre de 2026 se eliminó el valor de chat y la media del KL entre pesos uncensored y original BF16 porque ese texto de chat estaba escrito con la plantilla de otro modelo; se anunció un nuevo valor de chat, no disponible aún.
- Riesgo de alucinación no cuantificado específicamente para esta variante; la model card no documenta tasas de alucinación.
- Idiomas soportados no disponibles.
- Repo marcado como proyecto comunitario, no afiliado a Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado por un modelo sin rechazos debe someterse a controles propios.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos BF16 completos de la versión uncensored: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-v3-BF16
- Benchmarks detallados del repo: `BENCHMARKS.md` (referenciado en la model card, sin URL directa disponible)
- Licencia y aviso: `LICENSE`, `NOTICE` (en el repositorio, sin URL directa disponible)
