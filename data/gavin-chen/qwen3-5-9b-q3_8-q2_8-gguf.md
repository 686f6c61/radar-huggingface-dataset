# Gavin-chen/Qwen3.5-9B-Q3_8-Q2_8-GGUF

## Resumen

Qwen3.5-9B-Q3_8-Q2_8-GGUF es un conjunto de checkpoints GGUF pre-cuantizados del modelo Qwen3.5-9B, publicados por el usuario Gavin-chen. No se trata de un modelo nuevo, sino de una recuantización del archivo Qwen3.5-9B-Q4_K_S.gguf de Unsloth (base_model: unsloth/Qwen3.5-9B-GGUF) mediante una familia propia de cuantización de microbloques asimétrica y sin sesgo, con QK = 256 y precisión mixta estática por defecto.

El objetivo es ofrecer variantes de 2 a 3 bits por peso (formatos Q3_8, Q3_16, Q2_8 y Q2_16) que ocupen entre 3,23 y 4,21 GiB, de modo que un modelo de unos 8.950 millones de parámetros pueda ejecutarse íntegramente en GPU de consumo con 8 GB de VRAM, como una RTX 4060. La propuesta es relevante ahora porque introduce un formato de cuantización propietario que requiere un fork específico de llama.cpp y busca mantener la fidelidad frente a Q4_K_S mejorando el rendimiento de inferencia.

El repositorio tiene un tamaño total de 15,8 GB, acumula 726 descargas y se publicó el 25 de diciembre de 2026, con última actualización el 28 de diciembre de 2026. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada |
| Parametros totales | 8.953.803.264 (segun metadatos del Hub) |
| Parametros activos | No disponible (no se indica si es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q3_8 (3,5625 bpw), Q3_16 (3,3125 bpw), Q2_8 (2,5625 bpw), Q2_16 (2,3125 bpw); recuantizado desde Q4_K_S con imatrix |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); requiere el fork Gavin0725/llama.cpp-q3_8 |

## Arquitectura y entrenamiento

La ficha disponible no documenta la arquitectura interna de Qwen3.5-9B ni su proceso de entrenamiento: no se especifican tipo de transformer, número de capas, cabezas de atención, composición del dataset, tokens de entrenamiento ni si se aplicó RLHF o DPO. Lo único verificable es el número de parámetros (8.953.803.264) y que el modelo base es la versión GGUF de Unsloth.

