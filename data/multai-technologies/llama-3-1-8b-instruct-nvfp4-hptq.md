# MultAI-Technologies/Llama-3.1-8B-Instruct-NVFP4-HPTQ

## Resumen

Llama-3.1-8B-Instruct-NVFP4-HPTQ es una cuantización del modelo meta-llama/Llama-3.1-8B-Instruct realizada por MultAI-Technologies mediante su motor MultAI NEXUS Edge, con el esquema HPTQ-NVFP4 (instrucción nativa sm_120a m16n8k64.kind::mxf4nvf4). El modelo base es un transformer decoder-only de 8 mil millones de parámetros con ventana de contexto de 128K tokens; la versión cuantizada ocupa 4.751.307.312 parámetros de pesos en el Hub (5,3 GB de repositorio) y reduce el consumo de VRAM de 15.316,5 MiB en BF16 a 4.918,5 MiB en la variante INT4.

La relevancia de esta ficha está en su orientación al despliegue en GPU de consumo: el autor publica resultados verificados en RTX 4090 y RTX 5090 con latencias de decodificación de 43-55 tok/s y una divergencia media (KLD) de 0,107-0,112 frente al modelo BF16. El repositorio se distribuye como GGUF y se ejecuta con la CLI propia `nexus-cli`, con soporte de KV cache cuantizada (k8v4) y decodificación especulativa vía SpecNgram.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del modelo base Llama 3.1 8B Instruct) |
| Parámetros totales | 8B en el modelo base; 4.751.307.312 en los pesos publicados |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; `--max-seq 8192` en el ejemplo de quickstart; el modelo base soporta hasta 128K |
| Tipos de cuantización | NVFP4 (HPTQ-NVFP4); variantes citadas en benchmarks: HPTQ-INT4, SmoothRot-NVFP4, llama.cpp Q4_K_M e IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 |
| Formato de pesos | GGUF (+ tokenizer.json) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B Instruct: un transformer decoder-only con atención agrupada por consultas (GQA), prenormalización RMSNorm, activaciones SwiGLU y RoPE. El modelo base fue entrenado por Meta y afinado por instrucciones; los datos concretos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están detallados en la información proporcionada.

La aportación de esta versión es exclusivamente de cuantización: MultAI-Technologies aplica su método HPTQ con precisión NVFP4, apuntando a la instrucción nativa sm_120a m16n8k64.kind::mxf4nvf4, propia de GPUs Blackwell. La model card reporta métricas de fidelidad frente al modelo BF16: KLD medio de 0,10762 en RTX 4090 y 0,11158 en RTX 5090 para la variante HPTQ-INT4, y de 0,65575 para SmoothRot-NVFP4, lo que indica que las variantes HPTQ conservan mejor la distribución del modelo original. No se describen detalles del procedimiento de calibración ni del conjunto de datos empleado para cuantizar.

## Capacidades

- Generación de texto e instrucciones en inglés (capacidad heredada del modelo base Llama 3.1 8B Instruct).
- Razonamiento y respuesta a preguntas conversacionales de múltiples turnos.
- Generación y asistencia de código, si bien la model card no documenta benchmarks específicos sobre esta versión cuantizada.
- Soporte de tool calling y function calling (en principio conservado del modelo base; no hay verificación publicada específica para esta cuantización).
- Ejecución local en GPUs de consumo con KV cache cuantizada (k8v4) mediante `nexus-cli`.
- Decodificación especulativa opcional mediante SpecNgram (variantes con sufijo SpecNgram en los benchmarks).
- No se documentan capacidades de visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Despliegue de asistente conversacional en estación de trabajo con RTX 4090: la cuantización reduce la VRAM a 4.918,5 MiB (frente a 15.316,5 MiB en BF16), permitiendo mantener el modelo residente en memoria junto con otras cargas y con decodificación de 52,26 tok/s.
- Servicios de generación de texto de baja latencia en RTX 5090: 54,81 tok/s de decodificación y 219,63 tok/s de prefill en HPTQ-INT4, adecuado para aplicaciones interactivas de un solo usuario o pocos usuarios simultáneos.
- Entornos con restricción energética: el autor reporta 0,222-0,256 tok/J en HPTQ-INT4 y 0,1345 tok/J en SmoothRot-NVFP4 en RTX 5090, útil si se prioriza el consumo por token generado.
- Prototipado e investigación de cuantización: los datos de KLD medio permiten evaluar el compromiso fidelidad/velocidad entre HPTQ-INT4 y SmoothRot-NVFP4 sin reentrenar el modelo.
- Integración en pipelines de CI/CD para tareas auxiliares (resúmenes de diffs, generación de mensajes de commit) mediante la CLI `nexus-cli` con `--max-seq 8192` y KV cache k8v4.
- Evaluación comparativa de motores de inferencia: la model card publica resultados que permiten comparar NEXUS Edge frente a llama.cpp (Q4_K_M e IQ4_XS) en la misma RTX 5090, con 284,97 y 305,33 tok/s de decodificación respectivamente para llama.cpp.

## Benchmarks y rendimiento

Los únicos datos publicados son los resultados de rendimiento por GPU del autor (no hay benchmarks académicos como MMLU, HumanEval o GSM8K):

