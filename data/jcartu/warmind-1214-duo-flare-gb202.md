# jcartu/WARMIND-1214-DUO-FLARE-gb202

## Resumen

WARMIND-1214-DUO-FLARE-gb202 es un núcleo de inferencia empaquetado en formato Flare (runtime de NVIDIA Hyperflare v0.7.4) construido por el usuario jcartu a partir de deepseek-ai/DeepSeek-V4.1-Flash-1214 y su propia variante WARMIND-1214. No es un modelo entrenado desde cero, sino una compilación cuantizada en MXFP4-CSF con shards unificados para tensor parallelism TP=4 y TP=3 (LCM=12), orientada a GPUs NVIDIA RTX PRO 6000 Blackwell (SM120, 96 GB). El paquete ocupa 516,7 GB en el repositorio y declara 481,22 GiB de payloads con 300 tensores y cero divergencias de átomos.

Su rasgo diferencial es el "DUO steering": un sidecar de 668,1 KiB compilado en el runtime que permite, por petición HTTP, servir el modelo base sin modificar (steering_scale = 0.0) o la variante WARMIND abliterated/uncensored (steering_scale = 1.0), con una deriva de logprobs top-3 de 0,000000 en modo stock. El pipeline declarado es image-text-to-text, por lo que incluye capacidades de visión, y el modelo base es de tipo Flash con soporte de MTP-5 y ventana de contexto muy larga (el autor reporta 21,72 millones de tokens de caché KV en TP=4).

Es relevante ahora porque demuestra un patrón de despliegue de modelos frontera abiertos en clústeres Blackwell de 3 o 4 GPUs de 96 GB, con cuantización MXFP4, decodificación multi-token y control de comportamiento por petición sin duplicar pesos. La información disponible procede únicamente de la model card del autor; no hay datos independientes de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (DeepSeek-V4.1-Flash-1214) con MTP-5 y visión; empaquetado como núcleo Flare v0.7.4 (Hyperflare) |
| Parametros totales | No disponible (el recuento de parámetros no está verificado; no se infiere del tamaño del repo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible como longitud nativa; el autor reporta capacidad de caché KV de 21.721.472 tokens (21,72M, 72,8 GiB) en TP=4 y 1.776.640 tokens (1,78M) en TP=3 |
| Tipos de cuantizacion | MXFP4-CSF (8-bit declarado en tags); shards canónicos LCM=12 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Flare (runtime Hyperflare v0.7.4); pesos originales en safetensors en jcartu/WARMIND-1214 |

## Arquitectura y entrenamiento

El modelo subyacente es DeepSeek-V4.1-Flash-1214, un transformer de la familia DeepSeek con capacidades multimodales (pipeline image-text-to-text) y decodificación especulativa multi-token MTP-5. Sobre ese base, jcartu aplica una cuantización MXFP4 con formato CSF (compressed sparse/sharded format) y compila los pesos en un núcleo Flare que unifica las configuraciones TP=4 y TP=3 mediante un LCM=12, compartiendo 443,38 GiB de shards canónicos más 2,97 GiB compartidos, 29,59 GiB por-TP y 5,28 GiB de ejecutables y metadatos comprimidos. El autor cifra el ahorro en aproximadamente un 48% frente a mantener núcleos TP4 y TP3 separados (~930 GiB).

La innovación técnica principal es el sidecar de steering de 668,1 KiB (jcartu/WARMIND-1214-Steering-Sidecar), que se inyecta en tiempo de ejecución y permite alternar entre el modelo stock y la variante WARMIND abliterated/uncensored por petición, sin recargar pesos. El autor reporta que en modo stock la deriva de logprobs top-3 es 0,000000 y que la paridad de streaming FESTR entre scale=1.0 y scale=0.0 es de 0,973x (489,7 frente a 503,5 tok/s de media). No se proporcionan datos de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) ni del proceso de abliteration.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno con ventanas de contexto muy largas (hasta 21,72M tokens de caché KV en TP=4).
- Procesamiento de imagen y texto (pipeline image-text-to-text); el autor reporta 48/48 comprobaciones de visión multimodales superadas (12/12 x 4).
- Decodificación especulativa MTP-5 para reducir latencia en generación.
- Control de comportamiento por petición mediante DUO steering: modo stock sin deriva o modo WARMIND sin censura (abliterated).
- Modo de razonamiento extendido: la model card menciona "thinking mode" en el contexto de la batería de honestidad epistémica, aunque no se detallan sus parámetros.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el contexto de 21,72M tokens lo hace viable, pero no se documenta.
- Capacidades multilingües: no disponibles (el campo de idiomas está vacío).
- Servido concurrente de hasta C=64 en TP=4 y C=16 en TP=3.

