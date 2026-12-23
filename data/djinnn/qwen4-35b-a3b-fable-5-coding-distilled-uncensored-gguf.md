# djinnn/Qwen4-35B-A3B-Fable-5-Coding-Distilled-Uncensored-GGUF

## Resumen

`djinnn/Qwen4-35B-A3B-Fable-5-Coding-Distilled-Uncensored-GGUF` es una redistribución en GGUF de un fine-tune de código derivado de `Qwen/Qwen4-35B-A3B`, un modelo MoE de la familia Qwen4. El autor (djinnn) parte del checkpoint `banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF` —un LoRA rank-32 de una época sobre trazas de código y depuración (`DSFFGFG456/fable-5-coding-and-debugging-traces`)—, elimina las direcciones de rechazo en el espacio de pesos (ablación a escala 1,8 sobre lectores/escritores de atención y FFN, incluidos los routers MoE) y publica cuatro variantes cuantizadas con asignación de precisión mixta por tensor.

El resultado son cuatro ficheros GGUF v3 (Full, Premium, Balanced y Compact) con la tabla PLE n-gram incrustada en cada uno (11,52 GB, lectura perezosa vía `mmap`), lo que permite ejecutarlos con `llama.cpp` sin ficheros auxiliares ni flag `--ple`. La relevancia inmediata es doble: por un lado, ofrece un modelo de 35,90B de pesos transformer (56,38B totales contando PLE) con contexto declarado de 1.048.576 tokens en formato consumible por GPUs de consumo; por otro, la variante "uncensored" elimina deliberadamente las salvaguardas del modelo base, lo que exige evaluar el riesgo antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (`qwen4exp`), 40 capas + bloque MTP (`blk.40`), 256 expertos enrutados con top-8, atención lineal alternada (SSM) y atención completa cada 4 capas, hyper-connections (hc=4, low-rank 256) |
| Parametros totales | 56.376.690.560 (35,90B de pesos transformer + 20.480.458.752 de tabla PLE n-gram) |
| Parametros activos | No disponible de forma explícita; la nomenclatura A3B sugiere ~3B activos, pero la model card no lo confirma |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | Cuatro tiers de precisión mixta por tensor (asignador Pareto DP exacto): Full, Premium, Balanced y Compact; tabla PLE en IQ4_NL |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (912 tensores por fichero, incluye `per_layer_token_embd.weight` IQ4_NL incrustado y `TENSOR_READ_LAZY`) |

## Arquitectura y entrenamiento

El modelo base es `Qwen/Qwen4-35B-A3B` (revisión `c93e56b88723044caa5fb44d752795e41f7a0cc8`), un transformer MoE con 40 capas más un bloque MTP (multi-token prediction), 256 expertos enrutados con enrutamiento top-8, dimensión oculta de 2048 y hyper-connections (hc=4, low-rank 256). La atención es híbrida: capas de atención lineal tipo SSM alternadas con atención completa cada cuarta capa, lo que reduce el coste cuadrático y hace viable el contexto declarado de 1.048.576 tokens. Incluye además una tabla PLE (per-layer token embedding) de n-gramas de 20,48B de parámetros, que en esta release se cuantiza a IQ4_NL y se lee de forma perezosa desde disco.

El pipeline de ajuste tiene tres etapas. Primero, un LoRA nativo en BF16 de rango 32 durante una época sobre `DSFFGFG456/fable-5-coding-and-debugging-traces`, aplicado a atención, GatedDeltaNet y experto compartido, con los routers congelados, fusionado después sobre el backbone Q8_0. Segundo, la ablación de direcciones de rechazo: se proyectan fuera de los pesos BF16 direcciones específicas por componente (`attn_reader`, `attn_writer`, `ffn_reader`, `ffn_writer`, incluidos los routers MoE) a escala 1,8. Tercero, la cuantización en cuatro niveles mediante un asignador de precisión mixta por tensor basado en programación dinámica Pareto exacta, con presupuestos de memoria de GPU y disco. No se documenta el número de tokens de entrenamiento del LoRA ni la composición detallada del dataset.

## Capacidades

- Generación de texto en inglés con foco declarado en código y depuración (el dataset de ajuste son trazas de coding y debugging).
- Razonamiento multi-paso y trabajo agéntico, según el uso recomendado por el autor para el tier Full.
- Razonamiento y generación de código, con asistencia a depuración.
- Contexto largo de hasta 1.048.576 tokens, útil para repositorios completos o sesiones extensas.
- Capacidad de predicción multi-token (bloque MTP incluido en los pesos).
- Comportamiento "uncensored": los pesos han sido ablacionados para eliminar direcciones de rechazo, por lo que el modelo cumple peticiones que el base rechazaría.
- No se documenta soporte de tool calling, function calling, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Asistencia a la depuración de código: el ajuste se realizó específicamente sobre trazas de coding y debugging, por lo que el modelo está orientado a diagnosticar errores, proponer parches y explicar fallos en pipelines de desarrollo.
- Generación de código en local sobre GPU de consumo: los tiers Balanced (10,90 GB de pesos en VRAM) y Compact (8,30 GB) caben en GPUs de 12 GB y 8-10 GB respectivamente, lo que permite integrar el modelo en flujos de autocompletado o revisión sin depender de la nube.
- Análisis de repositorios completos: el contexto declarado de 1.048.576 tokens permite cargar ficheros o conjuntos de ficheros extensos para tareas de revisión, resumen o búsqueda semántica sin trocear en exceso.
- Generación de datos sintéticos y trazas de entrenamiento: el tier Full, con PPL heldout de 3,2336 y recuperación del 99,4 % frente al Q8_0 fuente, está pensado por el autor como referencia para generación de datos y evaluación.
- Investigación sobre alineación y seguridad: la release permite estudiar el efecto de la ablación de direcciones de rechazo en el espacio de pesos, comparando el comportamiento del modelo con y sin ablación.
- Evaluación comparativa de cuantizaciones: los cuatro tiers con métricas MC 200q, PPL heldout y recuperación frente al Q8_0 ofrecen un banco de pruebas para medir el impacto de la precisión mixta por tensor en tareas de código.
- Despliegue en portátiles y edge: el tier Compact (19,83 GB en disco, 8,30 GB de pesos en VRAM) está orientado a entornos con recursos limitados donde la huella importa más que la precisión en tareas difíciles.