| GPU | Motor / formato | Prefill (tok/s) | Decode (tok/s) | Energía (tok/J) | VRAM (MiB) | KLD medio vs BF16 |
|---|---|---|---|---|---|---|
| RTX 4090 (24 GB) | PyTorch-2.8-BF16-SDPA | 587,02 | 43,09 | 0,2183 | 15.316,5 | n/a |
| RTX 4090 (24 GB) | NEXUS-Edge-v050-HPTQ-INT4 | 226,25 | 52,26 | 0,2559 | 4.918,5 | 0,10762 |
| RTX 4090 (24 GB) | NEXUS-Edge-v050-HPTQ-INT4-SpecNgram | 226,1 | 44,18 | 0,2393 | 4.918,5 | n/a |
| RTX 5090 (32 GB) | PyTorch-2.8-BF16-SDPA | 904,19 | 81,58 | 0,2573 | 15.316,5 | n/a |
| RTX 5090 (32 GB) | NEXUS-Edge-v050-HPTQ-INT4 | 219,63 | 54,81 | 0,222 | 4.918,5 | 0,11158 |
| RTX 5090 (32 GB) | NEXUS-Edge-v050-HPTQ-INT4-SpecNgram | 219,39 | 43,09 | 0,1847 | 4.918,5 | n/a |
| RTX 5090 (32 GB) | NEXUS-Edge-v050-SmoothRot-NVFP4 | 209,17 | 37,35 | 0,1347 | 5.518,3 | 0,65575 |
| RTX 5090 (32 GB) | NEXUS-Edge-v050-SmoothRot-NVFP4-SpecNgram | 208,97 | 33,73 | 0,1345 | 5.518,3 | n/a |
| RTX 5090 (32 GB) | llama.cpp-Q4_K_M | 12.350,43 | 284,97 | 1,6117 | n/a | n/a |
| RTX 5090 (32 GB) | llama.cpp-IQ4_XS | 13.643,86 | 305,33 | 1,9301 | n/a | n/a |

## Requisitos de hardware

- VRAM estimada: 4.918,5 MiB para las variantes HPTQ-INT4 y 5.518,3 MiB para SmoothRot-NVFP4, según la model card; el modelo BF16 de referencia ocupa 15.316,5 MiB.
- GPUs recomendadas por el autor: RTX 4090 (24 GB) y RTX 5090 (32 GB). La instrucción nativa sm_120a apunta a arquitectura Blackwell; no se documenta compatibilidad con otras GPUs.
- Cabe en GPU de consumo de gama alta (RTX 4090, RTX 5090) con amplio margen de VRAM.
- Opciones de despliegue: `nexus-cli` (motor MultAI NEXUS Edge) con pesos GGUF y `tokenizer.json`; el autor también publica cifras de llama.cpp (Q4_K_M, IQ4_XS) sobre el modelo, aunque no especifica si esos pesos se incluyen en el repositorio. No se menciona soporte de vLLM, TGI, Ollama ni llama.cpp como vía oficial para esta cuantización concreta.
- Latencia/throughput: 52,26 tok/s de decodificación en RTX 4090 y 54,81 tok/s en RTX 5090 con HPTQ-INT4; prefill de 219,63-226,25 tok/s. SpecNgram reduce ligeramente la decodificación (43-44 tok/s) pero mejora la eficiencia energética en RTX 5090 (0,1847 tok/J).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MultAI Llama-3.1-8B-Instruct-NVFP4-HPTQ | 8B (4,75B en pesos publicados) | no disponible (base: 128K) | llama3.1 | GGUF | Cuantizado con NEXUS Edge HPTQ; KLD 0,107-0,112 vs BF16 |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128K | llama3.1 | safetensors | Modelo base de referencia en BF16; 15,3 GB de VRAM |
| Llama-3.1-8B-Instruct en llama.cpp Q4_K_M | 8B | 128K | llama3.1 | GGUF | 284,97 tok/s de decode en RTX 5090 según la model card |
| Llama-3.1-8B-Instruct en llama.cpp IQ4_XS | 8B | 128K | llama3.1 | GGUF | 305,33 tok/s de decode en RTX 5090 según la model card |

## Limitaciones y advertencias

- La model card no documenta sesgos ni evaluación de seguridad; al ser una cuantización del modelo base, conserva los sesgos del mismo y añade posibles degradaciones por cuantización (KLD medio 0,107-0,112 en HPTQ, 0,656 en SmoothRot).
- Riesgo de alucinación no cuantificado: no hay benchmarks de veracidad publicados para esta versión.
- Idiomas soportados no disponibles en la ficha; el modelo base es principalmente inglés.
- Longitud de contexto efectiva no documentada; el ejemplo de arranque limita `--max-seq` a 8192, por debajo de los 128K del modelo base.
- Requiere la librería `multai-nexus-edge` y, para el aprovechamiento del formato NVFP4, instrucciones nativas sm_120a; el rendimiento en GPUs no Blackwell no está verificado.
- Licencia llama3.1: su uso comercial está sujeto a la licencia de Meta para Llama 3.1, que incluye condiciones y umbrales de usuarios activos mensuales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; el autor no aporta dataset de calibración ni procedimiento reproducible de cuantización.
- La model card no especifica los pesos exactos incluidos (NVFP4, INT4 o SmoothRot) ni los ficheros GGUF concretos del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MultAI-Technologies/Llama-3.1-8B-Instruct-NVFP4-HPTQ
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
