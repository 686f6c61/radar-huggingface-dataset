# ahrazzle/Silqing-2.0

## Resumen

Silqing 2.0 (publicado en Hugging Face como `ahrazzle/SilInkling-2.0`) es una release de inferencia «bare-metal» para el modelo base `thinkingmachines/Inkling-2-Mini`, un transformer de mezcla de expertos (MoE) de 26,39 mil millones de parametros totales y 5,35 mil millones activos por token con profundidad de bucle por defecto `K=3`. Lo desarrolla Moissanite Labs / Foundation-0 bajo el usuario `ahrazzle`, y su objetivo concreto es reducir la cache de atencion (KV) para que contextos largos quepan en una GPU de portatil de 8 GiB.

La aportacion principal es una cache KV cuantizada y rotada mediante la transformada `H_8 x Had.16.3`, con niveles Lloyd-Max calibrados solo sobre validacion de WikiText-2, que ocupa 3,0625 bits por valor (5,2245 veces menos que BF16) o 2,5625 bits en modo compacto (6,2439 veces menos). Reutiliza sin reempaquetar el archivo de pesos `.slqi` de 11,239 GiB de SilInkling 1.0 y requiere el motor companion `silqing`, con kernels CUDA `sm_86` sin spill y rutas `AVX-512`/`AVX2` para expertos en frio.

Es relevante ahora porque demuestra que un MoE de 26B puede servir 32.768 tokens de contexto en 6,122 GiB de VRAM estatica con 0 B de asignacion dinamica durante la decodificacion, a costa de una degradacion medible pero acotada en calidad (entre +0,0009 y +0,0258 nats segun tarea). No es un modelo para serving general en produccion, sino una pieza de investigacion sobre caches KV cuantizadas y ejecucion hibrida CUDA + AVX-512.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con nucleo recurrente de 12 capas (`L6..17`) sobre 24 capas fisicas; 128 expertos enrutados por capa, top-8; `head_dim = 128` |
| Parametros totales | 26,39 mil millones (26,07B de texto) |
| Parametros activos | 5,35 mil millones con `K=3` |
| Longitud de contexto | 32.768 tokens (verificado en 6,122 GiB de VRAM estatica) |
| Tipos de cuantizacion | Cache KV rotada y cuantizada: `3bK/3bV` a 3,0625 bpw (5,2245x vs BF16) y `3bK/2bV` a 2,5625 bpw (6,2439x vs BF16); niveles Lloyd-Max calibrados en validacion de WikiText-2 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 (heredada de `thinkingmachines/Inkling-2-Mini`) |
| Formato de pesos | Archivo `.slqi` de 12.067.738.528 B (11,239 GiB), sin reempaquetado; libreria `custom-cuda` |

## Arquitectura y entrenamiento

El modelo base es un MoE con 24 capas fisicas y un nucleo recurrente de 12 capas (`L6..17`) que se ejecuta en bucle; la profundidad de bucle `K=3` es la configuracion por defecto y determina los 5,35B de parametros activos. Cada capa dispone de 128 expertos enrutados con top-8, `head_dim = 128` y `use_value_norm_no_gamma = true`, sin tensores `k_bias` de texto. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica de esta release esta en la inferencia, no en el entrenamiento. Antes de comprimir, cada vector de clave y valor de 128 dimensiones se rota con una transformada ortogonal exactamente invertible (`H_8 x Had.16.3`) para concentrar sus entradas en un rango predecible, y despues se redondea a 8 o 4 niveles Lloyd-Max no uniformes. Se anade una «cura de paridad split-KV»: la proyeccion de salida `W_o` se calcula como tres piezas BF16 (alta, media, baja) sumadas en FP32, y los resultados parciales de atencion de distintas teselas se fusionan en FP64, lo que reduce el error en `B=2` un factor de 29,9 (de 1,055e-3 a 3,529e-05). Los kernels CUDA `sm_86` compilan con 48 registros o menos y 0 B de pila y spill. El motor `AVX2`/`AVX-512` para expertos en frio incorpora una guarda de rango que rechaza entradas mayores que 128 y una comprobacion algebraica exacta (test de Freivalds sobre el cuerpo primo GF(2^61 - 1)) que detecto 64 de 64 fallos inyectados.

## Capacidades

- Generacion de texto en ingles con un modelo MoE de 26,39B totales y 5,35B activos.
- Razonamiento en bucle recurrente con profundidad configurable (`K=3` por defecto), lo que permite intercambiar computo por calidad.
- Recuperacion en contexto largo: 100,00% (40/40) en Passkey Needle con `L = 1024/2048` usando la cache KV cuantizada.
- Cache KV cuantizada a 3,0625 o 2,5625 bits por valor, con rotacion Hadamard y niveles Lloyd-Max.
- Ejecucion hibrida CUDA `sm_86` (GPU) mas `AVX-512`/`AVX2` (CPU) para expertos en frio.
- Verificacion de integridad de productos matriciales mediante test de Freivalds sobre GF(2^61 - 1).
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito con etiquetas think en la informacion disponible.

## Casos de uso

