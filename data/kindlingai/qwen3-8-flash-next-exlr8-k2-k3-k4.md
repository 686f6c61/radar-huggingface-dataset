# kindlingai/Qwen3.8-Flash-Next-exlr8-k2-k3-k4

## Resumen

Qwen3.8-Flash-Next exlr8 (K2/K3/K4) es una cuantización del modelo multimodal Qwen3.8-Flash-Next, publicada por kindlingai. El modelo base es un MoE híbrido multimodal desarrollado por el equipo Qwen de Alibaba, y esta versión lo reempaqueta en el formato propietario exlr8 v2, pensado específicamente para dispositivos con memoria unificada de clase NVIDIA GB10 (DGX Spark, ASUS GX10), servidos en una a cuatro máquinas.

El interés de esta ficha no está en el modelo base en sí, sino en el formato de cuantización: cada experto enrutado y compartido se almacena a tres anchos de trellis (K2, K3 y K4) dentro del mismo repositorio, y el ancho de servicio se elige en tiempo de carga. Esto permite pasar de 46,4 GB a 76,6 GB de huella residente según el perfil, con una divergencia KL frente al modelo BF16 que va de 0,0537 a 0,0046 (media). El repositorio ocupa 257,2 GB e incluye además un drafter especulativo DFlash en Q4_0 y la torre de visión en BF16.

