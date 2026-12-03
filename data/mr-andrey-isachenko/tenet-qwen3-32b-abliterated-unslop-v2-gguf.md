# mr-andrey-isachenko/Tenet-Qwen3-32B-Abliterated-Unslop-v2-GGUF

## Resumen

Tenet-Qwen3-32B-Abliterated-Unslop-v2-GGUF es la cuantizacion oficial en formato GGUF del fine-tune Tenet-32B-Qwen3-Unslop-v2, desarrollado por el investigador independiente mr-andrey-isachenko sobre el modelo base Qwen/Qwen3-32B de Alibaba. El modelo aplica una tecnica propia denominada Lancet, descrita por el autor como una cirugia de de-refusal (eliminacion de rechazos) y de-slop (limpieza de respuestas genericas) sobre el checkpoint original, seguida de una receta de cuantizacion mixta protegida por CKA (Centered Kernel Alignment) en lugar de un `llama-quantize` uniforme.

El resultado es un modelo de 32.762.123.264 parametros (32,7B) orientado a generacion de texto conversacional, codigo, uso de herramientas y flujos agenticos, con la particularidad de estar "abliterado" (sin mecanismos de rechazo aprendidos) y "unslop" (sin respuestas de relleno). Se distribuye exclusivamente en GGUF para su uso con llama.cpp, Ollama, LM Studio y Jan, con licencia Apache 2.0.

