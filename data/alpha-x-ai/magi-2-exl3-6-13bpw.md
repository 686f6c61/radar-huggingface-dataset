# alpha-x-ai/MAGI-2-EXL3-6.13bpw

## Resumen

MAGI-2-EXL3-6.13bpw es una cuantizacion no oficial en formato EXL3 (ExLlamaV3) del modelo MAGI-2 de Sand AI, un modelo generativo multimodal de 482.000 millones de parametros con arquitectura Mixture of Experts orientado a generacion de video y audio (text-to-video e image-to-video). La cuantizacion, publicada por el usuario alpha-x-ai, aplica un esquema de precision mixta con una media de 6,13 bits por peso (bpw), reduciendo el checkpoint de 899 GiB en BF16 a 368 GiB, un factor de 2,44x.

El interes de esta publicacion radica en su despliegue especifico: el checkpoint viene pre-particionado en 4 rangos para inferencia residente en memoria sobre 4 nodos NVIDIA DGX Spark (GB10, sm_121a, 128 GB de memoria unificada por nodo), con 96,12 GiB asignados por nodo y un pico de 98,08 GiB durante el denoising de un video de 540p a 12,5 fps y 5 segundos. La carga del modelo tarda entre 40,3 y 42,0 segundos mediante lecturas directas de safetensors a traves de CUDA.

Se trata de un formato personalizado que no puede cargarse con `transformers`, `diffusers` ni con los cargadores estandar de `exllamav3`; requiere el codigo de inferencia del repositorio mix64/MAGI-2-4x-DGX-Spark. La licencia es la MAGI Model Community License v1.0, restringida a uso no comercial salvo licencia escrita adicional de Sand AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) multimodal, con capas densas y enrutadas, adaptadores Pre/Post, atencion con sinks aprendidos y parametros mHC y linear_g |
| Parametros totales | 482.000 millones (modelo base MAGI-2) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 de precision mixta: K=7 en capas MoE con valores atipicos altos y proyecciones down de frontera; K=6 en el resto de matrices MoE; media real de 6,1296 bpw; capas densas multimodales (L0, L1, L38, L39), adaptadores Pre/Post, proyecciones de atencion y densas en BF16; routers, RMSNorm, mHC, sinks y linear_g en FP32 |
| Idiomas soportados | no disponible |
| Licencia | MAGI Model Community License Agreement v1.0 (uso no comercial) |
| Formato de pesos | safetensors con layout personalizado pre-particionado en 4 rangos: `moe_layer_XX_rankR.safetensors`, `dense_layer_XX.safetensors` y `quant_plan.json` |

## Arquitectura y entrenamiento

El modelo base MAGI-2 de Sand AI emplea una arquitectura Mixture of Experts con capas densas intercaladas (identificadas como L0, L1, L38 y L39 en la cuantizacion) y capas MoE enrutadas. Incluye adaptadores Pre y Post, proyecciones de atencion y densas en BF16, y parametros auxiliares en FP32: routers, normalizaciones RMSNorm, mHC, sinks de atencion aprendidos y un parametro `linear_g`. La atencion admite aceleracion con SageAttention 2++, que devuelve el log-sum-exp (`return_lse=True`) junto con los sinks aprendidos.

La cuantizacion EXL3 distribuye bits de forma no uniforme: las capas MoE con mas valores atipicos y las proyecciones down de frontera usan K=7 (SQNR aproximado de 40,55 dB), mientras que el resto de matrices MoE usa K=6 (SQNR aproximado de 34,90 dB). No hay capas con K=5. La generacion de video se realiza con denoising iterativo (solver Euler, 16 pasos) y decodificacion de video y audio mediante TurboVAED y EAR_VAE, produciendo video sincronizado con audio estereo a 44,1 kHz.

No se dispone de datos sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si el modelo base empleo RLHF o DPO. Tampoco se ha ejecutado una comparacion extremo a extremo frente al modelo original en BF16.

## Capacidades

