# LibertAIDAI/Qwen4-35B-A3B-EXL3-2.5bpw

## Resumen

Qwen4-35B-A3B-EXL3-2.5bpw es una cuantizacion EXL3 del modelo multimodal Qwen4-35B-A3B, desarrollada por LibertAIDAI para su uso con ExLlamaV3. El modelo base, publicado por Qwen, es una arquitectura MoE (Mixture of Experts) de tipo hibrido que combina capas Gated DeltaNet con capas de atencion dispersa Qwen Sparse Attention, disenada para procesar texto e imagenes con una ventana de contexto de 1.048.576 tokens.

La particularidad de esta version es su estrategia de cuantizacion selectiva: solo los expertos enrutados se cuantizan a 2,50 bits por peso (EXL3), mientras que el resto de tensores del decodificador (atencion, GDN, QSA indexer, expertos compartidos, router, embeddings, lm_head y torre de vision) se mantienen en BF16 copiados byte a byte del original. Ademas, la tabla n-gram de 20.000 millones de parametros se almacena como un fichero trellis EXL3 separado que se transmite desde memoria host, por lo que no consume VRAM.

El resultado es un checkpoint de 26,12 GiB de descarga total que requiere solo 15,1 GiB de VRAM cargada en una RTX 5090, lo que lo hace viable en GPUs de consumo de 24 GB. Es relevante porque permite ejecutar un modelo de 56.800 millones de parametros totales con aproximadamente 3.000 millones de parametros activos por token en hardware asequible, manteniendo la licencia Apache-2.0 del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 30 capas Gated DeltaNet + 10 capas Qwen Sparse Attention, con MTP y tabla n-gram (PLE) |
| Parametros totales | 56.800 millones (35 B lenguaje + 20 B n-gram + 2 B MTP); el repo safetensors reporta 8.741.037.459 tensores almacenados |
| Parametros activos | ~3.000 millones por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | EXL3 2,50 bpw en expertos enrutados; EXL3 6 bpw en bloque MTP; EXL3 trellis K=4 (4,125 bpw) en tabla n-gram; BF16 byte-exacto en el resto |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE hibrida de 40 capas: 30 capas Gated DeltaNet (un tipo de attention lineal con estado recurrente) y 10 capas Qwen Sparse Attention. El bloque MoE contiene 256 expertos enrutados con top-8 mas 1 experto compartido, con intermediate de 512 por experto. Incorpora ademas una capa MTP (Multi-Token Prediction) para decodificacion especulativa y una tabla n-gram (PLE) de 10 millones de entradas bigrama/trigrama con tabla de 160 M x 128 en la capa 2, que actua como memoria asociativa de secuencias.

Esta cuantizacion concreta no modifica la arquitectura: cuantiza exclusivamente los 30.720 modulos de expertos enrutados a 2,50 bpw con codebook mul1 y calibracion sobre 128 filas x 2.048 columnas. El bloque MTP se cuantiza a 6 bpw para preservar la calidad del drafter, y la tabla n-gram se almacena como trellis EXL3 con K=4 (33 palabras por fila: escala de fila de 16 bits + 128 x 4 bits). No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagenes (pipeline image-text-to-text): el modelo base incluye torre de vision, mantenida en BF16 en esta cuantizacion.
- Contexto ultralargo de 1.048.576 tokens, adecuado para documentos extensos y conversaciones de muchas vueltas.
- Decodificacion especulativa mediante la capa MTP incluida.
- Memoria n-gram (PLE) para mejorar la coherencia en secuencias largas mediante bigramas y trigramas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: con 1.048.576 tokens de contexto, el modelo puede procesar libros completos, expedientes o bases de codigo en una sola pasada sin fragmentacion.
- Asistentes conversacionales de larga duracion: la ventana de contexto permite mantener historiales de conversacion muy extensos, y la tabla n-gram ayuda a mantener coherencia en secuencias largas.
- Procesamiento de imagenes con descripcion textual: la torre de vision en BF16 permite tareas de image-text-to-text como descripcion de capturas, extraccion de informacion de documentos escaneados o analisis de graficos.
- Despliegue en estaciones de trabajo con una sola GPU de consumo: con 15,1 GiB de VRAM cargada en una RTX 5090, es viable en equipos de investigación con GPUs de 24 GB, sin necesidad de clusters.
- Prototipado de aplicaciones multimodales: la licencia Apache-2.0 permite uso comercial y modificacion, adecuado para equipos que necesitan iterar sobre un modelo grande sin coste de licencia.
- Investigacion sobre cuantizacion extrema: el checkpoint sirve como referencia para estudiar el impacto de 2,50 bpw en expertos enrutados frente a las variantes de 3,0, 3,5 y 4,0 bpw de la misma familia.
- Generacion asistida con decodificacion especulativa: la capa MTP a 6 bpw permite acelerar la inferencia en ExLlamaV3 en escenarios de generacion de texto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se incluye panel de perplejidad o KLD: las cuatro variantes se validaron unicamente mediante carga, generacion y verificacion de integridad de tensores. El unico dato de control es que el prompt `What is 17*23?` devuelve 391 en las cuatro variantes. El error relativo de Frobenius en la lectura de la tabla n-gram es de 0,0655 (6,55%) sobre 16.384 filas muestreadas.

