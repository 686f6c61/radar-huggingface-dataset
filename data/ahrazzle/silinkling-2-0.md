# ahrazzle/SilInkling-2.0

## Resumen

SilInkling 2.0 es una release de inferencia "bare-metal" para el modelo base `thinkingmachines/Inkling-2-Mini`, un modelo de lenguaje MoE de 26,39 mil millones de parametros totales y 5,35 mil millones activos por token con profundidad de bucle por defecto `K=3`. Lo desarrolla ahrazzle (Moissanite Labs / Foundation-0) y su proposito no es entrenar un modelo nuevo, sino comprimir la cache de atencion (KV) para que contextos largos quepan en una GPU de portatil.

La aportacion principal es una cache KV rotada y cuantizada construida con una transformada `H_8 x Had.16.3`, que almacena los estados de atencion a 3,0625 bits por valor (5,2245x menos que BF16) o 2,5625 bits (6,2439x). Reutiliza sin reempaquetar el archivo de pesos `.slqi` de 11,239 GiB de SilInkling 1.0 y requiere el motor complementario `silqing`. El hardware de referencia es una NVIDIA RTX 3080 Laptop de 8 GiB con un Intel Core i9-11900H, donde un contexto de 32.768 tokens ocupa 6,122 GiB de VRAM estatica con 0 B de asignacion dinamica durante la decodificacion.

Es relevante ahora porque demuestra una via practica para ejecutar un MoE de 26B con contexto de 32K en hardware de consumo, a costa de una degradacion medible y documentada de calidad y throughput. Esta dirigido a investigadores que prueban caches KV cuantizadas y ejecucion hibrida CUDA + AVX-512, no a serving de produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con nucleo recurrente de 12 capas (L6..17) sobre 24 capas fisicas; 128 expertos enrutados por capa, top-8; head_dim = 128 |
| Parametros totales | 26,39B (26,07B de texto) |
| Parametros activos | 5,35B por token con `K=3` |
| Longitud de contexto | 32.768 tokens (validado en 6,122 GiB de VRAM estatica) |
| Tipos de cuantizacion | Cache KV: `3bK/3bV` a 3,0625 bpw (5,2245x vs BF16) o `3bK/2bV` a 2,5625 bpw (6,2439x); niveles Lloyd-Max calibrados; pesos en archivo `.slqi` de 11,239 GiB |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 (heredada de `thinkingmachines/Inkling-2-Mini`) |
| Formato de pesos | `.slqi` (archivo propio del motor `silqing`), sin reempaquetado respecto a SilInkling 1.0 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 24 capas fisicas y un nucleo recurrente de 12 capas (L6..17), 128 expertos enrutados por capa con top-8, `head_dim = 128`, `use_value_norm_no_gamma = true` y 0 tensores `k_bias` de texto. SilInkling 2.0 no modifica los pesos: reutiliza bit a bit el archivo de 12.067.738.528 B (11,239 GiB) de SilInkling 1.0 con 0,0 s de reempaquetado y el `config.json` original.

Las innovaciones tecnicas de esta release son de inferencia, no de entrenamiento. Antes de comprimir la cache, cada vector de clave y valor de 128 dimensiones se rota mediante una transformada ortogonal exactamente invertible (`H_8 x Had.16.3`) para concentrar sus entradas en un rango predecible, y luego se redondea a 8 o 4 niveles Lloyd-Max calibrados exclusivamente con la validacion de WikiText-2, sin tocar los conjuntos de evaluacion. La proyeccion de salida `W_o` se calcula como tres piezas BF16 (alta, media, baja) sumadas en FP32, y los resultados parciales de atencion de distintos tiles se fusionan en FP64; en conjunto, esto reduce el error a `B=2` en 29,9x (de 1,055e-3 a 3,529e-05). El motor de expertos frios en AVX2/AVX-512 incorpora un guarda de rango que rechaza entradas mayores que 128 en lugar de dejar que una instruccion saturante envuelva en silencio, y una comprobacion algebraica exacta (test de Freivalds sobre el cuerpo primo `GF(2^61 - 1)`) que detecto 64/64 fallos inyectados. Los kernels `sm_86` compilan con 48 registros o menos y 0 B de pila y spill.

## Capacidades

- Generacion de texto en ingles con el modelo base Inkling-2-Mini.
- Razonamiento de multiples pasos mediante el nucleo recurrente de 12 capas con profundidad configurable (`K=3` por defecto).
- Recuperacion de contexto largo: 100,00% (40/40) en Passkey Needle con `L = 1024/2048` usando la cache KV cuantizada.
- Ejecucion hibrida CUDA `sm_86` (NVIDIA) + AVX-512/AVX2 (Intel), con expertos frios en CPU.
- Cache KV cuantizada con rotacion Hadamard y niveles Lloyd-Max, con dos modos de precision (`3bK/3bV` y `3bK/2bV`).
- Verificacion de integridad de productos matriciales mediante test de Freivalds sobre `GF(2^61 - 1)`.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision, audio ni modo thinking explicito.

## Casos de uso