- Generacion de video a partir de texto (text-to-video) a 540p (896x512), 12,5 fps y 5 segundos con semilla fija y solver Euler de 16 pasos.
- Generacion de video a partir de imagen (image-to-video), segun los tags de la ficha.
- Generacion de audio sincronizado con el video, en estereo a 44,1 kHz, mediante TurboVAED y EAR_VAE.
- Escenas de accion de alto movimiento, tanto en estilo live-action fotorrealista como en animacion 2D de tipo sakuga.
- Aceleracion opcional de la atencion con SageAttention 2++ (aproximacion INT8/FP8) frente a Flash SDPA.
- Inferencia residente en memoria repartida en 4 nodos DGX Spark mediante el layout pre-particionado del checkpoint.
- No hay informacion disponible sobre tool calling, function calling, soporte de agentes, capacidades multilingues ni modo de razonamiento extendido.

## Casos de uso

- Generacion de clips de accion para produccion audiovisual: el modelo produce 5 segundos de video a 540p y 12,5 fps con audio sincronizado, adecuado para prototipar escenas de accion con camara dinamica y fisicas de tela y pelo.
- Animacion 2D en estilo sakuga: los ejemplos de la model card muestran planos de parkour y accion con lineas de movimiento, efectos de polvo y chispas, utiles para previsualizacion de secuencias anime.
- Publicidad y prototipado de escenas fotorrealistas: prompts de tipo live-action con iluminacion neon, lluvia y reflejos sobre asfalto permiten validar conceptos visuales antes de rodaje real.
- Investigacion en cuantizacion de modelos generativos: el checkpoint ofrece un plan de bits por capa (`quant_plan.json`) y metricas de SQNR por nivel, util para estudiar el equilibrio entre compresion y calidad percibida.
- Despliegue en hardware de memoria unificada: el particionado en 4 rangos y el consumo de 96,12 GiB por nodo permiten ejecutar un modelo de 482.000 millones de parametros en 4 nodos DGX Spark sin GPUs de centro de datos convencionales.
- Evaluacion comparativa de backends de atencion: la model card incluye comparativas entre `flash` y `sage2++` con el mismo checkpoint y 16 pasos, utiles para medir el impacto de la aproximacion INT8/FP8 en detalle fino y movimiento.
- Pipeline de audio-video conjunto en un solo modelo: la generacion simultanea de pista estereo a 44,1 kHz elimina la necesidad de alinear un modelo de audio independiente en prototipos de video con sonido ambiental y efectos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay datos de MMLU, HumanEval, GSM8K ni metricas equivalentes de video).

Si se recogen mediciones de velocidad de la model card, realizadas en 4x NVIDIA DGX Spark (GB10, sm_121a, PyTorch 2.14.1+cu130, Triton 3.8.0, SageAttention 2.2.0), a 540p, 12,5 fps, 5,0 s (T2V), con aproximadamente 30,8k tokens totales:

| Metrica | Valor |
|---|---|
| Tamano del checkpoint | 368 GiB (frente a 899 GiB en BF16, 2,44x menor) |
| Memoria por nodo | 96,12 GiB asignados / 98,08 GiB pico |
| Tiempo de carga | 40,3 a 42,0 s (lecturas CUDA directas de safetensors) |
| Decodificacion VAE (TurboVAED + EAR_VAE) | aproximadamente 10,1 s |
| Denoising, Live-Action, flash, Euler, 16 pasos | 362,0 s |
| Denoising, Anime, flash, Euler, 16 pasos | 388,8 s |
| Bits por peso efectivos | 6,1296 |
| SQNR capas MoE K=7 | aproximadamente 40,55 dB |
| SQNR capas MoE K=6 | aproximadamente 34,90 dB |

Los datos de la tabla de velocidad con `sage2++` no aparecen completos en la informacion proporcionada. Tampoco se ha realizado una comparacion extremo a extremo frente al modelo original en BF16.

## Requisitos de hardware

