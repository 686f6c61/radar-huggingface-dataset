# gpustack/DaisyRose-27B-MLX-5bit-dynamic

## Resumen

DaisyRose-27B-MLX-5bit-dynamic es una cuantizacion nativa para MLX del modelo multimodal RadixArk/DaisyRose-27B, publicada por el equipo de gpustack. El modelo original es un transformer multimodal de tipo image-text-to-text con 27.781.427.952 parametros (~27,8 mil millones), construido sobre una arquitectura que combina atencion lineal con compuertas (GDN, *gated delta network*) y atencion estandar, e incluye una cabeza de prediccion multi-token (MTP) de una capa, segun los nombres de modulos presentes en el checkpoint.

Esta variante aplica una cuantizacion afin mixta de 5 bits con `group_size = 64` y asignacion dinamica de precision por modulo, calibrada con AWQ offline sobre 256 muestras. El resultado ocupa aproximadamente 20,13 GiB de pesos en 5 shards (21,6 GB de repositorio) y preserva en BF16 la torre de vision y todos los pesos de normalizacion, lo que la hace adecuada para ejecucion en Apple Silicon con el motor Genie de gpustack.

Su relevancia practica es doble: por un lado demuestra una estrategia de cuantizacion selectiva (8 bits en embeddings, atencion y cabeza de salida; 6 bits en proyecciones de salida y capas extremas del MLP; 5 bits en el interior del MLP) que busca minimizar la perdida de calidad en las partes mas sensibles del modelo; por otro, ofrece un checkpoint listo para ejecutarse en hardware de consumo Apple con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atencion lineal con compuertas (GDN), atencion estandar y cabeza MTP de 1 capa; torre de vision preservada en BF16 |
| Parametros totales | 27.781.427.952 (~27,8 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine 5 bits mixta (Q8G64, Q6G64, Q5G64) con `group_size = 64`; vision, RMSNorm, `A_log`, `dt_bias` y `conv1d.weight` en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, 5 shards, ~20,13 GiB) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion, no un entrenamiento nuevo: hereda la arquitectura y los pesos del modelo base RadixArk/DaisyRose-27B. Los nombres de modulo del `config.json` revelan una red hibrida con capas de atencion lineal con compuertas (`linear_attn.in_proj_a/b`, `in_proj_qkv`, `in_proj_z`, `out_proj`, `A_log`, `dt_bias`, `conv1d`) combinadas con capas de atencion estandar (`self_attn.{q,k,v,o}_proj`), un MLP con compuertas (`gate`, `up`, `down`) y una cabeza de prediccion multi-token (`mtp.*`) de una capa que se conserva en la cuantizacion. El tag `qwen3_5` sugiere un linaje compatible con la familia Qwen3.5.

El proceso de cuantizacion usa calibracion AWQ offline con plegado de escalas consciente de activaciones sobre 256 muestras de `seq_len = 1024` del dataset `bartowski-v3`, calibrando los 128 de 128 grupos de RMSNorm sin operaciones extra en tiempo de ejecucion. La asignacion de precision es dinamica por modulo: 8 bits para `embed_tokens`, `lm_head`, las proyecciones de atencion lineal de compuertas y todas las proyecciones de self-attention; 6 bits para las proyecciones de salida de atencion lineal y las proyecciones MLP de la primera y ultima capa; 5 bits para el interior del MLP y las proyecciones `in_proj_qkv`/`in_proj_z`. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo original, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en pipeline image-text-to-text.
- Procesamiento de imagenes y texto combinados (entrada multimodal), con torre de vision preservada en BF16.
- Prediccion multi-token (MTP) gracias a la cabeza `mtp.*` conservada, que puede habilitar decodificacion especulativa o generacion acelerada.
- Razonamiento multi-paso y conversacion multi-turno, segun el tag `conversational`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local en Mac con Apple Silicon: el checkpoint esta pensado para ejecutarse con Genie en macOS 14.0+ (recomendado 26.0+), lo que permite desplegar un modelo de ~27,8 B en hardware de consumo sin GPU dedicada.
- Analisis de imagenes y documentos: al conservar la torre de vision en BF16, puede recibir imagenes junto a texto para tareas de descripcion, extraccion de informacion o respuesta a preguntas visuales.
- Generacion de codigo asistida en local: el ejemplo de la model card (`Write a Python Fibonacci function`) ilustra el uso como asistente de programacion en el escritorio, sin enviar datos a la nube.
- Prototipado de pipelines multimodales: util para investigadores que necesitan validar arquitecturas image-text-to-text en MLX antes de escalar a GPUs, gracias a la compatibilidad con `mlx-vlm`.
- Servicio de inferencia en primer plano o en segundo plano: Genie permite `genie serve`, `genie start`/`genie stop` y `genie ps`, lo que facilita montar un endpoint local persistente para herramientas internas.
- Evaluacion de estrategias de cuantizacion mixta: el checkpoint sirve como referencia para comparar precision dinamica por modulo (8/6/5 bits) frente a cuantizaciones uniformes en terminos de calidad y memoria.
- Experimentacion con decodificacion especulativa: la cabeza MTP conservada permite probar tecnicas de generacion acelerada en entornos MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: los pesos ocupan ~20,13 GiB, por lo que se necesita un Mac con al menos 32 GB de memoria unificada para dejar margen a contexto y cache KV; 64 GB o mas es recomendable para contextos largos.
- Hardware objetivo: Apple Silicon (M-series). No esta pensado para GPUs NVIDIA ni CUDA.
- GPU dedicadas (A100, H100, RTX 4090): no aplicables a este checkpoint MLX; para esas plataformas habria que usar el modelo base en otro formato.
- Cabe en GPU de consumo: si, en Mac con memoria unificada suficiente; no en GPUs discretas por el formato MLX.
- Opciones de despliegue: Genie (recomendado, `npm install -g @gpustack/genie`), y por la libreria `mlx`/`mlx-vlm` es compatible con el ecosistema MLX. vLLM, llama.cpp, Ollama y TGI no soportan este formato de forma nativa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DaisyRose-27B-MLX-5bit-dynamic (este) | ~27,8 B | no disponible | MLX safetensors 5-bit mixto | Apache-2.0 | Hugging Face, ~53 descargas |
| RadixArk/DaisyRose-27B (base) | ~27,8 B | no disponible | safetensors BF16 | Apache-2.0 | Hugging Face |
| Alternativas MLX de ~27-30 B | no disponible | no disponible | MLX | no disponible | no disponible |

No se dispone de datos de rendimiento comparado con otras cuantizaciones MLX del mismo modelo ni con modelos de tamano similar, por lo que la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Es una cuantizacion de 5 bits: puede haber degradacion de calidad frente al modelo base BF16, especialmente en tareas de razonamiento numerico o generacion de codigo largo.
- La calibracion AWQ se hizo sobre 256 muestras de `bartowski-v3`; el sesgo de calibracion puede afectar a dominios alejados de esa distribucion.
- No hay informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad del modelo base.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base enlazada en `license_link` antes de desplegar en produccion.
- Dependencia de hardware Apple Silicon y del motor Genie; no es portable a CUDA sin reconversion.
- El tag `qwen3_5`/`qwen3.8` y la presencia de modulos GDN y MTP no estan documentados en detalle en la informacion disponible; validar el comportamiento real antes de usarlo en produccion.
- Repositorio con muy poca traccion (53 descargas, 0 likes) y creado recientemente; no hay garantias de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/gpustack/DaisyRose-27B-MLX-5bit-dynamic
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Licencia del modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Motor Genie: https://github.com/gpustack/genie
