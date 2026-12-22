# anik-jha/Qwen4-35B-A3B-16GB-DFlash-GGUF

## Resumen

Qwen4-35B-A3B-16GB-DFlash-GGUF es una versión podada a nivel de expertos (expert pruning) del modelo MoE Qwen/Qwen4-35B-A3B, publicada por el usuario anik-jha en Hugging Face. El objetivo es claro: hacer que un modelo de mezcla de expertos de 35B de parámetros totales con 3B activos pueda ejecutarse íntegramente en una GPU de 16 GB con una ventana de contexto de 32K, algo inviable con el modelo original en cuantización de 4 bits (que requiere 23,1 GB de VRAM en ese contexto).

La técnica empleada es REAP (expert pruning): de los 256 expertos por capa del modelo original se conservan los 128 más relevantes para texto con carga de código, y se eliminan el resto. Cada token sigue activando 8 expertos, pero ahora seleccionados entre los 128 supervivientes. El archivo del modelo pasa de 23,0 GB a 12,5 GB sin recuantizar: cada peso restante es copia byte a byte del archivo UD-Q4_K_XL de unsloth.

El repositorio incluye además un helper opcional de decodificación especulativa (DFlash2) de 0,75 GB que acelera la generación aproximadamente 1,4 veces, y la tabla n-gram obligatoria que Qwen4 necesita para funcionar. La licencia es Apache 2.0 y el formato de pesos es GGUF para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; 256 expertos por capa en el original, 128 tras poda REAP50; 8 expertos activos por token |
| Parametros totales | 18.920.993.920 (metadatos del Hub, versión podada); el modelo base Qwen4-35B-A3B declara 35B en su nombre |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | 32K recomendado en 16 GB; soporta hasta 128K con más memoria (14,7 GB sin helper) |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (4 bits, sin recuantizar respecto a unsloth); tabla n-gram en IQ4_NL; helper DFlash2 en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 sub-redes (expertos) por capa, de las cuales se activan 8 por token. Esta versión aplica poda REAP (expert pruning) al 50%: se retienen los 128 expertos por capa con mayor importancia medida sobre texto con carga de código, eliminando los 128 restantes. La poda no recuantiza pesos: cada tensor conservado es idéntico byte a byte al archivo UD-Q4_K_XL de unsloth. El número de expertos activos por token permanece en 8, por lo que el coste computacional por token no se reduce; lo que baja es el tamaño en disco y en VRAM.

Qwen4 emplea una tabla n-gram (lookup table) que el modelo consulta leyendo 16 filas por palabra; esta tabla es obligatoria y se carga desde disco mediante mmap sin ocupar VRAM. El repositorio añade un helper DFlash2 opcional (RadixArk, convertido a GGUF, BF16, 0,75 GB) para decodificación especulativa: el helper propone los siguientes tokens y el modelo principal los verifica en un solo paso. No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional con modo de razonamiento activado por defecto (etiquetas think).
- Generación y corrección de código: la poda de expertos se optimizó sobre texto con carga de código.
- Razonamiento multi-paso y resolución de problemas de programación competitiva.
- Decodificación especulativa opcional mediante helper DFlash2 para acelerar la generación.
- Contexto extenso: hasta 32K en 16 GB, hasta 128K con más memoria.
- Compatibilidad con endpoints (tag endpoints_compatible) y con llama.cpp mediante --jinja.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistente de programación en estación de trabajo con GPU de 16 GB: el modelo cabe completo en VRAM con 32K de contexto (13,1 GB), lo que permite mantener conversaciones largas sobre un repositorio sin recurrir a memoria del sistema.
- Generación de código en pipelines de CI/CD: con llama-server y --jinja se puede exponer como API compatible con OpenAI para tareas de autocompletado, revisión o generación de tests.
- Resolución de problemas de programación competitiva: el modo de razonamiento y los resultados en LiveCodeBench (108/130) lo hacen adecuado para entrenamiento o evaluación de agentes de código.
- Prototipado de agentes de codificación en local: la decodificación especulativa con DFlash2 eleva el rendimiento a unos 80 tokens/s en una sola petición, suficiente para bucles agente-herramienta interactivos.
- Evaluación de técnicas de poda de expertos: el repositorio incluye selections/ y eval/provenance.json con los expertos retenidos por capa y hashes, útil para investigación reproducible sobre REAP.
- Despliegue en hardware de borde con 16 GB (por ejemplo, DGX Spark o RTX 4080/4090): el modelo completo con 32K de contexto y tabla n-gram en disco encaja en el presupuesto de memoria.
- Servicio de chat con contexto largo: con 128K de contexto requiere 14,7 GB sin helper, viable en GPUs de 24 GB.

## Benchmarks y rendimiento