- VRAM/memoria: 96,12 GiB asignados por nodo y 98,08 GiB de pico, sobre 128 GB de memoria unificada por nodo. El checkpoint completo ocupa 368 GiB, por lo que no cabe en una sola GPU consumer ni en una sola GPU de centro de datos de 80 GB.
- Hardware objetivo: 4x NVIDIA DGX Spark (GB10, arquitectura sm_121a), con inferencia repartida en 4 rangos.
- GPU consumer: no cabe en ninguna GPU consumer individual (RTX 4090 de 24 GB, RTX 5090 de 32 GB, etc.). Requiere el conjunto de 4 nodos DGX Spark.
- Opciones de despliegue: no es compatible con `transformers`, `diffusers` ni con los cargadores estandar de `exllamav3`. Se debe usar el codigo de inferencia de mix64/MAGI-2-4x-DGX-Spark. No hay informacion sobre soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: carga de 40,3 a 42,0 s; decodificacion VAE de aproximadamente 10,1 s; denoising de 362,0 s (Live-Action) y 388,8 s (Anime) con `flash`, Euler y 16 pasos. No se dispone de throughput en clips por minuto ni de latencia con `sage2++` completa.
- Stack probado: PyTorch 2.14.1+cu130, Triton 3.8.0 y SageAttention 2.2.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAGI-2-EXL3-6.13bpw | 482.000 millones (MoE) | no disponible | EXL3 pre-particionado en 4 rangos, 368 GiB | MAGI Model Community License v1.0, solo uso no comercial | Hugging Face, cuantizacion no oficial |
| sand-ai/MAGI-2 (BF16) | 482.000 millones (MoE) | no disponible | BF16, 899 GiB | MAGI Model Community License v1.0 | Hugging Face, modelo oficial |
| Otros modelos de generacion de video open source | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es frente al propio modelo base en BF16: la cuantizacion reduce el tamano de 899 GiB a 368 GiB (2,44x), a cambio de una precision media de 6,13 bpw y de perder la carga directa con herramientas estandar. No se han publicado metricas de calidad frente al BF16 ni frente a modelos de video de terceros.

## Limitaciones y advertencias

- Licencia restrictiva: la MAGI Model Community License v1.0 solo permite uso no comercial. Cualquier uso por parte de una organizacion con animo de lucro, incluida I+D interna y evaluacion, se considera uso comercial y requiere una licencia escrita adicional de Sand AI (opensource@sand.ai).
- El uso del modelo o de sus salidas para entrenar, ajustar o destilar otros modelos de IA requiere autorizacion escrita previa.
- Todo uso queda sujeto a la Politica de Uso Aceptable (Anexo 1 de la licencia).
- Cuantizacion no oficial: alpha-x-ai no esta afiliado ni respaldado por Sand AI.
- Formato no estandar: el checkpoint no se puede cargar con `transformers`, `diffusers` ni con cargadores estandar de `exllamav3`; requiere codigo especifico y un layout de 4 rangos, lo que limita la portabilidad.
- No se ha ejecutado una comparativa extremo a extremo frente al modelo original en BF16, por lo que el impacto real de la cuantizacion en calidad visual y de audio no esta cuantificado.
- `sage2++` es una aproximacion INT8/FP8: los detalles finos y el movimiento pueden diferir ligeramente respecto a `flash`.
- Requisitos de hardware muy especificos: 4x DGX Spark con 128 GB de memoria unificada por nodo y arquitectura sm_121a; no es viable en GPUs consumer ni en configuraciones de una sola GPU.
- Riesgo de alucinacion y sesgos: no hay informacion disponible en la documentacion proporcionada. Dado que el modelo genera video y audio, los principales riesgos son contenido no fiel al prompt, artefactos visuales y sesgos de representacion no documentados.
- Idiomas soportados no disponibles; los prompts de ejemplo estan en ingles y no se documenta el comportamiento con prompts en castellano.
- Longitud de contexto no disponible, lo que impide evaluar el manejo de prompts o secuencias largas.
- El repo ocupa 394,9 GB y no registra descargas ni likes en el momento de la consulta, lo que reduce la evidencia de la comunidad sobre su funcionamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alpha-x-ai/MAGI-2-EXL3-6.13bpw
- Modelo base oficial: https://huggingface.co/sand-ai/MAGI-2
- Codigo de inferencia para 4x DGX Spark: https://github.com/mix64/MAGI-2-4x-DGX-Spark
- Licencia (archivo en el repo): https://huggingface.co/alpha-x-ai/MAGI-2-EXL3-6.13bpw/blob/main/LICENSE
- Contacto de licencias comerciales: opensource@sand.ai
- Video comparativo Live-Action: https://huggingface.co/alpha-x-ai/MAGI-2-EXL3-6.13bpw/resolve/main/assets/comparison_540p5s_live_action.mp4
- Video comparativo Anime: https://huggingface.co/alpha-x-ai/MAGI-2-EXL3-6.13bpw/resolve/main/assets/comparison_540p5s_anime.mp4
