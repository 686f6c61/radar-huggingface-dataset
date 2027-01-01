# androidli/DeepSeek-V4.1-Flash-1214-TrellisMX-2.35bpw-FLARE-GB10

## Resumen

DeepSeek-V4.1-Flash-1214-TrellisMX-2.35bpw-FLARE-GB10 es un paquete de inferencia multimodal (image-text-to-text) publicado por el usuario androidli, derivado por cuantización del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 y del paquete intermedio local-inference-lab/DeepSeek-V4.1-Flash-1214-TrellisMX-2.35bpw-FLARE. No es un modelo entrenado desde cero: es un reempaquetado de pesos ya cuantizados a 2,35 bits por peso (Hybrid TrellisMX) con escalas QAD de la versión v5, exportado sin modificación de pesos ni cuantización adicional.

El problema que resuelve es el despliegue de un modelo multimodal de gran tamaño en hardware de consumo profesional: el paquete está compilado y autoajustado para 2× NVIDIA DGX Spark / GB10 (SM121, 128 GB de memoria unificada) con paralelismo tensor TP=2 sobre ConnectX-7 RoCEv2, con un footprint fijo de 90,93 GiB por rank y una caché KV de 10.177.280 tokens. Incluye visión completa, 8 shards Engram nativos y decodificación especulativa MTP.

Su relevancia radica en que demuestra una vía de ejecución de modelos DeepSeek de última generación fuera de clústeres tradicionales, pero con una restricción fuerte: solo funciona con el runtime nativo NVIDIA Hyperflare/Flare (Rust, sin Python) en versión >= v0.7.5, y no es cargable por Transformers, vLLM, SGLang ni llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con MLA (BF16), mezcla de expertos implícita en el formato TrellisMX (k2/k3/k4), cabeza MTP DSpark, cabeza Markov FP8 y cabeza draft NVFP4; no se detalla la arquitectura completa del modelo base |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; no se debe inferir del tamaño de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens (configuración de runtime, `--packed-prefill` desactivado) |
| Tipos de cuantizacion | Hybrid TrellisMX 2,35 bpw con bloques puros {k2, k3, k4} (`k2=10.781`, `p25=0`, `k3=3.782`, `k4=797`), escalas de experto CSF, NVFP4 en cabeza draft, FP8 en cabeza Markov, BF16 en MLA |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetados para el runtime Flare (no compatible con Transformers, vLLM, SGLang ni llama.cpp) |

## Arquitectura y entrenamiento

El paquete parte de los pesos `v5` QAD de 201,3 millones de tokens, en configuración "2-Wave Hybrid QAD", con cuantización TrellisMX de 2,35 bpw y bloques puros k2/k3/k4 (sin expertos `p25` y sin poda de expertos). Conserva 8 shards Engram nativos y la torre de visión completa. Según la model card, esta versión reduce la verbosidad de tokens de razonamiento entre un 8,5 % y un 10,8 % en GPQA Diamond (p90 −17,2 %) manteniendo un 91,41 % de precisión (181/198), y mejora la aceptación de MTP en profundidades 4 y 5 en +6,0 y +5,6 puntos porcentuales. El KLD de 8K se reporta en 0,0995 frente a 0,1334 aguas arriba (−25,4 %).

