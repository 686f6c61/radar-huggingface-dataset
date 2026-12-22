# ahrazzle/SilInkling-2.0

## Resumen

SilInkling-2.0 (publicado como `ahrazzle/SilInkling-2.0`, y descrito en su model card como Moissanite Inkling 2.0) es una release de inferencia bare-metal sobre el modelo base `thinkingmachines/Inkling-2-Mini`, un transformer de mezcla de expertos (MoE) de 26,39 mil millones de parametros totales y 5,35 mil millones activos por token con profundidad de bucle `K=3`. Lo desarrolla el autor `ahrazzle` bajo la marca Moissanite Labs / Foundation-0, y su objetivo no es servir produccion general sino demostrar una cache KV cuantizada y rotada que permite mantener contextos largos en una GPU de portatil de 8 GiB.

La innovacion principal es una cache KV rotada mediante una transformada ortogonal `H_8 x Had.16.3` y cuantizada con niveles Lloyd-Max calibrados solo sobre validacion de WikiText-2, lo que reduce el estado de atencion a 3,0625 bits por valor (5,2245x menos que BF16) o 2,5625 bits (6,2439x). El archivo de pesos `.slqi` de 11,239 GiB se reutiliza sin reempaquetado desde la release anterior, y el modelo requiere el motor companion `qing` junto con kernels CUDA `sm_86` y rutas `AVX-512`/`AVX2`.

Es relevante ahora porque documenta de forma honesta el compromiso entre ahorro de memoria y calidad: la recuperacion en contexto largo es perfecta (40/40 en Passkey Needle), mientras que la perplejidad en WikiText-2 empeora solo 0,0124 nats y GSM8K 0,0258 nats. Es un artefacto de investigacion para quien quiera evaluar caches KV cuantizadas y ejecucion hibrida CUDA + AVX-512, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle recurrente: 24 capas fisicas, nucleo recurrente de 12 capas (`L6..17`), 128 expertos enrutados por capa con top-8, `head_dim = 128`, `use_value_norm_no_gamma = true` |
| Parametros totales | 26,39 mil millones (26,07 mil millones en la parte de texto) |
| Parametros activos | 5,35 mil millones por token con profundidad de bucle `K=3` |
| Longitud de contexto | 32.768 tokens (verificado con 6,122 GiB de VRAM estatica en el hardware de referencia) |
| Tipos de cuantizacion | Pesos en archivo `.slqi` de 11,239 GiB; cache KV cuantizada a 3,0625 bpw (`3bK/3bV`) o 2,5625 bpw (`3bK/2bV`) con niveles Lloyd-Max |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 (heredada de `thinkingmachines/Inkling-2-Mini`) |
| Formato de pesos | `.slqi` (archivo propietario del motor `qing`), sin reempaquetado desde la release v1 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 24 capas fisicas, de las cuales un nucleo de 12 capas (`L6..17`) se ejecuta en bucle recurrente con profundidad configurable `K` (por defecto `K=3`). Cada capa dispone de 128 expertos enrutados con seleccion top-8, `head_dim = 128`, normalizacion de valor sin gamma y ningun tensor `k_bias` en la parte de texto. Esta combinacion de bucle recurrente y MoE es la que permite declarar 26,39B parametros totales con solo 5,35B activos por token.