| Benchmark | Unsloth UD-Q4_K_XL (sin podar) | Este repo (REAP50) | Diferencia |
|---|---|---|---|
| LiveCodeBench (130 problemas) | 114 | 108 | -5 puntos (IC 95%: -12 a +2) |
| HumanEval+ (164 problemas) | 150 | 146 | -2 puntos (IC 95%: -7 a +2) |
| MBPP+ (378 problemas) | 271 | 278 | +2 puntos (IC 95%: -2 a +6) |
| Velocidad, 1 petición, temp 0 | 54,8 tok/s | 56,1 tok/s | — |
| Velocidad con DFlash, temp 0 | 90,1 tok/s | 92,7 tok/s | — |
| Velocidad con DFlash, ajustes recomendados | — | 80,4 tok/s | — |

Mediciones realizadas en una NVIDIA DGX Spark, una petición a la vez, sobre 30 problemas de código. Con el helper DFlash2 la ganancia es de aproximadamente 1,4 veces (IC 95%: 1,33 a 1,57). Con temperatura 0 el modelo principal acepta 3,0 tokens por paso de verificación de media; con los ajustes recomendados, 2,6.

## Requisitos de hardware

- VRAM para inferencia: 13,1 GB con 32K de contexto (sin helper); 14,4 GB con helper DFlash2 cargado; 14,7 GB con 128K sin helper; 16,0 GB con 128K y helper (no cabe en GPU de 16 GB).
- El modelo sin podar requiere 23,1 GB en 32K, por lo que en una GPU de 16 GB parte correría desde memoria del sistema.
- GPU recomendadas: cualquier GPU con 16 GB o más (RTX 4080, RTX 4090, RTX 5080, A4000, DGX Spark); con 24 GB se puede usar 128K de contexto.
- Cabe en GPU de consumo: sí, en modelos de 16 GB o superiores.
- Opciones de despliegue: llama.cpp (build con soporte Qwen4, PR #33626, verificado con commit a274a3948) mediante llama-server; no se menciona soporte en vLLM, Ollama ni TGI.
- La tabla n-gram (10,7 GB) permanece en disco con mmap y no consume VRAM; el proceso servidor usó 0,9 GB de RAM.
- Latencia y throughput: 56,9 tok/s sin helper y 80,4 tok/s con helper en una DGX Spark con los ajustes recomendados; 92,7 tok/s con temperatura 0 y helper.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en código | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (Qwen4-35B-A3B REAP50) | 18,9B (metadatos), 128 expertos/capa | 32K en 16 GB; 128K con más VRAM | LiveCodeBench 108/130; HumanEval+ 146/164; MBPP+ 278/378 | Apache 2.0 | GGUF en Hugging Face |
| Unsloth UD-Q4_K_XL (Qwen4-35B-A3B sin podar) | 35B (nombre), 256 expertos/capa | 32K requiere 23,1 GB | LiveCodeBench 114/130; HumanEval+ 150/164; MBPP+ 271/378 | Apache 2.0 | GGUF en Hugging Face |
| Modelos comparables de otros fabricantes | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa disponible es con la versión sin podar del mismo modelo base: la poda reduce el tamaño un 46% (de 23,0 a 12,5 GB) con una pérdida acotada en LiveCodeBench (-5 puntos) y prácticamente nula en HumanEval+ y MBPP+.

## Limitaciones y advertencias

- La poda REAP50 introduce una degradación medible en LiveCodeBench (-5 puntos respecto al modelo sin podar), con un intervalo de confianza que llega hasta -12 puntos.
- La poda se optimizó sobre texto con carga de código; el rendimiento en dominios distintos (prosa, otros idiomas) no está medido y puede degradarse más.
- La tabla n-gram es obligatoria: sin el flag --ple el modelo no arranca.
- El modelo base razona por defecto (etiquetas think), lo que aumenta la longitud de las respuestas y el consumo de tokens.
- El helper DFlash2 con 128K de contexto requiere 16,0 GB, por lo que no cabe en GPU de 16 GB.
- Las mediciones de velocidad provienen de una única plataforma (DGX Spark) con 30 problemas; en otras GPU los números diferirán.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible; no se garantiza cobertura multilingüe.
- Licencia Apache 2.0: permite uso comercial con atribución; no se indican restricciones adicionales.
- Requiere un build reciente de llama.cpp con soporte Qwen4 (PR #33626, diciembre de 2026); versiones anteriores no funcionan.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anik-jha/Qwen4-35B-A3B-16GB-DFlash-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper citado en tags (arXiv:2607.16721): https://arxiv.org/abs/2607.16721
- llama.cpp (PR #33626): https://github.com/ggml-org/llama.cpp/pull/33626
- Archivo cuantizado de referencia (unsloth UD-Q4_K_XL de Qwen4-35B-A3B): no disponible como enlace directo en la información proporcionada