## Benchmarks y rendimiento

Los datos publicados por el autor son métricas internas de cuantización (MC 200q, recuperación frente al Q8_0 fuente y perplejidad), no benchmarks estándar como MMLU o HumanEval.

| Variante | Disco (GB) | Pesos en VRAM (GB) | MC 200q | Recuperación vs Q8_0 | PPL heldout |
|---|---:|---:|---:|---:|---:|
| Full / near-lossless | 35,25 | 23,72 | 0,845 | 99,4 % | 3,2336 |
| Premium | 23,99 | 12,46 | 0,795 | 93,5 % | 8,9156 |
| Balanced | 22,43 | 10,90 | 0,745 | 87,6 % | 11,2627 |
| Compact | 19,83 | 8,30 | 0,695 | 81,8 % | 19,3863 |
| Referencia Q8_0 fuente | — | — | 0,850 | 100 % | 2,5846 |

Perplejidades de referencia del Q8_0 fuente en los mismos ficheros: heldout 2,5846, calib 4,8081, alice 1,0099, wikival 3,9669.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 8,30 GB (Compact) y 23,72 GB (Full) de pesos residentes en GPU; la tabla PLE de 11,52 GB se lee de forma perezosa vía `mmap` y no necesita residir en VRAM.
- Full: requiere aproximadamente 40 GB de RAM libre en CPU o una GPU grande / reparto multi-GPU.
- Premium: orientado a GPUs de 12-16 GB de VRAM y ~24 GB de disco libre.
- Balanced: orientado a GPUs de 12 GB de VRAM con ~22 GB de disco.
- Compact: orientado a GPUs de 8-10 GB de VRAM, ~20 GB de almacenamiento, portátiles y edge.
- Opciones de despliegue: `llama.cpp` (librería declarada, GGUF v3, sin flag `--ple` necesario); no se documentan otras opciones como vLLM, TGI u Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (Qwen4-35B-A3B Fable-5 Uncensored) | 56,38B totales (35,90B transformer + 20,48B PLE) | 1.048.576 | Apache 2.0 | GGUF v3, 4 tiers | Uncensored, ajustado a código y depuración |
| Qwen/Qwen4-35B-A3B (base) | 56,38B totales (según esta ficha) | 1.048.576 | Apache 2.0 | no disponible | Base alineado en seguridad, sin ajuste de código |
| banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF | 56,38B totales | 1.048.576 | Apache 2.0 | GGUF (Q8_0 y otros) | Upstream del LoRA de código, sin ablación de rechazo |
| Modelos MoE comparables de otros fabricantes | no disponible | no disponible | no disponible | no disponible | No hay datos en la información proporcionada |

## Limitaciones y advertencias

- Riesgo de seguridad elevado: las direcciones de rechazo se han ablacionado en el espacio de pesos a escala 1,8 y las salidas no están filtradas; el modelo cumplirá peticiones que el base rechaza, incluidas solicitudes de contenido peligroso o ilegal. El propio autor advierte de que el uso es responsabilidad del operador y debe cumplir la legislación aplicable.
- Sesgos conocidos: no documentados en la información disponible; al derivar de un modelo base alineado y de un dataset de trazas de código, es esperable sesgo hacia dominios de programación en inglés.
- Alucinación: no hay mediciones de fidelidad factual en la información proporcionada; la perplejidad heldout de los tiers compactos (hasta 19,3863 en Compact) indica degradación notable en tareas difíciles.
- Limitaciones de idioma: solo inglés (`en`); no se declara soporte multilingüe.
- Restricciones de licencia: Apache 2.0, pero sujeto también a los términos del modelo upstream; la licencia no exime de responsabilidad sobre el contenido generado.
- Caveats de producción: el tier Premium, pese a su mejor perplejidad por byte, tiene un aviso del autor sobre la pantalla de rechazo de contenido dañino; el tier Compact obtuvo 1/20 en esa misma pantalla. La tabla PLE se lee de forma perezosa desde disco, por lo que el almacenamiento debe ser rápido para evitar latencias altas. El fichero Compact de 19,83 GB incluye la tabla PLE de 11,52 GB, lo que explica que el tamaño en disco supere ampliamente los pesos en VRAM.
- Sin datos de benchmarks estándar ni de latencia/throughput, la evaluación en producción requiere pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/djinnn/Qwen4-35B-A3B-Fable-5-Coding-Distilled-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Upstream distill: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF
- Dataset: https://huggingface.co/datasets/DSFFGFG456/fable-5-coding-and-debugging-traces
- Librería: llama.cpp (https://github.com/ggml-org/llama.cpp)
