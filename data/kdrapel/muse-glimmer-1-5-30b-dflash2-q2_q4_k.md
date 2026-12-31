# kdrapel/Muse-Glimmer-1.5-30B-DFlash2-Q2_Q4_K

## Resumen

`kdrapel/Muse-Glimmer-1.5-30B-DFlash2-Q2_Q4_K` es una cuantizacion GGUF de precision mixta (`Q2_K`/`Q4_K`) del modelo borrador especulativo DFlash2 de Muse-Glimmer-1.5-30B. No se trata de un modelo generativo autonomo: es un draft model que se ejecuta junto al modelo objetivo para acelerar la decodificacion mediante speculation decoding. Lo publica el usuario kdrapel a partir de `meta-models/Muse-Glimmer-1.5-30B`, con licencia Apache 2.0.

La ficha tecnica del autor indica una arquitectura `dflash` de 5 bloques que extraen estados ocultos de las capas 2, 14, 26, 38 y 50 del modelo objetivo, con dimension de embedding 6656, dimension FFN 19968 y atencion de 32 cabezas Q y 8 KV (head_dim 128, ventana deslizante de 2048). La cuantizacion reduce el peso del borrador de 1488,24 MiB (`Q4_0`) a 1042,64 MiB (3,1550 BPW), un ahorro de 445,6 MiB (-29,9%) sin matriz de importancia (imatrix).

Su relevancia es practica: permite ejecutar decodificacion especulativa en GPUs de 16 GiB que de otro modo no tendrian margen de VRAM para un borrador de precision uniforme `Q4_0`, manteniendo una tasa de aceptacion media similar (2,50-2,56 tokens aceptados por borrador) y una velocidad de decodificacion de 37,68-45,50 tokens por segundo segun profundidad de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `dflash` (modelo borrador especulativo; 5 bloques, capas objetivo [2, 14, 26, 38, 50]) |
| Parametros totales | 2.772.159.744 (metadatos del Hub; no corresponde al modelo objetivo de 30B) |
| Parametros activos | no disponible (no es MoE; modelo borrador denso) |
| Longitud de contexto | no disponible como limite propio; depende del modelo objetivo (en pruebas: ctx = 16384, con ventana deslizante SWA de 2048 en el borrador) |
| Tipos de cuantizacion | GGUF de precision mixta: `Q2_K` en FFN (gate/up/down), `Q4_K` en atencion, `fc`, convoluciones y selector, `F32` en normas y `conv_base` |
| Idiomas soportados | no disponible (heredados del modelo objetivo, no especificados) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 1,1 GB) |

## Arquitectura y entrenamiento

El borrador DFlash2 emplea una arquitectura `dflash` con 5 bloques que proyectan estados ocultos tomados de las capas 2, 14, 26, 38 y 50 del modelo objetivo mediante una proyeccion `fc` (target-to-draft). Cada bloque incorpora atencion con 32 cabezas Q y 8 KV, head_dim 128 y ventana deslizante de 2048, ademas de convoluciones agrupadas dinamicas (`attn_conv_proj`, `ffn_conv_proj`). El selector de borrador usa `block_size = 16`, `selector_rank = 256` y `top_k = 16`, con pesos `selector_hidden`, `selector_predecessor` y `selector_successor` que predicen la continuidad de los tokens propuestos.

El modelo no comparte `token_embd` ni `output.weight` con el objetivo, de modo que el 71,9% de su tamano reside en los 15 tensores FFN densos. Por ese motivo la receta de cuantizacion comprime solo las matrices FFN a `Q2_K` (41,59 MiB por tensor cuantizado) y conserva atencion, `fc`, convoluciones y selector en `Q4_K`, y normas y `conv_base` en `F32`. La cuantizacion se ejecuto con `llama-quantize --allow-requantize` mediante reglas `--tensor-type`, sin imatrix, y completo en 25,8 segundos en CPU.

## Capacidades

- No genera texto de forma autonoma: es un modelo borrador para decodificacion especulativa (`--spec-type draft-dflash`).
- Propone hasta 7 tokens por paso de borrador (`--spec-draft-n-max 7`) que el modelo objetivo verifica en paralelo.
- Aceptacion medida por posicion 1-7: 0,657, 0,358, 0,205, 0,119, 0,082, 0,049 y 0,032, con longitud media aceptada de 2,50 tokens.
- Requiere un binario de `llama.cpp`/`llama-server` con soporte de decodificacion especulativa DFlash.
- Capacidades de codigo, razonamiento, vision, tool calling o multilingues: no disponibles en la informacion proporcionada, ya que dependen del modelo objetivo `Muse-Glimmer-1.5-30B` y no se documentan aqui.

## Casos de uso

- Despliegue de Muse-Glimmer-1.5-30B en GPUs de 16 GiB con contexto largo: el borrador consume 1042,64 MiB frente a 1488,24 MiB de `Q4_0`, liberando 445,6 MiB para pesos del objetivo o KV cache.
- Servidor de chat local con `llama-server`: activar `--spec-type draft-dflash` junto a un objetivo cuantizado tipo `GSQ-RCO` o `Ora-3.1bpw` para aumentar el throughput de decodificacion de 37,68 a 45,50 t/s al pasar de contexto de 1k a 4k.
- Evaluacion de tecnicas de speculation decoding: el bajo coste de la cuantizacion (25,8 s en CPU) permite generar borradores alternativos y comparar tasas de aceptacion en investigacion.
- Inferencia en entornos con ROCm: escenario validado en AMD Radeon RX 9060 XT (`gfx1200`, ROCm 7.14), util para pipelines sin NVIDIA.
- Prototipado rapido en un portatil o estacion con GPU consumer: el borrador cabe comodamente en 1 GB de VRAM adicional, lo que reduce la barrera para probar uso especulativo con modelos de 30B.
- Generacion interactiva con baja latencia percibida: con 2,50 tokens aceptados de media y 12,02 ms por llamada de borrador, se obtiene mas de un token por verificacion sin penalizar materialmente el prellenado (660-751 t/s).

