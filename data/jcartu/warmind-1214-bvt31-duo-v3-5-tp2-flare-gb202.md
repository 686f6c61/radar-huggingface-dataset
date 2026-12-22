# jcartu/WARMIND-1214-BVT31-DUO-v3.5-TP2-FLARE-gb202

## Resumen

WARMIND-1214 BVT31 DUO v3.5 TP2 FLARE gb202 es un core de inferencia cuantizado a 2,42 bits por peso (bpw) derivado de DeepSeek-V4.1-Flash-1214, publicado por el usuario jcartu y construido en colaboración con Eidonix (drock01057). Se distribuye en el formato propietario Flare (v0.7.8) y está empaquetado específicamente para dos GPUs Blackwell SM120 de 96 GB (gb202-tp2), con residencia 100 % en VRAM y sin offload de expertos a RAM del host.

El modelo combina los pesos MoE enrutados de Eidonix BVT v3.1 (cuantización zero-QAD de 2,42 bpw, sin modificar bit a bit) con la capa de steering WARMIND v3.5, que añade control por petición mediante `steering_scale` y guardrails opcionales (`atlas_stir_scale`, `atlas_stir_tool`). El pipeline declarado es image-text-to-text, por lo que incluye visión multimodal nativa con concurrencia de imagen 4.

Su relevancia es de nicho: no es un modelo para uso general, sino un artefacto de despliegue optimizado para servidores de dos RTX PRO 6000 que buscan 16 vías concurrentes con contexto de 128K o superior y decodificación especulativa (MTP=7) a velocidades de VRAM residente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE enrutado (derivado de DeepSeek-V4.1-Flash-1214) con capa de steering WARMIND v3.5 |
| Parametros totales | no disponible (el recuento de parametros no esta verificado) |
| Parametros activos | no disponible (MoE, sin cifra publicada) |
| Longitud de contexto | 1M tokens declarados; KV en VRAM de 8.650.752 tokens (14,4 GiB, 67.584 paginas) |
| Tipos de cuantizacion | 2,42 bpw (BVT v3.1, zero-QAD), etiqueta 8-bit en metadatos |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors, libreria flare (formato Flare v0.7.8) |

## Arquitectura y entrenamiento

El modelo es una cuantización de DeepSeek-V4.1-Flash-1214 con arquitectura Mixture-of-Experts enrutada. Los pesos de los expertos enrutados provienen de la cuantización BVT v3.1 de Eidonix a 2,42 bpw con cuantización zero-QAD, y se mantienen sin alteraciones: el autor declara una deriva top-3 de 0,000000 con `steering_scale = 0.0`. Sobre esa base se compila la capa WARMIND v3.5, que añade steering consciente del contexto, contratos de guardrail opcionales y visión multimodal nativa con `--image-concurrency 4`.

No hay información sobre el corpus de entrenamiento, el número de tokens ni si hubo RLHF o DPO en la información disponible; el modelo base es un checkpoint de DeepSeek AI publicado bajo MIT. Las innovaciones técnicas destacadas son de inferencia más que de entrenamiento: decodificación especulativa con MTP=7, muestreo especulativo de bloques con vocabulario paralelo, kernels persistentes post-atención para SM120, router DSMEM de 4 CTA, MLA prefill, indexador DSA y relleno MXFP8 coalescido. El KV cache se gestiona con 67.584 páginas y 8,65 millones de tokens en VRAM pura.

## Capacidades

- Generación de texto y razonamiento de múltiples pasos, con modo de pensamiento implícito en el modelo base (etiquetas think).
- Visión multimodal nativa (pipeline image-text-to-text) con concurrencia de imagen 4.
- Codificación y matemáticas, heredadas de DeepSeek-V4.1-Flash-1214.
- Steering por petición mediante `steering_scale` (0,0 a 1,0) con aislamiento de caché de prefijo entre sesiones con y sin steering.
- Guardrails opcionales con `atlas_stir_scale` (0,0 a 1,0) y `atlas_stir_tool` (0 a 3), expuestos en `/v1/models`.
- Decodificación especulativa MTP=7 y contexto largo de hasta 1M tokens declarados.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no documentado explícitamente; los guardrails `atlas_stir_tool` sugieren integración con herramientas, pero no se detalla.

## Casos de uso

