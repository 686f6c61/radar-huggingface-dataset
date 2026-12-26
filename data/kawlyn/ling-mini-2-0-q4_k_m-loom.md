# Kawlyn/ling-mini-2.0-q4_k_m-loom

## Resumen

Ling-mini-2.0 (`Q4_K_M`) — Dual-Target Loom Bundle (`@rdna4` + `@rdna3`) es un paquete de despliegue nativo en formato HRX Loom (v0.3.0) del modelo `inclusionAI/Ling-mini-2.0` de Ant Group, preparado por el autor Kawlyn. No contiene pesos GGUF propios: el archivo `model.json.lock` fija el modelo base `inclusionAI/Ling-mini-2.0-GGUF` (`Ling-mini-2.0-Q4_K_M.gguf`, 9,23 GiB) para su descarga automática mediante Lemonade Server o `loom-fetch`.

El modelo hereda la arquitectura `bailingmoe2`: un transformer MoE de 16.000 millones de parametros totales y 1.400 millones activos, con 256 expertos, enrutamiento sigmoide con sesgo y top-4 en 8 grupos, un experto compartido, una capa densa inicial y RoPE parcial (64/128). El bundle incorpora kernels tanto para RDNA4 (`gfx12-generic`) como para RDNA3 (`gfx11-generic`), con perfiles `chat-16gb` a 32K de contexto y `chat-8gb` a 8K de contexto para GPUs de 8 GB y APUs RDNA3.

