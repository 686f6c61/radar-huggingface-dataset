# foobarbif/Qwen4-35B-A3B-16GB-GGUF

## Resumen

Qwen4-35B-A3B-16GB-GGUF es una colección de cuantizaciones GGUF de precisión mixta del modelo Qwen4-35B-A3B, un transformer con arquitectura MoE (mixture of experts) desarrollado por el equipo Qwen de Alibaba. El autor de esta cuantización, foobarbif, ha diseñado las recetas de compresión específicamente para que el modelo quepa en una única GPU de consumo con 16 GB de VRAM (RTX 4060 Ti, RTX 5060 Ti, RTX 4080, RTX 5080, RX 9070 XT, Arc A770) manteniendo contexto de 64K a 128K y decodificación especulativa DFlash-2.

El problema que resuelve es concreto: las cuantizaciones sub-4-bit convencionales (como Q2_K estándar) degradan de forma catastrófica la capacidad de razonamiento y generación de código del modelo base, produciendo bucles de sintaxis infinita y colapso en tareas de código. Este autor invierte la asignación de bits, protegiendo en BF16/Q6_K/Q8_0 la columna vertebral de razonamiento (indexador disperso QSA, capas SSM Gated DeltaNet, expertos compartidos, router, Hyper-Connections) y comprimiendo únicamente los 256 expertos enrutados del MoE con una matriz de calibración multi-dominio (imatrix).

La relevancia actual radica en que permite ejecutar un modelo MoE de 35B parámetros totales (3B activos) en hardware de consumo asequible, con un drafter especulativo empaquetado que eleva el throughput de decodificación de 108 a 162-164 tok/s. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención dispersa QSA, capas SSM Gated DeltaNet y Hyper-Connections |
| Parámetros totales | 35B (modelo base); 395.158.784 en safetensors del repo (corresponden al drafter DFlash-2) |
| Parámetros activos | 3B (A3B) |
| Longitud de contexto | 32K, 64K y 128K según build y VRAM disponible |
| Tipos de cuantización | BF16, Q8_0, Q6_K, IQ4_NL (PLE en CPU), IQ3_S, IQ3_XXS, IQ2_S, Q2_K (expertos MTP) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 35B parámetros totales y 3B activos por token, combinando atención dispersa QSA (con un indexador dedicado), 30 capas SSM Gated DeltaNet con proyecciones `ssm_out`, expertos compartidos (`shexp`), Hyper-Connections (`hc_*`) y Per-Layer Embeddings (PLE) de gran tamaño. Incluye además una cabeza MTP (multi-token prediction) en el bloque 40, utilizada por el drafter especulativo. Los detalles de composición del dataset de entrenamiento original, número de tokens y si hubo RLHF/DPO no están disponibles en la información proporcionada.

La innovación de esta ficha no reside en el entrenamiento sino en la receta de cuantización: se preservan en BF16 el indexador QSA, `ssm_beta_alpha`, `ple_conv1d`, normas y puertas del router; en Q6_K o Q8_0 las atenciones, las 30 capas `ssm_out`, expertos compartidos, Hyper-Connections, `ple_key`, `ple_value` y `nextn.eh_proj`. Solo los 256 expertos enrutados se comprimen con IQ2_S/IQ3_XXS/IQ3_S, guiados por una imatrix calibrada con 80 chunks (40.960 tokens) de prosa WikiText-2, código C++/Python/Zig y prompts de matemáticas/JSON, con cobertura del 98-100% de los expertos. La tabla PLE se mantiene en RAM del sistema (IQ4_NL, 10,7 GiB) mediante `-ot "per_layer_token_embd=CPU"`, liberando esa VRAM. Se incluye decodificación especulativa DFlash-2 con drafter Q4_K_M (`n_max=3`).

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento (etiquetas think) según el modelo base.
- Generación de código en lenguajes como Python, C++, Zig; resolución de estructuras de datos avanzadas (segment trees, suffix automata, Li Chao trees, B+ trees) y algoritmos (min-cost max-flow, Tarjan 2-SAT, Myers diff).
- Razonamiento matemático y STEM: ecuaciones de Pell negativas, cadenas de Markov absorbentes, CRT + ModExp, cálculo de roofline en GPU.
- Soporte de tool calling y function calling (heredado del modelo base).
- Capacidades de agente y razonamiento multi-paso.
- Decodificación especulativa integrada mediante drafter DFlash-2.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión y audio: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de código en estación de trabajo con GPU de 16 GB: el build `16GB-Fit` permite mantener 64K-128K de contexto para cargar repositorios completos y razonar sobre ellos, con 13/20 en el gauntlet adversarial de código y STEM.
- Generación de código en producción con restricciones de hardware: integrable en pipelines de CI/CD mediante llama.cpp, con tool calling para invocar linters, compiladores o ejecutores de tests.
- Razonamiento matemático y científico en entornos con presupuesto: los 8/8 en problemas STEM del gauntlet lo hacen adecuado para verificación simbólica, cálculo numérico y resolución de problemas exactos.
- Atención al cliente multi-turno: la ventana de 64K-128K y el throughput de 147-164 tok/s con DFlash-2 permiten conversaciones largas con historial extenso en una sola GPU de consumo.
- Agentes autónomos locales: el soporte de tool calling y razonamiento multi-paso permite desplegar agentes que ejecutan comandos, consultan APIs y encadenan pasos en una máquina con RTX 4060 Ti o 5060 Ti.
- Procesamiento de documentos largos: análisis de contratos, informes o código fuente de gran tamaño aprovechando el contexto de 128K en el build `16GB-Fit`.
- Desarrollo y evaluación de cuantizaciones: el repo incluye `hard_gauntlet.py`, la imatrix y los recibos JSON, útiles para reproducir la evaluación y construir recetas propias para otras GPUs.

