# kindlingai/Qwen4-35B-A3B-exlr8-k2-k3-k4

## Resumen

`kindlingai/Qwen4-35B-A3B-exlr8-k2-k3-k4` es una cuantización de precisión mixta del modelo multimodal `Qwen/Qwen4-35B-A3B`, publicada por kindlingai mediante su formato propietario EXLR8 (contenedor `exlr8-v4`) y la librería `tessera`. El modelo base es un Mixture-of-Experts multimodal de 40 capas con Per-Layer Embeddings (PLE), codificador de visión y un drafter MTP nativo para decodificación especulativa. Esta release v2 (rama `main`) empaqueta los 10.240 expertos enrutados (256 por capa en 40 capas MoE) en siete anchos de trellis (K2 a K6) con 16 manifiestos calibrados que cubren desde 11,941 GiB hasta 25,906 GiB de pesos LM.

La relevancia de esta ficha radica en que permite desplegar un MoE multimodal de 35B parámetros totales en una única GPU de consumo (RTX 5090 de 32 GB) o en un DGX Spark de 128 GB, manteniendo calidad cercana a BF16 según la evaluación de divergencia KL del autor. El repo ocupa 314,2 GB porque contiene todos los perfiles y anchos trellis en una sola rama, no porque un despliegue individual requiera ese espacio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (`Qwen4MoeForConditionalGeneration`), 40 capas, con PLE, vision encoder y MTP drafter |
| Parametros totales | 35B (denominacion del modelo base); 10.240 expertos enrutados (256 por capa × 40 capas) |
| Parametros activos | A3B (aproximadamente 3B activos, segun denominacion del modelo base) |
| Longitud de contexto | Hasta 160K con KV FP8 en receta RTX 5090; hasta 1M con KV BF16 en DGX Spark |
| Tipos de cuantizacion | Trellis K2, K2.5, K3, K4, K4.5 (`pmul1x-f16`) y K5, K6 (`mul1-f16`); densos en INT8 y K4-trellis; PLE en BF16, FP8 y NF4; 16 manifiestos calibrados |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor `exlr8-v4` (trellis shards + `.index.safetensors`), densos en `exlr8-v2` safetensors, PLE en shards `fp8_row`/`nf4_row` |

## Arquitectura y entrenamiento

El modelo base `Qwen4-35B-A3B` es un MoE multimodal de 40 capas con `hidden_size = 2048` y `moe_intermediate_size = 512`, con 256 expertos enrutados por capa. Incorpora Per-Layer Embeddings (PLE) residentes en host (0 B de VRAM), un codificador de visión y un drafter MTP nativo que habilita decodificación especulativa (MTP=3 en las recetas recomendadas). Esta cuantización EXLR8 no reentrena el modelo: cuantiza los pesos del modelo base (revisión `c93e56b88723044caa5fb44d752795e41f7a0cc8`) mediante trellis de distintos anchos y calibra 16 manifiestos de despliegue.

Los 280 shards de expertos trellis usan offsets absolutos alineados a 64 KiB, mientras que los 40 ficheros `.index.safetensors` empaquetados son no alineados y llevan tensores `.checksum` xxhash64 embebidos. Los pesos densos no enrutados (vocab, vision tower, MTP drafter y capas densas) se empaquetan en layout safetensors estándar `exlr8-v2` (`exlr8-e4m3-v2`), que los lectores EXLR8 v4 aceptan directamente. No se dispone de datos sobre el dataset de entrenamiento del modelo base, número de tokens ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento en inglés y chino.
- Capacidades multimodales de imagen-a-texto (pipeline `image-text-to-text`) mediante el codificador de visión incluido.
- Decodificación especulativa nativa mediante drafter MTP (MTP=3 en recetas verificadas).
- Cuantización de precisión mixta seleccionable por ancho trellis (K2 a K6) para ajustar calidad frente a tamaño de pesos.
- Perfiles de PLE seleccionables (BF16, FP8, NF4) para ajustar el uso de memoria host.
- Soporte de contexto largo: hasta 160K con KV FP8 y hasta 1M con KV BF16 (según receta).
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni modo de razonamiento extendido.

## Casos de uso