Su relevancia radica en que ofrece ejecucion de un MoE de 16B en GPUs AMD de consumo (RX 9070 XT y Radeon 780M) con una reduccion notable de incrementos de carga en frio frente a ROCm y Vulkan, y con metricas de decodificacion medidas directamente en Lemonade Server.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`bailingmoe2`), 1 capa densa inicial, top-4 enrutamiento sobre 8 grupos con sigmoide y sesgo, 256 expertos, 1 experto compartido, RoPE parcial 64/128 |
| Parametros totales | 16B |
| Parametros activos | 1,4B |
| Longitud de contexto | 32K (`chat-16gb`, `rows=4`); 8K (`chat-8gb`, `rows=1`) |
| Tipos de cuantizacion | Q4_K_M (GGUF fijado por `model.json.lock`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Bundle HRX Loom v0.3.0 (sin pesos GGUF en el repo; descarga de `Ling-mini-2.0-Q4_K_M.gguf`, 9,23 GiB) |

## Arquitectura y entrenamiento

Ling-mini-2.0 sigue la familia `bailingmoe2` con 16B de parametros totales y 1,4B activos por token, 256 expertos, enrutamiento top-4 sobre 8 grupos con funcion sigmoide y termino de sesgo, un experto compartido siempre activo y una capa densa inicial. Usa RoPE parcial con dimensiones 64/128. El bundle de Loom describe la ejecucion en kernels Wave32 especificos para gfx12 (RDNA4) y gfx11 (RDNA3), con niveles de concurrencia (`rows=4` y `rows=1`) adaptados al presupuesto de memoria.

Los datos de entrenamiento del modelo base no estan detallados en la informacion disponible. El paquete de Loom declara paridad greedy frente a ROCm del 67,7% en prefijo (4/8 exactos), lo que indica pequeñas divergencias numericas entre backends.

## Capacidades

- Generacion de texto autoregresiva en el modelo base `inclusionAI/Ling-mini-2.0`.
- Razonamiento y generacion de codigo (medido en los benchmarks de decodificacion de codigo y ensayo).
- Seguimiento de instrucciones: 10/10 en IFEval dentro del conjunto de usabilidad de 18 pruebas, con 0 fugas.
- Atencion de contexto extendida verificada con Mini-NIAH (2×3) 6/6 a 8K y 31K.
- Ejecucion local optimizada en GPUs AMD RDNA3 y RDNA4 mediante HRX Loom y Lemonade Server.
- Multilingue: no disponible.
- Tool calling, agentes y modo de razonamiento: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPU AMD de consumo: ejecutar el MoE Q4_K_M en una RX 9070 XT con 12,25 GiB de VRAM pico y 291,8 tok/s en decodificacion, evitando dependencias de ROCm.
- Asistente de codigo en equipo de desarrollo: aprovechar la decodificacion de codigo a 286,4 tok/s y 16.417 tok/s en prefill 8K para autocompletado y generacion en el editor.
- Servicio multiusuario en un solo nodo consumer: con agregacion N=4 se alcanzan 543,0 tok/s (179,8 tok/s por usuario), suficiente para un chatbot interno de bajo trafico.
- Despliegue en APUs RDNA3 (Radeon 780M) con perfil `chat-8gb`: inferencia a 41,8-42,6 tok/s en decodificacion y carga en frio de 2,80 s para notebooks o mini PCs.
- Analisis de documentos largos: el perfil `chat-16gb` con 32K de contexto soporta resumen y preguntas sobre documentos, validado con Mini-NIAH 6/6.
- Razonamiento por lotes con restricciones energeticas: aunque Loom rinde mejor en velocidad, Vulkan obtiene 2,772 tok/s/W a 87,8 W, util en entornos donde la potencia es limitada.
- Evaluacion reproducible de la paridad numerica tras actualizar el backend: la metrica de paridad greedy frente a ROCm (67,7%) sirve como control de regresion para cambios en kernels.

## Benchmarks y rendimiento

| Metrica | RX 9070 XT · Loom v0.3.0 | RX 9070 XT · ROCm b12973 | RX 9070 XT · Vulkan0 | Radeon 780M · Loom @rdna3 | Radeon 780M · Vulkan1 |
|---|---:|---:|---:|---:|---:|
| Carga en frio | 1,77 s | 6,93 s | 5,83 s | 2,80 s | 6,78 s |
| Decodificacion ensayo | 291,8 tok/s (3,42 ms ITL) | 175,8 tok/s | 251,1 tok/s | 41,8 tok/s | 44,1 tok/s |
| Decodificacion codigo | 286,4 tok/s (3,44 ms ITL) | 226,2 tok/s | 251,7 tok/s | 42,6 tok/s | 44,3 tok/s |
| Prefill 1K | 13.544 tok/s | 10.130 tok/s | 3.047 tok/s | 1.008 tok/s | 995 tok/s |
| Prefill 8K | 16.417 tok/s (489 ms TTFT) | 11.299 tok/s | 8.225 tok/s | — | — |
| Agregado N=4 | 543,0 tok/s (179,8/usuario) | 435,0 tok/s | 329,7 tok/s | — | — |
| Eficiencia energetica | 1,169 tok/s/W (224,9 W) | 1,176 tok/s/W (175,1 W) | 2,772 tok/s/W (87,8 W) | — | — |
| VRAM pico | 12,25 GiB | 13,54 GiB | 13,14 GiB | slab | GTT+UMA |
| Mini-NIAH (2×3) | 6/6 (8K y 31K) | — | — | — | — |
| Usabilidad (18) | 16/18 (10/10 IFEval, 0 fugas) | — | — | — | — |
| Paridad greedy vs ROCm | 67,7% prefijo (4/8 exactos) | — | — | — | — |

No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM minima practica: 12,25 GiB pico medidos en RX 9070 XT con perfil `chat-16gb` (contexto 32K); el perfil `chat-8gb` esta pensado para GPUs de 8 GB y APUs RDNA3.
- GPU recomendadas: Radeon RX 9070 XT (RDNA4, gfx12) para el perfil de 32K; Radeon 780M u otras APUs RDNA3 (gfx11) con el perfil de 8K.
- Compatibilidad: kernels especificos para gfx1201 y gfx1103, con variantes genericas gfx12-generic y gfx11-generic.
- Despliegue: Lemonade Server (`lemonade pull Kawlyn/ling-mini-2.0-q4_k_m-loom`) y `loom-fetch` para la descarga automatica del GGUF fijado. Otros motores (llama.cpp, vLLM, Ollama, TGI) no estan contemplados en este bundle.
- Latencia y rendimiento: 3,42 ms de tiempo entre tokens en RX 9070 XT; 489 ms de TTFT a 8K; carga en frio de 1,77 s en RX 9070 XT y 2,80 s en 780M.
- Consumo: 224,9 W en Loom sobre RX 9070 XT, frente a 87,8 W en Vulkan.

## Comparativa con modelos similares

| Aspecto | Ling-mini-2.0 Q4_K_M Loom | Ling-mini-2.0 ROCm b12973 | Ling-mini-2.0 Vulkan0 | Ling-mini-2.0 Loom en 780M |
|---|---|---|---|---|
| Parametros | 16B totales / 1,4B activos | igual | igual | igual |
| Contexto | 32K | no disponible | no disponible | 8K (`chat-8gb`) |
| Decodificacion ensayo | 291,8 tok/s | 175,8 tok/s | 251,1 tok/s | 41,8 tok/s |
| Carga en frio | 1,77 s | 6,93 s | 5,83 s | 2,80 s |
| VRAM pico | 12,25 GiB | 13,54 GiB | 13,14 GiB | slab |
| Licencia | MIT | MIT (modelo base) | MIT (modelo base) | MIT |
| Prefill 1K | 13.544 tok/s | 10.130 tok/s | 3.047 tok/s | 1.008 tok/s |

No se dispone de datos de otros modelos de la misma categoria (MoE de ~16B con ~1-2B activos) en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete no contiene pesos: requiere conexion a internet o una copia previa de `Ling-mini-2.0-Q4_K_M.gguf` (commit `eaf4868610e601298e6f00381b2f7e6946a0e432`) para funcionar con Lemonade Server o `loom-fetch`.
- La paridad greedy frente a ROCm es del 67,7% en prefijo y 4/8 exactos: no se debe asumir salida identica a otros backends; conviene fijar un backend para evaluaciones reproducibles.
- El bundle solo cubre kernels AMD RDNA3 y RDNA4; no hay soporte documentado para NVIDIA ni para GPUs AMD anteriores a gfx11.
- El perfil `chat-8gb` reduce el contexto a 8K, lo que limita tareas que necesiten ventanas mayores.
- El conjunto de usabilidad arroja 16/18: dos pruebas fallan, por lo que no conviene darlo por valido sin evaluacion propia en el caso de uso concreto.
- En RDNA3 (780M) la decodificacion es ligeramente inferior a Vulkan (41,8 frente a 44,1 tok/s); el beneficio de Loom ahi es la carga en frio y el prefill.
- Las etiquetas `hrx-loom`, `lemonade-server`, `amd`, `rdna4`, `rdna3`, `gfx1201`, `gfx1103`, `moe` y `bailingmoe2` describen el entorno y la arquitectura, no garantias de calidad adicionales.
- La licencia MIT declarada corresponde al bundle; conviene verificar las condiciones de la licencia del modelo base `inclusionAI/Ling-mini-2.0` antes de uso comercial en produccion.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especificos de esta publicacion; aplican las advertencias habituales de cualquier modelo generativo de 16B y cuantizacion Q4_K_M.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Kawlyn/ling-mini-2.0-q4_k_m-loom
- Modelo base: https://huggingface.co/inclusionAI/Ling-mini-2.0
- Pesos GGUF referenciados: https://huggingface.co/inclusionAI/Ling-mini-2.0-GGUF (archivo `Ling-mini-2.0-Q4_K_M.gguf`, commit `eaf4868610e601298e6f00381b2f7e6946a0e432`)
- Lemonade Server: no disponible (enlace directo no incluido en la informacion disponible)
