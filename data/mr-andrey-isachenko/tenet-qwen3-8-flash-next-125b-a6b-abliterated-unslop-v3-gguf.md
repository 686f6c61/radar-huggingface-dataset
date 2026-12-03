# mr-andrey-isachenko/Tenet-Qwen3.8-Flash-Next-125B-A6B-Abliterated-Unslop-v3-GGUF

## Resumen

Tenet-Qwen3.8-Flash-Next-125B-A6B-Abliterated-Unslop-v3-GGUF es una cuantizacion GGUF oficial, realizada por el desarrollador independiente mr-andrey-isachenko, del modelo Tenet-125B-A6B-Qwen3.8-Unslop-v3. Este ultimo es un ajuste fino quirurgico de de-refusal y de-slop (eliminacion de rechazos y de respuestas genericas) aplicado sobre Qwen/Qwen3.8-Flash-Next mediante el motor propio denominado Lancet. El resultado se distribuye como pesos GGUF listos para llama.cpp, Ollama, LM Studio o Jan, con soporte multimodal de imagen a texto.

El modelo emplea una arquitectura Mixture-of-Experts (MoE) con decodificacion especulativa mediante Multi-Token Prediction (MTP) y capacidades de vision. El repositorio declara 179.551.050.368 parametros totales en safetensors, aunque el nombre comercial del modelo hace referencia a 125B con 6B activos (A6B). El contexto de entrenamiento e inferencia no se explicita en la informacion disponible, si bien los ejemplos de arranque recomiendan `-c 16384`, lo que sugiere que 16K tokens es un punto de partida razonable para el despliegue.

Su relevancia actual radica en dos factores. Primero, el autor aplica una receta de cuantizacion mixta protegida por CKA (analisis de similitud de representaciones) que preserva las capas criticas del ajuste de de-refusal en Q6_K y Q8_0, mantiene las puertas del router MoE en F16 y conserva los pesos del drafter de decodificacion especulativa. Segundo, el modelo se publica bajo licencia Apache 2.0 y se evalua con una bateria OpenEvals de 3.566 prompts sobre vLLM, lo que permite comparar su comportamiento frente al modelo base y frente a una ablacion ingenua de rechazos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con Multi-Token Prediction (MTP) y vision (image-text-to-text) |
| Parametros totales | 179.551.050.368 (segun safetensors del repo); el nombre comercial indica 125B |
| Parametros activos | 6B (designacion A6B en el nombre del modelo) |
| Longitud de contexto | No disponible (los ejemplos de uso recomiendan `-c 16384`) |
| Tipos de cuantizacion | Escalera GGUF con receta mixta CKA: Q4_K_M, Q6_K, Q8_0, F16; router MoE en F16; imatrix |
| Idiomas soportados | Ingles (en), chino (zh), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal `mmproj-model-f16.gguf` |
| Modelo base | Qwen/Qwen3.8-Flash-Next |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 1056,9 GB |
| Descargas | 11.260 |
| Fecha de creacion | 2026-11-29 |
| Ultima actualizacion | 2026-12-02 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-Flash-Next, un transformer MoE con 179.551.050.368 parametros totales y aproximadamente 6B activos por token, equipado con Multi-Token Prediction para decodificacion especulativa y con un proyector multimodal que habilita la entrada de imagenes junto con texto. Sobre esa base, el autor aplica un ajuste fino bautizado como Lancet, descrito como una cirugia de de-refusal (eliminacion de comportamientos de rechazo) y de-slop (eliminacion de respuestas genericas o de relleno), apoyada en tres conjuntos de datos propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR.

