# MyBrainz/Nemotron-3.5-Embed-1B-INT8-W8A8

## Resumen

Nemotron-3.5-Embed-1B-INT8-W8A8 es una cuantizacion W8A8 (INT8) del modelo de embeddings Nemotron-3.5-Embed-1B-BF16 de NVIDIA, producida de forma independiente por MyBrainz. Se trata de un checkpoint de extraccion de caracteristicas (feature-extraction) orientado a recuperacion de informacion, indexacion masiva de documentos y pipelines RAG, que conserva la arquitectura, el tokenizador y la salida de embeddings normalizados de 2048 dimensiones del modelo original. El proceso de cuantizacion es data-free: no se empleo fine-tuning ni dataset de calibracion.

La relevancia de esta version radica en su perfil de eficiencia para despliegues con restricciones de memoria y servir multiples modelos en una misma GPU. Segun las mediciones del autor en una A100 de 40 GB con vLLM 0.33.0, los pesos pasan de 3,109 GB a 2,238 GB (reduccion del 28,0%) y el pico de memoria de GPU muestreado baja de 4.271 MiB a 3.615 MiB (15,4% menos). El modelo base declara 1.554.710.528 parametros totales y el repo ocupa 2,3 GB.

El checkpoint esta pensado para cargas de trabajo por lotes: indexacion de documentos, generacion de embeddings para bases de datos vectoriales y busqueda semantica. Para consultas individuales sensibles a latencia, el propio autor recomienda comparar primero con BF16, ya que el throughput de query con batch 1 fue un 22,2% inferior en INT8. La licencia del modelo base es openmdw-1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (tag del repo: mistral3); modelo de embeddings con pooling normalizado a 2048 dimensiones |
| Parametros totales | 1.554.710.528 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 (limite de contexto usado en las pruebas del autor; no se declara el maximo nativo) |
| Tipos de cuantizacion | INT8 W8A8 con compressed-tensors: pesos INT8 simetricos channel-wise, activaciones INT8 dinamicas token-wise |
| Idiomas soportados | no disponible (la model card incluye evaluacion sintetica en coreano; no se declara lista oficial de idiomas) |
| Licencia | openmdw-1.1 (campo `license: other`) |
| Formato de pesos | safetensors (compressed-tensors `int-quantized`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint BF16 de NVIDIA Nemotron-3.5-Embed-1B, con la arquitectura y el tokenizador originales intactos. La cuantizacion se aplico sobre 112 modulos Linear de atencion y MLP del modelo de lenguaje; la torre de vision y las capas no objetivo conservan su precision original. Las listas exactas de modulos objetivo e ignorados estan en `config.json` y `recipe.yaml`. El entorno de cuantizacion fue LLM Compressor 0.15.0, compressed-tensors 0.20.1, Transformers 5.20.0 y PyTorch 2.11.0+cu130.

No hubo entrenamiento, fine-tuning ni calibracion con datos: la receta es data-free y reproducible, con hashes de origen en `provenance.json` que verifican equivalencia SHA-256 con la revision upstream `ca306f290762413d93288ace2cb4dcdf2ab7635d`. La inferencia se valido con vLLM 0.33.0 en una NVIDIA A100-SXM4-40GB, donde vLLM selecciono el kernel `CutlassInt8ScaledMMLinearKernel` para `CompressedTensorsW8A8Int8`, de modo que la ruta probada ejecuta operaciones lineales W8A8 INT8 reales. El autor advierte que no se reclama compatibilidad con otras GPU ni runtimes, y que no debe forzarse la carga como AWQ.

## Capacidades

- Generacion de embeddings de texto para recuperacion semantica, con salida normalizada de 2048 dimensiones (similitud coseno media de 0,995679 frente a BF16 en 60 vectores).
- Procesamiento multimodal: la model card menciona una torre de vision y evaluacion con lotes multimodales sinteticos.
- Extraccion de caracteristicas (pipeline `feature-extraction`) apta para indexacion de documentos y consultas.
- Soporte multilingue parcial: se reporta recuperacion sintetica en coreano con 20/20 aciertos top-1, igual que BF16; no hay lista oficial de idiomas.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento (thinking).
- Companion para segunda etapa de ranking: MyBrainz Nemotron-3.5-Rerank-8B-INT8-W8A8.

## Casos de uso

- Indexacion masiva de documentos: el modelo puede generar embeddings por lotes de gran tamano (document_b128 alcanzo 950,46 req/s en INT8 frente a 903,91 en BF16) para poblar bases de datos vectoriales, gracias a la reduccion de pesos y memoria.
- Pipelines RAG que comparten GPU con otros modelos: con un pico muestreado de 3.615 MiB en la ruta probada, encaja en despliegues multi-modelo; el autor valido un escenario de cuatro modelos en una sola A100 40 GB con 29.230 MiB de pico total.
- Busqueda semantica por lotes de consultas: para cargas con batch 32 o superior el throughput INT8 iguala o supera a BF16 (query_b32: 676,06 frente a 650,81 req/s), adecuado para servicios de recuperacion con agregacion de consultas.
- Recuperacion multimodal: los lotes multimodales sinteticos de 16 elementos mostraron un 54,0% mas de throughput (166,62 frente a 108,17 req/s), util para indexar documentos con imagenes.
- Sistemas de recuperacion en coreano: la evaluacion sintetica de recuperacion en coreano mantuvo 20/20 aciertos top-1, por lo que sirve para busqueda semantica en ese idioma dentro de los limites de la evaluacion.
- Segunda etapa de ranking en combinacion con el reranker companion: el embedding INT8 recupera candidatos y el modelo de reranking de 8B refina el orden, todo en la misma GPU.
- Entornos con VRAM limitada: la reduccion del 28,0% en pesos permite desplegar el modelo en GPU con menos memoria que la requerida por el BF16, siempre que se respete la compatibilidad declarada con vLLM.

## Benchmarks y rendimiento

Mediciones del autor en NVIDIA A100-SXM4-40GB con vLLM 0.33.0, ejecucion eager, contexto 2048, maximo 32 secuencias activas, utilizacion de memoria 0,75, 5 rondas tras warmup. Throughput en peticiones por segundo; P95 es latencia de lote, no por peticion.

| Carga | BF16 req/s | INT8 req/s | BF16 P95 lote (ms) | INT8 P95 lote (ms) |
|---|---:|---:|---:|---:|
| query_b1 | 78,87 | 61,38 | 12,91 | 16,42 |
| query_b8 | 303,54 | 232,87 | 26,99 | 34,55 |
| query_b32 | 650,81 | 676,06 | 49,81 | 47,94 |
| query_b128 | 553,87 | 1.017,66 | 568,66 | 126,93 |
| document_b1 | 79,04 | 60,91 | 12,92 | 16,50 |
| document_b32 | 568,35 | 619,04 | 56,96 | 58,60 |
| document_b128 | 903,91 | 950,46 | 143,51 | 138,51 |
| multimodal_b1 | 47,60 | 39,91 | 36,46 | 40,53 |
| multimodal_b16 | 108,17 | 166,62 | 270,85 | 98,22 |

| Metrica | BF16 | INT8 |
|---|---:|---:|
| Ficheros de pesos (GB decimales) | 3,109 | 2,238 |
| Pico de memoria GPU muestreado (MiB) | 4.271 | 3.615 |

Nota del autor: el ratio agregado de query_b128 (1,84x) esta influido por un lote BF16 de alta latencia (maximo 675,90 ms); la mediana de latencia por lote BF16 fue 118,36 ms frente a 125,19 ms en INT8. Los resultados de calidad son una criba sintetica limitada, no MTEB/MMTEB ni cifras de precision en produccion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: pico muestreado de 3.615 MiB en la configuracion de prueba (A100 40 GB, vLLM 0.33.0); no es un requisito aislado de produccion.
- GPU validadas: NVIDIA A100-SXM4-40GB. El autor no reclama compatibilidad con otras GPU ni runtimes.
- GPU de consumo: no disponible; no se ha validado en RTX 4090 u otras tarjetas consumer.
- Despliegue: vLLM 0.33.0 (unico runtime validado). No se mencionan llama.cpp, Ollama ni TGI.
- Memoria en escenario multi-modelo: cuatro modelos (este checkpoint, su companion INT8, un OCR/parser y un modelo de decision) alcanzaron 29.230 MiB de pico total en una sola A100 40 GB (resultado de laboratorio, no SLA).
- Latencia y throughput: ver tabla de benchmarks; en batch 1 el throughput es un 22,2% inferior a BF16, mientras que en lotes grandes (query_b128, document_b128, multimodal_b16) el INT8 supera al BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MyBrainz/Nemotron-3.5-Embed-1B-INT8-W8A8 | 1.554.710.528 | 2048 en pruebas | safetensors INT8 W8A8 | openmdw-1.1 | Hugging Face (0 descargas, 0 likes) |
| nvidia/Nemotron-3.5-Embed-1B-BF16 | 1.554.710.528 (mismo modelo base) | no disponible | safetensors BF16 | openmdw-1.1 | Hugging Face (modelo base oficial) |
| MyBrainz/Nemotron-3.5-Rerank-8B-INT8-W8A8 | no disponible | no disponible | safetensors INT8 W8A8 | no disponible | Hugging Face (companion para reranking) |

Frente al BF16, esta version reduce pesos un 28,0% y memoria un 15,4%, con mayor throughput en lotes grandes pero menor en batch 1. El reranker companion no es un sustituto: cubre la segunda etapa de ranking. No se dispone de datos de otros modelos de embeddings comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es una release oficial de NVIDIA; es una cuantizacion comunitaria de MyBrainz.
- La evaluacion de calidad es una criba sintetica limitada (incluida la recuperacion en coreano), no MTEB/MMTEB ni una garantia de precision en produccion.
- Solo se valido en vLLM 0.33.0 sobre A100 40 GB; otras GPU y runtimes no estan soportados segun el autor.
- No debe cargarse como AWQ: el formato es INT8 W8A8 de compressed-tensors.
- En batch 1 el throughput cae un 22,2% frente a BF16; no es adecuado para cargas de consulta individual sensibles a latencia sin comparar antes con BF16.
- El resultado de 1,84x en query_b128 esta sesgado por un lote BF16 atipico de alta latencia; la mediana favorece ligeramente a BF16.
- El escenario de cuatro modelos en una A100 es un resultado de laboratorio en GPU compartida, no un requisito de memoria aislado ni un SLA.
- La lista de idiomas soportados no esta declarada; el soporte multilingue solo esta evidenciado de forma sintetica en coreano.
- Uso comercial sujeto a los terminos de la licencia openmdw-1.1; conviene revisar el fichero LICENSE.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible; al ser un modelo de embeddings, el riesgo se traslada a la calidad de la recuperacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MyBrainz/Nemotron-3.5-Embed-1B-INT8-W8A8
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Embed-1B-BF16
- Revision upstream verificada: https://huggingface.co/nvidia/Nemotron-3.5-Embed-1B-BF16/tree/ca306f290762413d93288ace2cb4dcdf2ab7635d
- Companion reranker: https://huggingface.co/MyBrainz/Nemotron-3.5-Rerank-8B-INT8-W8A8