La relevancia es doble: por un lado, demuestra una estrategia de cuantización multi-ancho conmutables sin re-descargar pesos; por otro, impone una dependencia dura de motor (gr8) y de una operación de redondeo E4M3 que forma parte del formato, de modo que cualquier decoder genérico producirá pesos medibles peores a partir de los mismos bytes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida multimodal (transformer con capas de atención lineal Gated DeltaNet y atención completa GQA) |
| Parámetros totales | no disponible (el modelo base es MoE con 512 expertos enrutados por capa; el total no se declara en la información disponible) |
| Parámetros activos | top-10 expertos enrutados + 1 experto compartido con compuerta por capa (total de parámetros activos no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Trellis K2, K3 y K4 en codebook `pmcgx` (E4M3) para expertos; BF16 para proyecciones densas, vocabulario, MTP, torre de visión y PLE; Q4_0 para el drafter DFlash |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | Trellis/exlr8 v2 (`pmcgx`), safetensors BF16 para densos y visión, pack Q4_0 para el drafter |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next (`Qwen4ExpForConditionalGeneration`) es un MoE multimodal híbrido con 48 capas de texto: 36 capas de atención lineal Gated DeltaNet y 12 capas de atención completa GQA-12 con un indexador disperso QSA de bloque 4 en las capas 3, 7, …, 47. Incorpora hyper-conexiones de bajo rango de 4 flujos (`4 × 2560`, rango `320`), una tabla de embeddings por capa (PLE) de 2/3-gramas en la capa 1 de dimensiones `320.001.536 × 160` en BF16, 512 expertos enrutados con top-10 más un experto compartido con compuerta por capa, embeddings y LM head independientes de 248.320 tokens, un drafter especulativo MTP de una capa con atención completa (`mtp.layers.0`) y una torre de visión de 27 capas (`model.visual.*`).

Esta release de kindlingai no reentrena nada: cuantiza los expertos enrutados y compartidos de las capas 0-47 a `pmcgx` en K2/K3/K4 y mantiene intactos en BF16 las proyecciones densas, el vocabulario, el drafter MTP, la torre de visión y el rowstore PLE de la capa 1. La innovación técnica clave es que el encoder buscó únicamente sobre valores redondeados a FP8 E4M3, por lo que el redondeo (round to nearest even, saturating) antes de aplicar los vectores laterales es parte integrante del formato: un decoder EXL3 estándar, o cualquiera que omita el redondeo, lee pesos medibles peores de los mismos bytes. La versión v0.3 añade el drafter especulativo de bloques paralelos DFlash en Q4_0 (`drafter/dflash.q4_0.pack`, 523,8 MB) con su sidecar SHA-256, autodescubierto por el motor gr8, que reporta mejoras de +38 % en código y +61–66 % en tareas estructuradas y de conteo en single-stream con paridad greedy byte a byte al 100 %.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredados del modelo base.
- Procesamiento multimodal de imagen y texto (`image-text-to-text`): torre de visión de 27 capas en BF16 con MRoPE 3D intercalado, activable con `GR8_QW38_VISION=1`.
- Generación de código y tareas estructuradas, con mejoras de velocidad medidas mediante el drafter DFlash.
- Conteo y tareas estructuradas, con aceleración de +61–66 % en single-stream según el autor.
- Decodificación especulativa: drafter DFlash de bloques paralelos para single-stream y MTP grafo de capa 48 para concurrencia multi-stream (`--mtp 0..3`).
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el modelo base es conversacional.
- Caché de prefijo KV y de sesión en SSD vía `O_DIRECT` (`KV_STORE=ssd:...`), orientado a cargas con contexto largo persistente.

## Casos de uso

- Despliegue en DGX Spark o ASUS GX10 con memoria unificada: el perfil `bit200` deja el modelo residente en 46,4 GB, lo que permite servirlo en una sola caja de clase GB10 seleccionando K2 en tiempo de carga, sin re-descargar pesos.
- Servicio multi-caja con tensor parallelism: gr8 soporta `TP=1` a `TP=4` y escalado de ancho en vivo con `GR8_PTAB=2` y `bin/g6layout`, de modo que un clúster de cuatro boxes puede repartir los expertos (15,2 GB por caja en `bit200` con TP=2) y ajustar el perfil según la carga.
- Asistentes multimodales con imagen: con `GR8_QW38_VISION=1` el modelo procesa entrada de imagen y texto intercalados, adecuado para descripción de capturas, extracción de información de documentos escaneados o soporte visual en conversación.
- Generación de código asistida de baja latencia: el drafter DFlash Q4_0 ofrece +38 % de velocidad en código con paridad greedy byte a byte, útil en autocompletado en IDE o pipelines de CI/CD donde la latencia por token es crítica.
- Tareas de conteo y salida estructurada: las mejoras de +61–66 % en single-stream en tareas estructuradas y de conteo lo hacen adecuado para extracción de campos, validación de JSON o generación de tablas donde el formato exacto importa.
- Caché de sesión en SSD para contextos largos: `KV_STORE=ssd:...` con `O_DIRECT` permite reanudar conversaciones o documentos largos sin recalcular el prefijo, útil en atención al cliente o análisis documental repetido.
- Investigación en cuantización: los tres perfiles K2/K3/K4 con KL medido frente a BF16 (0,0537 / 0,0124 / 0,0046 de media) permiten estudiar la curva calidad-tamaño sobre un mismo checkpoint sin salir del repositorio.

## Benchmarks y rendimiento

| Perfil | bpw enrutado | Tamaño residente | KL media (model-written) | KL mediana (model-written) | Top-1 (model-written) | KL media (wikitext) | PPL wikitext (ref. 3,729) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bit200` | 2,00 | 46,4 GB | 0,0537 | 0,00743 | 92,60 % | 0,2177 | 3,845 (+3,11 %) |
| `bit300` | 3,00 | 61,5 GB | 0,0124 | 0,00157 | 96,34 % | 0,0796 | 3,737 (+0,23 %) |
| `bit400` | 4,00 | 76,6 GB | 0,0046 | 0,00054 | 97,70 % | 0,0373 | 3,723 (−0,17 %) |

Mediciones de KL a vocabulario completo en `float64` frente a BF16 (248.320 tokens), sobre 65.536 posiciones de test de WikiText-2 (32 × 2048) y 16.057 posiciones de asistente generadas por el modelo (8 × 2048). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: 46,4 GB (`bit200`), 61,5 GB (`bit300`) o 76,6 GB (`bit400`) residentes, incluyendo 16,0 GB de pesos densos, vocabulario, MTP y visión en BF16 (15,1 GB sin visión). El drafter DFlash añade 0,52 GB cuando se carga.
- Almacenamiento: el rowstore PLE (`ple/exlr8-ple-L001.bin`, 102,4 GB) se transmite de forma asíncrona desde NVMe local detrás de la capa 0; no reside en memoria.
- GPU objetivo: dispositivos de memoria unificada de clase NVIDIA GB10 (DGX Spark, ASUS GX10), en configuraciones de una a cuatro cajas.
- GPU de consumo: no disponible; el formato y el motor gr8 están orientados a GB10 y no se documenta soporte para RTX 4090 u otras GPU consumer.
- Despliegue: exclusivamente mediante `kindlingai/gr8` con `./gr8 qw38`, a `TP=1..4`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; un decoder EXL3 estándar produce pesos peores por la dependencia del redondeo E4M3.
- Latencia y throughput: el autor reporta +38 % en código y +61–66 % en tareas estructuradas y de conteo en single-stream con DFlash, con paridad greedy byte a byte; no se publican valores absolutos de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kindlingai/Qwen3.8-Flash-Next-exlr8-k2-k3-k4 | no disponible (MoE 512 expertos) | no disponible | exlr8/trellis + BF16 | qwen-community-1.0 | Hugging Face, motor gr8 |
| kindlingai/glm-5.3-exlr8-k2-k3-k4 | no disponible | no disponible | exlr8/trellis | no disponible | Hugging Face, motor gr8 |
| kindlingai/glm-5.3-flash-exlr8-k2-k3-k4 | no disponible | no disponible | exlr8/trellis | no disponible | Hugging Face, motor gr8 |

Las dos alternativas comparten el mismo formato byte a byte y el mismo motor, por lo que la comparación relevante es de modelo base (Qwen3.8-Flash-Next frente a GLM-5.3 y GLM-5.3-Flash), no de cuantización. No se dispone de datos de rendimiento comparativo entre ellas en la información proporcionada.

## Limitaciones y advertencias

- Dependencia dura del redondeo E4M3: sin redondeo round-to-nearest-even saturante antes de aplicar los vectores laterales, los pesos leídos de los mismos bytes son medibles peores. Un decoder EXL3 estándar no es válido.
- Dependencia de motor único: solo `kindlingai/gr8` sirve esta release; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Hardware restringido: orientado a GB10 (DGX Spark, ASUS GX10); no se documenta funcionamiento en GPU consumer.
- El perfil `bit200` degrada la perplejidad de WikiText un +3,11 % y baja el top-1 a 92,60 %; no es adecuado si la fidelidad al BF16 es prioritaria.
- El rowstore PLE de 102,4 GB requiere NVMe local con suficiente ancho de banda; sin él, el rendimiento de la capa 0 puede degradarse.
- Licencia `qwen-community-1.0` con implicaciones para uso comercial que deben revisarse en el archivo LICENSE; la model card la etiqueta como `other`.
- Idiomas soportados no declarados; no se puede asumir cobertura multilingüe sin verificación.
- Riesgo de alucinación y sesgos del modelo base: no cuantificados en la información disponible.
- Solo 1 like y 35.354 descargas en el momento de la ficha; el ecosistema alrededor del formato es reducido y el soporte comunitario, limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kindlingai/Qwen3.8-Flash-Next-exlr8-k2-k3-k4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor gr8: https://github.com/kindlingai/gr8
- Documentación de Qwen3.8 en gr8: https://github.com/kindlingai/gr8/blob/main/docs/QWEN38.md
- Especificación del formato exlr8: https://github.com/kindlingai/exlr8/blob/main/FORMAT.md
- Receta 1× DGX Spark: https://github.com/kindlingai/recipes/tree/main/qwen3.8-flash-next/dgx-spark/1x/exlr8-gr8
- Cuantización hermana GLM-5.3: https://huggingface.co/kindlingai/glm-5.3-exlr8-k2-k3-k4
- Cuantización hermana GLM-5.3-Flash: https://huggingface.co/kindlingai/glm-5.3-flash-exlr8-k2-k3-k4
