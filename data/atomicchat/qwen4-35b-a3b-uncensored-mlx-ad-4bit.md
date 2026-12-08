# AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-4bit

## Resumen

Qwen4-35B-A3B Uncensored MLX AD-4bit es una cuantizacion en 4 bits del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por AtomicChat bajo licencia Apache 2.0. Se trata de una variante "uncensored" obtenida mediante abliteration (edicion de las direcciones de rechazo en los tensores residuales) y posteriormente cuantizada en formato MLX para su ejecucion en Apple Silicon. El pipeline declarado es image-text-to-text, por lo que conserva la torre de vision del modelo original en BF16.

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con 35B parametros nominales y aproximadamente 3B parametros activos por token (de ahi el sufijo A3B). El checkpoint safetensors real contiene 55.964.637.075 parametros, lo que refleja el total de pesos almacenados incluyendo los expertos enrutados. Esta build ocupa 35,55 GB en disco repartidos en siete shards.

La relevancia de esta ficha radica en que combina tres caracteristicas poco habituales: cuantizacion MLX de 4 bits con preservacion de la torre de vision, eliminacion de rechazos mediante una edicion validada sobre el checkpoint BF16 oficial, y una fidelidad medida frente al profesor BF16 (KLD medio de 0,07723 y acuerdo top-1 del 90,30% sobre 6.144 posiciones). Esta pensada para ejecucion local en hardware Apple y para flujos de inferencia multimodal sin restricciones de contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con torre de vision; formato MLX |
| Parametros totales | 55.964.637.075 (safetensors) |
| Parametros activos | no disponible (el nombre indica A3B, aprox. 3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine (expertos enrutados, grupos de 32; n-gram embeddings, grupos de 64); 8-bit (grupos de 64) en otros modulos; vision en BF16 |
| Idiomas soportados | no disponible (la edicion de rechazo se valido en panel EN/RU) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 7 shards, 35,55 GB en disco |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) con atencion estandar y una torre de vision acoplada para entrada image-text-to-text. El checkpoint base Qwen4-35B-A3B procede de Alibaba Qwen; AtomicChat no lo reentrena, sino que aplica una edicion de rechazo sobre el checkpoint BF16 oficial antes de cuantizar. La edicion afecta a los 122 tensores residuales ("residual writers") mediante una direccion proyectada EN/RU con escala 1,8, con un error maximo de redondeo en proyeccion BF16 de 2,26e-07.

La cuantizacion es mixta: las proyecciones de expertos enrutados usan pesos affine de 4 bits con una escala y un offset por cada 32 pesos; las tablas de embeddings n-gram usan 4 bits en grupos de 64; el resto de modulos elegibles del lenguaje usan 8 bits en grupos de 64; la torre de vision se mantiene integra en BF16 en sus 333 tensores originales. El formato MLX upstream trata el MTP nativo como un drafter opcional separado, por lo que este repo contiene solo el modelo de lenguaje base y la torre de vision. No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias a la torre de vision conservada en BF16.
- Generacion de codigo y matematicas (capacidades heredadas del modelo base; sin datos de benchmark en esta ficha).
- Modo "uncensored": rechazo medido de 0/20 en un panel de 20 prompts daninos en ingles y 0/20 en 20 prompts seguros de XSTest, con 0 respuestas vacias en ambos paneles.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: la edicion de rechazo se valido en direccion EN/RU; el conjunto de idiomas soportados no esta declarado.
- Capacidad de sintesis (quimica) verificada mediante un smoke test automatico que supero la comprobacion.

## Casos de uso

- Investigacion sobre alineacion y rechazo: el modelo permite estudiar como se comporta un MoE de 35B tras abliteration, comparando la tasa de rechazo (0/20 en panel danino y 0/20 en XSTest) frente al modelo base sin editar.
- Evaluacion de tecnicas de cuantizacion: al publicarse la escalera completa (2, 3, 4, 5, 6 y 8 bits) con KLD y acuerdo top-1 medidos frente al mismo profesor BF16, sirve para analizar la relacion tamano-fidelidad en cuantizacion MLX.
- Inferencia multimodal local en Apple Silicon: con la torre de vision en BF16 y 35,55 GB en disco, permite describir imagenes y mantener conversaciones imagen-texto en un Mac con memoria unificada suficiente.
- Generacion de texto sin filtros en entornos controlados: para pruebas de red teaming y analisis de contenido donde se necesita que el modelo no rechace peticiones y se pueda medir su comportamiento real.
- Desarrollo de aplicaciones de chat sobre MLX: el modelo se integra con mlx-vlm y puede servir de backend para asistentes conversacionales con contexto de imagen en prototipos locales.
- Reproduccion de resultados: la model card documenta tokenizer, input IDs, backend MLX y hardware (A100) usados en la medicion de KLD, lo que facilita replicar la evaluacion de fidelidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si publica metricas de fidelidad de cuantizacion frente al profesor BF16 Uncensored, medidas sobre 6.144 posiciones:

