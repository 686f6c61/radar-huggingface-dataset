# Avifenesh/Qwen4-35B-A3B-EXL3-24GB

## Resumen

Qwen4-35B-A3B-EXL3-24GB es una cuantizacion EXL3 (ExLlamaV3) del modelo base Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token. La publica el usuario Avifenesh con el objetivo de que el modelo quepa integro en una unica GPU consumer de 24 GB (RTX 4090, RTX 3090 o RTX 5090) sin modificar el runtime ExLlamaV3 estandar (version 1.7.4 o superior).

El checkpoint ocupa 19,345 GiB de VRAM incluyendo una cache KV hibrida de 16.384 tokens, y mantiene el 95,54 % de acuerdo top-1 con el modelo nativo en BF16 sobre 49.749 posiciones de asistente no vistas, con una divergencia KL media de 0,03504 nats. Emplea una cuantizacion de 3,98 bits por peso (bpw) en los expertos enrutados con una estrategia 2D-Staircase por capa, y deja la tabla de embeddings de tokens (PLE, 10,56 GB) residente en RAM del sistema.

Su relevancia practica es inmediata: permite ejecutar un MoE de 35B con contexto de 16K-64K y decodificacion especulativa MTP en hardware de consumo, a costa de requerir al menos 32 GB de RAM del host. No es un modelo nuevo, sino una receta de cuantizacion reproducible con la herramienta drinkme del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas de atencion hibridas GatedDeltaNet (30) y QSA (10), mas torre de vision y drafter MTP |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | 16K-64K tokens en cache KV hibrida (verificado con 16.384 tokens) |
| Tipos de cuantizacion | EXL3: 3,98 bpw en expertos enrutados (2D-Staircase, con capas a 4,333 / 4,000 / 3,667 bpw), K=8.0 en capas de atencion, lm_head a K=6.0, PLE a 4,0625 bits (ng8), drafter MTP a 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ExLlamaV3 / exl3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas y 256 expertos enrutados por capa, mas un modulo shared_expert. La atencion combina 30 capas GatedDeltaNet y 10 capas QSA, e incorpora un modulo hyper_connection_mixer tras la capa 39. Dispone tambien de torre de vision y de un drafter MTP para decodificacion especulativa. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo base y no se reproducen aqui.

La cuantizacion se realizo con la herramienta drinkme (--door rtx4090-24g) sobre 294.912 tokens de calibracion limpios, combinando texto multidisciplinar no aleatorio y conversaciones Qwen4 disjuntas. La innovacion principal es la asignacion 2D-Staircase por capa: se probo que, a igualdad de 4,000 bpw, la combinacion (K_gu=3,5, K_down=5,0) reduce el MSE de SwiGLU un 6,17 % frente a (4,0, 4,0), y se asigno (4,0, 5,0) a L00-L15, (3,5, 5,0) a L16-L20 y L24, y (3,5, 4,0) a L21-L23 y L25-L39. Se aplico Schur-Kronecker two-sided ldlq_2hess, SwiGLU-GPTAQ y refit de escala w2 con Hessian cruzado en los 10.240 expertos enrutados y los 40 modulos shared_expert (K=8,0), con ponderacion RTAQ 2x sobre tokens de decision (etiquetas think y tool_call). El lm_head (248.320 x 2048) se elevo de K=5,0 a K=6,0 y se cuantizo secuencialmente contra los estados ocultos finales del hyper_connection_mixer.

## Capacidades

- Generacion de texto, razonamiento y matematicas (heredadas del modelo base Qwen4-35B-A3B).
- Generacion de codigo, con evaluacion especifica en el dominio software (12,6K tokens de calibracion de evaluacion).
- Tool calling y function calling, con tokens de decision dedicados (etiquetas tool_call) ponderados durante la cuantizacion.
- Razonamiento agente multi-paso, con dominio agentic evaluado (12,0K tokens).
- Capacidades multilingues, con dominio multilingual evaluado (8,5K tokens).
- Modo de razonamiento extendido mediante etiquetas think.
- Vision por imagen, al conservar la torre visual (model.visual.*) a 4 bits.
- Decodificacion especulativa MTP mediante drafter a 4 bits (mtp4.safetensors).
- Salida estructurada (JSON y similares), con dominio structured evaluado (7,2K tokens).
- Prosa larga, con dominio prose evaluado (9,4K tokens).