- Investigacion sobre caches KV cuantizadas: el modelo sirve como banco de pruebas reproducible para medir el impacto de la rotacion Hadamard y los niveles Lloyd-Max en la calidad de atencion, comparando `3bK/3bV` frente a `3bK/2bV` y frente a FP32.
- Recuperacion de aguja en pajar (passkey retrieval) a 32.768 tokens: con 100,00% de acierto en 40/40 pruebas y 6,122 GiB de VRAM estatica, es adecuado para validar pipelines de contexto largo en una unica GPU de portatil.
- Evaluacion de ejecucion hibrida GPU + CPU: los expertos en frio se ejecutan en rutas `AVX-512`/`AVX2` con guarda de rango y verificacion Freivalds, lo que permite estudiar el reparto de carga entre una RTX 3080 Laptop de 8 GiB y un Intel Core i9-11900H.
- Desarrollo de kernels CUDA de bajo registro: los puntos de entrada compilan con 48 registros o menos y 0 B de spill, por lo que el proyecto sirve de referencia para escribir decodificacion MoE sin spill en `sm_86`.
- Analisis de degradacion de calidad por cuantizacion: las cifras publicadas (+0,0124 nats en WikiText-2, +0,0258 en GSM8K, +0,0009 en Countdown) permiten construir estudios comparativos de tolerancia a la cuantizacion por tipo de tarea.
- Pruebas de batching y throughput en hardware modesto: con 36,47 tok/s a `B=1` y 134,07 tok/s a `B=16` en `K=3`, es util para caracterizar el escalado de un MoE de 26B en una GPU consumer.
- Verificacion de integridad en inferencia critica: el test de Freivalds sobre GF(2^61 - 1) detecta fallos inyectados (64/64), aplicable a entornos donde se quiera auditar la correccion de las multiplicaciones matriciales.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Passkey Needle (`L = 1024/2048`) | 100,00% (40/40) |
| WikiText-2 vs KV en FP32 | +0,0124 nats |
| GSM8K vs KV en FP32 | +0,0258 nats (0,0058 por encima del objetivo de +0,02) |
| Countdown vs KV en FP32 | +0,0009 nats |
| Error en `B=2` tras cura split-KV | 3,529e-05 (reduccion de 29,9x desde 1,055e-3) |
| Throughput `B=1`, `K=3` | 36,47 tok/s (frente a 39,34 tok/s con KV en FP32) |
| Throughput `B=16`, `K=3` | 134,07 tok/s (objetivo de portatil: 155 tok/s) |
| VRAM estatica a `T = 32.768` | 6,122 GiB |
| Asignacion dinamica en decodificacion | 0 B en 1.000 pasos |
| Fallos inyectados detectados por Freivalds | 64/64 |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 6,122 GiB estaticos para `T = 32.768` con `K=3`, mas el archivo de pesos `.slqi` de 11,239 GiB en disco; el modelo se probo en una NVIDIA RTX 3080 Laptop de 8 GiB.
- GPU recomendadas: el entorno de referencia es RTX 3080 Laptop (8 GiB); los kernels estan compilados para `sm_86`, por lo que se requiere una GPU Ampere o compatible con ese nivel de arquitectura.
- Cabe en GPU consumer: si, en RTX 3080 Laptop de 8 GiB con la cache KV cuantizada; no hay datos para otras GPU consumer.
- CPU complementaria: Intel Core i9-11900H con `AVX-512`/`AVX2` para los expertos en frio.
- Opciones de despliegue: motor `silqing` (repositorio GitHub de Moissanite Labs) con libreria `custom-cuda`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 36,47 tok/s a `B=1` y 134,07 tok/s a `B=16` con `K=3`; con KV en FP32 el `B=1` sube a 39,34 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Silqing 2.0 (`ahrazzle/SilInkling-2.0`) | 26,39B totales / 5,35B activos (`K=3`) | 32.768 tokens | Passkey 100% (40/40); 36,47 tok/s a `B=1`; 6,122 GiB de VRAM | Apache 2.0 | Hugging Face, requiere motor `silqing` |
| SilInkling 1.0 (`ahrazzle/SilInkling-1.0`) | 26,39B totales / 5,35B activos | No disponible | Pesos identicos (11,239 GiB); sin cache KV rotada | Apache 2.0 | Hugging Face |
| Inkling-2-Mini (`thinkingmachines/Inkling-2-Mini`) | 26,39B totales / 5,35B activos | No disponible | Modelo base upstream, sin cuantizacion de KV | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- La cuantizacion de la cache KV degrada la calidad: GSM8K pierde +0,0258 nats, 0,0058 por encima del objetivo declarado de +0,02 nats.
- El throughput con `K=3` es inferior al de FP32 en `B=1` (36,47 frente a 39,34 tok/s), y a `B=16` se queda en 134,07 tok/s frente al objetivo de 155 tok/s.
- Solo soporta ingles (`en`); no hay soporte multilingue documentado.
- Requiere el motor companion `silqing` y kernels compilados para `sm_86`; no es un modelo desplegable con las herramientas habituales (vLLM, llama.cpp, Ollama, TGI).
- El autor lo declara explicitamente no apto para serving general en produccion, sino para investigacion y pruebas de caches KV cuantizadas.
- La licencia Apache 2.0 se hereda de `thinkingmachines/Inkling-2-Mini`; conviene revisar el archivo LICENSE del modelo base para obligaciones de atribucion.
- No se han publicado datos sobre sesgos, tasas de alucinacion ni comportamiento fuera del ingles.
- Los niveles Lloyd-Max se calibraron solo con validacion de WikiText-2, por lo que su generalizacion a dominios muy distintos no esta verificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/Silqing-2.0
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia del modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/blob/main/LICENSE
- Release anterior SilInkling 1.0: https://huggingface.co/ahrazzle/SilInkling-1.0
- Coleccion «Best in Class (Custom Stack)»: https://huggingface.co/collections/ahrazzle/best-in-class-custom-stack-6b09fd348ec8b911eb469008
- Motor de inferencia `silqing` en GitHub: https://github.com/Moissanite-Labs/silqing