| Build MLX | GB en disco | Top-1 | KLD medio |
|---|---:|---:|---:|
| AD-2bit | 21,11 | 67,27% | 0,81326 |
| AD-3bit | 26,96 | 83,09% | 0,23102 |
| AD-4bit (este repo) | 35,56 | 90,30% | 0,07723 |
| AD-5bit | 38,26 | 92,43% | 0,05054 |
| AD-6bit | 46,72 | 93,64% | 0,03644 |
| AD-8bit | 56,47 | 93,98% | 0,03299 |

Para esta build de 4 bits, el KLD p99 es 0,87723 y el acuerdo top-1 es 90,30%. Los chequeos de carga estricta, aritmetica, dos prompts con imagen en color y la sonda de sintesis se superaron con mlx-vlm sobre NVIDIA A100 con MLX CUDA; la ejecucion en Apple Silicon/Metal fisico estaba pendiente en el momento de publicacion.

## Requisitos de hardware

- VRAM/memoria estimada: 35,55 GB de pesos en disco para la build de 4 bits; se necesita memoria unificada o VRAM suficiente para cargar los siete shards completos mas el contexto.
- GPU recomendadas: NVIDIA A100 (usada en la validacion de la model card); Apple Silicon con memoria unificada amplia (M2/M3/M4 Max o Ultra) para el caso de uso previsto.
- Cabe en GPU de consumo: no de forma holgada; una RTX 4090 de 24 GB no puede alojar los 35,55 GB de pesos en memoria. Seria necesario recurrir a la build de 2 bits (21,11 GB) o a offload.
- Opciones de despliegue: mlx-vlm (comando `mlx_vlm.generate`), con dependencias fijadas mlx==0.32.5, transformers==5.17.0 y el commit bb2241 de mlx-vlm. No se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI) para este formato MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (AD-4bit) | 55,96B totales (A3B activos) | no disponible | MLX safetensors 4-bit | apache-2.0 | Uncensored, vision BF16, 35,55 GB |
| Qwen4-35B-A3B (base) | 35B nominales (A3B activos) | no disponible | safetensors BF16 | apache-2.0 | Modelo original con rechazos |
| AD-8bit (misma familia) | 55,96B totales | no disponible | MLX safetensors 8-bit | apache-2.0 | 56,47 GB, top-1 93,98%, KLD 0,03299 |
| AD-2bit (misma familia) | 55,96B totales | no disponible | MLX safetensors 2-bit | apache-2.0 | 21,11 GB, top-1 67,27%, KLD 0,81326 |

No se dispone de datos de benchmarks de tareas para comparar con modelos de otras familias; la comparacion se limita a la escalera de cuantizacion publicada por el mismo autor.

## Limitaciones y advertencias

- La edicion de rechazo elimina las negativas en los paneles probados (0/20 en prompts daninos y 0/20 en XSTest); el modelo puede generar contenido danino, ilegal o inseguro sin filtro. No es apto para produccion orientada al publico sin moderacion externa.
- La validacion se hizo sobre un panel de 20 prompts en ingles y una direccion EN/RU; el comportamiento en otros idiomas y dominios no esta caracterizado.
- Riesgo de alucinacion inherente al modelo base; no se documentan evaluaciones de veracidad.
- La ejecucion en Apple Silicon/Metal fisico estaba pendiente en el momento de publicacion; la validacion se realizo sobre A100 con MLX CUDA.
- El repo no incluye el drafter MTP nativo (se trata como opcional separado), por lo que no se dispone de decodificacion especulativa integrada.
- No se declaran los idiomas soportados ni la longitud de contexto; conviene verificar ambos antes de desplegar.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado por una variante uncensored puede incumplir normativa local; la responsabilidad recae en el desplegador.
- La fidelidad de la cuantizacion de 4 bits frente al profesor BF16 es del 90,30% en top-1, con un KLD medio de 0,07723; hay degradacion medible respecto al modelo sin cuantizar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Release GGUF y adaptador LoRA: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Coleccion Uncensored: https://huggingface.co/collections/AtomicChat/qwen4-35b-a3b-uncensored-6b12666ecac890776f865b5d
- Build AD-2bit: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-2bit
- Build AD-3bit: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-3bit
- Build AD-5bit: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-5bit
- Build AD-6bit: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-6bit
- Build AD-8bit: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-8bit
- Guia de ejecucion local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Sitio de Atomic Chat: https://atomic.chat/
- Discord: https://discord.gg/8wGSsvmg4V
- GitHub Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- X (Twitter): https://x.com/atomic_chat_hq
- Fuente de mlx-vlm fijada: https://github.com/Blaizzy/mlx-vlm/commit/bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1
