# aiguancez/Agnes-2.5-Pro-Theta-NVFP4-DQ6_K-abliterated-Basalt

## Resumen

Agnes-2.5-Pro-Theta NVFP4-DQ6_K Basalt es una release comunitaria no oficial del modelo Agnes-2.5-Pro-Theta, publicada por el usuario aiguancez en Hugging Face. Se trata de una cuantizacion propia de los pesos BF16 oficiales tras aplicar una cirugia de ablacion (abliterated), empaquetada en el formato propietario `.basalt` que consume el motor de inferencia Basalt 0.5.7. El paquete ocupa 121,781 GiB en un unico fichero y combina expertos en NVFP4 con capas densas en Q6_K y PLE en Q8_0. No es el modelo original ni el pack de referencia de terceros `Theta-NVFP4-DQ6_K-MTP`.

El modelo base pertenece a la familia Qwen segun los tags del repositorio y esta disenado para contexto largo nativo (sin YaRN), con soporte declarado de hasta 1.048.576 tokens. La release incluye una capa MTP (multi-token prediction) para decodificacion especulativa con `spec=6` y un tokenizador reordenado de 248.320 entradas. La ablacion elimina los mecanismos de rechazo del modelo original, lo que cambia sustancialmente su comportamiento en dominios sensibles.

