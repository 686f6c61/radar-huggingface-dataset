# Aitherium/AitherApex-552B-1214-MixedV3-Hadamard

## Resumen

AitherApex-552B-1214-MixedV3-Hadamard es una cuantizacion de precision mixta del modelo MoE deepseek-ai/DeepSeek-V4.1-Flash-1214 publicada por Aitherium el 16 de diciembre de 2026. Con 552B parametros nominales y un total de 249,43 GB en disco, el artefacto combina rotacion Fast Walsh-Hadamard por bloques de 128 elementos (H_128), asignacion convexa Zipf de precision por expertos (MCKP en tres niveles) y una tabla Engram comprimida a 2,50 bits con PTQ2_A32. Incluye 10.704 expertos "calientes" en MXFP4 nativo sin perdida, 992 en H_128 + PTQ2_A32 y 34.384 en H_128 + PTQ2_0, sin ningun experto a 1 bit.

El objetivo declarado es ofrecer maxima fidelidad frente al modelo BF16 teacher en un espacio de disco restringido: segun el autor, 0,0884 KLD (desviacion estandar 0,0029), 5,6435 de perplejidad y 88,28% de Top-1 coincidente frente a BF16, con 0 NaNs, superando a Unsloth UD-IQ1_M en todas las metricas con 0,97 GB menos de disco. Su relevancia actual es practica: permite desplegar un modelo MoE de la familia DeepSeek V4.1 en entornos con alrededor de 64 GB de RAM por slab y GPU H100 o Graviton 5, siempre mediante el runtime propio awzeal-core.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) derivada de DeepSeek V4.1, con cuantizacion de precision mixta y rotacion Hadamard por bloques de 128 |
| Parametros totales | 552B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la evaluacion empírica usa una ventana de 512 tokens por chunk) |
| Tipos de cuantizacion | MXFP4 nativo, PTQ2_A32 (2,50 bits, asimetrico 4 x g=32, ggml_type 145), PTQ2_0, H_128 + PTQ2_A32, H_128 + PTQ2_0; tabla Engram PTQ2_A32 |
| Idiomas soportados | en, zh |
| Licencia | orrl-1.0 (categoria "other") |
| Formato de pesos | GGUF (biblioteca gguf, runtime awzeal-core) |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado desde cero, sino de una cuantizacion post-entrenamiento (PTQ) del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, que es un transformer MoE. El proceso de compresion se estructura en tres componentes. Primero, una rotacion Fast Walsh-Hadamard por bloques de 128 elementos (H_128) aplicada con un kernel fusionado de 1 warp y flag LB2_FLAG_HADAMARD_128 = 8, que ecualiza los valores y reduce el error de cuantizacion. Segundo, una asignacion convexa Zipf global de tres niveles mediante MCKP, que reparte los bits entre los expertos enrutados segun su sensibilidad medida.

Los 384/384 expertos se mantienen sin poda: 10.704 reciben MXFP4 nativo sin perdida, 992 reciben H_128 + PTQ2_A32 y 34.384 reciben H_128 + PTQ2_0. La tabla Engram se comprime a 2,50 bits (PTQ2_A32, 61,45 GB) frente a los 208,90 GB de Q8_0; el autor afirma en una ablacion controlada que este cambio solo anade +0,0013 KLD (0,2 sigma) y libera 49,15 GB que se reinvierten en los expertos enrutados. Los componentes del backbone y la tabla Engram suman 187,98 GB y 61,45 GB respectivamente. No se informa del numero de tokens de entrenamiento, de la composicion del dataset ni de si hubo RLHF o DPO; en las etiquetas del repositorio aparecen tecnicas como imatrix, io-uring y dspark.

## Capacidades

- Generacion de texto autoregresiva en un pipeline declarado `text-generation`, con soporte para contenido en razonamiento, matematicas, codigo y prosa tecnica segun el corpus de evaluacion empleado (Python, CUDA, pruebas matematicas, SQL, Rust, C, redes Linux, logica y prosa tecnica en chino).
- Razonamiento tecnico y codigo: el autor evalua dominios de codigo y demostraciones matematicas.
- Uso de herramientas: el corpus de evaluacion incluye JSON tool-calling; no se detallan formatos nativos de function calling.
- Multilingue limitado a ingles y chino (en, zh) segun la model card.
- Capacidad de contexto largo: no confirmada en la informacion disponible; la evaluacion de calidad usa ventanas de 512 tokens.
- Formato GGUF desplegable con el runtime awzeal-core; el repo se anuncia optimizado para slabs de 64 GB de RAM.
- No se declaran capacidades de vision ni de audio.

## Casos de uso

- Asistencia en ingenieria de software: generacion y revision de codigo en Python, Rust, C y CUDA, aprovechando el dominio y las capacidades MoE para respuestas largas y tecnicas; la evaluacion del autor cubre explicitamente estos lenguajes.
- Razonamiento matematico y pruebas formales: el modelo se evalua con pruebas matematicas y logica, y su Top-5 del 99,71% frente a BF16 indica que las respuestas correctas suelen quedar dentro de las alternativas mas probables.
- Atencion al cliente y soporte multilingue en ingles y chino: conversaciones tecnicas bilingues en dominios especializados.
- Generacion de JSON y llamadas a herramientas: el corpus incluye tool-calling JSON, por lo que es adecuado como backend de funciones en pipelines de automatizacion.
- Analisis de configuracion de redes y SQL: la evaluacion cubre SQL y redes Linux, util para asistentes de consultas y diagnostico.
- Despliegues en hardware no-GPU de gran memoria: el formato GGUF y la etiqueta 64gb-ram indican compatibilidad con servidores de CPU con io-uring y slabs de 64 GB, para inferencia batch o entornos sin GPU.
- Investigacion sobre tecnicas de cuantizacion: el modelo sirve como referencia reproducible de comparacion KLD/PPL frente a BF16 y frente a cuantizaciones IQ de terceros.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 2.040 posiciones de tokens evaluadas contra el BF16 teacher (8 chunks x 512 de contexto, segunda mitad puntuada; PPL BF16 = 5,4768):

