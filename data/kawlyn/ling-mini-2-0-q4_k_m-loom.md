# Kawlyn/ling-mini-2.0-q4_k_m-loom

## Resumen

Ling-mini-2.0 Q4_K_M Loom Bundle es un paquete de kernels y configuracion para ejecutar el modelo base de Ant Group `inclusionAI/Ling-mini-2.0` de forma nativa sobre GPUs AMD mediante el runtime HRX Loom (`v0.3.0`) y Lemonade Server. No contiene pesos propios: fija mediante `model.json.lock` el GGUF Q4_K_M de 9,23 GiB alojado en `inclusionAI/Ling-mini-2.0-GGUF`, que se descarga automaticamente en el arranque.

El modelo subyacente es un MoE `bailingmoe2` de 16B parametros totales y 1,4B activos, con 256 expertos, enrutamiento por grupos (top-4 en 8 grupos, sigmoid con bias), un experto compartido y una capa densa inicial, mas RoPE parcial 64/128. El bundle aporta kernels especificos para RDNA4 (`gfx12-generic`) y RDNA3 (`gfx11-generic`), e incluye dos perfiles: `chat-16gb` (32K de contexto, `rows=4`) y `chat-8gb` (8K de contexto, `rows=1`) para GPUs de 8 GB y APUs RDNA3.

Es relevante para desarrolladores e investigadores que quieran desplegar un MoE de 16B en hardware AMD de consumo, ya que las metricas publicadas por el autor muestran una aceleracion clara frente a ROCm y Vulkan en la RX 9070 XT (291,8 tok/s de decodificacion en tarea de ensayo y 13.544-16.417 tok/s de prefill), con 12,25 GiB de VRAM pico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`bailingmoe2`), 256 expertos, 8 grupos top-4, 1 experto compartido, 1 capa densa inicial, RoPE parcial 64/128 |
| Parametros totales | 16B (modelo base) |
| Parametros activos | 1,4B |
| Longitud de contexto | 32K (perfil `chat-16gb`), 8K (perfil `chat-8gb`) |
| Tipos de cuantizacion | Q4_K_M (GGUF fijado via `model.json.lock`, 9,23 GiB) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Sin pesos en el repositorio; kernel bundle HRX Loom (`v0.3.0`) para `@rdna4` y `@rdna3`, descarga GGUF Q4_K_M de `inclusionAI/Ling-mini-2.0-GGUF` (commit `eaf4868610e601298e6f00381b2f7e6946a0e432`) |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura MoE tipo `bailingmoe2`: 16B parametros totales con 1,4B activos por token, 256 expertos divididos en 8 grupos con seleccion top-4 por grupo, funcion de enrutamiento sigmoid con termino de bias y un experto compartido siempre activo. Ademas incorpora una capa densa inicial y RoPE parcial de dimension 64 sobre 128.