Esta release no entrena el modelo: hereda los pesos exactos de `thinkingmachines/Inkling-2-Mini` y el `config.json` upstream, y anade un stack de inferencia propio. Las innovaciones tecnicas documentadas son: (1) una cache KV rotada con transformada ortogonal invertible `H_8 x Had.16.3` aplicada a vectores de clave y valor de 128 dimensiones antes de cuantizar; (2) niveles Lloyd-Max no uniformes calibrados exclusivamente sobre validacion de WikiText-2; (3) una correccion de paridad split-KV que calcula la proyeccion de salida `W_o` como tres piezas BF16 (alta, media, baja) sumadas en FP32 y fusiona resultados parciales de atencion en FP64, reduciendo el error a `B=2` en 29,9x (de 1,055e-3 a 3,529e-05); (4) un motor de expertos frios AVX2/AVX-512 con guarda de rango que rechaza entradas mayores que 128 y verificacion algebraica de Freivalds sobre el cuerpo primo `GF(2^61 - 1)`, que detecto 64/64 fallos inyectados; y (5) kernels `sm_86` compilados con `<= 48` registros y 0 bytes de pila y spill. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en ingles con arquitectura MoE y bucle recurrente configurable (`K`).
- Razonamiento de multiples pasos mediante la profundidad de bucle del nucleo recurrente `L6..17`.
- Recuperacion en contexto largo: 100,00% (40/40) en Passkey Needle con `L = 1024/2048` usando la cache KV cuantizada.
- Ejecucion hibrida CUDA (`sm_86`) + CPU `AVX-512`/`AVX2` para expertos frios, con guarda de rango y verificacion algebraica de integridad.
- Decodificacion por lotes: metricas documentadas a `B=1` (36,47 tok/s) y `B=16` (134,07 tok/s) con `K=3`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso autonomo: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales: cache KV cuantizada con rotacion Hadamard y niveles Lloyd-Max, correccion de paridad split-KV en FP64, y modo compacto `3bK/2bV` de 2,5625 bpw.

## Casos de uso

- Investigacion de caches KV cuantizadas: el modelo sirve como banco de pruebas reproducible para medir el impacto de la rotacion Hadamard y los niveles Lloyd-Max en perplejidad (WikiText-2 +0,0124 nats) y en tareas de razonamiento (GSM8K +0,0258 nats) frente a una cache FP32.
- Evaluacion de recuperacion en contexto largo: con 32.768 tokens de ventana y 6,122 GiB de VRAM estatica, permite ejecutar pruebas Passkey Needle y tareas de retrieval a longitud completa en una GPU de portatil de 8 GiB, algo inviable con una cache BF16 sin cuantizar.
- Desarrollo de motores de inferencia hibridos CUDA + AVX-512: el stack de kernels `sm_86` con cero spill y las rutas AVX-512 para expertos frios son un caso de estudio para ingenieros que implementen offload de expertos a CPU.
- Validacion de tecnicas de correccion numerica: la correccion split-KV en FP64 y la verificacion de Freivalds sobre `GF(2^61 - 1)` permiten reproducir experimentos de tolerancia a fallos y de error numerico en produccion de bajo nivel.
- Pruebas de cuantizacion de pesos y cache en entornos de recursos limitados: el archivo `.slqi` de 11,239 GiB y la cache de 2,5625 bpw permiten estudiar el compromiso memoria-calidad en hardware consumer (RTX 3080 Laptop de 8 GiB).
- Benchmarking de throughput por lotes: las metricas a `B=1` y `B=16` con `K=3` sirven para comparar estrategias de batching y profundidad de bucle en modelos MoE recurrentes.
- Docencia y experimentacion con arquitecturas MoE recurrentes: la combinacion de 128 expertos top-8 con un nucleo de 12 capas en bucle es un ejemplo practico para estudiar el efecto de `K` en calidad y latencia.

## Benchmarks y rendimiento

