# ktquant/nemotron-3.5-bolt-e4b-ktq

## Resumen

`ktquant/nemotron-3.5-bolt-e4b-ktq` es una cuantizacion comunitaria de tercera generacion del modelo multimodal `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16`, publicada por el autor ktquant bajo el esquema KTQ-v1 (Knapsack Trellis Quant). El modelo cubre entrada de imagen, video y audio junto con texto, y esta pensado para ejecutarse en el runtime Radiance sobre GPUs AMD con arquitectura RDNA 4 (gfx1201), mediante el plugin `radiance-ktq`.

La cuantizacion aplica una asignacion de precision por matriz resuelta con programacion dinamica de Lagrange sobre curvas de distorsion medidas, en pasos fraccionarios de 1/8-bpw y combinando dos formatos: `mad` (INT8 con agrupacion a8g128) para las proyecciones FFN y `cub` en FP16 para atencion y cabeza LM. Se publican dos niveles, `m700` (techo de calidad, 9,60 GiB) y `m630` (recomendado, 9,29 GiB), que reducen el modelo de referencia de 14,52 GiB a menos de 10 GiB conservando todas las torres de vision, video y audio en BF16.

Es relevante ahora porque demuestra que un modelo multimodal de NVIDIA puede comprimirse con perdida casi despreciable (KLD de 0,0024 a 0,0046 frente a BF16) y acelerar la fase de prefill un 29,7 % a 2K y un 26,0 % a 16K respecto al nivel de mayor calidad, todo sobre una unica GPU Radeon AI PRO R9700. Incluye ademas el borrador especulativo DFlash de 5 capas que NVIDIA distribuye con el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base transformer multimodal con torres de vision, video y audio) |
| Parametros totales | No disponible en la informacion proporcionada |
| Parametros activos | No disponible en la informacion proporcionada |
| Longitud de contexto | Contexto evaluado hasta 64K tokens (prefill medido en 2K, 8K, 16K, 32K y 64K); longitud maxima nominal no disponible |
| Tipos de cuantizacion | KTQ-v1 con pasos fraccionarios de 1/8-bpw; hibrido `mad` (INT8 a8g128, rango K3.0-K6.0) y `cub` (FP16, rango K5.0-K8.0); embeddings por capa `ktq_hpack i8 g=256`; KV cache i8 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | NVIDIA Open Model License (`nvidia-open-model-license`) |
| Formato de pesos | Contenedores `.rad` (formato Radiance), no safetensors ni GGUF; repo de 47,0 GB |

## Arquitectura y entrenamiento

La ficha corresponde a una cuantizacion, no a un entrenamiento nuevo. El modelo base es `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16` y la cuantizacion KTQ-v1 preserva integras en BF16 las torres de vision, video y audio, mantiene el `token_embd` en BF16 sin perdida, usa embeddings por capa `ktq_hpack i8 g=256` residentes en host (0 GiB de VRAM PLE), una cabeza LM en orden natural `cub + hout` y el borrador especulativo DFlash de 5 capas incluido por NVIDIA.

El proceso de calibracion empleo 1.516.611 tokens de texto con plantilla nativa (sin solapamiento con los conjuntos de evaluacion) combinados con 96 pasadas PNG de vision en BF16 y 64 pasadas WAV de audio a 16 kHz, con 169/169 hessianos BF16-WMMA exactos. Una auditoria de curtosis sobre las 42 proyecciones `ffn_down` dio 0 capas atipicas (mediana `amp128 = 46,07`, maximo `rms_max/med = 142,33`), lo que permitio asignar el 100 % de las FFN a `mad <= K6.0` (a8g128) en el nivel `m630`. La asignacion de precision final se resolvio con un DP lagrangiano de envolvente convexa en pasos continuos de 1/8 sobre curvas de distorsion medidas por matriz. El nivel `m630` combina `mad <= K6.0` (WMMA a8g128 en RDNA 4) en las 42 proyecciones FFN con `cub` FP16 sin perdida (K6.5-K8.0) en atencion y cabeza LM; el nivel `m700` usa `cub` FP16 puro.

## Capacidades