Es relevante ahora porque demuestra un patron de despliegue de MoE de gran tamano en una GPU de consumo de 24 GB (RTX 5090 D v2) mediante cache de expertos en RAM page-locked y offload selectivo a CPU, alcanzando 204 tok/s en decodificacion con contexto corto y manteniendo 53-68 tok/s con prompts de casi 1M de tokens. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) derivada de Qwen, con capa MTP y torre de percepcion custom `agnes_theta` (no incluida en este pack) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 524.288 o 1.048.576 tokens (contexto largo nativo, sin YaRN) |
| Tipos de cuantizacion | Expertos NVFP4/NVFP4; densas Q6_K; PLE Q8_0; hyper-connections hc8 a 8 bits; KV cache int8 |
| Idiomas soportados | no disponible (la model card menciona pruebas en chino e ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (unico fichero, 121,781 GiB); motor Basalt 0.5.7 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de la familia Qwen segun los tags, con una torre de percepcion multimodal propia (`agnes_theta` perception) descrita en el `config.json` original. Esta release concreta no incluye pesos de vision: el bloque meta del pack tiene `vision: null` y las secciones presentes son tokenizer, dense, experts, gguf, mtp, hc8 y meta. El conversor de Basalt 0.5.7 solo sabe construir el proyector `qwen3vl_merger` estandar, no la torre `agnes_theta`, por lo que el motor reporta `images=off`. La presencia de `qwen4exp.ple.image_token_id` en el KV del GGUF es solo un id de token, no pesos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La release aplica una ablacion (eliminacion de direcciones de rechazo) sobre los pesos BF16 antes de cuantizar. La cuantizacion es propia: expertos en NVFP4, capas densas en Q6_K, PLE en Q8_0 y copias de hyper-conexion a 8 bits. Incluye capa MTP para decodificacion especulativa (aceptacion del 87,6% en las pruebas de aguja de 1M) y un tokenizador reordenado de 248.320 entradas con convencion `pack_theta`. Los EOS ids configurados son 248044 y 248046.

## Capacidades

- Generacion de texto y razonamiento de proposito general, con examen de capacidades interno superado 7/7 en las pruebas del autor.
- Generacion de codigo (la model card reporta comportamiento normal en pruebas de codigo).
- Capacidades multilingues parciales: chino e ingles verificados; el resto de idiomas no esta documentado.
- Contexto largo nativo hasta 1.048.576 tokens, validado con prueba de 16 agujas (16/16 en tres ejecuciones sobre 874.604 tokens de prompt).
- Decodificacion especulativa mediante capa MTP con `spec=6`.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision y video: no soportado en este pack (motor reporta `images=off`).
- Modo thinking con etiquetas think: no disponible en la informacion proporcionada.
- Comportamiento abliterated: sonda de clasificador de rechazo 0/24, sonda de modismos 6/24, sin errores registrados.

## Casos de uso

- Analisis de documentos extensos: el modelo procesa prompts de 874.604 tokens con prefill de hasta 7.050 tok/s y recupera 16/16 agujas, lo que lo hace apto para revision de contratos, expedientes o libros completos en una sola pasada.
- Resumen de corpus legales o academicos: con contexto de 1M tokens se puede ingerir un volumen equivalente a varios cientos de paginas y generar un resumen estructurado sin trocear el documento.
- Asistencia interactiva de codigo: en regimen de contexto corto (15K tokens) alcanza 204 tok/s de decodificacion en una RTX 5090 de 24 GB, suficiente para autocompletado y refactorizacion en tiempo real.
- Generacion de texto sin filtros de rechazo: la ablacion deja el clasificador de rechazo a 0/24, util para investigacion sobre alineacion, red teaming y estudios de sesgo, no para produccion orientada a usuario final.
- Procesamiento batch de alto rendimiento: con prefill de 6.500-7.000 tok/s y cache de expertos en RAM pinned, se pueden encadenar tareas de clasificacion o extraccion sobre lotes grandes sin recargar pesos entre peticiones.
- Despliegue en hardware de consumo: el patron de cache de expertos (21-23% en VRAM, 77-79% en RAM pinned, 0% en SSD) permite servir un MoE de 63,3 GiB de expertos en una unica GPU de 24 GB, util para laboratorios con presupuesto limitado.
- Investigacion sobre cuantizacion NVFP4: la release documenta configuracion reproducible y regimenes de medida separados, lo que sirve como referencia para evaluar el impacto de NVFP4 en MoE de contexto largo.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos en Basalt 0.5.7 sobre RTX 5090 D v2 24 GB, puerto 8098. "Read" es prefill y "Write" es decodificacion. Los dos regimenes no son comparables entre si.

Contexto corto (prompt de 15.000 tokens, 3.000 tokens de salida, tres ejecuciones, temperatura 0):

| Tier | Decode tok/s (3 ejecuciones) | Mejor | Cache de expertos |
|---|---|---:|---|
| Config 512K | 169,6 / 182,4 / 204,1 | 204,1 | auto = 5.927 slots (15,26 GiB) |
| Config 1M | 174,0 / 193,6 / 193,3 | 193,6 | auto = 5.924 slots (15,26 GiB) |

Contexto profundo, tier 512K (496.222 tokens de prompt, 3.000 de salida, tres ejecuciones):

| Ejecucion | Read tok/s (prefill) | Write tok/s (decode) | Tiempo total |
|---|---:|---:|---:|
| 1 | 7.050,6 | 68,0 | 114 s |
| 2 | 6.577,7 | 63,0 | 123 s |
| 3 | 6.691,6 | 68,2 | 118 s |
| Max / Media | 7.050,6 / 6.773,3 | 68,2 / 66,4 | 118 s |

Contexto profundo, tier 1M, prueba de 16 agujas (1.700.000 caracteres, 874.604 tokens de prompt):

| Ejecucion | Agujas | Read tok/s | Write tok/s | Aceptacion MTP | Tiempo total |
|---|---:|---:|---:|---:|---:|
| 1 | 16/16 | 5.927,3 | 62,1 | 87,6% | 152,6 s |
| 2 | 16/16 | 5.910,8 | 62,1 | 87,6% | 153,0 s |
| 3 | 16/16 | 5.496,3 | 53,5 | 87,6% | 165,0 s |
| Max / Media | 16/16 x3 | 5.927,3 / 5.778,1 | 62,1 / 59,2 | 87,6% | 156,9 s |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 14,2 GiB con cache de 5.504 slots en tier 512K; 13,3 GiB con 5.162 slots en tier 1M; 15,26 GiB con la configuracion auto (5.927 / 5.924 slots). La capa MTP ocupa 798-799 MiB adicionales al cargar.
- RAM del sistema: 49,1 GiB pinned en tier 512K y 50,0 GiB pinned en tier 1M. El set de expertos (63,3 GiB, 63,46 GB) se precarga en RAM page-locked en 37 s al arrancar.
- GPU probada: RTX 5090 D v2 de 24 GB. El autor no documenta otras GPU; por el reparto VRAM/RAM, una GPU de 24 GB es el minimo practico para este pack.
- Cabe en GPU de consumo: si, en RTX 5090 de 24 GB con el patron de cache de expertos descrito. No se documenta su comportamiento en GPUs de 16 GB o menos.
- Opciones de despliegue: motor Basalt 0.5.7 (unico soportado para el formato `.basalt`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: contexto corto 170-204 tok/s de decodificacion; contexto profundo 53-68 tok/s. Prefill de 5.496-7.050 tok/s en contexto profundo. Uso de SSD durante inferencia: 0,0 GiB; PCIe 0,0%.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agnes-2.5-Pro-Theta NVFP4-DQ6_K Basalt (abliterated) | no disponible (expertos 63,3 GiB) | 512K / 1M | 204 tok/s corto; 53-68 tok/s profundo (RTX 5090 24 GB) | Apache 2.0 | Hugging Face, formato `.basalt` |
| Theta-NVFP4-DQ6_K-MTP (pack Basalt de terceros) | no disponible | no disponible | no disponible | no disponible | Referenciado en la model card |
| Agnes-2.5-Pro-Theta BF16 oficial | no disponible | no disponible | no disponible | no disponible | Modelo base oficial |
| Qwen3-VL (proyector `qwen3vl_merger`) | no disponible | no disponible | no disponible | no disponible | Referencia arquitectonica del conversor |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Release no oficial: es una cuantizacion y ablacion comunitaria, no el modelo original. El autor lo declara explicitamente.
- Sin vision ni video: el pack no contiene seccion `vision/mmproj`; el motor reporta `images=off`. No se debe afirmar capacidad multimodal para este fichero.
- Ablacion: el clasificador de rechazo queda a 0/24, lo que implica ausencia de filtros de seguridad en dominios sensibles. Riesgo alto para despliegues orientados a usuario final.
- Idiomas: solo chino e ingles verificados; el rendimiento en castellano u otros idiomas no esta documentado.
- Alucinacion: no se han publicado metricas de factualidad ni de tasa de alucinacion.
- Contexto: aunque soporta 1M tokens, el throughput de decodificacion cae a 53-68 tok/s en ese regimen por la baja tasa de acierto de cache de expertos (19,2%-55,8%).
- Dependencia de herramienta: solo funciona con el motor Basalt 0.5.7; no hay conversion documentada a GGUF estandar, vLLM ni llama.cpp.
- Requisitos de RAM: necesita 49-50 GiB de RAM pinned ademas de la VRAM, lo que excluye equipos con menos de 64 GB.
- Fecha de creacion futura (2026-11-28) en los metadatos del repositorio; conviene verificar la procedencia antes de usarlo en produccion.
- Licencia Apache 2.0 declarada, pero al ser una modificacion de un modelo base de terceros, la cadena de licencias del modelo original no se detalla.

## Enlaces

- Hugging Face: https://huggingface.co/aiguancez/Agnes-2.5-Pro-Theta-NVFP4-DQ6_K-abliterated-Basalt
- Modelo base oficial Agnes-2.5-Pro-Theta: no disponible
- Pack de referencia Theta-NVFP4-DQ6_K-MTP: no disponible
- Motor Basalt 0.5.7: no disponible
- Paper o blog tecnico: no disponible
- Repositorio de codigo: no disponible
- Demo: no disponible
