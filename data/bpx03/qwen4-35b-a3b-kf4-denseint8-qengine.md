# bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine

## Resumen

Qwen4-35B-A3B-KF4-DenseINT8-QEngine es un checkpoint cuantizado del modelo Qwen/Qwen4-35B-A3B, un transformer MoE (mixture of experts) desarrollado originalmente por Alibaba Qwen. Este checkpoint lo publica el usuario bpx03 y esta empaquetado especificamente para QEngine, un motor de inferencia propio del mismo autor. El objetivo es ofrecer una version lista para ejecutar del modelo original con un consumo de VRAM reducido, manteniendo una calidad cercana al modelo en BF16.

La cuantizacion combina expertos enrutados a 4 bits con una rejilla simetrica no uniforme de 16 niveles (denominada "kf"), escalas fp16 por grupo de 128 y redondeo GPTQ, mientras que el experto compartido, las proyecciones densas y las claves/valores por capa se mantienen en INT8. El resultado cabe en una sola GPU de 24 GB, o en dos tarjetas sin necesidad de P2P entre GPU.

Es relevante porque permite desplegar un modelo de clase 35B (con 25.051.048.339 parametros reales en safetensors) en hardware de consumo y en servidores de una sola tarjeta, con velocidades de decodificacion de 293 tok/s en narrativa y 452 tok/s en codigo sobre una RTX 3090. Ademas incluye la torre de vision, la cabeza MTP y soporte opcional de drafts acelerados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con capas densas y proyecciones Gated DeltaNet |
| Parametros totales | 25.051.048.339 (segun safetensors) |
| Parametros activos | no disponible (el nombre indica A3B, es decir, aproximadamente 3B activos, pero no se confirma en la informacion disponible) |
| Longitud de contexto | no disponible (la model card menciona prompts de 90K tokens en pruebas de prefill, pero no declara el contexto maximo) |
| Tipos de cuantizacion | Expertos enrutados a 4 bits (rejilla kf de 16 niveles), experto compartido y capas densas en INT8, claves/valores por capa en INT8 |
| Idiomas soportados | no disponible (el conjunto de evaluacion incluye texto en ingles, japones y chino) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 46.1 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura MoE, con expertos enrutados y un experto compartido, ademas de proyecciones Gated DeltaNet en las capas densas. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esa informacion corresponde al modelo original Qwen/Qwen4-35B-A3B y no se reproduce aqui.

La innovacion principal de este checkpoint es el esquema de cuantizacion: los expertos enrutados usan 4 bits por peso con una rejilla simetrica no uniforme de 16 niveles (un bit de signo mas 8 magnitudes colocadas para pesos con distribucion normal, sin nivel cero), con escala fp16 por grupo de 128 y redondeo GPTQ. El experto compartido, las proyecciones densas (atencion, Gated DeltaNet) y las claves/valores por capa se mantienen en INT8. Se conserva la cabeza MTP original y se anaden ficheros para drafts y prompt lookup. Opcionalmente se puede descargar un modelo de drafts (RadixArk/Qwen4-35B-A3B-Dflash2) para acelerar la decodificacion especulativa. La torre de vision se incluye y se activa con el flag `--vision 1`.

## Capacidades

- Generacion de texto y narrativa, con velocidades medidas de 293 tok/s en una RTX 3090 (single stream).
- Generacion de codigo, con 452 tok/s en el mismo hardware y pruebas sobre documentos de codigo en varios lenguajes.
- Razonamiento y matematicas, evaluado en el conjunto de held-out que incluye documentos de matematicas.
- Capacidades multilingues parciales: el conjunto de evaluacion incluye Wikipedia en ingles, japones y chino.
- Vision: la torre de vision esta incluida y se activa con `--vision 1`.
- Decodificacion especulativa mediante la cabeza MTP y drafts opcionales (Dflash2) y prompt lookup.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en una sola GPU de 24 GB: el checkpoint esta disenado para ejecutarse en una tarjeta de 24 GB (o dos sin P2P), lo que permite servir el modelo en estaciones de trabajo con RTX 3090 o RTX 4090 sin infraestructura de centro de datos.
- Generacion de codigo en produccion: con 452 tok/s en codigo sobre RTX 3090, es adecuado para asistentes de programacion y autocompletado en entornos de desarrollo, integrable mediante el servidor de QEngine (`server/run.sh`).
- Narrativa y generacion de contenido largo: los 293 tok/s en narrativa y el prefill de 0.61 s para prompts de 10K tokens permiten generar articulos, resumenes o guiones con baja latencia percibida.
- Procesamiento de documentos extensos: el prefill de 5.1 s para prompts de 90K tokens en dos tarjetas habilita tareas de resumen y extraccion sobre documentos largos.
- Evaluacion de calidad de cuantizaciones: con KL de 0.072 frente a BF16 y 90.0 % de acuerdo top-1, sirve como referencia para comparar esquemas de cuantizacion en pipelines de investigacion.
- Modo de VRAM reducida: con QEngine 2.0.0 o superior se ejecuta en tarjetas de 8, 12 o 16 GB (80 / 136 / 240 tok/s en narrativa con memoria limitada en RTX 3090), util para prototipado en portatiles o GPUs de gama media.
- Tareas con vision: activando `--vision 1` se puede usar la torre de vision incluida para tareas multimodales, aunque la model card no detalla el alcance exacto.

