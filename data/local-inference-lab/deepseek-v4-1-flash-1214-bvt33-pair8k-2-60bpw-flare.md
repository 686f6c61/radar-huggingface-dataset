# local-inference-lab/DeepSeek-V4.1-Flash-1214-BVT33-PAIR8K-2.60bpw-FLARE

## Resumen

DeepSeek-V4.1-Flash-1214-BVT33-PAIR8K-2.60bpw-FLARE es un paquete de ejecución multimodal cuantizado de forma agresiva a partir del modelo base DeepSeek-V4.1-Flash-1214. Lo publica el repositorio local-inference-lab y lo empaqueta en el runtime Flare de NVIDIA, una implementación nativa en Rust que no puede cargarse con Transformers, vLLM, SGLang ni llama.cpp. El modelo base mantiene los 384 expertos enrutados por capa y la torre de visión completa, y se comprime a 2.600 bits por peso (bpw) mediante el formato BVT v3.3 PAIR8K con cuantización Single-Plane E4M3×E4M3.

La relevancia de esta publicación reside en que consigue reducir un modelo de 543.6B parámetros totales a un paquete de 372.64 GiB que cabe en dos RTX PRO 6000 Blackwell de 96 GB (SM120) en topología tensor-parallel de 2. El ajuste se realiza con QAD on-policy a T=1.0 sobre 268.44M tokens, lo que limita la degradación medible: el KL de OOD15 se sitúa en 0.02582 con el modo DCP=2 activado y la precisión Top-1 alcanza el 93.12%. Con DCP=2 el sistema reserva 3.7 GiB de VRAM para caché KV y sostiene 4.310.784 tokens de contexto en memoria, con prefills fríos de 64K–128K en torno a 4.14 s y un throughput de hasta 1.440 tok/s con concurrencia 16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base DeepSeek-V4.1-Flash-1214); peso comprimido en BVT v3.3 PAIR8K (Single-Plane E4M3×E4M3) con kernels Pure-CuTeDSL SM120 |
| Parametros totales | 543.6B (peso completo segun la model card; no se detallan parametros activos ni configuracion MoE en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 128K en prefill medido; cache KV de 4.310.784 tokens en modo DCP=2 (3.7 GiB) y 2.126.208 en modo no-DCP (3.6 GiB) sobre 2×96 GB |
| Tipos de cuantizacion | BVT v3.3 PAIR8K a 2.600 bpw; E4M3×E4M3 single-plane; calibracion QAD v2.2 on-policy T=1.0 sobre 268.44M tokens |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Paquete de runtime Flare (no compatible con Transformers, vLLM, SGLang ni llama.cpp); revisiones gb202 y gb202-tp2-dcp2 |

## Arquitectura y entrenamiento

La publicación no entrena un modelo nuevo: parte del checkpoint deepseek-ai/DeepSeek-V4.1-Flash-1214 y aplica una cuantización post-entrenamiento con codebook de vecinos pares (PAIR8K, 8K entradas por celda de trellis) sobre una única matriz E4M3×E4M3. El códec trellis de Viterbi rápido O(S) y la empaquetación Lane-Local Super-Block se basan en el formato BVT y en EidoCal-PTQ de Derek Yates/Eidonix. La calibración QAD v2.2 se ejecuta con rollouts on-policy a temperatura 1.0 sobre 268.44M tokens, lo que aproxima la distribución de activaciones a la del modelo en uso real y minimiza el sesgo de cuantización.

Toda la parte de inferencia se implementa como kernels Pure-CuTeDSL para SM120 (GB202, tarjetas RTX PRO 6000 Blackwell), con persistencia de decode y exportación a núcleo unificado firmado. Se conservan los 384 expertos enrutados por capa y la torre de visión completa, de modo que el paquete mantiene el comportamiento multimodal (image-text-to-text). El autor describe el formato BVT como un esquema de "block vector trellis" pensado para cuantización extrema manteniendo fidelidad; el uso de FLARE implica que solo es desplegable dentro del runtime de NVIDIA.

## Capacidades

- Generación de texto y razonamiento conversacional en flujo multi-turno, con hasta 128K tokens de contexto en prefill.
- Comprensión multimodal image-text-to-text: la torre de visión se conserva íntegra en el paquete cuantizado (validado con 12/12 en pruebas de vision).
- Generación de código de alta velocidad: throughput medido de 403.9–408.1 tok/s de promedio en tareas de coding en modo DCP=2, con pico de 603.1 tok/s.
- Razonamiento de varios pasos soportado por la arquitectura del modelo base (el paquete no pierde capacidades del checkpoint original).
- Decodificación persistente (persistent-decode) dentro del runtime Flare, que reduce la sobrecarga por token.
- Soporte multi-contexto KV: 4.310.784 tokens de caché KV en VRAM en DCP=2 y 2.126.208 en modo sin DCP.
- Compatible con despliegues en topología tensor-parallel 2 con DCP=2 o DCP=1 sobre dos RTX PRO 6000.
- No se documentan capacidades de tool calling, agentes o modo "thinking" en la información proporcionada; debe asumirse que dependen del modelo base, no verificadas aquí.

## Casos de uso

- Servicio de chat multimodal en producción: el paquete mantiene la torre de visión y 4.3M tokens de caché KV, permitiendo conversaciones image-text-to-text con contextos muy largos (hasta 128K tokens de prefill medidos a 4.14 s) sobre hardware local de dos GPUs Blackwell.
- Generación de código asistida de alta concurrencia: con 1.428–1.440 tok/s en C=16 @ 0K y ~1.440 tok/s en C=16 @ 32K, el modo DCP=2 resulta adecuado para endpoints de autocompletado o revisión de código donde importa el throughput agregado.
- Sistemas de análisis documental con imágenes: la combinación de visión intacta y contexto KV extenso permite cargar lotes de páginas escaneadas y hacer preguntas de seguimiento sin reenviar el prompt (validación vision 12/12 en el soak test).
- Evaluación cualitativa y fidelidad de cuantización: el paquete publica métricas de divergencia (KL OOD15=0.0258, Top-1=93.12%) y realizaciones de soak test 82/82 (estonia 30/30, hotel 30/30, lavd 10/10, vision 12/12), lo que lo convierte en referencia para investigar formatos de cuantización extrema.
- Despliegue de investigación reproducible con presupuesto de VRAM acotado: con 3.7 GiB de caché KV y 372.64 GiB de pesos, el paquete cabe en estaciones de trabajo de dos RTX PRO 6000 de 96 GB, ofreciendo un modelo de 543.6B en local para experimentación.
- Benchmark de runtimes alternativos: dado que el formato solo es consumible por Flare, supone una pieza útil para comparaciones cuantitativas entre runtimes de inferencia en Blackwell (latencia de prefill, decodificación persistente, coste por token).
- Detección de degradación en tareas multilingues o de razonamiento: la model card no publica idiomas soportados, por lo que el paquete sirve para auditar si el checkpoint base mantiene sus capacidades tras la compresión a 2.6 bpw.

## Benchmarks y rendimiento

Resultados publicados para la revisión gb202-tp2-202612250633 ejecutada sobre flare v0.7.8:

| Escenario / Metrica | gb202-tp2-dcp2 (recomendado) | gb202-tp2 (sin DCP) |
|---|---:|---:|
| Tokens KV en VRAM | 4.310.784 (3.7 GiB) | 2.126.208 (3.6 GiB) |
| Prefill frio 64K–128K | 31.8K–31.9K tok/s, 4.14 s @ 128K | 31.8K–32.0K tok/s, 4.14 s @ 128K |
| Coding avg | 403.9–408.1 tok/s (pico 603.1) | 421.5–426.2 tok/s (pico 592.0) |
| Throughput C=1/4/8/16 @ 0K | 269.8 / 600.6 / 975.5 / 1.428,5 tok/s | 265.4 / 633.2 / 990.8 / 1.472,3 tok/s |
| Throughput C=1/4/8/16 @ 32K | 252.5 / 822.1 / 992.2 / 1.439,7 tok/s | 256.0 / 620.9 / 1.004,5 / 1.460,6 tok/s |
| OOD15 KL / Top-1 | 0.02582 / 93.12% | 0.02838 / 92.81% |
| Divergencia ref_1214 | 2k prefill 0.0923 / 8k prefill 0.0958 / 2k decode1 0.0852 | no disponible |
| Soak test | 82/82 (estonia 30/30, hotel 30/30 EXACT, lavd 10/10 EXACT, vision 12/12), 0 errores | estonia 30/30, hotel 29/30, lavd 10/10 EXACT, vision 12/12, 0 errores |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: el paquete completo ocupa 372.64 GiB de pesos; con dos RTX PRO 6000 de 96 GB (SM120) se reparten por tensor-parallel 2 y se añaden 3.6–3.7 GiB para caché KV.
- GPU recomendadas: 2× NVIDIA RTX PRO 6000 Blackwell (GB202, SM120) en topología TP=2; el autor no publica configuración para H100/A100 ni para el resto del catálogo.
- Consumer GPU: no cabe en tarjetas de consumo (una RTX 4090 con 24 GB es insuficiente por dos órdenes de magnitud); no hay variantes con menor número de expertos.
- Runtime: exclusivamente Flare (>= v0.7.7; verificado en v0.7.8). El paquete BVT v3.3 PAIR8K no es cargable por Transformers, vLLM, SGLang ni llama.cpp.
- Opciones de despliegue: revisiones gb202-tp2-dcp2 (dos GPUs con DCP=2) y gb202-tp2 (sin DCP); se documentan comandos nativos y Docker en el README de la revisión gb202.
- Latencia y throughput: prefill de 128K en 4.14 s; decodificación sostenida de 403–426 tok/s en coding, con pícos de ~600 tok/s; throughput de 265–1.472 tok/s según concurrencia y 0K/32K de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (original, precisión nativa) | no disponible en la ficha | no disponible | safetensors (deepseek-ai) | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1214 BVT33 PAIR8K 2.60 bpw FLARE (este paquete) | 543.6B totales | hasta 128K prefill; 4.3M tokens KV | paquete Flare (SM120) | MIT | solo runtime Flare |
| Alternativas cuantizadas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

Solo se dispone del enlace al modelo base; no se han encontrado en la información proporcionada otros checkpoints cuantizados de DeepSeek-V4.1-Flash-1214 en 2–3 bpw con los que comparar.

## Limitaciones y advertencias

- Formato propietario: el paquete es inutilizable fuera de Flare; se descarta cualquier integración con Transformers, vLLM, SGLang o llama.cpp.
- Requisito de hardware Blackwell: los kernels Pure-CuTeDSL SM120 están optimizados para GB202; no se menciona compatibilidad con SM90 (H100) ni anteriores.
- Degradación cuantitativa no despreciable: aunque el KL OOD15 sea bajo (0.0258), las divergencias de referencia son de 0.085–0.096 en distintas ventanas, lo que implica desviaciones respecto al modelo en precisión nativa; en tareas sensibles a un token concreto puede ser relevante.
- Licencia MIT del paquete y del modelo base: permite uso comercial, pero no cubre derechos sobre el dataset de calibración (OnPolicy T1 Rollouts) ni sobre el formato BVT/EidoCal-PTQ, cuya licencia Apache-2.0 se atribuye a Eidonix.
- Sin información sobre idiomas: no se documenta cobertura multilingue del modelo base ni del paquete; no asuma rendimiento fuera del inglés.
- No se documentan capacidades de agentes, tool calling ni modo "thinking"; dependen del checkpoint base y no están verificadas en esta publicación.
- Riesgo de alucinación: inherente a un modelo de 543.6B de lenguaje multimodal; la compresión a 2.6 bpw puede amplificar la pérdida de precisión en tareas de razonamiento largo.
- El paquete tiene 0 descargas y 1 like en el momento de la ficha; el autor no es el equipo de DeepSeek sino un tercero, lo que introduce riesgo de mantenimiento y de reproducción.
- Reproducibilidad limitada: los resultados de rendimiento se han medido en un entorno concreto (dos RTX PRO 6000, flare v0.7.8) y no hay garantía de que se reproduzcan en otras configuraciones.

## Enlaces

- Repositorio del paquete: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1214-BVT33-PAIR8K-2.60bpw-FLARE
- Revisión gb202 (setup & benchmarks): https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1214-BVT33-PAIR8K-2.60bpw-FLARE/blob/gb202/README.md
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Dataset de calibración QAD (OnPolicy T1 Rollouts): https://huggingface.co/datasets/brandonmusic/DeepSeek-V4.1-Flash-1214-OnPolicy-T1-Rollouts
- Repositorio BVT / EidoCal-PTQ: https://github.com/eidonix-ai/bvt
