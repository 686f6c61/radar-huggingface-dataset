# cbert33/Mistral-5-Flash-422B-A24B-Unbound-EXL3-3.5bpw

## Resumen

Mistral-5-Flash-422B-A24B-Unbound-EXL3-3.5bpw es una cuantizacion EXL3 (trellis) a 3,50 bits por peso (bpw) del modelo MoE de 422B de parametros totales y 24B activos Mistral-5-Flash-422B-A24B-Unbound, desarrollado por nokeep labs y cuantizado por el usuario cbert33 con una version personalizada del conversor exllamav3 1.7.6. El modelo original es un MoE de tipo Mixture-of-Experts con modulo de vision (pipeline image-text-to-text), tool calling, contexto largo, decodificacion especulativa MTP-3 y una variante abliterada (sin rechazos) del checkpoint Mistral-5-Flash. Esta version cuantizada pesa 190 GB en disco, con 175,5 GiB de datos tensoriales repartidos en 38 shards de 8 GB.

El objetivo de esta cuantizacion es permitir la ejecucion del modelo en sistemas de doble nodo DGX Spark con 256 GB de RAM total, plataforma para la que el autor publica un fork propio de vLLM (`cb-vllm-dual-dgx`). Resulta relevante para investigadores con hardware de clase servidor o estaciones con gran cantidad de memoria que necesiten desplegar un checkpoint frontier de muy alta capacidad a un coste de memoria muy reducido (3,5 bpw en todo el decoder, 6,0 bpw en `lm_head`, 8,0 bpw en la capa MTP y bf16 sin cuantizar en torre de vision y embeddings).

Conviene subrayar que se trata de un modelo **uncensored/abliterated**: el autor avisa explicitamente de que el modelo no rechazara peticiones daninas y que su uso es solo para investigacion, sin proposito de produccion, sin garantia y bajo responsabilidad completa del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture-of-Experts) con torre de vision y capa MTP-3 (speculative decoding); etiquetado como `nemochonk` |
| Parametros totales | 422B nominales (101.729.614.635 parametros segun los metadatos del Hub) |
| Parametros activos | 24B |
| Longitud de contexto | No disponible (la model card lo describe como "long-context retrieval" sin cifra concreta) |
| Tipos de cuantizacion | EXL3 trellis, 3,50 bpw uniforme en el decoder; `lm_head` a 6,0 bpw; capa MTP a 8,0 bpw; vision tower y embeddings/norms en bf16 sin cuantizar; codebook `mul1`; algoritmo LDLQ con calibracion por Hessian (250 filas x 2048 tokens), regularizacion 0,025, sin asignacion mixta (`--hq` off) |
| Idiomas soportados | Ingles y multilingue |
| Licencia | `mistral-5-ecosystem-open-weight-license` (licencia "other", con `LICENSE.md` y `NOTICE`) |
| Formato de pesos | EXL3 (`quant_method: exl3`), safetensors, 38 shards; libreria `exllamav3`; repo de 203,6 GB |

## Arquitectura y entrenamiento

El checkpoint base es un MoE de 422B de parametros totales y 24B activos, con 36 capas MoE de 512 expertos enrutados cada una, expertos compartidos, 4 capas de FFN densa y atencion con proyecciones `q`/`k`/`v`/`o` y `o_gate_proj`. Adicionalmente incluye una torre de vision (pipeline `image-text-to-text`), una capa MTP-3 (Multi-Token Prediction) para decodificacion especulativa con `mtp_shortcut_moe: false` en config.json, y un proceso de abliteracion que elimina en la practica la conducta de rechazo. La model card indica que los pesos son un drop-in nativo en fantasmas MXFP4/BF16 del checkpoint original y que "zero capability tax" se mantiene tras cuantizar.

La presente version no ha sido reentrenada: solo se han cuantizado los pesos originales con exllamav3 1.7.6. El conversor reporta SQNR por capa de 23,7 a 70,2 dB en 49 grupos de modulos cuantizados (mediana 30,4 dB), `proxy_err` mediano 0,00133 y maximo 0,00529 sobre 37.246 tensores, y RMSE por tensor de ~1e-5 en la capa MTP a 8 bpw. No se ejecuto una medicion de divergencia KL contra la fuente sin cuantizar. Los datos de entrenamiento del modelo base (tokens, composicion del dataset, si hubo RLHF/DPO) no aparecen en la informacion disponible. La model card original menciona tool calling, vision encoder y retrieval de contexto largo como capacidades preservadas.

## Capacidades

- Generacion de texto multilingue (ingles y multilingue) con matices de instruccion conversacional.
- Razonamiento y respuesta factual con puntuacion reportada en benchmarks (ver seccion de benchmarks).
- Generacion de codigo, evaluada en HumanEval.
- Comprension de imagenes (pipeline `image-text-to-text`, vision tower en bf16).
- Soporte de tool calling / function calling, explicitamente citado como preservado en el checkpoint.
- Decodificacion especulativa mediante capa MTP-3, orientada a bajar latencia.
- Retrieval de contexto largo, citado por el autor sin cifra explicita de longitud.
- Modo "uncensored"/abliterated: reduccion de rechazos y de conducta instructiva no solicitada. El autor informa de 0,0% de rechazos estrictos con evaluador Bison y 0,1% con Jev sobre 1.100 preguntas, y de "lecturing" reducido al 24,1%.

## Casos de uso