| Modelo | Disco total | PPL | KLD medio ± SE | Top-1 igual | Top-5 | NaNs |
|---|---|---|---|---|---|---|
| BF16 teacher | 514,57 GB | 5,4768 | 0,0000 | 100,00% | 100,00% | 0 |
| AitherApex-552B-1214-MixedV3-Hadamard (este) | 249,43 GB | 5,6435 | 0,0884 ± 0,0029 | 88,28% | 99,71% | 0 |
| Unsloth UD-IQ1_M (Engram Q8_0) | 348,71 GB | 5,8731 | 0,1079 ± 0,0040 | 87,84% | no disponible | 0 |
| Unsloth UD-IQ1_M (Engram IQ4_NL) | 250,40 GB | 5,8694 | 0,1093 ± 0,0040 | 87,45% | no disponible | 0 |
| AitherApex v3.0 (PTQ2_A32 uniforme) | 243,20 GB | 5,7970 | 0,1213 ± 0,0048 | 86,27% | 98,38% | 0 |
| Unsloth UD-IQ1_S | 232,98 GB | 6,1663 | 0,1437 ± 0,0052 | 84,46% | no disponible | 0 |
| AitherApex-MixedImatrix-Full384 (v2) | 249,56 GB | 6,4583 | 0,2748 ± 0,0085 | 80,25% | 95,98% | 0 |
| AitherApex-PTQ1_0-Full384 (v1) | 336,55 GB | 7,5497 | 0,4603 ± 0,0128 | 73,92% | 92,75% | 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Disco: 249,43 GB de pesos totales (187,98 GB de backbone y 61,45 GB de tabla Engram).
- Memoria: el autor indica necesidad de alrededor de 64 GB de RAM para el slab frio y un tiempo de carga fria de 15,4 s.
- GPU: el autor reporta decodificacion de 27,3-28,7 tok/s con 2 x H100, y 49,8 tok/s en Graviton 5.
- GPU de consumo: no se declara soporte; el diseno apunta a servidores y hardware de gran memoria, no a GPUs de consumo.
- Despliegue: runtime propio awzeal-core (repositorio github.com/Aitherium/awzeal-core), con GGUF y posibles etiquetas de io-uring y slabs de 64 GB; no se declaran compatibilidades con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: solo los datos de tok/s anteriores; no se informa del tiempo hasta el primer token.

## Comparativa con modelos similares

| Modelo | Tamano en disco | KLD vs BF16 | Top-1 vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AitherApex-552B-1214-MixedV3-Hadamard | 249,43 GB | 0,0884 | 88,28% | orrl-1.0 | Hugging Face + awzeal-core |
| Unsloth UD-IQ1_M | 250,40 GB | 0,1093 | 87,45% | la del modelo base, no disponible | GGUF estandar |
| Unsloth UD-IQ1_S | 232,98 GB | 0,1437 | 84,46% | la del modelo base, no disponible | GGUF estandar |
| AitherApex-PTQ1_0-Full384 | 336,55 GB | 0,4603 | 73,92% | orrl-1.0 | Hugging Face |

La comparacion con DeepSeek-V4.1-Flash-1214 sin cuantizar no se detalla en la informacion disponible.

## Limitaciones y advertencias

- Evaluacion autopublicada por el autor: los resultados KLD, PPL y Top-1 no han sido replicados de forma independiente.
- El corpus de evaluacion es pequeno (2.040 posiciones de tokens, ventanas de 512) y no mide tareas generativas completas como HumanEval o MMLU.
- Requiere el runtime propietario awzeal-core y, segun las etiquetas, kernels y formatos propios (por ejemplo PTQ2_A32, ggml_type 145); no es portable a llama.cpp estandar sin soporte adicional.
- Licencia orrl-1.0 de categoria "other": es necesario revisar el archivo LICENSE del repositorio antes de cualquier uso comercial.
- El modelo base solo declara ingles y chino; el rendimiento en castellano no esta documentado.
- No se declara la longitud de contexto soportada, por lo que no se puede asumir contexto largo en produccion.
- Al ser un proceso post-entrenamiento agresivo (2,50 bits en la tabla Engram) pueden aparecer errores especificos en dominios no representados en la evaluacion, pese a los 0 NaNs reportados.
- Riesgo general de alucinacion propio de modelos MoE de texto; no se aportan datos sobre sesgos.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validacion comunitaria es minima.

## Enlaces

- Hugging Face: https://huggingface.co/Aitherium/AitherApex-552B-1214-MixedV3-Hadamard
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Runtime awzeal-core: https://github.com/Aitherium/awzeal-core
- Variante de velocidad alta: https://huggingface.co/Aitherium/AitherApex-552B-1214-PTQ1_0-Full384
- Variante imatrix: https://huggingface.co/Aitherium/AitherApex-552B-1214-MixedImatrix-Full384
- Modelo para una GPU (12-32 GB): https://huggingface.co/Aitherium/AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE
- Modelo para una GPU (12-32 GB): https://huggingface.co/Aitherium/AitherCore-14B-Hadamard-PTQ2_A32
