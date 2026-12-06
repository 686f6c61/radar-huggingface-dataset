# Krasnopjorovs/Qwen4-35B-A3B-Imatrix-GGUF

## Resumen

Qwen4-35B-A3B es un modelo multimodal de tipo image-text-to-text desarrollado por el equipo Qwen (Alibaba). Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, disenado para tareas de razonamiento, generacion de codigo, matematicas y comprension de imagenes con una ventana de contexto nativa de 1.048.576 tokens.

La ficha que nos ocupa no documenta el modelo original, sino una familia de cuantizaciones GGUF publicadas por el usuario Krasnopjorovs bajo licencia Apache 2.0. Estas builds emplean calibracion con matriz de importancia (imatrix) sobre un corpus multilingue, de codigo y matematicas, y estan pensadas para su uso con llama.cpp. La relevancia practica radica en que permiten ejecutar un MoE multimodal de 35B en hardware modesto, ya que solo se activan ~3B parametros por token y las versiones Q4 rondan los 33 GiB.

El repositorio incluye ademas el proyector multimodal (`mmproj-Qwen4-35B-A3B-BF16.gguf`) y cabezas MTP (multi-token prediction) para decodificacion especulativa integradas en cada cuantizacion. La arquitectura interna se identifica como `qwen4exp` en llama.cpp y requiere builds recientes (PR #33626).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), identificador `qwen4exp` en llama.cpp |
| Parametros totales | 35B (aproximado; incluye tabla de embeddings n-gram de ~20B) |
| Parametros activos | ~3B (MoE, segun el sufijo A3B) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | Q8_0, Q6_K, Q6_K_L, Q5_K_M, Q5_K_L, Q5_K_S, Q4_K_M, Q4_K_L, Q4_K_S, IQ4_NL, IQ4_XS, Q4_K_M_MTP8 |
| Idiomas soportados | No disponible (corpus de calibracion multilingue; lista de idiomas no publicada) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal en BF16 GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer con capas Mixture of Experts: 35B parametros totales con ~3B activos por token, lo que reduce el coste computacional por token frente a un denso equivalente. Incorpora un codificador visual para entrada de imagenes (pipeline image-text-to-text) y una tabla de embeddings n-gram de aproximadamente 20B parametros adicionales a los embeddings de tokens convencionales. Dispone de cabezas MTP (multi-token prediction) que permiten decodificacion especulativa nativa, con aceptacion de borrador medida en 0,44 sobre Q4_K_M. El contexto nativo alcanza 1.048.576 tokens.

Las cuantizaciones de este repositorio se generaron con llama.cpp `version: 1.1.1-dev (build 13001, commit fb8774a79)` usando calibracion imatrix sobre `reapmix` (community calibration mix), aproximadamente 1,1M tokens en 2154 chunks de 512. No se dispone de informacion sobre el dataset de preentrenamiento del modelo base, el volumen de tokens, ni si hubo etapas de RLHF o DPO. El prompt template incluye un sistema de control de esfuerzo de razonamiento (`reasoning_effort` con valores `xhigh`, `high`, `low`, `off`) y etiquetas think para el bloque de razonamiento.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento configurable (`reasoning_effort`: xhigh, high, low, off).
- Comprension de imagenes (image-text-to-text) mediante el proyector `mmproj-Qwen4-35B-A3B-BF16.gguf`, que se pasa con `--mmproj`.
- Tool calling / function calling verificado: `finish_reason: tool_calls`, argumentos JSON validos y continuacion correcta tras recibir el resultado de la herramienta.
- Razonamiento matematico y generacion de codigo (corpus de calibracion incluye codigo y matematicas; capacidades no cuantificadas en la informacion disponible).
- Capacidades multilingues (calibracion multilingue; idiomas concretos no disponibles).
- Decodificacion especulativa mediante cabezas MTP integradas (`--spec-type draft-mtp --spec-draft-n-max 3`).
- Separacion limpia del razonamiento en el campo `reasoning_content`, nunca en `content`.
- Contexto ultralargo de 1.048.576 tokens para documentos extensos o conversaciones multi-turno.

## Casos de uso

- Analisis de documentos extensos: con 1.048.576 tokens de contexto, el modelo puede ingerir libros tecnicos, expedientes o bases de codigo completas en una sola pasada sin trocear, manteniendo coherencia entre secciones.
- Asistente de codigo en local: las builds Q4_K_M (33,6 GiB) permiten ejecutar un modelo de 35B en una estacion de trabajo con 48 GB de RAM o una GPU de 48 GB, ofreciendo generacion y explicacion de codigo sin depender de la nube.
- Automatizacion con tool calling: integrado en llama-server con `--jinja`, el modelo emite llamadas a funciones con JSON valido, lo que permite orquestar APIs, consultas a bases de datos o pipelines de CI/CD.
- Procesamiento de imagenes y texto combinados: con el proyector mmproj, admite capturas de pantalla, diagramas o documentos escaneados junto a instrucciones textuales, util para digitalizacion y extraccion de informacion.
- Razonamiento con control de coste: el parametro `reasoning_effort` permite bajar a `low` u `off` en tareas simples (clasificacion, extraccion) y subir a `high` o `xhigh` en problemas complejos, ajustando latencia y consumo.
- Despliegue en CPU o hardware de gama media: las builds IQ4_XS (28,84 GiB) e IQ4_NL (29,85 GiB) hacen viable la inferencia en servidores sin GPU o con GPU consumer de 24-32 GB, con throughput medido de 10,6-11,8 tok/s en CPU-only.
- Investigacion y evaluacion de MoE multimodal: al ser Apache 2.0 y estar en GGUF, sirve para experimentar con decodificacion especulativa MTP y comparar cuantizaciones sin licencias restrictivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de rendimiento medido es la decodificacion especulativa MTP en CPU-only (Q4_K_M, thinking off, 256 tokens, media de 3 ejecuciones):

| Configuracion | Aceptacion de borrador | tok/s |
|---|---|---|
| Sin MTP | — | 10,6 |
| MTP | 0,44 | 11,8 |
| MTP con cabeza Q8_0 (`Q4_K_M_MTP8`) | 0,42 | 11,3 |

La ganancia de MTP es de aproximadamente +12 %; la cabeza Q8_0 no aporta mejora fuera del ruido entre ejecuciones.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion: Q8_0 55,87 GiB; Q6_K 47,79 GiB; Q5_K_M 38,20 GiB; Q4_K_M 33,60 GiB; IQ4_XS 28,84 GiB; IQ4_NL 29,85 GiB. Las variantes `_L` anaden unos 7,5 GiB por mantener embeddings en Q8_0 (Q4_K_L 41,10 GiB).
- GPU recomendadas: A100 80 GB o H100 para Q8_0/Q6_K; A100 40 GB, L40S o RTX 6000 Ada para Q5/Q4; RTX 4090 (24 GB) no aloja el modelo completo, requiere offload parcial a RAM.
- Cabe en GPU consumer: solo parcialmente. IQ4_XS (28,84 GiB) e IQ4_NL (29,85 GiB) superan los 24 GB de una RTX 4090, por lo que necesitan offload a RAM del sistema o GPUs de 32 GB (por ejemplo, RTX 5090 si dispone de esa VRAM).
- Opciones de despliegue: llama.cpp con build reciente (PR #33626) y `llama-server --jinja`; el proyector multimodal se carga con `--mmproj`. No se mencionan otras herramientas (vLLM, TGI, Ollama) en la informacion disponible.
- Latencia y throughput: 10,6 tok/s sin MTP y 11,8 tok/s con MTP en CPU-only, Q4_K_M, thinking off, 256 tokens. No hay datos de throughput en GPU.
- Muestreo recomendado: temp 1.0, top_p 0.95, top_k 20.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de la misma categoria (MoE multimodal de ~35B con contexto de 1M tokens). La comparacion cuantitativa con alternativas como Qwen2.5-VL, Llama 3.2 Vision o Mixtral no puede realizarse sin inventar cifras.

## Limitaciones y advertencias

- Requiere una build muy reciente de llama.cpp (arquitectura `qwen4exp`, PR #33626); versiones antiguas rechazan cargar los ficheros.
- El template de chat en texto plano no impide que los tokens de control dentro del texto del usuario se interpreten como tokens especiales: riesgo de inyeccion de prompt con entradas no confiables.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados que permitan estimar la fiabilidad en tareas factuales.
- Idiomas soportados no documentados; el rendimiento fuera de los idiomas de calibracion es incierto.
- Las cuantizaciones Q4 e inferiores introducen perdida de calidad respecto al modelo original; las variantes `_L` mitigan parte de esa perdida a costa de ~7,5 GiB adicionales.
- La tabla de embeddings n-gram de ~20B parametros no admite K-quants (filas de 128 de ancho); en las builds base queda en IQ4_NL, Q5_0, Q5_1 o Q8_0, lo que condiciona el tamano final.
- El repositorio no registra descargas ni likes y fue creado en diciembre de 2026; no hay validacion independiente de la calidad de las cuantizaciones mas alla de las pruebas del autor.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base es de terceros (Qwen) y conviene verificar sus terminos adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Krasnopjorovs/Qwen4-35B-A3B-Imatrix-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp: https://github.com/ggerganov/llama.cpp
- PR de la arquitectura `qwen4exp`: https://github.com/ggml-org/llama.cpp/pull/33626
- Dataset de calibracion imatrix: https://huggingface.co/datasets/eaddario/imatrix-calibration