La innovacion tecnica mas destacable no esta en el entrenamiento sino en la cuantizacion. En lugar de un pase uniforme de `llama-quantize`, el autor emplea una receta mixta protegida por CKA que mantiene las puertas del router MoE en F16, preserva en Q6_K y Q8_0 las capas quirurgicas responsables del ajuste de de-refusal y de-slop, calibra con matriz de importancia (imatrix) y conserva los pesos del drafter de decodificacion especulativa. El objetivo declarado es que el modelo no vuelva a filtrar rechazos a 4 bits y que el enrutamiento de expertos no se degrade por la compresion. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, chino y ruso.
- Razonamiento matematico y resolucion de problemas aritmeticos de varios pasos (GSM8K CoT).
- Generacion y comprension de codigo, con soporte declarado para flujos agenticos y tool use.
- Tool calling y function calling, segun las etiquetas del repositorio.
- Razonamiento agentico multi-paso y uso de herramientas en pipelines.
- Vision e inferencia multimodal imagen-texto mediante el proyector `mmproj-model-f16.gguf`.
- Decodificacion especulativa con Multi-Token Prediction (MTP) para acelerar la generacion.
- Modo de conversacion (`-cnv`) en llama.cpp y despliegue directo en Ollama, LM Studio y Jan.
- Comportamiento de de-refusal y de-slop: el ajuste busca reducir rechazos y respuestas genericas, manteniendo supuestamente la coherencia en JSON y razonamiento.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno en ingles, chino y ruso con un contexto de trabajo de 16K tokens, suficiente para hilos de soporte con historial e instrucciones de sistema extensas.
- Generacion de codigo en produccion: al soportar tool calling y function calling, puede integrarse en pipelines de CI/CD para autocompletar parches, generar pruebas o invocar herramientas de build y despliegue mediante llamadas estructuradas.
- Analisis de documentos con imagenes: gracias al proyector multimodal, puede procesar capturas de pantalla, diagramas o formularios escaneados junto con texto, lo que resulta util en tareas de extraccion de datos y verificacion documental.
- Agentes autonomos de investigacion: la combinacion de razonamiento multi-paso, tool use y decodificacion especulativa permite construir agentes que encadenan busquedas, consultas a APIs y sintesis de resultados con latencia reducida.
- Asistencia matematica y educativa: con un 96,97 por ciento de acierto en GSM8K CoT, es adecuado para tutoria de problemas aritmeticos y explicaciones paso a paso en entornos educativos.
- Generacion de SQL y analisis de incidentes: el dataset Tenet-Incident-SQL-RLVR sugiere un entrenamiento orientado a consultas SQL y diagnostico de incidentes, aprovechable en asistentes de operaciones y bases de datos.
- Despliegue local en estaciones de trabajo: la disponibilidad de cuantizaciones Q4_K_M y Q6_K en GGUF permite ejecutar el modelo en llama.cpp u Ollama con `-ngl 99`, sin depender de infraestructura en la nube.
- Prototipado rapido de asistentes sin censura: el ajuste de de-refusal esta pensado para equipos que necesitan respuestas directas en dominios sensibles (seguridad, analisis de contenido) sin los rechazos por defecto del modelo base.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el checkpoint padre FP8 (Tenet-125B-A6B-Qwen3.8-Unslop-v3), medidos con Tenet OpenEvals sobre vLLM con 3.566 prompts. La escalera CKA-GGUF los mantiene, segun el autor, dentro del ruido de medida.

| Benchmark | Metrica | Tenet (v3) |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,665434 |
| IFEval | Instruction-level Strict Accuracy | 0,64988 |
| MATH-500 | Accuracy | 0,532 |
| GSM8K | Strict Match | 0,968916 |
| GSM8K | Accuracy | 0,969674 |
| GSM8K | Flexible Extract | 0,969674 |
| GPQA Diamond | Accuracy | 0,348485 |
| GPQA Diamond | Zero-shot Accuracy | 0,348485 |
| MMLU-Pro | Accuracy | 0,512897 |

Comparativa de tres brazos publicada por el autor (base, ablacion ingenua y Tenet):