## Benchmarks y rendimiento

| Metrica | A-KF (este checkpoint) | A-INT6 | A (INT4) | B (INT4 dense) |
|---|---:|---:|---:|---:|
| KL next-token vs BF16 | 0.072 | 0.041 | 0.088 | 0.131 |
| Acuerdo top-1 | 90.0 % | no disponible | 88.9 % | no disponible |
| NLL en held-out vs A | -0.020 (mejor) | no disponible | referencia | no disponible |
| Velocidad vs A | similar (decode +1-2 %) | -8 a -10 % (1 conversacion), -25 % (4 a la vez) | referencia | mas rapido que A |
| Tarjetas necesarias | 1 o 2 | 2 | 1 o 2 | 1 o 2 |

Rendimiento medido en RTX 3090, servidor por defecto, 6 de diciembre de 2026, single stream:

| Metrica | 1 tarjeta | 2 tarjetas |
|---|---:|---:|
| Narrativa (tok/s) | 293 | 391 |
| Codigo (tok/s) | 452 | ~600 |
| Prefill 10K tokens (TTFT) | no disponible | 0.61 s |
| Prefill 90K tokens (TTFT) | no disponible | 5.1 s |

Modo de VRAM reducida (QEngine 2.0.0+, RTX 3090 con memoria limitada, narrativa single-stream): 80 tok/s en 8 GB, 136 tok/s en 12 GB, 240 tok/s en 16 GB.

## Requisitos de hardware

- VRAM estimada: 24 GB para una tarjeta en modo normal; 8, 12 o 16 GB en modo de VRAM reducida (QEngine 2.0.0 o superior, mas lento).
- Configuracion multi-GPU: dos tarjetas sin necesidad de P2P entre GPU.
- GPU recomendadas: RTX 3090 (mediciones oficiales), RTX 4090 y GPUs de 24 GB en general; A100 y H100 no se mencionan en la informacion disponible.
- Cabe en GPU de consumo: si, en RTX 3090 y previsiblemente en RTX 4090 (24 GB); tambien en GPUs de 8-16 GB con el modo de VRAM reducida.
- Opciones de despliegue: QEngine 1.7.3 o superior (obligatorio; versiones anteriores rechazan el checkpoint al cargar). Compatible con Linux y Windows mediante el instalador. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 293/452 tok/s (narrativa/codigo) en una RTX 3090; 391/~600 tok/s en dos; TTFT de 0.61 s para 10K tokens y 5.1 s para 90K tokens en dos tarjetas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL vs BF16) | Velocidad | Tarjetas | Licencia |
|---|---|---|---|---|---|---|
| A-KF (este) | 25.05B (safetensors) | no disponible | 0.072 | referencia | 1 o 2 | no disponible |
| A-INT6 | mismo base | no disponible | 0.041 | -8 a -10 % (1 conv.), -25 % (4 conv.) | 2 | no disponible |
| A (INT4) | mismo base | no disponible | 0.088 | referencia | 1 o 2 | no disponible |
| B (INT4 dense) | mismo base | no disponible | 0.131 | mas rapido que A | 1 o 2 | no disponible |

No se dispone de comparaciones con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere QEngine 1.7.3 o superior; versiones anteriores rechazan el checkpoint al cargar, lo que limita la portabilidad a otros motores de inferencia.
- La cuantizacion introduce perdida de calidad respecto a BF16: KL de 0.072 y acuerdo top-1 del 90.0 %, inferior al checkpoint A-INT6 (KL 0.041) a costa de velocidad y de requerir dos tarjetas.
- El modo de VRAM reducida (8-16 GB) es notablemente mas lento (80-240 tok/s frente a 293 tok/s en 24 GB).
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; hay que consultar la licencia del modelo base Qwen/Qwen4-35B-A3B.
- Idiomas soportados no declarados; la evaluacion solo cubre ingles, japones y chino, ademas de codigo en varios lenguajes.
- Longitud de contexto maxima no declarada, aunque se han probado prompts de 90K tokens.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; se heredan del modelo base.
- El checkpoint es una publicacion de un tercero (bpx03), no del equipo oficial de Qwen, por lo que la trazabilidad del proceso de cuantizacion depende de la documentacion del autor.
- La torre de vision solo se activa con `--vision 1`; su comportamiento por defecto no esta detallado.

## Enlaces

- Hugging Face: https://huggingface.co/bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio QEngine: https://github.com/bpx03/QEngine
- Documentacion del modelo en QEngine: https://github.com/bpx03/QEngine/blob/main/docs/models/qwen4-35b-a3b.md
- Guia de Windows: https://github.com/bpx03/QEngine/blob/main/docs/windows.md
- Checkpoint A-INT6: https://huggingface.co/bpx03/Qwen4-35B-A3B-INT6-DenseINT8-QEngine
- Checkpoint A (INT4): https://huggingface.co/bpx03/Qwen4-35B-A3B-INT4-DenseINT8-QEngine
- Checkpoint B (INT4 dense): https://huggingface.co/bpx03/Qwen4-35B-A3B-INT4-DenseINT4-QEngine
- Drafts opcionales: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