- Generacion de texto y razonamiento en modo "Thinking ON/OFF" (etiquetas think).
- Comprension de imagen en flujo image-text-to-text, con torre de vision BF16 preservada (verificado en reconocimiento OCR de PNG).
- Comprension de video, con torre de video BF16 preservada.
- Comprension de audio, con torre de audio BF16 preservada (verificado sobre sonda WAV).
- Llamada a herramientas y salida estructurada (structured tool call verificado en las pruebas de completitud).
- Razonamiento multi-paso de contexto largo: prueba de aguja en profundidad superada a 82K tokens.
- Decodificacion especulativa mediante el borrador DFlash de 5 capas incluido, con paridad verificada frente al modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multimodal: el modelo acepta texto, imagen y audio en la misma conversacion, de modo que un usuario puede enviar una captura de su incidencia o un audio y recibir una respuesta contextualizada; la ventana de 64K evaluada permite mantener hilos largos con historial completo.
- Automatizacion documental con OCR: la torre de vision BF16 permite extraer texto de facturas y formularios escaneados; la verificacion de OCR sobre PNG en BF16 confirma que la cuantizacion no degrada esa capacidad, y el modelo puede encadenar extraccion y estructuracion en tool calls.
- Analisis de llamadas o notas de voz: la torre de audio BF16 procesa WAV a 16 kHz, lo que permite transcribir y resumir grabaciones dentro de un mismo pipeline sin cambiar de modelo.
- Agentes de codigo y operaciones: la salida estructurada y el tool calling verificados permiten integrar el modelo como planificador en bucles de agentes que invocan APIs, con contexto de 64K para incluir trazas y ficheros largos.
- Busqueda de informacion en repositorios extensos: la prueba de aguja superada a 82K tokens lo hace apto para recuperar datos enterrados en documentos muy largos, como normativa o expedientes tecnicos.
- Despliegue soberano en hungar AMD: al ejecutarse mediante Radiance sobre una Radeon AI PRO R9700 con 9,29-9,60 GiB, encaja en estaciones de trabajo con GPUs RDNA 4 de 16-32 GiB sin depender de CUDA; el prefill de 11.232 tok/s a 2K reduce la latencia inicial en cargas de aplicacion web interactiva.
- Servicio de generacion asistida en tiempo real: con 79,5 tok/s de decodificacion a un solo usuario y DFlash activado, es viable para autocompletado y chat ligero con un solo flujo concurrente por GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos publicados son metricas de calidad de cuantizacion (KLD y Top-1 frente a la referencia BF16) y de velocidad de inferencia medidos en una AMD Radeon AI PRO R9700 (gfx1201, TP1, KV en bf16 o i8, `spec=0` para las pruebas de KLD).

| Nivel | Tamano | eval160 KLD | eval160 Top-1 | wikitext-2 KLD | wikitext-2 Top-1 | Prefill 2K / 16K / 64K | Decode c=1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| m700 (techo de calidad) | 9,60 GiB | 0,002359 | 98,51 % | 0,002957 | 98,03 % | 8.659 / 7.794 / 5.507 tok/s | 76,8 tok/s |
| m630 (recomendado) | 9,29 GiB | 0,004562 | 97,89 % | 0,006096 | 97,10 % | 11.232 / 9.822 / 6.372 tok/s | 79,5 tok/s |

Detalle de los corpus: `eval160_v2` con 160 documentos y 267.823 posiciones puntuadas (PPL de referencia BF16 29,6099); `wikitext-2-raw-v1` con 488 documentos y 292.281 posiciones (PPL de referencia BF16 161,5293). En `eval160_v2`, `m630` obtiene un PPL de 29,6299 frente a 29,6290 de `m700`; en wikitext-2, 161,9071 frente a 161,3772. El prefill de `m630` es un 29,7 % mas rapido a 2K, un 26,0 % a 16K y un 15,7 % a 64K que `m700` (prefill de 8K: 10.827 frente a 8.349 tok/s; de 32K: 8.440 frente a 6.874 tok/s). Ambas variantes superaron todas las puertas de completitud en silicio: Thinking ON/OFF, tool call estructurado, aguja a 82K, OCR de vision en BF16, sonda de audio WAV en BF16, paridad DFlash y 0 errores en tiempo de ejecucion. Mediciones de velocidad con cache de prefijo en frio.

## Requisitos de hardware