- Despliegue en una sola RTX 5090: la receta `k4` (4,00 bpw) con KV FP8 permite servir el modelo con 160K de contexto y 4 slots (655K KV agrupado) en 32 GB de VRAM, adecuado para asistentes locales con contexto largo.
- Despliegue en DGX Spark: la receta `bit555` (5,55 bpw, con KL mejor que el FP8 oficial según el autor) con KV BF16 permite 1M de contexto y 16 slots (2,88M KV agrupado) en 128 GB, para cargas de documentos extensos.
- Servicio multimodal imagen-a-texto: el pipeline `image-text-to-text` con vision tower incluido permite describir imágenes, responder preguntas sobre capturas o extraer información de documentos escaneados.
- Inferencia con decodificación especulativa: el drafter MTP nativo (MTP=3) reduce la latencia de generación en despliegues interactivos donde el throughput por usuario es crítico.
- Evaluación comparativa de cuantizaciones: los 16 manifiestos calibrados permiten seleccionar el punto de la frontera de Pareto (KL frente a BF16 vs. tamaño de pesos) que mejor se ajuste a la VRAM disponible.
- Investigación en cuantización trellis: el repo sirve como referencia reproducible del formato EXLR8 v4 (alineación de shards, checksums xxhash64) para desarrolladores que implementen lectores o pipelines propios.
- Aplicaciones en inglés y chino: atención al cliente o generación de contenido bilingüe en mercados donde ambos idiomas son necesarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor reporta únicamente evaluación de divergencia KL forward multi-dominio frente a los logits de referencia BF16 de `Qwen/Qwen4-35B-A3B` sobre 84 documentos (201.036 tokens con máscara de asistente) en 7 dominios, más WikiText-103 (split `test`, 64×4096 ventanas). Los valores numéricos de KL por manifiesto no aparecen en el extracto disponible.

## Requisitos de hardware

- VRAM de pesos LM: de 11,941 GiB a 25,906 GiB según manifiesto (12,09 GiB a 26,05 GiB en pesos Tesserax por defecto; 13,49 GiB a 27,45 GiB con Vision + MTP drafter).
- PLE en host: 40,96 GB (BF16), 20,80 GB (FP8) o 10,56 GB (NF4), con 0 B de VRAM.
- RTX 5090 (32 GB VRAM, ≥56 GiB de memoria host detectada): receta `k4` (4,00 bpw), KV FP8, 160K de contexto, MTP=3.
- DGX Spark (128 GB, experimental): receta `bit555` (5,55 bpw), KV BF16, 1M de contexto, MTP=3.
- No se documentan requisitos para A100, H100 ni otras GPUs de datacenter en la información disponible.
- Despliegue mediante la librería `tessera` y las recetas `@kindlingai/recipe` (instalación vía `npx`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16 base) | 35B totales / ~3B activos | No disponible | Referencia BF16 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B FP8 oficial | 35B totales / ~3B activos | No disponible | KL peor que EXLR8 bit555 según el autor | Apache 2.0 | Hugging Face |
| Este modelo (EXLR8 v2) | 35B totales / ~3B activos | 160K (KV FP8) a 1M (KV BF16) | KL frente a BF16 por manifiesto (valores no disponibles) | Apache 2.0 | Hugging Face (770 descargas, 1 like) |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés y chino; no hay evidencia de capacidades en castellano.
- El repo ocupa 314,2 GB; un despliegue debe descargar únicamente los shards del manifiesto elegido, no el repo completo.
- Requiere la librería `tessera` y el formato EXLR8; no es compatible directamente con runtimes estándar (vLLM, llama.cpp, Ollama) según la información disponible.
- El perfil PLE NF4 requiere 10,56 GB de memoria host adicional; el BF16 requiere 40,96 GB.
- Riesgo de alucinación y sesgos del modelo base no documentados en la información disponible.
- Las recetas recomendadas deben fijarse a un commit SHA inmutable de 40 caracteres, no a `main`, para evitar roturas.
- La receta para DGX Spark está marcada como experimental.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los términos del modelo base y del formato EXLR8.
- No se documenta soporte de tool calling ni de modo de razonamiento extendido, lo que limita su uso en pipelines de agentes.

## Enlaces

- Hugging Face: https://huggingface.co/kindlingai/Qwen4-35B-A3B-exlr8-k2-k3-k4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio EXLR8: https://github.com/kindlingai/exlr8
- Formato EXLR8: https://github.com/kindlingai/exlr8/blob/main/FORMAT.md
- Recetas: https://github.com/kindlingai/recipes