Los datos de entrenamiento (numero de tokens, composicion del corpus, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. El bundle de Kawlyn no modifica los pesos: aporta kernels nativos de HRX Loom `v0.3.0` compilados para `gfx12-generic` (RDNA4) y `gfx11-generic` (RDNA3), con kernels Wave32 y dos configuraciones de ejecucion (`chat-16gb` y `chat-8gb`). El resultado publicado frente a ROCm en greedy es una coincidencia de prefijo del 67,7% (4 de 8 exactas), lo que conviene tener en cuenta al evaluar la fidelidad numerica.

## Capacidades

- Generacion de texto en tareas de redaccion de ensayo: 291,8 tok/s en RX 9070 XT con Loom frente a 175,8 tok/s con ROCm.
- Generacion de codigo: 286,4 tok/s en RX 9070 XT con Loom frente a 226,2 tok/s con ROCm y 251,7 tok/s con Vulkan.
- Contexto largo verificado: prueba mini-NIAH (2x3) superada 6/6 con 8K y 31K de contexto.
- Instrucciones complejas: 16/18 en evaluacion de usabilidad del autor, incluido 10/10 en IFEval y 0 fugas de razonamiento.
- Ejecucion agregada multiusuario: 543,0 tok/s con `N=4` (179,8 tok/s por usuario) en RX 9070 XT.
- Despliegue en GPUs de 8 GB y APUs RDNA3 mediante el perfil `chat-8gb` (8K de contexto, `rows=1`).
- Tool calling, uso de agentes, vision y audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de redaccion en local: el modelo puede generar ensayos completos a 291,8 tok/s en RX 9070 XT, lo que permite ciclos de generacion y revision iterativos sin coste de API por token.
- Generacion de codigo en un IDE o pipeline: a 286,4 tok/s de decodificacion y 13.544-16.417 tok/s de prefill, es viable autocompletar archivos y procesar prompts con varios archivos de contexto en menos de 500 ms de TTFT.
- Servidor multiusuario pequeno: con `N=4` y 543,0 tok/s agregados sobre una unica RX 9070 XT, se pueden atender cuatro flujos simultaneos con un modelo MoE de 16B.
- Razonamiento sobre documentos largos: los 32K de contexto del perfil `chat-16gb` y el resultado 6/6 en mini-NIAH permiten resumir y responder preguntas sobre contratos, informes o notas tecnicas extensas.
- Despliegue en portatil con APU RDNA3 (Radeon 780M): el perfil `chat-8gb` ofrece 41,8-42,6 tok/s de decodificacion y 1.008 tok/s de prefill, suficiente para asistentes interactivos y transcripcion de tareas off-line.
- Evaluacion de infraestructura AMD en investigacion: al incluir kernels RDNA4 y RDNA3 en un mismo bundle y metricas de eficiencia energetica (`1,169 tok/s/W` con Loom frente a `2,772 tok/s/W` en Vulkan), sirve para comparar latencias, consumo y fidelidad numerica de distintos backends.
- Prototipado con requisitos de privacidad: los pesos se descargan una vez y se ejecutan en local con `lemonade pull`, evitando enviar datos fuera del equipo.

## Benchmarks y rendimiento

Datos publicados por el autor con Lemonade Server `2026.51.5`:

| Metrica | RX 9070 XT · Loom `v0.3.0` | RX 9070 XT · ROCm `b12973` | RX 9070 XT · Vulkan0 | Radeon 780M · Loom `@rdna3` | Radeon 780M · Vulkan1 |
|---|---:|---:|---:|---:|---:|
| Cold load | 1,77 s | 6,93 s | 5,83 s | 2,80 s | 6,78 s |
| Decode (ensayo) | 291,8 tok/s (3,42 ms ITL) | 175,8 tok/s | 251,1 tok/s | 41,8 tok/s | 44,1 tok/s |
| Decode (codigo) | 286,4 tok/s (3,44 ms ITL) | 226,2 tok/s | 251,7 tok/s | 42,6 tok/s | 44,3 tok/s |
| Prefill 1K | 13.544 tok/s | 10.130 tok/s | 3.047 tok/s | 1.008 tok/s | 995 tok/s |
| Prefill 8K | 16.417 tok/s (489 ms TTFT) | 11.299 tok/s | 8.225 tok/s | no disponible | no disponible |
| Agregado N=4 | 543,0 tok/s (179,8/usuario) | 435,0 tok/s | 329,7 tok/s | no disponible | no disponible |
| Eficiencia energetica | 1,169 tok/s/W (224,9 W) | 1,176 tok/s/W (175,1 W) | 2,772 tok/s/W (87,8 W) | no disponible | no disponible |
| VRAM pico | 12,25 GiB | 13,54 GiB | 13,14 GiB | slab | GTT+UMA |
| Mini-NIAH (2x3) | 6/6 (8K y 31K) | no disponible | no disponible | no disponible | no disponible |
| Usabilidad (18) | 16/18 (10/10 IFEval, 0 fugas) | no disponible | no disponible | no disponible | no disponible |
| Paridad greedy vs ROCm | 67,7% prefijo (4/8 exactas) | referencia | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 12,25 GiB pico en RX 9070 XT con el perfil `chat-16gb` (Q4_K_M de 9,23 GiB mas overhead de kernels y KV cache a 32K). El perfil `chat-8gb` reduce el contexto a 8K y `rows=1` para GPUs de 8 GB y APUs.
- GPUs validadas: RDNA4 (`gfx1201`, RX 9070 XT) y RDNA3 (`gfx1103`, Radeon 780M iGPU) segun los tags y kernels incluidos.
- Cabe en GPU de consumo: si, en RX 9070 XT de 16 GB con el perfil `chat-16gb`, y en GPUs de 8 GB o APUs RDNA3 con el perfil `chat-8gb`.
- Despliegue: Lemonade Server (`lemonade pull Kawlyn/ling-mini-2.0-q4_k_m-loom`) con backends HRX Loom `v0.3.0`, y comparativas del autor frente a ROCm `b12973` y Vulkan. Otros backends (vLLM, llama.cpp, Ollama, TGI) no estan documentados en este bundle, aunque el GGUF Q4_K_M subyacente es el de `inclusionAI/Ling-mini-2.0-GGUF`.
- Latencia y throughput: 1,77 s de carga en frio, 3,42-3,44 ms por token en decodificacion, 489 ms de TTFT con 8K de prefill y 543,0 tok/s agregados con `N=4` en RX 9070 XT; en Radeon 780M, 41,8-42,6 tok/s de decodificacion y 1.008 tok/s de prefill 1K.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento en RX 9070 XT | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| Ling-mini-2.0 Q4_K_M Loom (este bundle) | 16B / 1,4B | 32K (`chat-16gb`), 8K (`chat-8gb`) | 291,8 tok/s decode, 16.417 tok/s prefill 8K | MIT | HRX Loom para AMD RDNA4/RDNA3 |
| Ling-mini-2.0 GGUF Q4_K_M en ROCm `b12973` | 16B / 1,4B | no disponible | 175,8 tok/s decode, 11.299 tok/s prefill 8K | MIT (modelo base) | GGUF generico |
| Ling-mini-2.0 GGUF Q4_K_M en Vulkan | 16B / 1,4B | no disponible | 251,1 tok/s decode, 8.225 tok/s prefill 8K; eficiencia 2,772 tok/s/W | MIT (modelo base) | GGUF generico |
| Otros MoE comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a los tres backends medidos por el autor sobre el mismo modelo base; no hay datos de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Fidelidad numerica: la paridad greedy frente a ROCm es del 67,7% de prefijo (4 de 8 exactas), por lo que las salidas no coinciden token a token con la implementacion ROCm.
- Riesgo de alucinacion: no hay evaluaciones publicadas de factualidad (MMLU, GSM8K, HumanEval) en la informacion disponible; la unica medida de calidad es la evaluacion de usabilidad 16/18 del autor.
- Idiomas soportados no disponibles: no se documenta la cobertura multilingue del modelo en este bundle ni en los datos proporcionados.
- Eficiencia energetica: frente a Vulkan, Loom consume mas potencia (224,9 W frente a 87,8 W) con una eficiencia por vatio menor (`1,169` frente a `2,772 tok/s/W`); en escenarios sensibles al consumo, Vulkan puede ser preferible pese a su menor throughput.
- Hardware limitado: el bundle solo incluye kernels `@rdna4` (`gfx12-generic`) y `@rdna3` (`gfx11-generic`); no cubre GPUs NVIDIA ni generaciones anteriores de AMD.
- Dependencia de infraestructura propietaria: requiere HRX Loom `v0.3.0` y Lemonade Server `2026.51.5` o compatible, y la descarga automatica del GGUF fijado al commit indicado; cambios en el repositorio origen o en el runtime pueden romper la ejecucion.
- Licencia MIT: permite uso comercial, pero al ser un finetune/bundle de `inclusionAI/Ling-mini-2.0`, conviene revisar las condiciones del repositorio base para redistribucion y atribucion.
- Comunidad reducida: 33 descargas y 0 likes en el momento de la ficha, y metricas procedentes de un unico autor en un unico equipo, sin validacion independiente.

## Enlaces

- Repositorio del bundle: https://huggingface.co/Kawlyn/ling-mini-2.0-q4_k_m-loom
- Modelo base: https://huggingface.co/inclusionAI/Ling-mini-2.0
- GGUF referenciado: https://huggingface.co/inclusionAI/Ling-mini-2.0-GGUF
- Repositorio de metodologia y scripts: https://github.com/kawlyn/rx9070xt-loom-models
- Informe interactivo de benchmarks: https://lemoncream.paniclab.org/
- Datos de Lemonade Server: no disponible en la informacion proporcionada
- Paper del modelo: no disponible en la informacion proporcionada
