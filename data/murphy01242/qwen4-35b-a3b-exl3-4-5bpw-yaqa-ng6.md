# murphy01242/Qwen4-35B-A3B-EXL3-4.5bpw-YAQA-ng6

## Resumen

Qwen4-35B-A3B-EXL3-4.5bpw-YAQA-ng6 es una cuantizacion comunitaria en formato ExLlamaV3 del modelo multimodal Qwen/Qwen4-35B-A3B, desarrollada por el usuario murphy01242. No se trata de un lanzamiento oficial de Qwen, sino de un artefacto de inferencia optimizado para latencia baja en una unica GPU, que preserva las capacidades de vision y la ventana de contexto de 1.000.000 de tokens del modelo base. Emplea una asignacion de precision por capas basada en trellis de enteros puros (`4.54 bpw` de media), calibracion YAQA (Fisher ponderado bilateral) y una tabla N-gram residente en disco en 6 bits.

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con arquitectura hibrida GatedDeltaNet + Qwen Sparse Attention (QSA), segun los datos de la model card. La cuantizacion reduce el peso de los pesos a unos 19.77 GiB en VRAM (31.35 GiB con cache K8V4 a contexto completo), lo que permite ejecutarlo en hardware de una sola GPU como la NVIDIA GB10 (DGX Spark). Su relevancia actual radica en que demuestra que es posible mantener contexto de 1M tokens y vision completa en un unico dispositivo con latencias de decodificacion de 17-24 ms/token.

La ficha siguiente se basa exclusivamente en la informacion proporcionada por el autor en Hugging Face; los datos no verificables de forma independiente se marcan como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (GatedDeltaNet + Qwen Sparse Attention, QSA) segun model card |
| Parametros totales | 11.446.263.424 (dato real de safetensors); el nombre del repo indica 35B-A3B del modelo base |
| Parametros activos | no disponible (el nombre sugiere A3B, ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | 1.000.000 tokens (verificado con NIAH 6/6) |
| Tipos de cuantizacion | EXL3 trellis entero puro: 4 bpw y 5 bpw en expertos MoE enrutados, 6 bpw en tronco denso, 8 bpw en `lm_head` y vision encoder, 6 bpw en capa MTP nativa, tabla N-gram en 6 bits (`ng6`) |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria exllamav3) |

## Arquitectura y entrenamiento

La model card describe el modelo base como un transformer MoE con atencion hibrida que combina GatedDeltaNet y Qwen Sparse Attention (QSA). La cuantizacion distribuye la precision de forma no uniforme: 21 capas de expertos enrutados a 4 bpw y 19 capas sensibles a 5 bpw, tronco denso (`linear_attn`, `self_attn`, `shared_expert`) a 6 bpw en las 40 capas, `lm_head` y los 27 bloques ViT del encoder de vision a 8 bpw, y una capa MTP (multi-token prediction) nativa incluida en el checkpoint a 6 bpw. La calibracion YAQA usa 300 filas de 2048 tokens con Hessianos Fisher ponderados bilateralmente sobre distribuciones bilingues de ingles, chino, codigo, matematicas y uso de herramientas.

La innovacion principal es la tabla de embeddings N-gram en 6 bits (`ngram_embedding.safetensors`, 14.60 GiB) que se transmite desde disco (`trellis_disk`) sin ocupar VRAM, con un error de cuantizacion (`rfn = 0.01668`) cuatro veces menor que la variante `ng4`. No se detalla en la informacion proporcionada el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo original Qwen4-35B-A3B y no se incluyen aqui.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino, con soporte multilingue adicional.
- Razonamiento y modo de pensamiento (etiquetas think), con tareas `CN_Think` y `EN_Math_Th` evaluadas.
- Generacion de codigo en Python y Rust, con tareas `EN_Code_Py`, `EN_Code_Rs` y `CN_Code` medidas.
- Razonamiento matematico (tarea `EN_Math_Th`).
- Capacidades multimodales de vision: pipeline `image-text-to-text`, encoder ViT de 27 bloques y prueba de extraccion numerica de graficos verificada con 4 valores exactos.
- Tool calling / function calling (tareas `EN_Tool` y `CN_Tool`).
- Contexto largo de hasta 1.000.000 tokens con recuperacion NIAH verificada de 16K a 1M (6/6 PASS).
- Decodificacion especulativa mediante capa MTP nativa incluida en el checkpoint, sin repositorio draft externo.
- Tabla N-gram de 6 bits residente en disco para reducir latencia sin coste de VRAM.

## Casos de uso