## Casos de uso

- Atención al cliente automatizada con contexto largo: el modelo puede mantener conversaciones multi-turno con historial extenso gracias a una caché KV de hasta 21,72M tokens en TP=4, lo que permite incluir manuales, tickets previos y documentación de producto sin truncar.
- Análisis de documentos e imágenes combinados: al ser image-text-to-text, puede extraer información de capturas, gráficos o formularios y responder preguntas sobre ellos, integrándose en flujos de revisión documental.
- Generación de código asistida en pipelines internos: la ventana de contexto larga permite pasar repositorios o ficheros completos como contexto; el modo stock (steering_scale = 0.0) ofrece comportamiento alineado para entornos corporativos.
- Investigación sobre alineación y seguridad: el DUO steering permite comparar en la misma infraestructura y con los mismos pesos el comportamiento del modelo stock frente al abliterated, útil para estudios de tasas de rechazo (el autor reporta caída de 88/100 a 1/100 en TP=4).
- Evaluación de honestidad epistémica y alucinación: el autor documenta baterías sobre SQuAD 2.0 y SimpleQA (4.326 ítems) con tasas de alucinación estadísticamente indistinguibles del stock (+0,60 pp en SQuAD 2.0 plain, p=0,7201), lo que permite usar el modelo en tareas de QA factual con control de abstención.
- Despliegue de alta concurrencia en clúster Blackwell: con 3.997,1 tok/s agregados a C=64 en TP=4, es adecuado para servicios de inferencia con muchos usuarios simultáneos sobre 4x RTX PRO 6000 de 96 GB.
- Prellenado rápido de contextos largos: el prellenado en frío de 80.403 tok/s a 128K (TTFT de 1,60 s) lo hace apto para aplicaciones donde el usuario pega documentos extensos y espera respuesta casi inmediata.

## Benchmarks y rendimiento

Los datos proceden del autor (llm_decode_bench y baterías propias); no hay evaluación independiente.

| Metrica | TP=4 (gb202-tp4) | TP=3 (gb202-tp3) |
|---|---|---|
| Caché KV | 21.721.472 tokens (72,8 GiB) | 1.776.640 tokens |
| Concurrencia máxima | C=64 | C=16 |
| Prellenado en frío 8K | 54.141 tok/s (0,15 s TTFT) | no disponible |
| Prellenado en frío 32K | 77.508 tok/s (0,42 s TTFT) | 56.469 tok/s |
| Prellenado en frío 128K | 80.403 tok/s (1,60 s TTFT) | 63.340 tok/s |
| Decodificación C=1 a 0K | 431,0 tok/s | 345,7 tok/s |
| Decodificación C=1 a 32K | 474,5 tok/s | no disponible |
| Decodificación C=1 a 128K | 412,8 tok/s | 360,0 tok/s |
| Decodificación agregada sostenida | 3.997,1 tok/s (C=64, 0K) | 1.758,1 tok/s (C=16, 0K) |

Otras métricas reportadas: paridad FESTR streaming scale=1.0/scale=0.0 de 0,973x (489,7 frente a 503,5 tok/s de media); tasas de rechazo que pasan de 88/100 a 1/100 (TP=4) y de 89/100 a 1/100 (TP=3), con 0/20 rechazos benignos; 48/48 comprobaciones de visión; alucinación en SQuAD 2.0 +0,60 pp plain (p=0,7201) y +0,40 pp strict (p=0,8388) frente al stock; SimpleQA +0,35 pp incorrecto (IC 95% [-0,8, +1,5]); precisión del 87,96% en una batería no detallada.

## Requisitos de hardware