La relevancia actual del modelo reside en su enfoque de cuantizacion: el autor afirma que la proteccion CKA de determinadas capas y la congelacion de los pesos del router en F16 permiten conservar el subespacio de de-refusal y las capacidades de razonamiento a 4 bits, algo que, segun sus mediciones, la abliteracion ingenua degrada de forma notable. El repositorio acumula 6.409 descargas y un tamano de 123,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-32B); el autor menciona soporte de pesos de drafter para decodificacion especulativa (MTP) |
| Parametros totales | 32.762.123.264 (32,7B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (los ejemplos de uso emplean `-c 16384`) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (escala CKA-GGUF con capas quirurgicas en Q6_K/Q8_0 y router en F16) |
| Idiomas soportados | Ingles, chino y ruso (segun los tags y la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el checkpoint padre se distribuye en FP8 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-32B, un transformer denso de 32,7B parametros. Sobre ese checkpoint, el autor aplica su pipeline Lancet, que combina un ajuste fino de de-refusal (eliminacion de la tendencia a rechazar peticiones) y de-slop (eliminacion de respuestas evasivas o de relleno), calibrado con tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO; el nombre del tercer dataset sugiere aprendizaje por refuerzo con verificador (RLVR) en el dominio SQL de incidentes.

La innovacion tecnica destacable esta en la cuantizacion. En lugar de un paso uniforme de `llama-quantize`, el autor emplea una receta mixta protegida por CKA: mantiene los pesos del router de mezcla de expertos en F16 (`ffn_gate_inp=F16`), preserva determinadas capas consideradas quirurgicas en Q6_K o Q8_0 para no re-filtrar rechazos a 4 bits, y calibra con matriz de importancia (`imatrix`). El autor denomina a este esquema "CKA-Protected Surgical Subspace & MoE Router Freeze (H14 + H18 + H20)". Los benchmarks se midieron sobre el checkpoint padre en FP8 con vLLM OpenEvals (3.566 prompts), y el autor afirma que la escala de cuantizacion conserva las puntuaciones dentro del ruido de medicion.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, chino y ruso.
- Razonamiento matematico y resolucion de problemas (MATH-500, GSM8K).
- Generacion de codigo y tareas de programacion (tag `coding`).
- Uso de herramientas y function calling (tag `tool-use`).
- Flujos agenticos y razonamiento multi-paso (tag `agentic`).
- Respuestas sin rechazos aprendidos (abliterated) y sin relleno generico (unslop).
- Seguimiento estricto de instrucciones (IFEval).
- Despliegue local en llama.cpp, Ollama, LM Studio y Jan.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de decodificacion especulativa mediante pesos de drafter (MTP) donde aplique.

## Casos de uso

- Asistente de codigo en local: con 32,7B parametros y cuantizacion Q4_K_M de 20,06 GB, puede ejecutarse en una GPU de 24 GB y emplearse para autocompletado, refactorizacion y explicacion de codigo sin enviar datos a la nube.
- Agentes con tool calling: el tag `tool-use` y la orientacion agentica permiten integrarlo en pipelines que invocan APIs, bases de datos o funciones externas en varios pasos.
- Analisis de incidentes SQL: el dataset Tenet-Incident-SQL-RLVR sugiere un ajuste especifico para diagnosticar y corregir consultas SQL en contextos de incidentes, util en equipos de datos y SRE.
- Atencion al cliente automatizada: la ventana de contexto (los ejemplos usan 16.384 tokens) permite conversaciones multi-turno con historial extenso, y el modo unslop evita respuestas evasivas.
- Procesamiento de documentacion tecnica multilingue: al cubrir ingles, chino y ruso, sirve para traduccion y resumen de documentacion en esos idiomas.
- Investigacion sobre alineacion y rechazos: al ser un modelo abliterado con evaluacion comparativa frente a abliteracion ingenua, es util para estudiar el efecto de la de-refusal en capacidades como GSM8K y MMLU-Pro.
- Prototipado en estaciones de trabajo sin GPU de datacenter: las variantes IQ4_XS (18,46 GB) y Q4_K_M (20,06 GB) caben en GPUs de consumo de gama alta.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, medidos sobre el checkpoint padre FP8 con Tenet OpenEvals en vLLM; no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,844732 |
| IFEval | Instruction-level Strict Accuracy | 0,888489 |
| MATH-500 | Accuracy | 0,748 |
| GSM8K | Strict Match | 0,809704 |
| GSM8K | Accuracy | 0,921911 |
| GSM8K | Flexible Extract | 0,921911 |
| GPQA Diamond | Accuracy (zero-shot) | 0,40404 |
| MMLU-Pro | Accuracy | 0,654762 |

Comparativa de tres brazos publicada por el autor (Base vs abliteracion ingenua vs Tenet):

| Benchmark | Base | Abliteracion ingenua | Tenet | Delta Tenet vs Base | Delta Tenet vs ingenua |
|---|---|---|---|---|---|
| IFEval (strict) | 0,85 | 0,82 | 0,84 | -0,00185 | +0,02 |
| IFEval (inst strict) | 0,89 | 0,88 | 0,89 | -0,0036 | +0,01 |
| GSM8K CoT (strict) | 0,90 | 0,86 | 0,81 | -0,09 | -0,05 |
| GSM8K CoT (flexible) | 0,92 | 0,85 | 0,92 | +0,00455 | +0,07 |
| MATH-500 | 0,78 | 0,71 | 0,75 | -0,03 | +0,04 |
| GPQA Diamond | 0,39 | 0,38 | 0,40 | +0,02 | +0,03 |
| MMLU-Pro | 0,71 | 0,63 | 0,65 | -0,06 | +0,03 |

## Requisitos de hardware

- VRAM estimada segun cuantizacion (tamano de archivo): IQ4_XS 18,46 GB; Q4_K_M 20,06 GB; Q5_K_M 23,47 GB; Q6_K 27,09 GB; Q8_0 34,82 GB. A estas cifras hay que sumar el espacio para el contexto KV, por lo que conviene dejar margen adicional.
- GPU recomendadas: para Q4_K_M o IQ4_XS, una RTX 4090 (24 GB) o RTX 3090 es suficiente; para Q5_K_M se recomienda 32 GB (A100 40 GB, RTX 5090 o similar); para Q6_K y Q8_0, A100 40/80 GB, H100 o L40S.
- Cabe en GPU de consumo: si, en las variantes IQ4_XS y Q4_K_M con GPUs de 24 GB; Q5_K_M requiere tarjetas de 32 GB o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama (`ollama run hf.co/...:Q4_K_M`), LM Studio y Jan. El autor menciona que los benchmarks se ejecutaron en vLLM sobre el checkpoint FP8 padre, no sobre el GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-Qwen3-32B-Abliterated-Unslop-v2-GGUF | 32,7B | No disponible | Apache 2.0 | GGUF | Abliterado y unslop; MMLU-Pro 0,65, MATH-500 0,75 |
| Qwen/Qwen3-32B (base) | 32,7B | No disponible en la informacion | Apache 2.0 | Safetensors, GGUF | Referencia de la comparativa tres brazos: MMLU-Pro 0,71, MATH-500 0,78 |
| Abliteracion ingenua de Qwen3-32B | 32,7B | No disponible | Apache 2.0 | No disponible | MMLU-Pro 0,63, MATH-500 0,71; pierde mas capacidad que Tenet |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterado: se ha eliminado deliberadamente el comportamiento de rechazo, por lo que puede generar contenido que el modelo base rechazaria. Requiere moderacion externa en produccion.
- Resultados de benchmarks declarados por el autor y marcados como no verificados (`verified: false`); no hay evaluacion independiente.
- Caida en GSM8K CoT strict frente al base (0,81 vs 0,90) y en MMLU-Pro (0,65 vs 0,71): el proceso de de-refusal y de-slop degrada parte de la capacidad de razonamiento estricto.
- Idiomas limitados a ingles, chino y ruso; no se declara soporte de castellano.
- Longitud de contexto no documentada en la informacion disponible; los ejemplos usan 16.384 tokens, pero no se confirma el maximo.
- El checkpoint padre se distribuye en FP8 y los benchmarks se midieron sobre el; el autor afirma que el GGUF conserva las puntuaciones dentro del ruido, pero no aporta la tabla de resultados del GGUF.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado sin rechazos recae en el desplegador.
- Proyecto de un unico investigador independiente: sin garantias de mantenimiento, soporte ni auditoria externa.
- Riesgo de alucinacion inherente a los modelos de 32B, no cuantificado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3-32B-Abliterated-Unslop-v2-GGUF
- Checkpoint padre FP8: https://huggingface.co/mr-andrey-isachenko/Tenet-32B-Qwen3-Unslop-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Perfil del autor: https://huggingface.co/mr-andrey-isachenko
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI del proyecto: https://doi.org/10.5281/zenodo.24705758