## Casos de uso

- Asistente de programacion en local: el modelo conserva el 96,82 % de acuerdo top-1 con BF16 en el dominio software, por lo que puede usarse como copiloto de codigo en una RTX 4090 con contexto de 16K-64K sin depender de la nube.
- Agentes autonomos con tool calling: los tokens de decision tool_call se ponderaron 2x durante la cuantizacion, lo que reduce la deriva en llamadas a funciones; adecuado para pipelines de agentes multi-paso en una sola GPU.
- Atencion al cliente automatizada: la ventana de 16K-64K permite conversaciones multi-turno con historial largo, y el checkpoint cabe en 19,345 GiB de VRAM con la cache KV incluida.
- Generacion de codigo en produccion: soporta tool calling y salida estructurada, integrable en pipelines de CI/CD que requieran inferencia local sin fuga de datos.
- Procesamiento de documentos con vision: la torre visual a 4 bits permite extraccion de informacion de imagenes y PDFs escaneados en el mismo nodo.
- Razonamiento matematico y analisis con modo think: util para tareas de varios pasos donde el modelo debe mostrar su cadena de razonamiento antes de responder.
- Despliegue en estaciones de trabajo con RTX 3090 o RTX 5090: el checkpoint esta disenado para 24 GB de VRAM y 32 GB de RAM del host, lo que cubre equipos de desarrollo individuales.
- Evaluacion comparativa de cuantizaciones: el checkpoint sirve como referencia reproducible (receta drinkme) para medir KLD y acuerdo top-1 frente a BF16 en dominios concretos.

## Benchmarks y rendimiento

Evaluacion frente a BF16 nativo de Qwen4-35B-A3B (PPL BF16 = 1,2763) sobre 49.749 posiciones de asistente no vistas (120 conversaciones en 5 dominios):

| Checkpoint | VRAM GPU (+16K KV) | KLD medio | p99 KLD | Top-1 | PPL asistente | software KLD / Top-1 | agentic KLD / Top-1 | prose KLD / Top-1 | structured KLD / Top-1 | multilingual KLD / Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Avifenesh/Qwen4-35B-A3B-EXL3-24GB (este) | 19,345 GiB | 0,03504 | 0,6047 | 95,54 % | 1,2905 | 0,01774 / 96,82 % | 0,02727 / 96,06 % | 0,04640 / 93,82 % | 0,03057 (p99 0,550) / 96,74 % | 0,06296 / 93,76 % |
| turboderp/Qwen4-35B-A3B-exl3 (4,17bpw_h5_ng8) | 19,411 GiB | 0,03573 | 0,6015 | 95,30 % | 1,2900 | 0,01923 / 96,45 % | 0,03076 / 95,83 % | 0,05067 / 93,61 % | 0,03053 (p99 0,606) / 96,44 % | 0,05512 / 93,76 % |
| Mia-AiLab/Qwen4-35B-A3B-EXL3-v2-24GB (4,00 bpw) | 18,970 GiB | 0,04041 | 0,6646 | 95,14 % | 1,2934 | 0,02156 / 96,44 % | 0,03270 / 95,64 % | 0,05159 / 93,34 % | 0,03853 (p99 0,725) / 96,51 % | 0,06858 / 93,33 % |
| turboderp/Qwen4-35B-A3B-exl3 (3,65bpw_h5_ng8) | 17,281 GiB | 0,04933 | 0,8221 | 94,45 % | 1,3073 | 0,02624 / 95,76 % | 0,04109 / 94,79 % | 0,06960 / 92,84 % | 0,04350 (p99 0,893) / 95,63 % | 0,07780 / 92,82 % |