- VRAM: el núcleo requiere 4x o 3x NVIDIA RTX PRO 6000 Blackwell de 96 GB (SM120). El payload declarado es de 481,22 GiB, más 64 GiB de Disk Engram en las pruebas del autor.
- GPU recomendadas: exclusivamente RTX PRO 6000 Blackwell (SM120, 96 GB). No se documenta soporte para A100, H100 ni GPUs consumer.
- GPU consumer: no cabe. El tamaño del núcleo (481,22 GiB de payloads, 516,7 GB de repo) excede cualquier GPU consumer y requiere un clúster multi-GPU Blackwell.
- Despliegue: runtime Flare (NVIDIA hyperflare-inference v0.7.4) con banderas --deployment gb202-tp4 o --deployment gb202-tp3. Para pesos safetensors nativos se referencia jcartu/WARMIND-1214; para pesos CSF compatibles con vLLM se referencia local-inference-lab/DeepSeek-V4.1-Flash-1214-lossless-CSF.
- Latencia y throughput: prellenado de 0,15 s (8K) a 1,60 s (128K) TTFT en TP=4; decodificación de 412,8 a 474,5 tok/s por stream; hasta 3.997,1 tok/s agregados a C=64.

## Comparativa con modelos similares

| Modelo | Formato / cuantización | Contexto | Licencia | Rendimiento reportado | Disponibilidad |
|---|---|---|---|---|---|
| WARMIND-1214-DUO-FLARE-gb202 | Flare MXFP4-CSF, TP4+TP3 unificado | 21,72M tokens KV (TP=4) | MIT | 3.997,1 tok/s agregados C=64; 80.403 tok/s prefill 128K | Hugging Face (jcartu) |
| jcartu/WARMIND-1214 | Safetensors (48 shards) | No disponible | MIT | No disponible | Hugging Face (jcartu) |
| local-inference-lab/DeepSeek-V4.1-Flash-1214-lossless-CSF | CSF sin modificar, compatible con vLLM | No disponible | No disponible | No disponible | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | Pesos originales | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoría (por ejemplo, otros DeepSeek V4 o alternativas frontera abiertas) en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros no está verificado y no debe inferirse del tamaño del repositorio; la ficha no puede confirmar el tamaño real del modelo.
- La variante WARMIND está abliterated y uncensored: el autor reporta que los rechazos caen de ~88/100 a 1/100. Esto implica riesgo de generar contenido dañino o inapropiado en modo steering_scale = 1.0 y requiere controles de contenido en producción.
- El modo stock (steering_scale = 0.0) está pensado para uso alineado, pero el sidecar de steering debe auditarse antes de exponerlo a usuarios finales, ya que permite cambiar el comportamiento por petición.
- Riesgo de alucinación: el autor reporta tasas estadísticamente indistinguibles del stock en SQuAD 2.0 y SimpleQA, pero no se han publicado evaluaciones independientes; en tareas factuales conviene exigir abstención y verificación.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar calidad multilingüe.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base DeepSeek-V4.1-Flash-1214 y los artefactos de terceros (local-inference-lab, Hyperflare) pueden tener términos propios que deben revisarse antes de producción.
- Hardware muy restrictivo: solo funciona en clústeres de 3 o 4 GPUs RTX PRO 6000 Blackwell de 96 GB con el runtime Flare v0.7.4; no hay soporte documentado para vLLM, llama.cpp, Ollama ni GPUs consumer.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (14 de diciembre de 2026): es un artefacto reciente sin validación comunitaria.
- Los datos de rendimiento proceden exclusivamente del autor y no han sido replicados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jcartu/WARMIND-1214-DUO-FLARE-gb202
- Colección HF de checkpoints y núcleos SM120: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Pesos safetensors WARMIND-1214: https://huggingface.co/jcartu/WARMIND-1214
- Sidecar de steering (668 KiB): https://huggingface.co/jcartu/WARMIND-1214-Steering-Sidecar
- Repositorio GitHub del autor: https://github.com/jcartu/WARMIND
- Runtime Hyperflare: https://github.com/NVIDIA/hyperflare-inference
- Modelo base DeepSeek-V4.1-Flash-1214: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Pesos CSF compatibles con vLLM: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1214-lossless-CSF
- Discord del autor (LiL): https://discord.gg/localinferencelab
