# keptn/ripple-65b-preview-ktq

## Resumen

Ripple-65B-Preview KTQ-v1 es una cuantizacion del modelo denso `ricursiveAI/Ripple-65B-Preview` realizada por el usuario `keptn` mediante el esquema propietario KTQ-v1 (Knapsack Trellis Quant). El modelo base es un transformer denso de 65.000 millones de parametros con 80 capas y una atencion hibrida 4:1 entre ventanas deslizantes y globales sin codificacion posicional (NoPE), con una ventana de contexto nativa de 2 millones de tokens.

El objetivo de esta publicacion no es ofrecer un modelo nuevo, sino un empaquetado optimizado para hardware AMD RDNA 4 (RX 9070 de 16 GiB y Radeon AI PRO R9700 de 32 GiB) sobre el runtime Radiance. Cada fichero `.rad` incorpora ademas el drafter especulativo oficial DFlash2, que acelera la decodificacion entre 2,8x y 3,7x.

La relevancia actual reside en que demuestra que un modelo de 65B con contexto de 2M puede servirse en GPUs de consumo profesional AMD mediante cuantizacion agresiva (hasta 2,875 bits por peso) manteniendo una fidelidad cercana al BF16 (99,34 % de coincidencia top-1 en el nivel mas alto). El repositorio ocupa 368,8 GB e incluye seis niveles de cuantizacion con recetas y mediciones de KLD publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 80 capas, atencion hibrida 4:1 sliding/global NoPE |
| Parametros totales | 65.000 millones (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2.000.000 tokens nativos |
| Tipos de cuantizacion | KTQ-v1 en seis niveles: 2,875 / 3,125 / 4,125 / 4,5 / 5,0 / 6,0 bits por peso (bpw) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.rad` (Radiance), con drafter DFlash2 embebido |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura transformer densa con 80 capas. La innovacion estructural principal es una atencion hibrida en proporcion 4:1 entre ventanas deslizantes y atencion global, sin codificacion posicional explicita (NoPE), lo que permite extender el contexto hasta 2 millones de tokens. El identificador de clase es `RicursiveForCausalLM`.

La publicacion de `keptn` no entrena el modelo, sino que lo cuantiza. El esquema KTQ-v1 aplica una asignacion de bits por tallo basada en la informacion de Fisher bilateral pura (`H_out`), con una base K2.5-K6.0 y los componentes `H_out`, `post.swj` y `post.c9`. Cada contenedor `.rad` incluye el drafter especulativo de bloques DFlash2 (`ricursiveAI/Ripple-65B-Preview-DFlash2`, profundidad 15), que proporciona una aceleracion de decodificacion de entre 2,8x y 3,7x. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens ni las etapas de RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva con ventana de contexto nativa de 2 millones de tokens.
- Razonamiento de multiples pasos gracias a la ventana extendida y a la atencion hibrida.
- Decodificacion especulativa integrada mediante DFlash2, con profundidad 15 y aceleracion de 2,8x a 3,7x.
- Servicio en tensor paralelo (TP1, TP2) sobre GPUs AMD RDNA 4 con el runtime Radiance.
- Soporte de cache KV en `i8` y `bf16`, con pools que alcanzan los 1,9 millones de tokens en configuraciones de 4x 32 GB.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling, agentes, vision o audio: no disponible.

## Casos de uso

- Analisis de documentos extensos: con 2 millones de tokens de contexto nativo, el modelo puede procesar libros completos, expedientes legales o bases de codigo sin fragmentacion, y el nivel `m600` conserva un 99,34 % de coincidencia top-1 frente a BF16.
- Servicio de inferencia en estaciones de trabajo AMD: el nivel `m312` (26,94 GiB) cabe en una unica Radeon AI PRO R9700 de 32 GiB y ofrece 50,1 t/s en decodificacion a 300 W, adecuado para asistentes internos de codigo.
- Despliegue en clústeres de GPUs de consumo: el nivel `m450` (37,14 GiB) con TP2 sobre dos R9700 alcanza 78,1 t/s y un pool KV de aproximadamente 715.000 tokens, util para servir APIs de chat multi-turno con contexto largo.
- Generacion aumentada por recuperacion (RAG) sobre corpus masivos: el pool KV `i8` de hasta 1,9 millones de tokens en 4x 32 GB permite mantener en memoria muchos documentos simultaneos sin recompilar el prefijo.
- Evaluacion de cuantizacion en produccion: las recetas y el CSV de KLD publicados permiten reproducir la escalera de fidelidad y elegir el nivel segun la relacion calidad/VRAM, util para equipos que calibran despliegues en ROCm.
- Investigacion sobre decodificacion especulativa: el drafter DFlash2 embebido y la configuracion de ventana adaptativa sirven como banco de pruebas para medir aceleraciones reales en RDNA 4.
- Prototipado de agentes con contexto largo: la combinacion de 2M de contexto y tool calling (si el modelo base lo soporta) permitiria orquestar tareas de varios pasos sobre repositorios completos.

## Benchmarks y rendimiento

Los datos publicados son mediciones de fidelidad de cuantizacion (KLD y top-1) frente a la referencia BF16, sobre MT-Bench con 160 documentos, 40.638 posiciones y un vocabulario completo de 100.352 tokens, medidas en RDNA 4 con Radiance 2.7.0 y ktq-2.7.0-r0.6.3.

| Modelo | Tamano `.rad` | KV | TP | KL media | Top-1 | PPL | Decodificacion |
|---|---:|---|---:|---:|---:|---:|---:|
| BF16 (referencia) | 121,00 GiB | bf16 | 1 | 0,000000 | 100,00 % | 1,8793 | no disponible |
| ktq-v1-m600 | 48,28 GiB | i8 | 2 | 0,000330 | 99,34 % | 1,8780 | 78,3 t/s (230 W) |
| ktq-v1-m500 | 40,86 GiB | bf16 | 2 | 0,000645 | 99,08 % | 1,8785 | 83,2 t/s (230 W) |
| ktq-v1-m450 | 37,14 GiB | i8 | 2 | 0,001110 | 98,93 % | no disponible | 78,1 t/s (300 W) |
| ktq-v1-m312 | 26,94 GiB | i8 | 1 | 0,006562 | 97,14 % | no disponible | 50,1 t/s (300 W) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estatica en servicio (Radiance 2.7.0, DFlash2 activo, KV `i8`): 23,87 GiB por tarjeta en TP2 para `m600`; 20,16 GiB para `m500`; 18,30 GiB para `m450`; 16,91 GiB para `m412`; 25,97 GiB en TP1 para `m312`; 24,12 GiB en TP1 para `m287`.
- Pool KV `i8` con DFlash2 activo: aproximadamente 380.000 tokens en 2x 32 GB (1,9M en 4x 32 GB) para `m600`; aproximadamente 600.000 en 2x 32 GB para `m500`; aproximadamente 715.000 en 2x 32 GB para `m450`; 105.984 tokens en 1x 32 GB para `m312`.
- GPUs objetivo: AMD RX 9070 (16 GiB) y Radeon AI PRO R9700 (32 GiB), todas RDNA 4. No se menciona soporte para CUDA, A100, H100 ni RTX 4090.
- Configuraciones validadas: 1x 32 GB (`m312`, `m287`), 2x 16 GB (`m287` en TP2), 2x 32 GB (`m412`, `m450`, `m500`, `m600`), 4x 16 GB y 4x 32 GB.
- Despliegue: runtime Radiance con el plugin `radiance-ktq` (version `ktq-2.7.0-r0.6.3` o superior) y la configuracion de servicio `examples/ripple-65b-tp2.yaml`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput de decodificacion medido: de 50,1 t/s (`m312`, TP1, 300 W) a 83,2 t/s (`m500`, TP2, 230 W). El peso de embeddings `token_embd.weight` se fija en RAM del host (980 MiB totales, 490 MiB por rango en TP2).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Ripple-65B-Preview KTQ-v1 (esta ficha) | 65B densos | 2M | `.rad` (Radiance) | Apache 2.0 | AMD RDNA 4 |
| Ripple-65B-Preview BF16 (base) | 65B densos | 2M | safetensors (presumible) | Apache 2.0 | GPU con 121 GiB |
| Ripple-65B-Preview DFlash2 (drafter) | no disponible | no disponible | no disponible | Apache 2.0 (segun repositorio) | AMD RDNA 4 |

No se dispone de informacion sobre modelos alternativos de otros autores con los que comparar parametros, contexto o rendimiento. Los unicos puntos de comparacion documentados son las variantes del propio modelo base y su drafter.

## Limitaciones y advertencias

- El modelo solo se ha validado sobre GPUs AMD RDNA 4 con el runtime Radiance; no hay soporte documentado para CUDA, vLLM, llama.cpp ni otros motores, lo que limita su portabilidad.
- La cuantizacion introduce degradacion medible: el nivel `m312` baja al 97,14 % de coincidencia top-1 y una KL media de 0,006562, frente al 99,34 % y 0,000330 de `m600`.
- El nivel `m600` requiere 48,28 GiB de pesos y al menos 2x 32 GB o 4x 16 GB, por lo que no cabe en una unica GPU de 32 GiB.
- El repositorio ocupa 368,8 GB, lo que exige planificacion de almacenamiento y ancho de banda de descarga considerables.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni capacidades de tool calling del modelo base; deben evaluarse empiricamente antes de produccion.
- La licencia Apache 2.0 permite uso comercial, pero las recetas y el plugin `radiance-ktq` se distribuyen desde Codeberg y conviene verificar sus terminos por separado.
- El modelo base es una "Preview", lo que sugiere posibles cambios o retirada de la version definitiva.
- Los datos de fidelidad provienen del propio autor de la cuantizacion; no se han publicado evaluaciones independientes de tareas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/keptn/ripple-65b-preview-ktq
- Modelo base: https://huggingface.co/ricursiveAI/Ripple-65B-Preview
- Drafter DFlash2: https://huggingface.co/ricursiveAI/Ripple-65B-Preview-DFlash2
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Plugin radiance-ktq: https://codeberg.org/keptn42/radiance-ktq
- Releases del plugin: https://codeberg.org/keptn42/radiance-ktq/releases
- Configuracion de servicio TP2: https://codeberg.org/keptn42/radiance-ktq/src/branch/main/examples/ripple-65b-tp2.yaml
- Mediciones KLD: `measurements/kl.csv` dentro del repositorio
- Recetas de cuantizacion: `recipes/ripple-65b-preview-ktq-v1-m600-dflash2.recipe` y equivalentes en el repositorio