Resultados destacados: este checkpoint mejora un 13,30 % el KLD medio frente a Mia-AiLab v2 y un 11,35 % en el dominio agentic frente a turboderp 4,17bpw, con 0,066 GiB menos de VRAM. La decodificacion single-stream no-MTP rinde un 4,7 % mas lenta que una cuantizacion uniforme 4,0/4,0 (215,1 frente a 225,6 tok/s) porque 22 de las 40 capas leen trellises de 5,0 bits en down_proj.

## Requisitos de hardware

- VRAM estimada: 19,345 GiB en GPU con cache KV hibrida de 16.384 tokens; el rango de trabajo es 16K-64K de contexto.
- GPU recomendadas: RTX 4090, RTX 3090 o RTX 5090 (24 GB), cargando el checkpoint completo en una sola GPU con tope duro de 24,0 GB.
- RAM del host: al menos 32 GB, porque la tabla PLE de 10,56 GB (4,0625 bits, ng8) permanece en RAM del sistema con prefer_cpu = True (0 VRAM).
- Cabe en GPU consumer: si, en RTX 4090 / 3090 / 5090 de 24 GB; no cabe en GPUs de 16 GB o menos.
- Despliegue: ExLlamaV3 (>= 1.7.4) en stock, con support_fused = True en las 40 capas; la model card proporciona codigo Python de carga con Config, Model, Tokenizer, Cache y Generator.
- Latencia y throughput: 215,1 tok/s en decodificacion single-stream no-MTP (4,7 % mas lento que uniforme 4,0/4,0 a 225,6 tok/s).

## Comparativa con modelos similares

| Modelo | Parametros / activos | Contexto | KLD medio (vs BF16) | Top-1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Avifenesh/Qwen4-35B-A3B-EXL3-24GB | 35B / 3B | 16K-64K | 0,03504 | 95,54 % | Apache 2.0 | Hugging Face (0 descargas) |
| turboderp/Qwen4-35B-A3B-exl3 (4,17bpw_h5_ng8) | 35B / 3B | 16K-64K | 0,03573 | 95,30 % | Apache 2.0 (heredada) | Hugging Face |
| Mia-AiLab/Qwen4-35B-A3B-EXL3-v2-24GB | 35B / 3B | 16K-64K | 0,04041 | 95,14 % | Apache 2.0 (heredada) | Hugging Face |
| turboderp/Qwen4-35B-A3B-exl3 (3,65bpw_h5_ng8) | 35B / 3B | 16K-64K | 0,04933 | 94,45 % | Apache 2.0 (heredada) | Hugging Face |

Todos comparten el mismo modelo base Qwen4-35B-A3B y el runtime ExLlamaV3; las diferencias estan en la receta de cuantizacion y el presupuesto de VRAM resultante.

## Limitaciones y advertencias

- Requiere al menos 32 GB de RAM del host ademas de los 24 GB de GPU, por la tabla PLE residente en CPU.
- La decodificacion single-stream no-MTP es un 4,7 % mas lenta que una cuantizacion uniforme 4,0/4,0.
- El repo figura con 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria independiente.
- La model card no detalla sesgos, datos de entrenamiento ni comportamiento en idiomas distintos de los evaluados; los sesgos del modelo base no se atenuan con la cuantizacion.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion introduce una divergencia adicional de 0,03504 nats KLD medio (p99 de 0,6047), apreciable en generacion larga.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.
- El checkpoint esta orientado exclusivamente a ExLlamaV3; no se proporcionan pesos GGUF ni safetensors en otros formatos, por lo que no es directamente desplegable en vLLM, llama.cpp u Ollama.
- La longitud de contexto practica esta limitada por la VRAM disponible: 16K tokens verificados; 64K exige margen adicional de cache KV.

## Enlaces

- Hugging Face: https://huggingface.co/Avifenesh/Qwen4-35B-A3B-EXL3-24GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Herramienta drinkme: https://github.com/avifenesh/drinkme
- Checkpoint comparable turboderp: turboderp/Qwen4-35B-A3B-exl3 (Hugging Face)
- Checkpoint comparable Mia-AiLab: Mia-AiLab/Qwen4-35B-A3B-EXL3-v2-24GB (Hugging Face)