- Investigacion en caches KV cuantizadas: el modelo permite comparar directamente `FP32` KV frente a `3bK/3bV` y `3bK/2bV` sobre las mismas tareas (WikiText-2, GSM8K, Countdown) con deltas de perplejidad medidos, lo que resulta adecuado para validar esquemas de cuantizacion de atencion.
- Evaluacion de recuperacion en contexto largo: con 32.768 tokens en 6,122 GiB de VRAM y 100% en Passkey Needle, sirve para probar pipelines de retrieval sobre documentos extensos en una unica GPU de portatil.
- Prototipado de inferencia hibrida GPU+CPU: la combinacion de kernels CUDA `sm_86` y motor AVX-512 para expertos frios es un banco de pruebas para arquitecturas de descarga parcial de MoE.
- Auditoria de robustez numerica: el test de Freivalds y la fusion en FP64 de resultados parciales permiten estudiar tolerancia a fallos en productos matriciales y errores de redondeo en atencion.
- Desarrollo de motores de inferencia personalizados: el contrato `.slqi` y el motor `silqing` sirven como referencia para implementar formatos de pesos sin reempaquetado y kernels con cero spill.
- Experimentos de calibracion de cuantizacion: los niveles Lloyd-Max ajustados solo con validacion de WikiText-2 ofrecen una metodologia reproducible para calibrar cuantizadores sin fuga de datos de evaluacion.
- No se recomienda su uso en serving de produccion general, segun la propia model card.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Passkey Needle (`L = 1024/2048`) | 100,00% (40/40) |
| WikiText-2 vs KV FP32 | +0,0124 nats |
| GSM8K vs KV FP32 | +0,0258 nats (0,0058 por encima del objetivo de +0,02) |
| Countdown vs KV FP32 | +0,0009 nats |
| Throughput `B=1`, `K=3` | 36,47 tok/s (frente a 39,34 tok/s con KV FP32) |
| Throughput `B=16`, `K=3` | 134,07 tok/s (objetivo de portatil: 155 tok/s) |
| VRAM estatica a `T = 32,768` | 6,122 GiB (0 B de asignacion dinamica en 1.000 pasos) |
| Error a `B=2` (split-KV) | 3,529e-05 (reduccion de 29,9x desde 1,055e-3) |
| Deteccion de fallos inyectados (Freivalds) | 64/64 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 6,122 GiB estaticos para `T = 32.768` con `K=3`; el archivo de pesos ocupa 11,239 GiB en disco y se carga desde el.
- Hardware de referencia validado: NVIDIA RTX 3080 Laptop GPU (8 GiB, `sm_86`) + Intel Core i9-11900H con AVX-512.
- Cabe en GPU de consumo: si, en el hardware de referencia de 8 GiB; los kernels estan compilados para `sm_86`.
- Despliegue: requiere el motor `silqing` (libreria `custom-cuda`), no vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible.
- Throughput: 36,47 tok/s a `B=1` y 134,07 tok/s a `B=16` con `K=3`.
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SilInkling 2.0 | 26,39B totales / 5,35B activos (`K=3`) | 32.768 | Apache 2.0 | Cache KV cuantizada `3bK/3bV` o `3bK/2bV`, motor `silqing` |
| SilInkling 1.0 (`ahrazzle/SilInkling-1.0`) | 26,39B totales / 5,35B activos | no disponible | Apache 2.0 (heredada) | Mismo archivo `.slqi` de 11,239 GiB; sin cache KV rotada |
| Inkling-2-Mini (`thinkingmachines/Inkling-2-Mini`) | 26,39B totales / 5,35B activos | no disponible | Apache 2.0 | Modelo base upstream; pesos y `config.json` originales |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de la cache KV degrada la calidad: +0,0258 nats en GSM8K, por encima del objetivo de +0,02 declarado por el autor.
- El throughput a `B=1` con `K=3` (36,47 tok/s) es inferior al de KV en FP32 (39,34 tok/s), y a `B=16` (134,07 tok/s) queda por debajo del objetivo de 155 tok/s.
- Solo soporta ingles; no hay soporte multilingue documentado.
- Depende de un motor propietario (`silqing`) y de un formato de pesos propio (`.slqi`), sin integracion con ecosistemas estandar de serving.
- Los kernels estan compilados para `sm_86` y AVX-512/AVX2, lo que restringe el hardware compatible.
- La model card la declara explicitamente no apta para serving de produccion general.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Licencia Apache 2.0 heredada del modelo base; se debe consultar el archivo LICENSE del repositorio upstream para condiciones exactas.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/SilInkling-2.0
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Version anterior: https://huggingface.co/ahrazzle/SilInkling-1.0
- Coleccion "Best in Class (Custom Stack)": https://huggingface.co/collections/ahrazzle/best-in-class-custom-stack-6b09fd348ec8b911eb469008
- Motor `silqing` (GitHub): https://github.com/Moissanite-Labs/silqing
- Licencia: https://huggingface.co/thinkingmachines/Inkling-2-Mini/blob/main/LICENSE
