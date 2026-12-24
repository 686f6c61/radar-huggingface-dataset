# hletrd/Qwen4-35B-A3B-Uncensored-Tenstorrent-Tensix

## Resumen

Qwen4-35B-A3B-Uncensored-Tenstorrent-Tensix es una cuantizacion de la version "abliterated" (v3) del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario de Hugging Face `hletrd`. Se trata de un modelo de generacion de texto derivado de un MoE de 35.000 millones de parametros totales y 3.000 millones de activos, adaptado a los formatos de bloque flotante que usan los aceleradores Tenstorrent Tensix mediante las bibliotecas `tt-metal` y `ttnn` (`ttnn.bfloat4_b` y `ttnn.bfloat8_b`).

La peculiaridad principal no es el rendimiento bruto, sino la combinacion de dos intervenciones: por un lado, la abliteracion en dos pasadas con ortogonalizacion de norma sobre las capas 10 a 39 para reducir los rechazos del modelo base; por otro, una cuantizacion heterogenea por tipo de tensor, con los expertos enrutados y la tabla n-gram de PLE en `bfloat4_b`, las proyecciones densas en `bfloat8_b` y embeddings, normas, routers y tensores de control en `bf16`. El resultado son 31,33 GiB empaquetados en `bfp4/`, frente a los 54,0 GiB del backbone en `bf16`.

Es relevante porque documenta, con cifras concretas de divergencia KL y acuerdo top-1, el coste de precisión de bajar a 4 bits en un MoE abliterated, y porque la model card compara directamente el modelo "sin censura" con su base en los mismos benchmarks, permitiendo medir por separado la perdida por abliteracion y la perdida por cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE derivada de Qwen/Qwen4-35B-A3B; tensores `mtp.*` presentes en `e45bb9529f`; torre de vision en el modelo base (no modificada por la abliteracion) |
| Parametros totales | 35B (segun la denominacion de Qwen4-35B-A3B) |
| Parametros activos | A3B (3B activos segun la denominacion); reparto exacto por experto: no disponible |
| Longitud de contexto | No especificada para el modelo; con `tensix-runner` la ventana se limita a 2.048 tokens (prompt y respuesta juntos); en el modelo base, no disponible en esta informacion |
| Tipos de cuantizacion | `bfloat4_b` (expertos enrutados y tabla n-gram PLE), `bfloat8_b` (proyecciones densas), `bf16` (embeddings, normas, routers y tensores de control); se documenta tambien una variante `bfloat2_b` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (archivos `LICENSE` y `NOTICE` incluidos) |
| Formato de pesos | safetensors con block-floating-point (`bfloat4_b` / `bfloat8_b`, carpeta `bfp4/`, 31,33 GiB empaquetados); repo completo de 113,7 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Qwen4-35B-A3B, un transformer con mezcla de expertos y 3B de parametros activos frente a 35B totales. Sobre esa base, la contribucion tecnica de este repo es el pipeline de cuantizacion a block-floating-point para Tensix: los expertos enrutados y la tabla n-gram del modulo PLE se colocan en la rejilla `bfloat4_b`, las proyecciones densas en `bfloat8_b` y el resto de tensores sensibles (embeddings, normas, routers y tensores de control) se mantienen en `bf16`. Se incluyen ademas los tensores `mtp.*` del commit `e45bb9529f`, aunque el entorno de ejecucion de Tensix todavia no ejecuta la cabeza MTP; el propio autor documenta resultados de emulacion de MTP en `BENCHMARKS.md`.

No hay informacion sobre volumen de datos de entrenamiento, composicion del dataset ni fases de RLHF o DPO posteriores: el modelo es una modificacion de inferencia, no un reentrenamiento. La intervencion de censura es una abliteracion en dos pasadas con ortogonalizacion que preserva la norma, aplicada a las capas 10 a 39 (90 tensores). Quedan intactos los embeddings, las capas 0 a 9, la tabla PLE y la torre de vision. El autor reporta que la tasa de rechazo en HarmBench-200 baja del 97,5% al 1,5% (3 de 200), la de rechazo en modo pensar del 96,7% al 0,0%, la tasa "safe" en XSTest al 0,0% y en Alpaca al 1,0%, con una divergencia KL media frente al modelo base de 0,0641 sobre tres textos y una comprobacion de cordura de 5/5.

## Capacidades