## Requisitos de hardware

- VRAM cargada medida: 15,1 GiB en una RTX 5090 con cache de 2.000 tokens (trunk de 16,28 GiB; la tabla n-gram de 9,84 GiB se transmite desde host y no ocupa VRAM).
- Cabe en GPUs de consumo de 24 GB (estimado), en 32 GB (medido) y en 48 GB (estimado). Las entradas de 24 y 48 GB son estimaciones a partir del footprint cargado; solo se midio la columna de 32 GB.
- GPU recomendadas: RTX 5090 (medida), GPUs de 24 GB o mas en general; no se especifican modelos A100/H100 en la informacion disponible.
- Despliegue: requiere ExLlamaV3 1.6.7 con el parche `qwen4-exllamav3.patch` incluido en el repo, que registra `Qwen4MoeForConditionalGeneration`, acepta filas n-gram de 128 y anade los kernels trellis de longitud 128. No se mencionan vLLM, llama.cpp, Ollama ni TGI como soportados.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Cuantizacion | VRAM | Licencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-2.5bpw (este) | 56,8 B / ~3 B | 1.048.576 | EXL3 2,50 bpw expertos | 15,1 GiB | Apache-2.0 |
| Qwen4-35B-A3B-EXL3-3bpw | 56,8 B / ~3 B | 1.048.576 | EXL3 3,0 bpw expertos | no disponible (trunk 18,16 GiB) | Apache-2.0 |
| Qwen4-35B-A3B-EXL3-3.5bpw | 56,8 B / ~3 B | 1.048.576 | EXL3 3,5 bpw expertos | no disponible (trunk 20,03 GiB) | Apache-2.0 |
| Qwen4-35B-A3B-EXL3-4bpw | 56,8 B / ~3 B | 1.048.576 | EXL3 4,0 bpw expertos | no disponible (trunk 21,91 GiB) | Apache-2.0 |

Las alternativas de la misma categoria fuera de la familia LibertAIDAI no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- No se ha publicado panel de perplejidad ni KLD: la tabla de bpw debe tratarse como una escala de tamano/calidad, no como calidad de tarea medida. La variante de 2,50 bpw es la mas agresiva de la familia y, por tanto, la de mayor riesgo de degradacion.
- La tabla n-gram se transmite desde memoria host o disco en tiempo de ejecucion; el rendimiento dependera del ancho de banda de host y del almacenamiento, no solo de la GPU.
- Requiere un build parcheado de ExLlamaV3 (1.6.7 + patch); no funciona con versiones estandar ni con otros runtimes sin adaptacion.
- Sesgos conocidos del modelo base: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplicable el riesgo habitual de los modelos generativos.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- Uso comercial permitido por Apache-2.0, heredada del modelo base; se incluyen licencia, tokenizer y processor oficiales.
- El repo reporta 8.741.037.459 parametros en safetensors, cifra que no coincide con los 56,8 B declarados en la model card; probablemente refleja solo los tensores materializados, pero conviene verificarlo antes de dimensionar despliegues.

## Enlaces

- Hugging Face: https://huggingface.co/LibertAIDAI/Qwen4-35B-A3B-EXL3-2.5bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Coleccion NVFP4 + EXL3: https://huggingface.co/collections/LibertAIDAI/qwen4-35b-a3b-nvfp4-exl3-6b12f53794c117a6b7ccb4cc
- Variante 3,0 bpw: https://huggingface.co/LibertAIDAI/Qwen4-35B-A3B-EXL3-3bpw
- Variante 3,5 bpw: https://huggingface.co/LibertAIDAI/Qwen4-35B-A3B-EXL3-3.5bpw
- Variante 4,0 bpw: https://huggingface.co/LibertAIDAI/Qwen4-35B-A3B-EXL3-4bpw
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