No se documentan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO). La innovación técnica destacable de este paquete es de despliegue: compilación nativa Rust con grafos CUDA y cubins precompilados, optimizaciones de RoCE (PR #1146 de hyperflare-inference, one-shot CuTe sync), ocultación de RTT en Sinkhorn, fusión de mHC post-Y RMSNorm, decodificación especulativa MTP-only con 5 tokens draft, capacidad especulativa de 96 tokens y verificación adaptativa con alpha=1.0.

## Capacidades

- Generación de texto y razonamiento multimodal (pipeline image-text-to-text, con torre de visión completa).
- Razonamiento de varios pasos con modo de pensamiento (la model card menciona etiquetas think en el contexto de la reducción de tokens de razonamiento).
- Decodificación especulativa MTP (DSpark) con verificación adaptativa.
- Soporte de concurrencia: hasta 16 peticiones simultáneas y 4 peticiones de imagen en paralelo.
- Contexto muy largo: hasta 1.048.576 tokens con caché KV de 10.177.280 tokens.
- Tool calling y evaluación de herramientas: la model card cita `tool-eval-bench` en modo hardmode con resultado "★★★★★ Excellent" y 0 fallos reales de seguridad.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Análisis de documentos e imágenes a gran escala: el modelo acepta entrada image-text-to-text con contexto de hasta 1.048.576 tokens, lo que permite procesar informes extensos con figuras, capturas o diagramas en una sola pasada sin troceado agresivo.
- Atención al cliente con historial largo: con 16 peticiones concurrentes y caché KV de más de 10 millones de tokens, se pueden mantener conversaciones multi-turno muy extensas con memoria de contexto persistente.
- Agentes con uso de herramientas: el rendimiento reportado en `tool-eval-bench` hardmode (0 fallos de seguridad, 197/216 puntos de rúbrica) lo hace adecuado para flujos de agente con llamadas a funciones y verificación de resultados.
- Razonamiento científico y matemático asistido: el 91,41 % en GPQA Diamond (181/198) con reducción de tokens de razonamiento lo sitúa como opción para asistencia en dominios técnicos donde el coste por consulta importa.
- Procesamiento por lotes en local con dos DGX Spark: el arranque en caché caliente de ~27,3 s y el throughput de prefill de hasta 7.404 tok/s permiten servir cargas batch en infraestructura de escritorio o laboratorio.
- Evaluación de modelos cuantizados: este paquete sirve como referencia reproducible de cuantización a 2,35 bpw con QAD, útil para comparar pérdida de calidad frente al modelo base en tareas de visión y razonamiento.
- Despliegue de inferencia de baja latencia en 128K: la decodificación C=1 a 128K reporta 52,3 tok/s, adecuada para asistentes interactivos con contextos muy largos.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| GPQA Diamond | 91,41 % (181/198) | Reducción de tokens de razonamiento del 8,5 %–10,8 %; p90 −17,2 % |
| tool-eval-bench hardmode | 91 de puntuación final; 197/216 puntos de rúbrica; 0 fallos reales de seguridad | Calificación "★★★★★ Excellent" (partía de "★★★ Adequate (safety-capped)") |
| KLD 8K | 0,0995 | Frente a 0,1334 aguas arriba (−25,4 %) |
| Aceptación MTP profundidad 4/5 | +6,0 / +5,6 pp | Respecto a la versión anterior |
| Prefill en frío | Hasta 7.404 tok/s; +4,6 % a +11,1 % | Según la model card |
| Decode multiusuario | Hasta 269,8 tok/s a C=16; +4,1 % a +12,3 % | Según la model card |
| Decode 128K C=1 | 52,3 tok/s; +24,5 % | Según la model card |
| Visión 4-way | −18,7 % de latencia | Según la model card |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: footprint fijo de 90,93 GiB de GPU por rank, con 385,1 MiB de memoria host mapeada, 112 grafos y 7.847 kernels en 3.315 módulos. Requiere 2 ranks (TP=2).
- GPU recomendadas: 2× NVIDIA GB10 (DGX Spark o ASUS Ascent GX10) con 128 GB de memoria unificada y ConnectX-7 RoCEv2 de doble raíl con MTU 9000; arquitectura SM121.
- Cabe en GPU de consumo: no en el sentido habitual; el hardware objetivo son dos nodos DGX Spark, no tarjetas RTX.
- Opciones de despliegue: exclusivamente NVIDIA Hyperflare/Flare >= v0.7.5 (runtime Rust nativo, sin Python). Transformers, vLLM, SGLang y llama.cpp no pueden cargar este formato.
- Latencia y throughput: prefill en frío de hasta 7.404 tok/s, decode multiusuario de hasta 269,8 tok/s a C=16, decode 128K C=1 de 52,3 tok/s; arranque en caché caliente de ~27,3 s entre los dos nodos.
- Memoria adicional: caché de filas Engram respaldada en disco de 2 GiB y escalas Engram residentes de 2,86 GiB; `--memory-limit=-6GiB` para la caché KV.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| androidli/DeepSeek-V4.1-Flash-1214-TrellisMX-2.35bpw-FLARE-GB10 | No disponible | 1.048.576 | GPQA Diamond 91,41 %; tool-eval-bench 91 | MIT | Hugging Face, runtime Flare >= v0.7.5 |
| local-inference-lab/DeepSeek-V4.1-Flash-1214-TrellisMX-2.35bpw-FLARE | No disponible | No disponible | Base del paquete; KLD 8K 0,1334 | No disponible | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | No disponible | No disponible | Modelo base sin cuantizar | No disponible | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones de los modelos comparables en la información proporcionada, más allá de las relaciones de derivación indicadas.

## Limitaciones y advertencias

- El paquete solo es cargable con el runtime NVIDIA Hyperflare/Flare >= v0.7.5; cualquier intento con Transformers, vLLM, SGLang o llama.cpp fallará.
- El hardware objetivo es muy específico: 2× GB10 (SM121) con ConnectX-7 RoCEv2. No hay indicios de compatibilidad con otras GPU.
- La cuantización a 2,35 bpw introduce pérdida de calidad respecto al modelo base; el KLD de 8K reportado es de 0,0995, no cero.
- El contrato de muestreo está fijado en `temperature=1.0`, `top_p=1.0`, `top_k=-1`, `min_p=0.0` y `repetition_penalty=1.0` (rango 1,0–1,1), lo que limita el control fino sobre la generación.
- La model card no documenta sesgos conocidos, idiomas soportados ni riesgos de alucinación específicos.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- El paquete está firmado por `allenc87` (Ed25519), pero el autor del repositorio en Hugging Face es `androidli`; conviene verificar la procedencia antes de usarlo en producción.
- La licencia MIT se declara en los metadatos, pero no se especifican restricciones adicionales del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de uso comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/androidli/DeepSeek-V4.1-Flash-1214-TrellisMX-2.35bpw-FLARE-GB10
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Paquete intermedio: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1214-TrellisMX-2.35bpw-FLARE
- Runtime NVIDIA Hyperflare/Flare: https://github.com/NVIDIA/hyperflare-inference
- PR #1146 de hyperflare-inference: https://github.com/NVIDIA/hyperflare-inference/pull/1146
- PRs de hyperflare-recipes: https://github.com/local-inference-lab/hyperflare-recipes/pull/459, https://github.com/local-inference-lab/hyperflare-recipes/pull/475, https://github.com/local-inference-lab/hyperflare-recipes/pull/476, https://github.com/local-inference-lab/hyperflare-recipes/pull/478, https://github.com/local-inference-lab/hyperflare-recipes/pull/483
- PRs de flashinfer: https://github.com/local-inference-lab/flashinfer/pull/540, https://github.com/local-inference-lab/flashinfer/pull/556