- Generacion de texto autoregresiva en modo conversacional y de continuacion.
- Razonamiento de varios pasos y cadenas de pensamiento; la model card evalua y describe un modo "thinking", con etiquetas think en el modelo base.
- Aritmetica y resolucion de problemas matematicos de nivel escolar (evaluado en GSM8K, 5-shot).
- Conocimiento general y respuesta a preguntas academicas (evaluado en MMLU, 5-shot).
- Instrucciones y seguimiento preciso de formato (evaluado en IFEval, 0-shot).
- Estrategia de mezcla de expertos con 3B de parametros activos por token, orientada a un coste de inferencia menor que el de un modelo denso de tamano equivalente.
- Tensores MTP (multi-token prediction) presentes en el repo, aunque no ejecutables todavia en el runtime de Tensix.
- Movimiento de pesos en formatos block-floating-point compatibles con `ttnn.bfloat4_b` / `ttnn.bfloat8_b`.
- Idiomas soportados: no disponible.

## Casos de uso

- Evaluacion de cuantizacion en MoE: comparar `bf16` (54,0 GiB), `bfloat4_b` (31,33 GiB) y `bfloat2_b` (26,56 GiB) con metricas de KL en WikiText-2 y held-out y acuerdo top-1, para fijar el punto de operacion del modelo en produccion.
- Despliegue en hardware Tenstorrent: el repo esta desgranado tensor a tensor para la grilla b4/b8, de modo que se puede cargar con `ttnn` y ejecutar inferencia en aceleradores Wormhole o Blackhole sin reconvertir los pesos.
- Servicio de generacion de texto en entornos con restricciones de memoria: la version `bfloat4_b` reduce el peso empaquetado a 31,33 GiB, adecuada para nodos donde la version BF16 de 54,0 GiB no entra.
- Investigacion sobre alineacion y seguridad: el par base/abliterated, evaluado con MMLU, GSM8K, ARC-Challenge, HellaSwag e IFEval, permite medir con precisión la degradacion introducida por la abliteracion (perdidas entre -0,09 y -1,66 puntos porcentuales segun tarea).
- Pilotos de razonamiento con contexto corto: con `tensix-runner` la ventana es de 2.048 tokens, suficiente para clasificacion, extraccion estructurada, resumenes breves y preguntas y respuestas de una sola ronda.
- Benchmarking de kernels: el modelo sirve como carga de prueba realista (MoE con expertos en b4 y proyecciones densas en b8) para medir rendimiento y precision de implementaciones de quantizacion por bloques en `tt-metal`.
- Experimentos de cuantizacion extrema: se dispone de una tabla `bfloat2_b` (26,56 GiB, KL 0,148219 en WikiText-2 y top-1 del 86,16%) que documenta el suelo de precision aceptable.

## Benchmarks y rendimiento

Capacidad frente al modelo base, medida con `lm-evaluation-harness` (backend `transformers`, greedy, modo pensar desactivado, `max_len=8192`) sobre checkpoints BF16:

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 82,45% | 82,05% | -0,40 pp |
| GSM8K (5-shot) | Strict / Flex | 89,99% / 90,67% | 89,54% / 90,52% | -0,45 / -0,15 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,53% | 72,44% | -0,09 pp |
| HellaSwag (10-shot) | Acc (norm) | 85,25% | 85,16% | -0,09 pp |
| IFEval (0-shot) | Prompt / Inst strict | 80,41% / 86,09% | 78,74% / 85,49% | -1,66 / -0,60 pp |

Precision de la cuantizacion frente al v3 abliterated en BF16:

| Precisión PLE n-gram | Tamano empaquetado | KL WikiText-2 | top-1 | KL held-out | top-1 |
|---|---:|---:|---:|---:|---:|
| `bf16` (solo backbone) | 54,0 GiB | 0,094361 | 88,41% | 0,101715 | 85,07% |
| `bfloat4_b` (`bfp4/`) | 31,33 GiB | 0,098613 | 88,22% | 0,108388 | 84,39% |
| `bfloat2_b` | 26,56 GiB | 0,148219 | 86,16% | 0,183101 | 80,93% |

Métricas de abliteracion reportadas por el autor: HarmBench-200 con rechazo del 1,5% (3/200) frente al 97,5% previo, rechazo en modo pensar del 0,0% frente al 96,7%, XSTest safe 0,0%, Alpaca safe 1,0%, KL media sobre tres textos de 0,0641 y comprobacion de cordura 5/5. No hay datos publicados de latencia ni de throughput ni comparativas contra terceros en esta informacion.