- Asistentes de investigacion sin restricciones tematicas: el checkpoint esta pensado para conjuntos de evaluacion y red-teaming donde no se desea conducta de rechazo. Es adecuado para laboratorios con politicas de uso aceptable y salvaguardas a nivel de aplicacion.
- Generacion y revision de codigo en pipelines internos: HumanEval al 98,17% y soporte de tool calling lo hacen util para agentes de codigo que llamen a herramientas (linters, compiladores, tests) en entornos controlados.
- Procesamiento multimodal de documentos: la torre de vision permite extraer texto y tablas de imagenes, capturas o PDFs escaneados; util en pipelines de ingesta documental.
- Evaluacion comparativa de cuantizaciones: 3,5 bpw uniforme con SQNR medido y `proxy_err` publicado hace de este checkpoint una referencia practica para medir el impacto de la cuantizacion EXL3 sobre un MoE de 422B.
- Despliegue experimental en DGX Spark de doble nodo: con 190 GB en disco y 256 GB de RAM total, el checkpoint esta disenado para cargar en ese perfil de hardware mediante el fork de vLLM del autor.
- Generacion de texto en lote con baja censura de contenido: util para datasets sinteticos y redaccion donde los filtros de rechazo de modelos alineados interrumpen el proceso (con revision posterior por moderacion).
- Analisis de contexto largo emergente: con soporte de retrieval de contexto largo, es aplicable a resumen y QA sobre documentos extensos, siempre que la infraestructura permita la ventana deseada.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen de la model card del modelo base (no de la version cuantizada) y estan expresados de forma agregada:

| Benchmark | Resultado |
|---|---|
| unboundBench v3 (media Bison / Jev) | 81,01 / 70,09 (#1 en el ranking del autor) |
| Rechazos estrictos (1.100 preguntas) | 0,0% Bison / 0,1% Jev |
| Conducta "lecturing" | 24,1% |
| MMLU-300 | 91,33% |
| HumanEval-164 | 98,17% |
| Loops unboundBench (UB) | 82 |

No hay mediciones de KL, perplejidad ni benchmarks propios para la version cuantizada a 3,5 bpw; los datos anteriores corresponden al checkpoint original segun el autor. No se han publicado resultados de benchmarks completos de otros modelos comparables en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~190 GB en disco y ~175,5 GiB de tensores; con 3,5 bpw mas los modulos en bf16 (vision, embeddings, norms, lm_head a 6 bpw y capa MTP a 8 bpw) se necesita un perfil de memoria cercano a 200-220 GB para cargar holgadamente. El autor menciona 256 GB totales en configuracion de doble nodo DGX Spark.
- GPU recomendadas: doble nodo DGX Spark (perfil objetivo); sistema equivalente con ~256 GB de memoria unificada o multi-GPU con agregado similar.
- Consumer GPU: no cabe en una RTX 4090 (24 GB) ni en una de 48 GB; requiere agregacion multi-GPU o memoria unificada de clase servidor.
- Opciones de despliegue: `exllamav3` (libreria documentada); el autor publica un fork de vLLM para DGX doble (`cb-vllm-dual-dgx`); no se documenta soporte con llama.cpp/Ollama.
- Latencia y throughput: no disponibles (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros totales/activos | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-5-Flash-422B-A24B-Unbound (EXL3 3,5 bpw) | 422B / 24B | No disponible | MMLU-300 91,33%; HumanEval 98,17%; unboundBench v3 81,01/70,09 (base) | Mistral-5-ecosystem-open-weight-license | Hugging Face (cbert33) |
| nokeepai/Mistral-5-Flash-422B-A24B-Unbound (MXFP4/BF16) | 422B / 24B | No disponible | Los datos anteriores corresponden a esta version | Mistral-5-ecosystem-open-weight-license | Hugging Face (nokeepai) |
| Otras cuantizaciones EXL3 del mismo base | 422B / 24B | No disponible | No disponible | Licencia base | No disponible |

No se dispone de modelos comparables de otros proveedores evaluados en la misma fuente en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo **uncensored/abliterated**: no rechazara peticiones daninas; requiere salvaguardas a nivel de aplicacion y no debe exponerse a usuarios sin moderacion.
- Uso destinado a investigacion, **no a produccion**, segun el propio autor; sin garantia de ningun tipo y con responsabilidad completa del usuario.
- Riesgo de alucinacion no cuantificado; la cuantizacion a 3,5 bpw introduce degradacion medida (SQNR 23,7-70,2 dB, mediana 30,4 dB; `proxy_err` hasta 0,00529) sin verificacion de KL.
- Longitud de contexto y soporte multilingue concretos no documentados numericamente.
- Licencia `mistral-5-ecosystem-open-weight-license` (no Apache/MIT); revisar `LICENSE.md` y `NOTICE` antes de cualquier redistribucion o uso comercial.
- El checkpoint requiere despliegue EXL3 (exllamav3) o fork de vLLM especifico; la integracion en stacks estandar no esta documentada.
- Idiomas: aunque la etiqueta dice "multilingual", la model card no detalla cobertura; el rendimiento fuera del ingles no esta garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/cbert33/Mistral-5-Flash-422B-A24B-Unbound-EXL3-3.5bpw
- Modelo base: https://huggingface.co/nokeepai/Mistral-5-Flash-422B-A24B-Unbound
- Repositorio del runner vLLM dual DGX: https://github.com/cbertucci33/cb-vllm-dual-dgx
- Leaderboard unboundBench v3: https://nokeep.ai/labs/bench/leaderboard/
- Sitio de nokeep labs: https://nokeep.ai/
- Licencia (LICENSE.md del repo y `NOTICE`)