## Benchmarks y rendimiento

Mediciones del autor en AMD Radeon RX 9060 XT (16 GiB, ROCm 7.14), `llama-server`, objetivo `Muse-Glimmer-1.5-30B-Ora-3.1bpw.gguf`, ctx = 16384:

| Borrador | VRAM | Profundidad | Prefill (t/s) | Decode (t/s) | Borrador (ms) | Verificacion (ms) | Long. media |
|---|---:|---|---:|---:|---:|---:|---:|
| `Q4_0` | 1488,24 MiB | 1k | 660,3 | 39,21 | 8,81 | 59,43 | 2,67 |
| `mixed-Q2_K` | 1042,64 MiB | 1k | 663,2 | 37,68 | 9,61 | 58,54 | 2,56 |
| `mixed-Q2_K` | 1042,64 MiB | 4k | 751,3 | 45,50 | 9,83 | 60,80 | 3,21 |

Sesion real (5.341 tokens, 1.602 llamadas de borrador, `truncated = 0`, objetivo `GSQ-RCO`): longitud media aceptada de 2,50 (2.404 de 11.214 tokens aceptados, 1.052 de 1.602 borradores aceptados), tiempo medio de borrador de 12,02 ms por llamada (19.258,1 ms totales).

No se han publicado resultados de benchmarks de conocimiento (MMLU, HumanEval, GSM8K) en la informacion disponible, y no aplicarian a un modelo borrador.

## Requisitos de hardware

- VRAM del borrador: 1042,64 MiB con `mixed-Q2_K` (3,1550 BPW) frente a 1488,24 MiB con `Q4_0`; el BF16 de origen ocupa 5288,14 MiB.
- VRAM total: la del modelo objetivo (un 30B cuantizado a ~3 bits) mas ~1 GB del borrador; el autor valida el conjunto en una GPU de 16 GiB.
- Cabe en GPU consumer de 16 GiB (AMD RX 9060 XT, validada con ROCm 7.14); tambien seria viable en RTX 4090 (24 GiB) y GPUs profesionales (A100, H100), si bien no hay mediciones publicadas para estas.
- Despliegue: `llama.cpp` / `llama-server` con `--spec-type draft-dflash`, `--spec-draft-n-max 7`, `--spec-draft-n-ubatch 32` y `-fa on`; no es compatible con vLLM, TGI u Ollama tal como se documenta.
- Rendimiento observado: prefill de 660,3-751,3 t/s, decodificacion de 37,68-45,50 t/s, con coste de borrador de 8,81-12,02 ms y verificacion de ~58,5-60,8 ms; latencia de borrador ligeramente mayor que `Q4_0` (0,8-3,4 ms por llamada).

## Comparativa con modelos similares

| Modelo | Tipo | Tamano / VRAM | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `mixed-Q2_K` (este) | Borrador DFlash2 GGUF | 1042,64 MiB (3,1550 BPW) | Depende del objetivo | 45,50 t/s @4k; long. media 3,21 | Apache 2.0 | HF |
| `Q4_0` de referencia | Borrador DFlash2 GGUF | 1488,24 MiB | Depende del objetivo | 39,21 t/s @1k; long. media 2,67 | Apache 2.0 | Referencia del autor |
| `BF16` de origen | Borrador DFlash2 GGUF | 5288,14 MiB (16,0020 BPW) | Depende del objetivo | No disponible | Apache 2.0 | Referencia del autor |
| Otros borradores (borrador generico, MTP, Eagle) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es ejecutable de forma independiente: debe cargarse con `-md` junto a `Muse-Glimmer-1.5-30B`; sin el objetivo no produce salida.
- La cuantizacion a `Q2_K` en FFN reduce la tasa de aceptacion en contexto corto (long. media 2,56 frente a 2,67 en `Q4_0`) y aumenta la latencia del borrador en 0,8-3,4 ms por llamada.
- Dependencia fuerte del modelo objetivo y del binario: los pesos asumen las capas objetivo 2, 14, 26, 38 y 50, por lo que no son compatibles con otras arquitecturas ni versiones de `llama.cpp` sin soporte `draft-dflash`.
- Los datos de rendimiento provienen de una unica GPU (RX 9060 XT, ROCm 7.14) y de un objetivo cuantizado concreto; el comportamiento puede variar con otras GPUs, backends CUDA o modelos objetivo distintos.
- El numero de parametros del Hub (2.772.159.744) corresponde al borrador cuantizado, no al modelo base de 30B, y no debe interpretarse como tamano del modelo principal.
- Idiomas y posibles sesgos no estan documentados; dependen del modelo objetivo.
- Licencia Apache 2.0 permitida para uso comercial, pero sin garantias por parte del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kdrapel/Muse-Glimmer-1.5-30B-DFlash2-Q2_Q4_K
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la busqueda web proporcionada.
