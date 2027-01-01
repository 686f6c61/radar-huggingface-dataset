# colt2822/Qwen4-35B-A3B-NABI-2.9bit

## Resumen

Qwen4-35B-A3B-NABI-2.9bit es una cuantizacion de precision mixta del modelo Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones de parametros activos. La conversion la ha realizado el usuario colt2822 para su runner CUDA propio, NaBi v0.4.1, con el objetivo de ejecutar el modelo en una sola GPU NVIDIA de 24 GB con contextos de hasta 524.288 tokens, salida incluida.

El modelo almacena los expertos enrutados de las 40 capas del backbone a una media de 2,9 bits por peso (166 expertos por capa a 3,25 bits y 90 a 2,25 bits, escalas incluidas), mientras que el experto compartido y las proyecciones de atencion usan 3,25 bits. El router y los embeddings de tokens permanecen en BF16 y la cabeza de salida en Q8. Incluye una tabla de n-gramas separada en el host y soporta decodificacion especulativa hibrida.

Es relevante por su perfil de despliegue: ocupa aproximadamente 26 GB en disco (15 GB el fichero `.nabi` del modelo y 10,56 GB la tabla de n-gramas), alcanza 288 tokens/s en decodificacion con borradores en una RTX 4090 y obtiene 89,0% en HumanEval (146 de 164) sin modo think. Su principal limitacion es que solo funciona con el ejecutable standalone de NaBi v5, no con Transformers ni con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), 40 capas de backbone, texto unicamente |
| Parametros totales | 35.000 millones (35B-A3B, segun el modelo base) |
| Parametros activos | 3.000 millones (3B-A3B, segun el modelo base) |
| Longitud de contexto | 524.288 tokens (prompt y salida incluidos), configurable con `--max-seq` |
| Tipos de cuantizacion | Precision mixta: 2,9 bits de media en expertos enrutados (166 expertos/capa a 3,25 bits, 90 a 2,25 bits, escalas incluidas); experto compartido y proyecciones de atencion a 3,25 bits; router y embeddings de tokens en BF16; cabeza de salida en Q8; tabla de n-gramas en INT4 con escala FP16 por fila; KV cache PRO-Q4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Propietario NaBi v5 (`.nabi`, `.ngram_q4`), tokenizer en `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas de backbone, 35.000 millones de parametros totales y 3.000 millones activos. Esta conversion no entrena pesos nuevos: transforma las precisiones y el layout del checkpoint original separando la tabla de n-gramas en un fichero independiente de 10,56 GB y conservando el tokenizer de compatibilidad sin modificar. El fichero principal `qwen4_35b_a3b_65_35.nabi` (14,99 GB) contiene el modelo de lenguaje, los embeddings de tokens y una capa de borrador.

La innovacion tecnica del release reside en la gestion de memoria y en la aceleracion de la decodificacion. Los embeddings y la tabla de n-gramas se mantienen en el host, de modo que la GPU solo contiene pesos y estados de atencion, con una KV cache PRO-Q4 dimensionada para 512K que consume un pico de 18.797 MiB en una RTX 4090. La decodificacion especulativa hibrida (`--spec hybrid`) combina la capa de borrador con la tabla de n-gramas precalentada, lo que incrementa el rendimiento de 191 a 288 tokens/s a 4K de contexto. El modelo omite el codificador de vision presente en el modelo base.

## Capacidades

- Generacion de texto en modo chat mediante launcher `tools/qwen4_run.py`.
- Razonamiento y resolucion de problemas de programacion: HumanEval por encima del 89% sin modo think.
- Salida larga estructurada en contextos de gran longitud, hasta 524.288 tokens.
- Decodificacion especulativa hibrida con borradores n-gram precalentados (hasta 288 tokens/s en RTX 4090).
- Contabilidad de tokens de prompt y salida dentro del mismo limite de 524.288 tokens.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el modelo card no declara idiomas soportados.
- Vision: no incluida (el release omite el codificador de vision del modelo base).

## Casos de uso

- Asistencia de programacion con contextos largos: con 524.288 tokens de ventana y 89,0% en HumanEval, admite introducir repositorios o transcripciones extensas junto con la consulta sin trocear, y la tabla n-gram acelera la generacion de codigo repetitivo.
- Completado de codigo en IDE local: la capa de borrador y los n-gramas permiten decodificar a 264-288 tokens/s en una sola RTX 4090, rata suficiente para sugerencias interactivas sin servidor dedicado.
- Analisis de documentos extensos: informes, libros o historiales que superen los 200K tokens caben en una sola pasada, con prefill de 6.521-8.589 tokens/s, lo que hace viable el procesamiento por lotes en hardware de consumo.
- Generacion de informes largos con salida estructurada: el limite de contexto incluye la salida, de modo que se pueden generar respuestas de decenas de miles de tokens sin desbordar la ventana.
- Despliegue en estaciones de trabajo con una unica GPU: un equipo con RTX 4090 y 32 GB de RAM puede hospedar el modelo con pico de 18.797 MiB de VRAM, util para entornos con requisitos de confidencialidad que impiden enviar datos a APIs.
- Evaluacion e investigacion sobre cuantizacion MoE: la precision mixta por experto (2,25/3,25/2,9 bits) y la comparativa entre releases 2,25 y 2,9 bits ofrecen un caso de estudio reproducible para medir el impacto de la cuantizacion en capacidades de codigo.
- Resolucion de tareas de razonamiento en lote: el modelo no exige modo think, por lo que cada consulta se resuelve en una unica pasada con 2.048 tokens de presupuesto, adecuado para pipelines masivos de clasificacion o respuesta corta.

## Benchmarks y rendimiento

HumanEval con las mismas prompts y evaluador (146/164 = 89,0%), intento greedy, modo think desactivado, maximo 2.048 tokens:

| Modelo | Resueltos |
|---|---:|
| NaBi 2.25-bit | 139 (84,8%) |
| NaBi 2.9-bit | 146 (89,0%) |
| llama.cpp UD-IQ2_XXS | 151 (92,1%) |
| llama.cpp UD-Q4_K_M | 153 (93,3%) |

Rendimiento medido en una RTX 4090 (WikiText, KV cache PRO-Q4 reservada para 512K, tabla n-gram precalentada):

| Contexto | 4K | 64K | 256K | 512K |
|---|---:|---:|---:|---:|
| Prefill (tokens/s) | 8.589 | 8.082 | 7.307 | 6.521 |
| Decodificacion sin borradores (tokens/s) | 191 | 189 | 182 | 174 |
| Decodificacion con borradores hibridos (tokens/s) | 288 | 265 | 264 | 287 |

Las cifras de 4K y 64K son medianas de tres ejecuciones; las de 256K y 512K son ejecuciones unicas. El pico de memoria GPU observado fue de 18.797 MiB. No se han publicado resultados de benchmarks adicionales (MMLU, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: pico medido de 18.797 MiB con KV cache PRO-Q4 a 512K en RTX 4090; por encima de 24 GB no cabe. Reducir `--max-seq` libera memoria.
- RAM del host: debe alojar los embeddings de tokens y la tabla de n-gramas de 10,56 GB; se recomienda al menos 32 GB de RAM libres para el cacheo.
- Almacenamiento: aproximadamente 26 GB en disco (14,99 GB `.nabi` + 10,56 GB `.ngram_q4` + tokenizer).
- GPUs objetivo: RTX 4090 (`QWEN4_ARCH=89`, unica medica), RTX 3090 (`QWEN4_ARCH=86`), RTX 5090 (`QWEN4_ARCH=120`, requiere CUDA 12.8 o superior). No se dan medidas para A100 o H100.
- Aptitud para GPU de consumo: si, en tarjetas de 24 GB como la RTX 4090; no en GPUs con menos VRAM con el `--max-seq` completo.
- Despliegue: unicamente el ejecutable standalone NaBi v5 (`build/nabi_qwen4_cuda`) con el launcher `tools/qwen4_run.py`. El paquete NaBi para CPU, los lectores NaBi anteriores y los cargadores estandar de Transformers no pueden abrir este formato. No hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Entorno: Linux x86-64, driver NVIDIA compatible, CUDA toolkit, compilador C++17, Make, cabeceras de zlib, Git y Python 3.10+.
- Latencia y throughput: 6.521-8.589 tokens/s de prefill y 174-288 tokens/s de decodificacion segun contexto y modo de borradores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval (mismo evaluador) | Licencia | Ejecutable |
|---|---|---|---|---|---|
| NaBi 2.9-bit | 35B totales / 3B activos | 524.288 | 146/164 (89,0%) | Apache 2.0 | NaBi v5 |
| NaBi 2.25-bit | 35B totales / 3B activos | no disponible | 139/164 (84,8%) | Apache 2.0 | NaBi v5 |
| llama.cpp UD-IQ2_XXS (Qwen4-35B-A3B) | 35B totales / 3B activos | no disponible | 151/164 (92,1%) | Apache 2.0 | llama.cpp |
| llama.cpp UD-Q4_K_M (Qwen4-35B-A3B) | 35B totales / 3B activos | no disponible | 153/164 (93,3%) | Apache 2.0 | llama.cpp |

La comparativa con llama.cpp usa las mismas prompts y evaluador segun el autor; llama.cpp resuelve mas problemas con ambas cuantizaciones, pero no se han publicado cifras de contexto ni de rendimiento para esas configuraciones en la informacion disponible.

## Limitaciones y advertencias

- Sesgos: la model card no documenta sesgos especificos; hereda los del modelo base Qwen4-35B-A3B.
- Alucinacion y deriva: dos respuestas en HumanEval entraron en bucle hasta el limite de tokens; la decodificacion especulativa puede amplificar la repeticion en segun que textos.
- Compatibilidad de formato: solo funciona con el ejecutable NaBi v5; no es cargable con Transformers, llama.cpp, vLLM ni Ollama, y el paquete NaBi para CPU tampoco lo lee.
- Impacto de la cuantizacion: la propia model card advierte de que la cuantizacion puede alterar las salidas respecto al modelo base; con 164 problemas de HumanEval las diferencias frente a otros releases son inciertas (McNemar exacto p = 0,12 frente al 2,25-bit).
- Comparabilidad de resultados: las puntuaciones no son comparables con resultados publicados que emplean modo think.
- Sin vision: el release omite el codificador de vision, por lo que no admite entradas de imagen.
- Idiomas: no se declara la lista de idiomas soportados; no asumir cobertura multilingue.
- Licencia: Apache 2.0 permite uso comercial, pero exige mantener los avisos de licencia y atribucion; conviene revisar tambien los terminos del modelo base.
- Hardware: no hay medidas publicadas para A100, H100 ni GPUs de menos de 24 GB, y la unica tarjeta verificada es la RTX 4090.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/colt2822/Qwen4-35B-A3B-NABI-2.9bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision del modelo base referenciada: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Release NaBi 2.25-bit: https://huggingface.co/colt2822/Qwen4-35B-A3B-NABI-2.25bit
- Runner NaBi v0.4.1: https://github.com/colt2822/nabi/tree/v0.4.1
- Guia del runner: https://github.com/colt2822/nabi/blob/v0.4.1/docs/QWEN4_NABI_V5.md