- VRAM estimada: el peso cuantizado ocupa 9,29 GiB (`m630`) o 9,60 GiB (`m700`); la referencia BF16 ocupa 14,52 GiB. El modelo base completo se beneficia de un presupuesto de 16-32 GiB al sumar KV cache, torres en BF16 y buffers.
- Los embeddings por capa (`ktq_hpack i8 g=256`) residen en host, con 0 GiB de VRAM dedicados a PLE, segun el autor.
- GPU usada en las mediciones: 1x AMD Radeon AI PRO R9700 (gfx1201, RDNA 4). El soporte declarado es AMD ROCm sobre RDNA 4; no hay datos publicados para CUDA ni para GPUs NVIDIA.
- Encaje en GPU de consumo: no disponible en la informacion proporcionada; el rango objetivo declarado es de 16 a 32 GiB en una unica GPU, lo que excluye tarjetas de menos de 16 GiB.
- Opciones de despliegue: runtime Radiance 2.14.0 o superior con el plugin `ktquant/radiance-ktq` r0.7.18 o superior, mediante la imagen `stilldeadcode/radiance:2.14.0`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: prefill entre 11.232 tok/s (2K) y 6.372 tok/s (64K) en `m630`; decodificacion de 79,5 tok/s con un solo flujo y DFlash activado. Latencia de primer token: no disponible.

## Comparativa con modelos similares

| Modelo | Tamano en disco | Contexto evaluado | Calidad frente a BF16 | Licencia | Plataforma |
|---|---:|---:|---|---|---|
| nemotron-3.5-bolt-e4b-ktq m630 (esta ficha) | 9,29 GiB | 64K (aguja a 82K) | KLD 0,004562 en eval160, Top-1 97,89 % | NVIDIA Open Model License | Radiance, ROCm, RDNA 4 |
| nemotron-3.5-bolt-e4b-ktq m700 | 9,60 GiB | 64K (aguja a 82K) | KLD 0,002359 en eval160, Top-1 98,51 % | NVIDIA Open Model License | Radiance, ROCm, RDNA 4 |
| NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 (referencia) | 14,52 GiB | no disponible | referencia | NVIDIA Open Model License | no disponible en la informacion proporcionada |
| Otras cuantizaciones del mismo modelo base | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de cuantizaciones comparables (GGUF, AWQ o GPTQ) de este modelo en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser una cuantizacion del modelo base, hereda los sesgos de `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16`.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; los datos disponibles solo miden divergencia de distribucion (KLD) frente a BF16. El p99.9 de KLD llega a 0,1620 en `m700` y a 0,3158 en `m630` en `eval160_v2`, con maximos de 5,159 y 12,820 respectivamente, lo que indica posiciones puntuales de mayor divergencia.
- Restriccion de plataforma: los contenedores `.rad` requieren el runtime Radiance 2.14.0+ y el plugin `radiance-ktq` r0.7.18+; no son cargables en vLLM, llama.cpp, Ollama ni transformers.
- Restriccion de hardware: el rendimiento documentado corresponde a ROCm sobre RDNA 4 (gfx1201); las rutas `a8g128` y WMMA son especificas de esa familia.
- Licencia: NVIDIA Open Model License, con terminos adicionales respecto a una licencia permisiva estandar; deben revisarse antes de uso comercial.
- Idiomas soportados: no documentados, por lo que no hay garantia de rendimiento fuera de los idiomas del modelo base.
- Longitud de contexto maxima nominal: no documentada; el extremo verificado es de 82K tokens en prueba de aguja.
- El repositorio no incluye resultados de benchmarks estandar de capacidad, de modo que no se puede inferir calidad de razonamiento o de codigo a partir de la ficha.

## Enlaces

- Hugging Face: https://huggingface.co/ktquant/nemotron-3.5-bolt-e4b-ktq
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Runtime Radiance: https://git.stilldeadco.de/radiance/radiance-ro
- Plugin radiance-ktq: https://git.stilldeadco.de/ktquant/radiance-ktq
- Releases del plugin: https://git.stilldeadco.de/ktquant/radiance-ktq/releases
- Creditos y agradecimientos: https://git.stilldeadco.de/ktquant/radiance-ktq#credits-and-acknowledgments
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-services/nvidia-open-model-license/
- Contacto: mail@ktquant.org