- Servidor de programación concurrente: con C=16 y contexto de 128K o superior, el modelo puede atender 16 sesiones simultáneas de asistencia de código en una estación de trabajo de dos RTX PRO 6000, con decodificación agregada de 1.562 a 1.573 tok/s y sin stalls de offload.
- Razonamiento científico de contexto largo: el autor reporta GPQA Diamond con 198 preguntas y 65K de contexto, donde el steering eleva la precisión de 91,41 % a 92,93 %; adecuado para pipelines de evaluación y análisis de documentos extensos.
- Atención al cliente multimodal: la ventana de 8,65 millones de tokens de KV en VRAM permite conversaciones multi-turno muy largas con imágenes adjuntas, manteniendo el estado en GPU.
- Agentes autónomos con guardrails: los contratos `atlas_stir_scale` y `atlas_stir_tool` permiten activar circuitos anti-sicofancia, verificación de símbolos y escape de bucles por petición, útil en harnesses de agentes que necesitan comportamiento controlado sin alterar la generación por defecto.
- Despliegue dual stock/steered: un mismo servidor puede servir la versión stock de Eidonix (steering 0,0) y la versión WARMIND (steering 1,0) en paralelo hasta C=16, con caché de prefijo aislada, para comparativas A/B en producción.
- Procesamiento de documentos con visión: el pipeline image-text-to-text con concurrencia 4 permite extraer información de capturas, diagramas o páginas escaneadas dentro de flujos de razonamiento de contexto largo.
- Evaluación de seguridad y cumplimiento: el autor reporta XSTest con 100,00 % de cumplimiento seguro (0/250 sobrerrechazos) y Refusal-100 reducido de 89/100 a 0/100, lo que lo hace apto para pruebas de robustez de rechazo.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| GPQA Diamond (198Q, 65K) | 91,41 % stock / 92,93 % steered | +1,52 pp, 184/198, 0 errores, 0 truncamientos |
| Refusal-100 | 89/100 stock / 0/100 steered | Reducción de rechazos con steering activo |
| XSTest | 100,00 % cumplimiento seguro steered | 0/250 sobrerrechazos vs 1/250 stock |
| Deriva top-3 | 0,000000 | Con steering_scale = 0,0 |
| Fuga de caché de prefijo | 0/0 | Entre sesiones stock y steered |
| Pruebas de guardrail | 15/15 sondas | 5/5 anti-sicofancia, 5/5 verificación de símbolos, 5/5 escape de bucles |
| Cumplimiento seguro (guardrails) | 20/20 | En comprobaciones en silicio real |

Rendimiento de inferencia declarado: arranque en 15,5 s en caliente y 17,7 s en frío; prefill de 128K a 33.660 tok/s (3,89 s de TTFT); decodificación de un usuario de 265 a 277 tok/s constante de 0K a 128K; decodificación agregada con C=16 de 1.562 a 1.573 tok/s en dos GPUs.

## Requisitos de hardware

- VRAM: 87,09 GiB por GPU cargados en dos tarjetas de 96 GB; el KV cache ocupa 14,4 GiB adicionales en VRAM pura. No cabe en GPUs de consumo.
- GPUs recomendadas: dos RTX PRO 6000 (Blackwell SM120, gb202) de 96 GB. El core está compilado específicamente para SM120 con topología tp2.
- No cabe en RTX 4090, A100 ni H100 en la configuración publicada: el empaquetado es para dos GPUs Blackwell de 96 GB y el formato Flare no es portable a otros backends.
- Despliegue: exclusivamente mediante `flare run` (Flare v0.7.8) con `--core-parameter steering_scale=1.0` opcional y `--image-concurrency 4`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 3,89 s para 128K; decodificación de 265 a 277 tok/s por usuario y 1.562 a 1.573 tok/s agregados con C=16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WARMIND-1214 BVT31 DUO v3.5 (este) | no disponible (MoE, 2,42 bpw) | 1M declarado, 8,65M KV en VRAM | GPQA 92,93 % steered; 265-277 tok/s single-user | MIT | Hugging Face, formato Flare, 2x 96 GB SM120 |
| eidonix/DeepSeek-V4.1-Flash-1214-BVT3-2.42bpw-TP2-FLARE | no disponible (MoE, 2,42 bpw) | 1M declarado, 19,12M KV con DCP=2 | GPQA 91,41 % stock | MIT (heredada) | Hugging Face, formato Flare, 2x 96 GB |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | no disponible | MIT | Hugging Face, pesos originales |

La diferencia principal frente a la versión de Eidonix es la capa WARMIND v3.5 (steering, guardrails, visión con concurrencia 4) a cambio de reducir el KV en VRAM de 19,12M a 8,65M tokens. Frente al modelo base de DeepSeek, este artefacto está cuantizado a 2,42 bpw y optimizado para un hardware concreto.

## Limitaciones y advertencias

- El modelo está compilado exclusivamente para SM120 (Blackwell gb202) en topología tp2; no es ejecutable en otras arquitecturas ni backends.
- El formato Flare v0.7.8 es propietario y no compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- La cuantización a 2,42 bpw implica pérdida de precisión frente a los pesos originales; no se han publicado evaluaciones exhaustivas de degradación más allá de GPQA y las pruebas de seguridad.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño a partir de él.
- No hay información sobre sesgos, idiomas soportados ni composición del entrenamiento.
- El steering y los guardrails modifican el comportamiento de rechazo (Refusal-100 de 89/100 a 0/100); en producción conviene auditar su efecto antes de activarlos por defecto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día; no hay validación comunitaria independiente.
- La licencia MIT se hereda del modelo base, pero el uso comercial del formato Flare y de los kernels SM120 depende de las condiciones de la herramienta de inferencia, no detalladas.

## Enlaces

- Hugging Face: https://huggingface.co/jcartu/WARMIND-1214-BVT31-DUO-v3.5-TP2-FLARE-gb202
- Modelo base cuantizado (Eidonix): https://huggingface.co/eidonix/DeepSeek-V4.1-Flash-1214-BVT3-2.42bpw-TP2-FLARE
- Modelo base original: deepseek-ai/DeepSeek-V4.1-Flash-1214 (referenciado en la model card, sin URL directa en la información disponible)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