La innovación técnica documentada corresponde al proceso de cuantización, no al entrenamiento. Los checkpoints se generan con una familia de cuantización de microbloques con QK = 256, estructura SoA (structure of arrays) duplicada, alineación a 2 bytes y precisión mixta estática por defecto, sin dependencias de kernels IQ. El autor recalca que se trata de una cuantización asimétrica de libro de códigos en espejo y "zero-bias", aplicada sobre Q4_K_S con la matriz de importancia imatrix_unsloth.gguf_file. Los formatos Q3_8, Q3_16, Q2_8 y Q2_16 no son compatibles con llama.cpp upstream: exigen el fork Gavin0725/llama.cpp-q3_8, aunque existe una discusión RFC (#35883) y un PR orientado a CPU (#35964) en el repositorio oficial.

## Capacidades

- Generación de texto conversacional: la etiqueta conversational y el uso con llama-cli -cnv indican soporte de chat multi-turno.
- Razonamiento y conocimiento general: heredados de Qwen3.5-9B, aunque la ficha no detalla capacidades específicas.
- Generación de código y matemáticas: no confirmado en la información disponible.
- Tool calling y function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponibles (el campo de idiomas está vacío).
- Capacidades especiales: no se mencionan modo thinking, visión ni audio.

## Casos de uso

- Inferencia local en GPU de 8 GB: los cuatro formatos caben en una RTX 4060 8 GB con -ngl 99; Q3_8 ocupa 4,21 GiB y Q2_16 3,23 GiB, lo que permite ejecutar un modelo de 9B en equipos de consumo sin descarga a CPU.
- Asistente conversacional en estación de trabajo: con llama-cli -m Qwen3.5-9B-Q3_16.gguf -ngl 99 -cnv se obtiene un chat interactivo a 50,82 t/s de generación en RTX 4060, suficiente para uso personal.
- Evaluación de formatos de cuantización: el repositorio incluye un informe comparativo con PPL, KLD y coincidencia top-1 frente a Q4_K_S, útil para decidir el equilibrio tamaño/calidad antes de desplegar.
- Investigación sobre cuantización de baja precisión: los datos de paridad 0-protection comparan Q3_8, Q3_16, Q2_8 y Q2_16 con IQ3_S, Q3_K, IQ2_XS e IQ2_S, lo que sirve como referencia para estudiar pérdidas de calidad a 2-3 bpw.
- Procesamiento por lotes en CPU o GPU modesta: el PR #35964 está orientado a CPU y el fork permite pp512 de 1.820 a 1.974 t/s en RTX 4060, adecuado para tareas de prefill masivo en entornos con VRAM limitada.
- Integración en pipelines llama.cpp personalizados: al estar en formato GGUF y ser compatible con endpoints_compatible, puede servirse mediante llama-server del fork para prototipos de API local.

## Benchmarks y rendimiento

Datos publicados por el autor en WikiText-2 (50 chunks, c=512, -ngl 99, RTX 4060), comparando con Qwen3.5-9B-Q4_K_S.gguf (5,01 GiB, PPL 7,5640 ± 0,1705):

| Formato | Tamano | BPW efectivo | PPL (50c) | KLD medio vs Q4_K_S | Same Top-1 | CUDA pp512 / tg128 |
|---|---:|---:|---:|---:|---:|---:|
| Q4_K_S (base) | 5,01 GiB | — | 7,5640 | 0,0000 | 100,00% | 1759,1 / 40,39 t/s |
| Q3_8 | 4,18 GiB | 4,0367 | 7,7986 | 0,0689 | 88,75% | 1805,4 / 47,86 t/s |
| IQ3_S | 4,08 GiB | — | 8,0684 | 0,0740 | 87,98% | 1072,9 / 39,27 t/s |
| Q3_K | 4,08 GiB | — | 8,5682 | 0,1250 | 84,65% | 1661,6 / 48,47 t/s |
| Q3_16 | 3,98 GiB | 3,7198 | 7,9501 | 0,0890 | 87,29% | 1824,3 / 50,82 t/s |
| Q2_8 | 3,38 GiB | 3,2548 | 9,8215 | 0,3236 | 75,43% | 1893,5 / 53,49 t/s |
| IQ2_XS / IQ2_S | 3,18 GiB | — | 10,5245 | 0,3834 | 72,76% | 1719,0 / 47,80 t/s |
| Q2_16 | 3,18 GiB | 3,1000 | 11,2164 | 0,4386 | 70,49% | 1898,5 / 55,86 t/s |

En la tabla de ficheros incluidos (precisión mixta por defecto, RTX 4060) el autor reporta Same Top-1 del 89,88% para Q3_8, 87,21% para Q3_16, 77,22% para Q2_8 y 74,23% para Q2_16, con pp512/tg128 de 1974,0/48,45, 1820,1/51,43, 1952,0/55,14 y 1952,4/51,13 t/s respectivamente. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: Q3_8 ≈ 4,21 GiB, Q3_16 ≈ 3,88 GiB, Q2_8 ≈ 3,39 GiB y Q2_16 ≈ 3,23 GiB de pesos; hay que sumar el contexto KV cache, cuyo tamaño no se especifica.
- GPU verificada: RTX 4060 8 GB, con -ngl 99 y todos los pesos en GPU para los cuatro formatos.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM (RTX 4060/4070, RTX 3060 12 GB, A10, L4); en A100/H100 no hay datos publicados.
- Cabe en GPU de consumo: sí, en las cuatro variantes dentro de 8 GB.
- Despliegue: exclusivamente con el fork Gavin0725/llama.cpp-q3_8 (compilación con GGML_CUDA=ON). No es compatible con llama.cpp upstream, Ollama ni vLLM en su estado actual.
- Rendimiento en RTX 4060: prefill de 1.820 a 1.974 t/s y generación de 48 a 55 t/s según formato.

## Comparativa con modelos similares

| Modelo / formato | Tamano | PPL (50c) | Same Top-1 vs Q4_K_S | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Qwen3.5-9B Q3_8 (este repo) | 4,18 GiB | 7,7986 | 88,75% | Apache 2.0 | Requiere fork llama.cpp-q3_8 |
| Qwen3.5-9B IQ3_S | 4,08 GiB | 8,0684 | 87,98% | Apache 2.0 (modelo base) | llama.cpp upstream |
| Qwen3.5-9B Q3_K | 4,08 GiB | 8,5682 | 84,65% | Apache 2.0 (modelo base) | llama.cpp upstream |
| Qwen3.5-9B Q2_8 (este repo) | 3,38 GiB | 9,8215 | 75,43% | Apache 2.0 | Requiere fork llama.cpp-q3_8 |
| Qwen3.5-9B IQ2_XS / IQ2_S | 3,18 GiB | 10,5245 | 72,76% | Apache 2.0 (modelo base) | llama.cpp upstream |
| Qwen3.5-9B Q2_16 (este repo) | 3,18 GiB | 11,2164 | 70,49% | Apache 2.0 | Requiere fork llama.cpp-q3_8 |

En el tramo de 3 bits, Q3_8 y Q3_16 mejoran PPL y fidelidad top-1 frente a IQ3_S y Q3_K con un tamaño de archivo muy similar. En el tramo de 2 bits, Q2_8 supera a IQ2_XS/IQ2_S en calidad con solo 0,20 GiB más, mientras que Q2_16 queda por debajo de IQ2 a igual tamaño.

## Limitaciones y advertencias

- Incompatibilidad con llama.cpp upstream: los formatos Q3_8, Q3_16, Q2_8 y Q2_16 solo cargan en el fork Gavin0725/llama.cpp-q3_8; el PR #35964 sigue abierto y no está integrado.
- Pérdida de calidad medible: frente a Q4_K_S, Q2_8 pierde un 24,57% de coincidencia top-1 y Q2_16 un 29,51%; Q3_8 y Q3_16 quedan en torno al 11-13% de divergencia. Para tareas sensibles a la fidelidad, Q3_8 es el mínimo razonable.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no cuantificado para este modelo; el aumento de PPL en Q2_8 y Q2_16 (9,82 y 11,22 frente a 7,56 de Q4_K_S) sugiere mayor degradación.
- Limitaciones de contexto e idioma: no se especifican ni la ventana de contexto ni los idiomas soportados.
- Licencia: Apache 2.0 según la model card, pero el uso comercial depende también de los términos del modelo base Qwen3.5-9B y de la compatibilidad del fork de llama.cpp.
- Repositorio de baja tracción: 726 descargas y 0 likes; los únicos benchmarks son los del autor, en una sola GPU (RTX 4060) y un único corpus (WikiText-2), sin validación independiente.
- Requiere compilación manual con CMake y CUDA nativa; no hay paquetes precompilados listados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Gavin-chen/Qwen3.5-9B-Q3_8-Q2_8-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
- Fork de llama.cpp: https://github.com/Gavin0725/llama.cpp-q3_8
- Informe de benchmarks: https://github.com/Gavin0725/llama.cpp-q3_8/blob/master/BENCHMARK_REPORT.md
- Discusión RFC en llama.cpp: https://github.com/ggml-org/llama.cpp/discussions/35883
- PR CPU-first: https://github.com/ggml-org/llama.cpp/pull/35964
- Showcase LFM2.5-230M: https://huggingface.co/Gavin-chen/LFM2.5-230M-Q3_8-Q2_8-GGUF
- Showcase Gemma-4-12B-It-QAT: https://huggingface.co/Gavin-chen/gemma-4-12B-it-qat-Q3_8-Q2_8-GGUF