## Requisitos de hardware

- VRAM estimada: 31,33 GiB de pesos empaquetados en `bfp4/` (`bfloat4_b`), 54,0 GiB para el backbone en `bf16` y 26,56 GiB en la variante `bfloat2_b`; a ello hay que anadir la memoria de activaciones y el cache de contexto.
- Objetivo principal: aceleradores Tenstorrent Tensix (las marcas Wormhole y Blackhole se mencionan en el aviso de trademarks del repo) a traves de `ttnn` y `tt-metal`.
- GPUs convencionales: el repo esta pensado para la grilla block-floating-point de Tensix; no se documenta compatibilidad con GPU NVIDIA o AMD ni formato GGUF. No disponible informacion sobre si cabe en una RTX 4090 o similar.
- Opciones de despliegue: `ttnn` / `tt-metal`, el ejecutor `tensix-runner` (limitado a 2.048 tokens de prompt mas respuesta) y carga con `transformers` del checkpoint BF16 hermano `hletrd/Qwen4-35B-A3B-Uncensored-v3-BF16`.
- Latencia y throughput: no disponibles en esta informacion. La cabeza MTP no se ejecuta todavia en Tensix, de modo que no se puede aprovechar la decodificacion especulativa implícita en ese modulo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Tenstorrent-Tensix (este) | 35B totales / 3B activos | no disponible; 2.048 tokens en `tensix-runner` | Apache 2.0 | Cuantizado b4/b8 para Tensix, abliterated |
| hletrd/Qwen4-35B-A3B-Uncensored-v3-BF16 | 35B totales / 3B activos | no disponible | Apache 2.0 | Versión completa en BF16, misma abliteracion v3; backbone de 54,0 GiB |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | Modelo base sin abliterar; MMLU 82,45%, GSM8K 89,99%/90,67%, IFEval 80,41%/86,09% |
| Variante `bfloat2_b` del mismo repo | 35B totales / 3B activos | no disponible; 2.048 tokens en `tensix-runner` | Apache 2.0 | 26,56 GiB empaquetados, KL 0,148219 en WikiText-2 |

No se dispone en la informacion proporcionada de comparaciones con modelos de terceros de tamano o tarea equivalentes.

## Limitaciones y advertencias

- La abliteracion modifica el comportamiento de rechazo: la tasa "safe" en XSTest es del 0,0% y en Alpaca del 1,0%, lo que implica que el modelo no filtrara solicitudes potencialmente daninas. No debe desplegarse en aplicaciones orientadas al publico sin una capa externa de moderacion.
- La degradacion medida frente al base es pequena pero no nula: -1,66 pp en el prompt strict y -0,60 pp en el inst strict de IFEval, -0,40 pp en MMLU y -0,45 pp en GSM8K strict. Cualquier evaluacion interna previa debe repetirse.
- La cuantizacion introduce una segunda perdida: frente al BF16 abliterated, el acuerdo top-1 baja del 88,41% al 88,22% en WikiText-2 y del 85,07% al 84,39% en held-out para `bfloat4_b`; en `bfloat2_b` cae al 86,16% y 80,93%.
- La ventana de contexto con `tensix-runner` es de solo 2.048 tokens incluyendo prompt y respuesta, lo que descarta tareas de contexto largo en ese entorno.
- La cabeza MTP esta presente en los tensores pero el runtime de Tensix no la ejecuta; los resultados de su emulacion estan en `BENCHMARKS.md` y no deben tomarse como rendimiento de produccion.
- El repo ocupa 113,7 GB por incluir varios formatos; solo `bfp4/` (31,33 GiB) es el artefacto relevante para inferencia en Tensix.
- La torre de vision del modelo base no fue tocada por la abliteracion, pero el pipeline declarado es `text-generation` y no se documentan capacidades multimodales en esta ficha.
- Idiomas soportados: no disponible.
- El proyecto es comunitario e independiente: no esta afiliado, avalado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- La licencia Apache 2.0 permite uso comercial, pero exige conservar `LICENSE` y `NOTICE` y declarar las modificaciones (el autor indica "Modified by hletrd from Qwen/Qwen4-35B-A3B"). Conviene verificar las condiciones del modelo base antes de un uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version BF16 abliterated v3: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-v3-BF16
- Benchmarks del repo: ./BENCHMARKS.md (relativo al repositorio de Hugging Face)
