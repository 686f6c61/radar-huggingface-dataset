# gpustack/Cyber-Frost-35B-MLX-4bit-dynamic

## Resumen

Cyber-Frost-35B-MLX-4bit-dynamic es una cuantizacion dinamica de precision mixta en formato MLX del modelo multimodal Blackfrost-AI/Cyber-Frost-35B, publicada por gpustack para ejecucion nativa en Apple Silicon. El modelo base pertenece a la familia `qwen4_moe` (arquitectura Mixture-of-Experts) y tiene una pipeline `image-text-to-text`, es decir, acepta imagenes y texto como entrada y genera texto.

La cuantizacion emplea empaquetado afine de MLX (`group_size = 64`, metodo `rtn`) con precisiones por modulo: la torre de vision se mantiene integra en BF16, ciertos modulos sensibles (embeddings, proyecciones de atencion, `lm_head`) se conservan en BF16 u 8 bits, y el resto de proyecciones bajan a 4 bits. El resultado pesa aproximadamente 32,96 GiB repartidos en 33 shards.

Su relevancia radica en que permite ejecutar un modelo MoE multimodal de 35B parametros en Macs con memoria unificada, con decodificacion especulativa incluida mediante el drafter DFlash2 empaquetado en `speculator/`. La licencia es Apache 2.0 tanto para el modelo objetivo como para el drafter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (`qwen4_moe`) multimodal con torre de vision |
| Parametros totales | 35B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit dinamica de precision mixta (MLX affine, `group_size = 64`, `rtn`); modulos selectos en 8-bit (`Q8G64`) y BF16 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 33 shards, ~32,96 GiB), alineado a cabeceras de 64 bytes |

## Arquitectura y entrenamiento

El modelo base es `Blackfrost-AI/Cyber-Frost-35B`, identificado en los tags como `qwen4_moe`, lo que indica una arquitectura Mixture-of-Experts con enrutadores (`mlp.gate`) por bloque. El checkpoint incluye una torre de vision (`vision_tower.*`) que se preserva integra en BF16, lo que confirma su naturaleza multimodal. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal de esta publicacion es el esquema de cuantizacion: override de precision por modulo declarado en `config.json` (363 modulos forzados a BF16, 163 a 8 bits), preservacion de componentes criticos para estabilidad numerica (normas, routers MoE, `A_log`, `dt_bias`, `conv1d`) y empaquetado sin claves de relleno virtual. Ademas, se incluye bajo `speculator/` el modelo Blackfrost-AI/Cyber-Frost-35B-DFlash2 como drafter de decodificacion especulativa, que Genie carga automaticamente.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes y texto combinados (`image-text-to-text`).
- Razonamiento y generacion de codigo (capacidades heredadas del modelo base, sin detalles publicados).
- Decodificacion especulativa integrada mediante el drafter DFlash2.
- Ejecucion nativa en Apple Silicon con kernels Metal / Metal 4.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente multimodal local en Mac: el modelo puede procesar capturas de pantalla o fotografias junto con instrucciones de texto para responder preguntas sobre el contenido, aprovechando la torre de vision en BF16 sin perdida de precision.
- Generacion de codigo en entorno de desarrollo local: con ~33 GiB de pesos cabe en Macs de 64 GB o superiores, permitiendo autocompletado y explicacion de codigo sin salida a la nube.
- Analisis de documentos con imagenes: digitalizacion de graficos, diagramas o tablas en PDF renderizado a imagen y extraccion de informacion estructurada.
- Prototipado de agentes conversacionales: el formato MLX y el servidor `genie serve` exponen un endpoint local compatible con flujos de inferencia estandar.
- Evaluacion de cuantizaciones: este checkpoint sirve como referencia para comparar la degradacion de calidad entre BF16 y 4-bit dinamico en tareas multimodales.
- Despliegue en estaciones de trabajo sin GPU dedicada: al depender solo de memoria unificada de Apple Silicon, evita la necesidad de GPUs NVIDIA para inferencia de un modelo 35B.
- Investigacion sobre decodificacion especulativa: el drafter DFlash2 empaquetado permite medir ganancias de throughput frente a decodificacion autoregresiva estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~33 GiB solo para pesos; con cache KV y overhead de contexto se recomienda un Mac con 48 GB o 64 GB de memoria unificada.
- GPU recomendadas: exclusivamente Apple Silicon (M-series). No es compatible con CUDA ni con GPUs NVIDIA o AMD.
- Cabe en consumer GPU: no aplica; no esta pensado para GPUs dedicadas. Cabe en Mac Studio y MacBook Pro de gama alta con 64 GB o mas.
- Opciones de despliegue: Genie (recomendado por el autor, `genie serve` / `genie start` / `genie generate`), y en general el ecosistema MLX / mlx-vlm.
- Latencia y throughput: no disponibles. Se espera mejora por decodificacion especulativa con el drafter DFlash2, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| gpustack/Cyber-Frost-35B-MLX-4bit-dynamic | 35B (MoE) | no disponible | Si | Apache 2.0 | MLX safetensors 4-bit |
| Blackfrost-AI/Cyber-Frost-35B (original) | 35B (MoE) | no disponible | Si | Apache 2.0 | BF16 safetensors |
| Blackfrost-AI/Cyber-Frost-35B-DFlash2 | no disponible | no disponible | no disponible | Apache 2.0 | Drafter especulativo |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits puede degradar la precision en tareas de razonamiento complejo o generacion de codigo respecto al modelo BF16 original.
- El checkpoint esta restringido a Apple Silicon y al runtime MLX; no es portable a vLLM, llama.cpp, Ollama ni TGI en su forma actual.
- El recuento de parametros (35B) proviene del nombre del modelo y no ha sido verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- No se declaran idiomas soportados, por lo que el comportamiento multilingue es incierto.
- No hay informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original.
- El modelo se publico el 16 de diciembre de 2026 con 0 descargas y 0 likes; no existe validacion comunitaria publica.

## Enlaces

- Hugging Face: https://huggingface.co/gpustack/Cyber-Frost-35B-MLX-4bit-dynamic
- Modelo base: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Drafter especulativo: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-DFlash2
- Motor de inferencia Genie: https://github.com/gpustack/genie
