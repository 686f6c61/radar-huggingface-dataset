# ahrazzle/Silqing-2.0

## Resumen

Silqing-2.0 es una release de inferencia "bare-metal" del modelo base `thinkingmachines/Inkling-2-Mini`, un transformer de mezcla de expertos (MoE) de 26,39 mil millones de parametros totales y 5,35 mil millones activos por token con profundidad de bucle por defecto `K=3`. Lo publica el usuario `ahrazzle` bajo la organizacion Moissanite Labs / Foundation-0, y su objetivo no es el serving generalista sino la investigacion sobre caches KV cuantizadas de baja precision en contextos largos.

La aportacion principal es un anillo de cache KV rotado y cuantizado construido con una transformada `H_8 x Had.16.3` sobre vectores de 128 dimensiones, que reduce el estado de atencion a 3,0625 bits por valor (5,2245x menos que BF16) o 2,5625 bits (6,2439x), con niveles Lloyd-Max calibrados solo sobre validacion de WikiText-2. Reutiliza sin reempaquetar un archivo de pesos `.slqi` de 11,239 GiB y requiere el motor companion `qing`, con kernels CUDA `sm_86` sin spill y un motor de expertos frios en AVX2/AVX-512.

La relevancia es practica: permite ejecutar un contexto de 32.768 tokens en 6,122 GiB de VRAM estatica sobre una RTX 3080 Laptop de 8 GiB, con recuperacion perfecta en Passkey Needle (40/40) a costa de una perdida medible de calidad en GSM8K (+0,0258 nats).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con nucleo de bucle recurrente de 12 capas (L6..17) sobre 24 capas fisicas; 128 expertos enrutados por capa, top-8; `head_dim = 128`; `use_value_norm_no_gamma = true` |
| Parametros totales | 26,39 mil millones (26,07 mil millones en la parte de texto) |
| Parametros activos | 5,35 mil millones por token con `K=3` |
| Longitud de contexto | 32.768 tokens verificados en 6,122 GiB de VRAM estatica |
| Tipos de cuantizacion | Pesos en archivo `.slqi` (lattice quantization `a16-lattice`, block-Hadamard H4); cache KV a 3,0625 bpw (`3bK/3bV`) y 2,5625 bpw (`3bK/2bV`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 (heredada de `thinkingmachines/Inkling-2-Mini`) |
| Formato de pesos | `.slqi` (archivo propietario de 12.067.738.528 B / 11,239 GiB); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es un MoE de 24 capas fisicas con un nucleo recurrente de 12 capas (L6..17) que se itera `K` veces, lo que explica la diferencia entre parametros totales (26,39B) y activos (5,35B a `K=3`). Cada capa enruta hacia 128 expertos con top-8, con `head_dim = 128` y normalizacion de valor sin gamma. No se dispone de datos sobre el corpus de entrenamiento, el numero de tokens vistos ni si hubo RLHF o DPO: esa informacion no esta en la model card.

Las innovaciones de esta release son de inferencia, no de entrenamiento. Primero, el anillo KV rotado: cada vector clave y valor de 128 dimensiones se rota con una transformada ortogonal exactamente invertible (`H_8 x Had.16.3`) antes de redondearlo a niveles Lloyd-Max calibrados sobre validacion de WikiText-2. Segundo, la correccion de paridad split-KV: la proyeccion de salida `W_o` se calcula como tres piezas BF16 (alta, media, baja) sumadas en FP32 y los resultados parciales de atencion de distintas tiles se fusionan en FP64, lo que reduce el error a `B=2` en 29,9x (de 1,055e-3 a 3,529e-05). Tercero, un motor de expertos frios en AVX2/AVX-512 con guarda de rango que rechaza entradas mayores que 128 y verificacion algebraica de Freivalds sobre `GF(2^61 - 1)`, que detecto 64/64 fallos inyectados. Los kernels CUDA `sm_86` compilan con 48 registros o menos y 0 B de stack y spill.

## Capacidades

- Generacion de texto en ingles con razonamiento multi-paso mediante el nucleo recurrente (`K` iteraciones configurables).
- Recuperacion en contexto largo: 100,00% (40/40) en Passkey Needle a longitudes de 1024 y 2048.
- Ejecucion hibrida CUDA + AVX-512, con parte del computo de expertos frios en CPU.
- Cache KV cuantizada con precision configurable (3 bits clave / 3 bits valor o 3 bits clave / 2 bits valor).
- Verificacion algebraica de integridad de productos matriciales (test de Freivalds) en el motor de expertos.
- Soporte de tool calling, function calling, modo thinking o vision: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a ingles segun el campo `language`.

## Casos de uso

- Investigacion sobre cuantizacion de cache KV: el modelo sirve como banco de pruebas reproducible para medir el impacto de 3,0625 bpw y 2,5625 bpw frente a FP32 KV en WikiText-2, GSM8K y Countdown, con deltas documentados (+0,0124, +0,0258 y +0,0009 nats).
- Experimentos de contexto largo en hardware de consumo: con 32.768 tokens en 6,122 GiB de VRAM estatica y 0 B de asignacion dinamica durante decode, permite estudiar recuperacion de agujas (needle) en una RTX 3080 Laptop de 8 GiB.
- Validacion de ejecucion hibrida GPU+CPU: el motor AVX-512/AVX2 de expertos frios es util para medir el equilibrio de reparto de expertos entre una GPU sm_86 y un Intel Core i9-11900H.
- Pruebas de robustez numerica: la combinacion de split-KV en FP64 y `W_o` en tres piezas BF16 sirve para estudiar propagacion de error en atencion con lotes pequenos (`B=2`).
- Auditoria de integridad de kernels: el test de Freivalds sobre `GF(2^61 - 1)` y la guarda de rango superior a 128 permiten validar pipelines de inferencia frente a fallos silenciosos.
- Docencia y prototipado de MoE recurrente: el bucle de 12 capas con `K=3` es un caso concreto para explicar el intercambio entre profundidad efectiva, parametros activos y latencia.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Passkey Needle (`L = 1024/2048`) | 100,00% (40/40) |
| WikiText-2 vs KV FP32 | +0,0124 nats |
| GSM8K vs KV FP32 | +0,0258 nats (0,0058 por encima del objetivo de +0,02) |
| Countdown vs KV FP32 | +0,0009 nats |
| Throughput `B=1`, `K=3` | 36,47 tok/s (frente a 39,34 tok/s con KV FP32) |
| Throughput `B=16`, `K=3` | 134,07 tok/s (objetivo de portatil: 155 tok/s) |
| Reduccion de error a `B=2` con split-KV | 29,9x (1,055e-3 a 3,529e-05) |
| Deteccion de fallos inyectados (Freivalds) | 64/64 |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM: 6,122 GiB estaticos para un contexto de 32.768 tokens con la cache KV cuantizada; 0 B de asignacion dinamica durante decode.
- Pesos en disco: 11,239 GiB (12.067.738.528 B) en formato `.slqi`.
- GPU de referencia: NVIDIA RTX 3080 Laptop con 8 GiB, acompanada de un Intel Core i9-11900H.
- Compatibilidad CUDA: kernels compilados para `sm_86`; no se indica soporte para otras arquitecturas.
- CPU: requiere AVX2 o AVX-512 para el motor de expertos frios.
- Cabe en GPU de consumo: si, en el hardware de referencia de 8 GiB.
- Opciones de despliegue: exclusivamente el motor `qing` (repositorio Moissanite-Labs/qing); no hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 36,47 tok/s a `B=1` y 134,07 tok/s a `B=16`, ambos con `K=3`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| Silqing-2.0 (esta ficha) | 26,39B totales / 5,35B activos (`K=3`) | 32.768 tokens | Apache 2.0 | `.slqi` + motor `qing` |
| `thinkingmachines/Inkling-2-Mini` (base) | 26,39B totales / 5,35B activos (`K=3`) | no disponible | Apache 2.0 | no disponible |
| `ahrazzle/Inkling-2-Mini-A16-BlockH4-CUDA-sm86-AVX512-v1-mlabs` | 26,39B totales / 5,35B activos (`K=3`) | no disponible | Apache 2.0 | `.slqi` (mismo archivo de 11,239 GiB) |

La diferencia frente a la v1 de la misma familia es la incorporacion del anillo KV rotado y cuantizado, la correccion split-KV y el endurecimiento del motor AVX-512/AVX2. No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor indica que el modelo no esta orientado a serving en produccion general, sino a investigacion sobre caches KV cuantizadas.
- Perdida de calidad medible con cache cuantizada: +0,0258 nats en GSM8K, por encima del objetivo declarado de +0,02.
- El throughput a `B=1` con cache cuantizada (36,47 tok/s) es inferior al de KV en FP32 (39,34 tok/s); la ventaja es de memoria, no de velocidad.
- Dependencia obligatoria del motor `qing` y del formato propietario `.slqi`, sin soporte de ecosistemas estandar (GGUF, safetensors, vLLM).
- Kernels limitados a `sm_86`; el motor de expertos frios exige AVX2 o AVX-512.
- Soporte linguistico restringido a ingles.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de seguridad, sesgo ni tasas de alucinacion.
- La licencia Apache 2.0 se hereda del modelo base; conviene revisar el archivo LICENSE enlazado en el repositorio base antes de uso comercial.
- No hay informacion sobre datos de entrenamiento, composicion del dataset ni procesos de alineacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/Silqing-2.0
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Release v1 relacionada: https://huggingface.co/ahrazzle/Inkling-2-Mini-A16-BlockH4-KVQuant-HadamardRot-CUDA-sm86-v2-mlabs
- Coleccion "Best in Class (Custom Stack)": https://huggingface.co/collections/ahrazzle/best-in-class-custom-stack-6b09fd348ec8b911eb469008
- Motor de inferencia `qing`: https://github.com/Moissanite-Labs/qing
- Licencia: https://huggingface.co/thinkingmachines/Inkling-2-Mini/blob/main/LICENSE
