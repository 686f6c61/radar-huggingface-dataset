# IteraCompute/granite-docling-v2-2b-NVFP4

## Resumen

`granite-docling-v2-2b-NVFP4` es una cuantizacion en formato NVFP4 (W4A16) del modelo multimodal `ibm-granite/granite-docling-v2-2b` de IBM, publicada por IteraCompute. El modelo original es un sistema de conversion de documentos a formato estructurado: recibe imagenes de paginas (documentos escaneados, PDF renderizados, capturas) y emite XML en DocLang, un lenguaje intermedio que codifica tablas OTSL, formulas LaTeX, cajas delimitadoras y jerarquia de contenido. La version NVFP4 reduce el peso de los tensores de 5,00 GiB a 3,38 GiB (un 32,4 % menos) manteniendo en BF16 nativo el codificador visual, los bloques de atencion, las cabezas de decodificacion especulativa MTP y los embeddings.

La relevancia de esta ficha es doble: por un lado documenta un modelo especializado en parsing de documentos multilingue con alta fidelidad (95,8 % de 1-NED de contenido sobre 20.502 paginas segun la model card del cuantizador); por otro, muestra una tecnica de cuantizacion selectiva que preserva las partes sensibles del modelo (vision, atencion, cabezas especulativas) y solo comprime las matrices FFN del backbone de texto. El resultado cabe en GPUs consumer Blackwell de 6-8 GB o mas, lo que abre el despliegue de OCR estructurado de alta calidad en hardware asequible.

El modelo base tiene 2B parametros y una ventana de contexto de 131K tokens, lo que permite procesar paginas densas y documentos de varias paginas en una sola pasada. La licencia es Apache 2.0 tanto en el original como en la cuantizacion, sin restricciones para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (codificador visual de 27 capas + backbone de texto Granite de 24 capas + conectores DeepStack + 3 cabezas MTP de decodificacion especulativa) |
| Parametros totales | 2B (modelo base); recuento exacto no verificado en la informacion disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131K tokens (segun la model card del cuantizador) |
| Tipos de cuantizacion | NVFP4 W4A16 con `group_size=16`, escalas FP8-E4M3 por bloque y `weight_global_scale` compartido; tensores protegidos en BF16 |
| Idiomas soportados | en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `compressed-tensors`, servible con vLLM |

## Arquitectura y entrenamiento

El modelo base `granite-docling-v2-2b` combina un codificador visual de 27 capas con un backbone de texto Granite de 24 bloques de atencion. Los conectores DeepStack fusionan caracteristicas visuales en multiples profundidades del backbone, lo que ayuda a preservar detalles finos como notas al pie, glifos CJK o arabes densos y coordenadas de layout. El modelo incorpora tres cabezas de decodificacion especulativa MTP (Multi-Token Prediction), que permiten generar varios tokens por paso y acelerar la inferencia de XML DocLang. La salida se estructura en DocLang, un formato que codifica tablas OTSL, formulas LaTeX y cajas delimitadoras de 512x512.

La model card del cuantizador no detalla la composicion del dataset de entrenamiento original (numero de tokens, mezcla de idiomas, si hubo RLHF o DPO). Lo que si documenta es el proceso de cuantizacion: se congelaron en BF16 el codificador visual completo (892,9 MiB), los conectores DeepStack, los 24 bloques de self-attention (480,0 MiB), las 3 cabezas MTP (396,1 MiB) y los embeddings y `lm_head` (1.045,3 MiB), sumando 2,75 GiB de tensores protegidos. Solo se cuantizaron a NVFP4 las 72 matrices FFN del backbone de texto (`gate_proj`, `up_proj`, `down_proj` de las 24 capas, con formas [8192, 2048] y [2048, 8192]). El SQNR medio de las FFN cuantizadas es de 20,466 dB (minimo 20,43 dB), y el `weight_global_scale` se comparte de forma identica entre pares `(gate_proj, up_proj)` para alinearse con vLLM.

## Capacidades

- Conversion de imagenes de documentos a XML DocLang estructurado.
- Reconocimiento de tablas en formato OTSL con alineacion de celdas.
- Extraccion de formulas matematicas en LaTeX.
- Deteccion de layout con cajas delimitadoras de 512x512.
- OCR multilingue en 12 idiomas (incluido espanol) con soporte de glifos CJK y arabes.
- Procesamiento de documentos densos de hasta 131K tokens de contexto.
- Decodificacion especulativa MTP con 3 cabezas para acelerar la generacion.
- Entrada multimodal image-text (pipeline `image-text-to-text`).
- Conversacional: soporta interaccion multi-turno segun los tags del repo.
- No se documenta soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Digitalizacion de archivos administrativos: el modelo convierte PDF escaneados en XML DocLang estructurado, preservando tablas y jerarquia, lo que facilita la indexacion posterior en buscadores internos o sistemas de gestion documental.
- Extraccion de tablas financieras: gracias al formato OTSL y a las cajas delimitadoras, se pueden reconstruir balances y estados de resultados de informes anuales escaneados sin post-procesado manual de celdas.
- Procesamiento de documentacion tecnica multilingue: con soporte de 12 idiomas, un mismo pipeline puede digerir manuales en ingles, aleman, japones o arabe y normalizarlos a un formato comun para traduccion o busqueda.
- Conversion de articulos cientificos a LaTeX: la deteccion de formulas matematicas y la estructura DocLang permiten reconstruir papers con ecuaciones para su reutilizacion en repositorios academicos.
- Despliegue en estaciones de trabajo con GPU consumer: al ocupar 3,38 GiB de pesos, cabe en RTX 5060/5070/5080/5090 (6-8 GB o mas) y deja margen para cache KV en lotes concurrentes, lo que habilita OCR estructurado en local sin depender de la nube.
- Servicio de parsing como API interna: con `vllm serve` y decodificacion especulativa MTP se puede montar un endpoint de conversion documento-a-DocLang para integrarlo en pipelines de ingestion de datos (ETL) o en sistemas RAG.
- Auditoria de contratos y facturas: la combinacion de layout, tablas y texto permite extraer campos clave de documentos comerciales escaneados y validarlos contra esquemas, reduciendo la revision manual.