## Benchmarks y rendimiento

Resultados del gauntlet determinista de 20 problemas (12 de código con tests unitarios ocultos, 8 de STEM con verificación exacta), temperatura 0.0, `max_tokens=16384`, llama.cpp b13077 con DFlash-2 (`n_max=3`):

| Modelo | Tamaño disco | VRAM GPU | PPL WikiText-2 | KLD medio vs Q8_0 | Top-1 igual | Código (12) | STEM (8) | Total (20) | Bucles 16K | Velocidad media |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 referencia | 55,87 GiB | 38,6 GiB pesos | 6,04 | 0,000 | 100,0% | 6/12 | 7/8 | 13/20 (65%) | 1 | 24,9 t/s (híbrido) |
| Surgical 16GB-Max | 25,13 GiB | 15,36 GiB en vivo | 6,48 | 0,192 | no disponible | 6/12 | 8/8 | 14/20 (70%) | no disponible | no disponible |
| Surgical 16GB-Fit | 23,62 GiB | 13,87 GiB (32K), 14,48 GiB (64K), 15,55 GiB (128K) | no disponible | 0,250 | no disponible | 5/12 | 8/8 | 13/20 (65%) | no disponible | no disponible |
| Naive Q2_K | 13,86 GiB en vivo | 13,86 GiB | 31,23 | 2,031 | no disponible | 0/12 | 1/20 total | 1/20 (5%) | 17/20 | no disponible |

El throughput con DFlash-2 se sitúa en 147-164 tok/s (frente a 108 tok/s sin drafter, +50% de speedup). Los datos de la tabla se cortan en la información proporcionada para algunas celdas; las marcadas como "no disponible" no aparecen en el extracto.

## Requisitos de hardware

- VRAM estimada: `16GB-Fit` ocupa 13,87 GiB con contexto 32K, 14,48 GiB con 64K y 15,55 GiB con 128K (incluyendo KV cache y DFlash-2). `16GB-Max` ocupa 15,43 GiB con 32K y 15,97 GiB con 64K.
- RAM del sistema: 16-32 GB mínimo, ya que la tabla PLE (10,7 GiB, IQ4_NL) reside en CPU.
- GPUs objetivo: RTX 5060 Ti 16 GB, RTX 4060 Ti 16 GB, RTX 4080, RTX 5080, RX 9070 XT, Arc A770 16 GB. Para `16GB-Max` con 64K-128K se recomienda una GPU de 24 GB.
- Cabe en GPU de consumo de 16 GB; es el propósito central del repo.
- Despliegue: llama.cpp (versión b13077 o superior), con soporte de `-ot` para offload de PLE a CPU y del drafter DFlash-2. vLLM, Ollama y TGI no están confirmados en la información disponible.
- Throughput: 147-164 tok/s con DFlash-2; 108 tok/s sin drafter. Latencia no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B | 3B | no disponible | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-16GB-GGUF (esta ficha) | 35B | 3B | 32K-128K | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-B70-GGUF | 35B | 3B | no disponible | Apache 2.0 | Hugging Face (builds 24-32 GB) |
| Qwen4-35B-A3B-DFlash2-GGUF | 35B | 3B | no disponible | Apache 2.0 | Hugging Face (drafter aislado) |

No se dispone de datos de benchmarks de modelos alternativos de otros fabricantes en la información proporcionada para una comparativa cruzada fiable.

## Limitaciones y advertencias

- La cuantización sub-4-bit de los expertos introduce una degradación medible: KLD de 0,192-0,250 frente a Q8_0 y caída de 13/20 a 14/20 en el gauntlet; el rendimiento en código cae de 6/12 (Q8_0) a 5/12 en `16GB-Fit`.
- El build `16GB-Fit` con 128K de contexto deja solo ~0,45 GiB de margen en una GPU de 16 GB; variaciones de drivers o del KV cache pueden provocar OOM.
- Requiere offload de la tabla PLE a RAM del sistema; sin 16-32 GB de RAM el modelo no arranca en el modo previsto.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de sesgo en la información disponible.
- Idiomas soportados no documentados; el rendimiento multilingüe no está verificado.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y del drafter incoai.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es una publicación reciente sin validación comunitaria independiente.
- Los benchmarks proceden del propio autor; no hay replicación externa disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/foobarbif/Qwen4-35B-A3B-16GB-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Builds para 24-32 GB: https://huggingface.co/foobarbif/Qwen4-35B-A3B-B70-GGUF
- Drafter DFlash-2 aislado: https://huggingface.co/foobarbif/Qwen4-35B-A3B-DFlash2-GGUF
- Modelo base del drafter: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash-2
