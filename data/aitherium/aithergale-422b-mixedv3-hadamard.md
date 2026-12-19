# Aitherium/AitherGale-422B-MixedV3-Hadamard

## Resumen

AitherGale-422B-MixedV3-Hadamard es una cuantizacion GGUF mixta de Mistral 5 Flash (`mistralai/NemoChonk-Flash-422B-A24B-Preview`), un modelo de arquitectura MoE con 422,1B parametros totales y 24,1B activos, publicado por Aitherium dentro de su familia Aither. El modelo base combina 512 expertos enrutados por bloque (37 bloques), una ventana de contexto de 1M tokens y vision nativa, con una torre de proyecto multimodal separada.

La contribucion principal de esta publicacion es el esquema de compresion `mixed_v3_hadamard`: los expertos enrutados se cuantizan con transformada de Walsh-Hadamard `H_128` y asignacion Zipf global `LB2_BIN` v3, repartiendo los 37.888 slices de experto entre `PTQ2_0`, `PTQ2_A32` y un pequeno conjunto de expertos "calientes" en `MXFP4` sin perdida. El tronco protegido (proyecciones de atencion, embeddings, normas, gates del router, Hyper-Connections y parametros SSM) se mantiene en `Q8_0`, `Q6_K` o `F32` segun el tensor.