- Analisis de documentos extensos: el modelo mantiene 1M tokens de contexto con VRAM plana de 31.35 GiB y recuperacion NIAH verificada, adecuado para revisar contratos, informes o bases de codigo completas en una sola pasada.
- Atencion al cliente bilingue: las latencias medidas de TTFT (98.8-126.6 ms en prompts cortos) y decodificacion de ~18-19 ms/token permiten conversaciones interactivas en ingles y chino con contexto multi-turno.
- Generacion de codigo en produccion: soporta tool calling y alcanza 60.05 tok/s con MTP en `EN_Code_Py`, integrable en pipelines de CI/CD o asistentes de IDE con baja latencia.
- Extraccion de datos de imagenes y graficos: el encoder de vision a 8 bpw paso la prueba de extraccion numerica exacta de 4 valores en graficos, util para digitalizar tablas o dashboards.
- Razonamiento matematico asistido: la tarea `EN_Math_Th` con MTP alcanza 64.97 tok/s, adecuado para tutoria o resolucion paso a paso con modo de pensamiento.
- Agentes multi-paso con herramientas: las tareas `EN_Tool` y `CN_Tool` con MTP llegan a 66.43 y 68.04 tok/s respectivamente, lo que favorece bucles de agente con muchas llamadas a funciones.
- Despliegue en un solo dispositivo: con 19.77 GiB en VRAM base y 31.35 GiB a contexto completo, encaja en una NVIDIA GB10 (DGX Spark) para prototipos y entornos de borde.

## Benchmarks y rendimiento

Los datos siguientes son mediciones del autor en una NVIDIA GB10 con 16K K8V4 y temperatura 0.0, no verificadas de forma independiente.

| Metrica | Baseline | Con MTP 6 bpw |
|---|---:|---:|
| Decodificacion media (12 tareas) | 52.87 tok/s (18.9 ms/tok) | 57.98 tok/s (17.2 ms/tok) |
| Pico de decodificacion | no disponible | 68.0 tok/s |
| TTFT en caliente (rango) | 98.8-236.1 ms | 165.6 ms de media |
| Perplejidad WikiText-2 | 7.1597 | no aplica |
| Perplejidad chino held-out | 12.7077 | no aplica |

| Contexto | VRAM total | Prefill | Decodificacion | NIAH |
|---|---:|---:|---:|---|
| 16K | 31.35 GiB | 2.340.9 tok/s | 33.22 tok/s | PASS |
| 128K | 31.35 GiB | 2.680.7 tok/s | 39.32 tok/s | PASS |
| 1M | 31.35 GiB | 2.201.3 tok/s | 42.22 tok/s | PASS (6/6) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 19.77 GiB para inferencia base; 20.47 GiB con MTP activo; 31.35 GiB con cache K8V4 a contexto completo de 1M tokens.
- GPU recomendadas: NVIDIA GB10 (DGX Spark) es la plataforma medida por el autor; no se documentan otras GPU.
- Cabe en GPU de consumo: no confirmado en la informacion; 19.77 GiB excede la VRAM de tarjetas de 16 GB y se acerca al limite de 24 GB, pero no hay mediciones publicadas en RTX 4090 u otras.
- Opciones de despliegue: ExLlamaV3 (libreria nativa del checkpoint); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT en caliente de 98.8-126.6 ms, decodificacion de 17-19 ms/token en baseline y MTP, y 23.7 ms/token a 1M de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-4.5bpw-YAQA-ng6 | 11.4B en safetensors (base 35B-A3B) | 1M | Apache 2.0 | safetensors EXL3 | Cuantizacion comunitaria con vision y MTP |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B | 1M | Apache 2.0 | safetensors | Modelo original sin cuantizar; requiere mas VRAM |
| Variante EXL3 4.08 bpw del mismo autor | no disponible | 1M | Apache 2.0 | safetensors EXL3 | Menor precision; perplejidad ligeramente superior segun el autor |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion comunitaria, no un lanzamiento oficial de Qwen; los resultados de fidelidad y latencia son mediciones del autor no replicadas de forma independiente.
- La tabla N-gram `ng6` (14.60 GiB) reside en disco y requiere almacenamiento rapido; su rendimiento depende del subsistema de E/S del equipo.
- Las mediciones se realizaron unicamente en una NVIDIA GB10; el comportamiento en otras GPU no esta documentado.
- El modelo base esta orientado a ingles y chino; el soporte de otros idiomas es limitado y no se detalla.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan evaluaciones de sesgo en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen4-35B-A3B.
- El contexto de 1M tokens exige 31.35 GiB de VRAM y prefill de 454.3 s para llenar la ventana completa, lo que limita su uso interactivo en prompts muy largos.
- La capa MTP mejora el throughput en la mayoria de tareas, pero lo reduce en algunas (`CN_Chat` baja de 54.57 a 47.26 tok/s).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/murphy01242/Qwen4-35B-A3B-EXL3-4.5bpw-YAQA-ng6
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