| Metrica | Resultado | Referencia / nota |
|---|---|---|
| Passkey Needle (`L = 1024/2048`) | 100,00% (40/40) | Cache KV cuantizada |
| WikiText-2 vs KV FP32 | +0,0124 nats | Perdida de calidad |
| GSM8K vs KV FP32 | +0,0258 nats | 0,0058 por encima del objetivo de +0,02 |
| Countdown vs KV FP32 | +0,0009 nats | Perdida de calidad |
| Throughput `B=1`, `K=3` | 36,47 tok/s | Por debajo de 39,34 tok/s con KV FP32 |
| Throughput `B=16`, `K=3` | 134,07 tok/s | Por debajo del objetivo de 155 tok/s en portatil |
| Error a `B=2` con correccion split-KV | 3,529e-05 | Reduccion de 29,9x frente a 1,055e-3 |
| Deteccion de fallos inyectados | 64/64 | Verificacion de Freivalds sobre `GF(2^61 - 1)` |
| VRAM estatica a `T = 32.768` | 6,122 GiB | 0 B de asignacion dinamica durante decodificacion |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K en porcentaje de acierto) en la informacion disponible; las cifras anteriores son deltas de perplejidad y metricas de sistema, no puntuaciones de tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: 6,122 GiB estaticos a `T = 32.768` con la cache KV cuantizada (3,0625 bpw por defecto); el archivo de pesos ocupa 11,239 GiB en disco, por lo que el modelo completo no cabe en una GPU de 8 GiB y requiere el esquema de offload de expertos frios a CPU.
- GPU recomendadas: NVIDIA RTX 3080 Laptop (8 GiB, `sm_86`) es el hardware de referencia documentado; cualquier GPU `sm_86` o superior con al menos 8 GiB puede ejecutar los kernels CUDA. No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en el hardware de referencia (RTX 3080 Laptop de 8 GiB) con el motor `qing` y offload de expertos a CPU.
- CPU: Intel Core i9-11900H con `AVX-512` (se documentan tambien rutas `AVX2`).
- Opciones de despliegue: exclusivamente el motor companion `qing` (repositorio `Moissanite-Labs/qing`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y la libreria declarada es `custom-cuda`.
- Latencia y throughput: 36,47 tok/s a `B=1` y `K=3`; 134,07 tok/s a `B=16` y `K=3`; 0 B de asignacion dinamica durante decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cache KV | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SilInkling-2.0 (esta ficha) | 26,39B totales / 5,35B activos (`K=3`) | 32.768 tokens | Cuantizada 3,0625 bpw (5,2245x vs BF16) | Apache 2.0 | Hugging Face, requiere motor `qing` |
| `thinkingmachines/Inkling-2-Mini` (modelo base) | 26,39B totales / 5,35B activos | No disponible en la informacion proporcionada | No disponible | Apache 2.0 | Hugging Face |
| `ahrazzle/Inkling-2-Mini-A16-BlockH4-CUDA-sm86-AVX512-v1-mlabs` (release anterior) | 26,39B totales / 5,35B activos | No disponible en la informacion proporcionada | Sin cache KV rotada/cuantizada | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto, esquema de cache, licencia y disponibilidad.

## Limitaciones y advertencias

- Solo soporta ingles (`en`); no hay capacidades multilingues documentadas.
- La cache KV cuantizada degrada GSM8K en +0,0258 nats frente a FP32, 0,0058 por encima del objetivo de +0,02 fijado por el propio autor.
- El throughput con `K=3` es inferior al de una cache FP32: 36,47 tok/s frente a 39,34 tok/s a `B=1`, y 134,07 tok/s frente al objetivo de 155 tok/s a `B=16`.
- El modelo esta orientado explicitamente a investigacion y pruebas de caches KV cuantizadas, no a servir en produccion general, segun la propia model card.
- Requiere el motor companion `qing` y kernels CUDA `sm_86`; no es compatible con stacks estandar como vLLM, llama.cpp, Ollama o TGI.
- El formato de pesos `.slqi` es propietario y no se documenta conversion a safetensors o GGUF.
- El archivo de pesos de 11,239 GiB no cabe integro en una GPU de 8 GiB; la ejecucion depende del offload de expertos frios a CPU con AVX-512/AVX2.
- Riesgo de alucinacion y sesgos conocidos: no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 heredada del modelo base, con enlace a la licencia upstream; no se documentan restricciones adicionales para uso comercial.
- La calibracion de los niveles Lloyd-Max se hizo solo sobre validacion de WikiText-2, lo que puede introducir sesgo hacia ese dominio.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/ahrazzle/SilInkling-2.0
- Release anterior referenciada: https://huggingface.co/ahrazzle/Inkling-2-Mini-A16-BlockH4-KVQuant-HadamardRot-CUDA-sm86-v2-mlabs
- Coleccion "Best in Class (Custom Stack)": https://huggingface.co/collections/ahrazzle/best-in-class-custom-stack-6b09fd348ec8b911eb469008
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia: https://huggingface.co/thinkingmachines/Inkling-2-Mini/blob/main/LICENSE
- Motor de inferencia `qing`: https://github.com/Moissanite-Labs/qing