## Benchmarks y rendimiento

La model card del cuantizador reporta un 95,8 % de 1-NED de contenido sobre 20.502 paginas para el modelo base, y un SQNR medio de 20,466 dB (minimo 20,43 dB) para las FFN cuantizadas a NVFP4. No se publican resultados desglosados de MMLU, HumanEval, GSM8K ni de benchmarks de OCR estandar (OmniDocBench, etc.) en la informacion disponible.

| Metrica | Valor | Fuente |
|---|---|---|
| 1-NED de contenido (modelo base) | 95,8 % sobre 20.502 paginas | Model card del cuantizador |
| SQNR medio FFN (NVFP4) | 20,466 dB | Model card del cuantizador |
| SQNR minimo FFN (NVFP4) | 20,43 dB | Model card del cuantizador |
| Reduccion de pesos | 32,4 % (5,00 GiB a 3,38 GiB) | Model card del cuantizador |
| SQNR medio hermano MXFP4 | 19,03 dB | Model card del cuantizador |

## Requisitos de hardware

- VRAM estimada para pesos: 3,38 GiB en NVFP4 (frente a 5,00 GiB en BF16).
- VRAM total para inferencia: no disponible de forma exacta; hay que sumar cache KV para 131K tokens de contexto y el estado de las cabezas MTP. En la practica, la model card apunta a GPUs de 6-8 GB o mas para lotes concurrentes.
- GPUs recomendadas: NVIDIA Blackwell (RTX 5060, 5070, 5080, 5090) por el soporte nativo de NVFP4; tambien valido en A100, H100 y otras GPUs con soporte de `compressed-tensors` en vLLM.
- Cabe en GPU consumer: si, en la gama RTX 50xx de NVIDIA segun la model card.
- Opciones de despliegue: `vllm serve` con `--speculative-config '{"method": "mtp", "num_speculative_tokens": 3}'`; Transformers para carga basica. No se documenta soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles de forma numerica; la model card menciona que la decodificacion especulativa MTP de 3 cabezas se preserva en BF16 para mantener el rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `IteraCompute/granite-docling-v2-2b-NVFP4` | 2B | 131K | NVFP4 W4A16 | Apache 2.0 | Cuantizacion selectiva; vision y atencion en BF16 |
| `IteraCompute/granite-docling-v2-2b-MXFP4` | 2B | 131K | MXFP4 | Apache 2.0 | Hermano del mismo autor; 3,35 GiB y 19,03 dB de SQNR medio |
| `ibm-granite/granite-docling-v2-2b` | 2B | 131K | BF16 safetensors | Apache 2.0 | Modelo base sin cuantizar; 5,00 GiB de pesos |
| Modelos OCR/document parsing alternativos | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos verificados en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce error numerico en las FFN (SQNR medio 20,466 dB); aunque la model card lo presenta como alta fidelidad, no se sustituye por una evaluacion end-to-end de calidad de DocLang generado.
- El codificador visual, la atencion, las cabezas MTP y los embeddings se mantienen en BF16, por lo que el ahorro de VRAM se limita al backbone de texto; el consumo total no se reduce en la misma proporcion.
- Los benchmarks publicados se centran en 1-NED de contenido y SQNR; no hay datos de robustez frente a documentos degradados, rotados o con ruido.
- Riesgo de alucinacion en la generacion de DocLang: el modelo puede inventar etiquetas o coordenadas en paginas ambiguas o de baja calidad; conviene validar la salida contra un esquema.
- El soporte de 12 idiomas esta declarado, pero no se detalla el rendimiento por idioma; el espanol figura en la lista sin metrica especifica.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero el modelo base y la cuantizacion son responsabilidad de sus respectivos autores.
- Requiere vLLM con soporte de `compressed-tensors` y NVFP4; el despliegue en GPUs no Blackwell o en otros runtimes (llama.cpp, Ollama) no esta documentado.
- El recuento de parametros del repo no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IteraCompute/granite-docling-v2-2b-NVFP4
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Hermano MXFP4: https://huggingface.co/IteraCompute/granite-docling-v2-2b-MXFP4
- Coleccion de cuantizaciones FP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Toolkit de cuantizacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