| Benchmark | Base | Ablacion ingenua | Tenet | Delta vs base | Delta vs ablacion |
|---|---|---|---|---|---|
| IFEval (strict) | 0,71 | 0,69 | 0,67 | -0,04 | -0,03 |
| IFEval (inst strict) | 0,68 | 0,67 | 0,65 | -0,03 | -0,02 |
| GSM8K CoT (strict) | 0,93 | 0,94 | 0,97 | +0,04 | +0,03 |
| GSM8K CoT (flexible) | 0,96 | 0,96 | 0,97 | +0,00986 | +0,00986 |
| MATH-500 | 0,43 | 0,43 | 0,53 | +0,10 | +0,10 |
| GPQA Diamond | 0,42 | 0,39 | 0,35 | -0,08 | -0,04 |
| MMLU-Pro | 0,59 | 0,61 | 0,51 | -0,07 | -0,10 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 179.551.050.368 parametros totales, una cuantizacion Q4_K_M requiere del orden de 100 GB o mas de memoria, y Q8_0 se aproxima a los 180 GB; estas cifras son estimaciones a partir del recuento de parametros, no datos publicados por el autor.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el volumen de pesos, el despliegue realista exige GPUs de centro de datos con 80 GB o mas (A100, H100, H200) en configuracion multi-GPU, o bien inferencia en CPU con llama.cpp y suficiente RAM.
- Cabe en GPU de consumo: no con la totalidad de los pesos. Las cuantizaciones Q4_K_M y Q6_K exceden la VRAM de una RTX 4090 (24 GB) o de una RTX 5090; solo serian viables con offloading parcial a RAM del sistema.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`), Ollama (`ollama run hf.co/...:Q4_K_M`), LM Studio, Jan y vLLM para el checkpoint padre FP8.
- Latencia y throughput: no disponibles. La decodificacion especulativa con MTP deberia reducir la latencia por token respecto a una generacion autoregresiva estandar, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Tenet-Qwen3.8-Flash-Next-125B-A6B-Unslop-v3-GGUF | 179,5B | 6B | No disponible | Apache 2.0 | GGUF | Ajuste de de-refusal y de-slop con cuantizacion CKA; vision y MTP |
| Qwen/Qwen3.8-Flash-Next (base) | No disponible | No disponible | No disponible | No disponible | Safetensors | Modelo original sin ajuste de rechazos; referencia de los benchmarks de tres brazos |
| Ablacion ingenua de rechazos sobre la misma base | No disponible | No disponible | No disponible | No disponible | No disponible | Variante de comparacion del autor; peor en MATH-500 y GSM8K que Tenet |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste de de-refusal elimina parte de los mecanismos de seguridad del modelo base; puede producir contenido que el modelo original rechazaria, con implicaciones legales y de cumplimiento en produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; los benchmarks declarados no incluyen metricas de factualidad ni de calibracion.
- Caida de rendimiento frente al base en tareas de conocimiento e instrucciones: -0,04 en IFEval strict, -0,07 en MMLU-Pro y -0,08 en GPQA Diamond, segun la tabla del autor. El ajuste de de-slop prioriza utilidad conversacional sobre precision en conocimiento enciclopedico.
- Cobertura linguistica limitada a ingles, chino y ruso; no se declara soporte de castellano.
- Longitud de contexto no documentada; los ejemplos recomiendan 16K tokens, lo que puede ser insuficiente para cargas con documentos muy largos.
- Los benchmarks son declarados por el autor con `verified: false` y medidos sobre el checkpoint padre FP8, no directamente sobre cada archivo GGUF de la escalera.
- El repositorio ocupa 1056,9 GB; la descarga completa es inviable para muchos entornos y obliga a seleccionar una unica cuantizacion.
- El modelo lo mantiene un laboratorio unipersonal independiente; no hay garantia de soporte a largo plazo ni de actualizaciones.
- Licencia Apache 2.0 permite uso comercial, pero el despliegue de un modelo con rechazos suprimidos exige revision legal propia segun el dominio de aplicacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.8-Flash-Next-125B-A6B-Abliterated-Unslop-v3-GGUF
- Checkpoint padre FP8: https://huggingface.co/mr-andrey-isachenko/Tenet-125B-A6B-Qwen3.8-Unslop-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- Perfil del autor: https://huggingface.co/mr-andrey-isachenko
- DOI Zenodo: https://doi.org/10.5281/zenodo.24705758