El resultado ocupa 123,955 GiB en 11 shards GGUF, 24,61 GB menos que el `IQ2_M` de referencia del upstream (157,71 GB). Esta pensado para estaciones de trabajo con 192 GB de memoria unificada, 2x H100 de 80 GB o despliegue en dos nodos Blackwell con paralelismo de pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con Hyper-Connections y parametros SSM (arquitectura `nemochonk` en llama.cpp); vision nativa |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | Mixta: `PTQ2_0`, `PTQ2_A32`, `MXFP4` (expertos); `Q8_0`, `Q6_K`, `F32` (tronco) |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | GGUF (11 shards, 123,955 GiB) + proyector multimodal GGUF `Q8_0` (1,729 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 512 expertos enrutados distribuidos en 37 bloques, 422,1B parametros totales y 24,1B activos por token. Incorpora Hyper-Connections (`hc_*`) y parametros de tipo SSM, lo que exige un grafo de ejecucion especifico en llama.cpp (`ggml-org/llama.cpp#35028`, arquitectura `nemochonk`). La vision es nativa y se sirve mediante un proyector multimodal independiente (`AitherGale-422B-mmproj-Q8_0.gguf`, 1,729 GiB).

El proceso de cuantizacion lo realiza Aitherium con `deepseek_v4_quantizer.py` en modo `mixed_v3_hadamard`, con un tiempo de ejecucion de 4417,12 s sobre CUDA. Los expertos enrutados se transforman con Walsh-Hadamard `H_128` y se asignan con Zipf global `LB2_BIN` v3 (`TYPE_LB2_BIN` 150, `flags=13`): 30.090 slices en `PTQ2_0`, 7.401 en `PTQ2_A32` y 397 expertos calientes en `MXFP4` sin perdida. El tronco se protege con `Q8_0` en proyecciones 2D de atencion, GDP, compartidas y latentes; `Q6_K` en `token_embd` y `output`; y `F32` literal en normas, gates del router, Hyper-Connections y parametros SSM. No se dispone de datos sobre el dataset de entrenamiento, numero de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento de un solo turno y multi-turno con ventana de 1M tokens.
- Procesamiento de imagen y texto (`pipeline_tag: image-text-to-text`) mediante el proyector multimodal `Q8_0`.
- Capacidad MoE con 24,1B parametros activos, orientada a reducir coste por token frente a un modelo denso de 422B.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.
- Audio: no disponible en este modelo (la familia Aither publica proyectores de audio separados).

## Casos de uso

- Analisis de documentos extensos con vision: el modelo puede ingerir imagenes de paginas escaneadas junto con texto en una ventana de 1M tokens, lo que permite procesar informes, contratos o expedientes completos sin trocear el contexto.
- Asistencia de codigo en entornos de alto contexto: con 1M tokens de ventana y 24,1B parametros activos, es adecuado para revisar repositorios completos o ficheros de configuracion largos en una sola pasada.
- Inferencia local en estaciones de trabajo con 192 GB de memoria unificada: el tamano de 123,955 GiB permite ejecutar el modelo completo en un unico nodo sin offload a disco.
- Despliegue en 2x H100 80 GB con paralelismo de pipeline: el reparto en 11 shards y la reduccion de 24,61 GB frente al `IQ2_M` upstream facilita encajar el modelo en dos aceleradores.
- Evaluacion comparativa de tecnicas de cuantizacion: el esquema `H_128` + `LB2_BIN` v3 con expertos calientes en `MXFP4` sirve como referencia reproducible (SHA-256 y headers verificados) para medir el impacto de cuantizacion mixta en MoE.
- Procesamiento multimodal por lotes en pipelines de investigacion: la separacion entre cuerpo GGUF y proyector `Q8_0` permite sustituir o versionar el proyector sin recargar el modelo principal.
- Servicio interno de inferencia con licencia local-first: la licencia permite uso local, benchmarks y productos embebidos sin necesidad de licencia comercial adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las mediciones de KLD en vivo y de tok/s en decodificacion `batch=1` estan pendientes de integrar el grafo `nemochonk` de `ggml-org/llama.cpp#35028` en el runtime propio `PTQ1_0`/`LB2_BIN` de Aitherium.

## Requisitos de hardware

- VRAM estimada: 123,955 GiB para el cuerpo GGUF completo (11 shards) mas 1,729 GiB para el proyector multimodal `Q8_0`.
- GPU recomendadas: 2x H100 de 80 GB con paralelismo de pipeline, o configuracion de dos nodos Blackwell PP.
- Estaciones de trabajo: 192 GB de memoria unificada como objetivo declarado.
- GPU de consumo: no cabe en GPU consumer; el tamano de pesos excede cualquier tarjeta individual actual.
- Opciones de despliegue: llama.cpp con la arquitectura `nemochonk` (pendiente de cherry-pick del PR #35028 sobre el runtime `PTQ1_0`/`LB2_BIN` propio de Aitherium); vLLM, Ollama y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles; la model card indica que las cifras de `batch=1` decode tok/s estan pendientes de verificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| AitherGale-422B-MixedV3-Hadamard | 422,1B total / 24,1B activos | 1M | GGUF mixto (123,955 GiB) | Mistral 5 Ecosystem Open-Weight | Vision nativa, MoE 512E, `H_128` + `LB2_BIN` v3 |
| NemoChonk-Flash-422B-A24B-Preview (upstream) | 422,1B total / 24,1B activos | 1M | GGUF `IQ2_M` (157,71 GB) | Mistral 5 Ecosystem Open-Weight | Modelo base sin compresion Hadamard; 24,61 GB mayor |
| AitherZeal-35B-v2.1-PTQ1_0-MoTE | 35B (A3B) | 1M | GGUF `PTQ1_0` | Apache-2.0 (base Qwen4-35B-A3B) | Mismo autor, tier inferior; 8,81 GiB GPU, cabe en RTX 5090 |

## Limitaciones y advertencias

- Estado de verificacion: la model card confirma SHA-256 de los 11 shards, headers de tensor y payloads `LB2_BIN` v3, pero las mediciones de calidad (KLD) y rendimiento (tok/s) no estan publicadas; no hay evidencia publicada de la perdida de calidad frente al modelo base.
- Dependencia de runtime: requiere el grafo `nemochonk` de llama.cpp (PR #35028) integrado en el runtime `PTQ1_0`/`LB2_BIN` de Aitherium; no es ejecutable en builds estandar de llama.cpp, vLLM u Ollama sin ese soporte.
- Licencia: uso local, benchmarks y productos embebidos permitidos; el hosting de Model-as-a-Service por API requiere licencia comercial de Mistral.
- Idiomas soportados: no disponible; no se puede garantizar cobertura multilingue.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; al tratarse de un modelo base sin datos de ajuste publicados, no hay garantias documentadas.
- Uso en produccion: el autor declara estado de verificacion pendiente de receipts de rendimiento, por lo que no se recomienda como dependencia critica de produccion hasta que se publiquen esas mediciones.
- Reensamblaje manual: el repo se distribuye en 11 partes que deben concatenarse y verificarse con `SHA256SUMS.txt` antes de usar.

## Enlaces

- Hugging Face: https://huggingface.co/Aitherium/AitherGale-422B-MixedV3-Hadamard
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- GGUF upstream: https://huggingface.co/ggml-org/NemoChonk-Flash-422B-A24B-Preview-GGUF
- PR de llama.cpp para arquitectura `nemochonk`: https://github.com/ggml-org/llama.cpp/pull/35028
- Proyector de audio de la familia: https://huggingface.co/Aitherium/Aither-AudioProj-v3-WhisperSmall
- Aither Model Forge: https://app.aitherium.com/forge/models
