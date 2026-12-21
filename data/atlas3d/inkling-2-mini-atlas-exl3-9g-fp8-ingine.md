# Atlas3D/Inkling-2-Mini-atlas-exl3-9g-fp8-ingine

## Resumen

Inkling-2-Mini-atlas-exl3-9g-fp8-ingine es una version cuantizada y pre-empaquetada del modelo base Inkling-2-Mini (31B MoE), publicada por Atlas3D bajo el identificador `Atlas3D/Inkling-2-Mini-atlas-exl3-9g-fp8-ingine`. El objetivo de esta exportacion es evitar el reempaquetado de pesos en el arranque: los pesos densos de texto se almacenan ya en FP8 (`fp8_e4m3` por fila) y los expertos MoE en precision mixta EXL3 (2 y 3 bits), de modo que el motor `atlas-ingine` los lee directamente.

El checkpoint ocupa 8,967 GB en el shard de texto, 0,637 GB en el shard de vision (BF16) y 0,636 GB en el drafter especulativo DSpark, para un total de 10,270 GB en los 18 ficheros del repositorio. La model card declara una ventana de contexto de 1.048.576 tokens y esta orientada a GPUs NVIDIA de 12-24 GB con paging y offload de expertos. El autor reporta una carga en caliente de 4,4 s en una RTX 3090 y paridad numerica de 0,000000 de divergencia KL y 129/129 coincidencias top-1 frente al empaquetado FP8 en tiempo de ejecucion.

La relevancia de esta ficha es acotada: se trata de una exportacion de cuantizacion de bajo trafico (197 descargas, 0 likes) con documentacion tecnica detallada pero sin evaluacion de calidad de respuesta ni de recuperacion en contexto largo, y con dudas explicitas sobre si los pesos base fueron modificados por abliteration antes de la compresion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Inkling-2-Mini, 31B MoE); atencion local en capas concretas; incluye torre de vision y drafter especulativo DSpark |
| Parametros totales | 31B (segun la model card, "Inkling-2-Mini (31B MoE)") |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (segun configuracion; no verificado en retrieval) |
| Tipos de cuantizacion | FP8 `fp8_e4m3` por fila (177 tensores densos de texto), EXL3 mixto `exl3_2` (20 tensores `w13` de atencion local) y `exl3_3` (28 tensores MoE), embedding `q4_0`; vision y DSpark en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (dos shards de modelo: texto y vision; mas `mtp.safetensors` para DSpark); requiere motor `atlas-ingine` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) con atencion local en determinadas capas, heredada de Inkling-2-Mini. La exportacion reorganiza los pesos en tres regimenes de precision: los tensores densos de texto se empaquetan por fila en `fp8_e4m3` (177 tensores), los expertos MoE se cuantizan en EXL3 mixto (20 tensores `w13` a 2 bits en capas de atencion local y 28 tensores a 3 bits que cubren las 24 capas `w2` mas las capas 5, 11, 17 y 23 de `w13`), y el embedding de entrada se guarda en `q4_0`. La torre de vision (422 tensores `model.visual.*`) y el drafter DSpark (54 tensores BF16 en `mtp.safetensors`) permanecen en BF16.

`hf_quant_config.json` enumera 1.116 tensores de parametros primarios: 177 `fp8_e4m3`, 20 `exl3_2`, 28 `exl3_3`, 1 `q4_0`, 816 `bfloat16` (394 de texto y 422 de vision) y 74 `float32`, mas 273 tensores auxiliares de escala y rotacion en `model.safetensors.index.json`. Un punto relevante: los ajustes NVFP4 heredados en `config.json` describen un layout distinto del realmente empaquetado, y el `NOTICE` copiado junto con la ausencia de registros de conversion dejan sin aclarar si los pesos base fueron sometidos a abliteration antes de la compresion. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni etapas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Inkling-2-Mini (capacidades concretas no verificadas en esta exportacion).
- Capacidad multimodal de entrada: incluye un codificador de vision separado (422 tensores BF16), aunque la calidad visual no ha sido medida.
- Decodificacion especulativa mediante el drafter DSpark (`mtp.safetensors`), activable con el flag `--spec` y umbral configurable (`--spec-threshold 0.8` en el ejemplo del autor).
- Contexto largo declarado de 1.048.576 tokens, con cache KV cuantizable en 4 bits mediante `--kv-q4`.
- Despliegue con paging y offload de expertos para GPUs de 6-24 GB, segun la model card.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento con etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo: el checkpoint esta disenado para GPUs NVIDIA de 12-24 GB con paging y offload de expertos, de modo que un modelo MoE de 31B puede ejecutarse en una RTX 3090 o similar sin reempaquetar pesos en cada arranque (el autor reporta 4,4 s de carga en caliente).
- Procesamiento de documentos largos: la ventana declarada de 1.048.576 tokens permite cargar libros completos, expedientes o bases de codigo en una sola pasada, aunque el autor advierte que el retrieval en contexto largo no ha sido medido y debe validarse antes de produccion.
- Analisis de imagenes con texto asociado: el shard de vision BF16 (0,637 GB) habilita tareas de descripcion o extraccion sobre imagenes, integradas en el mismo pipeline que el texto; la calidad visual queda sin evaluar.
- Servicio de inferencia con baja latencia de arranque: al almacenar los pesos densos ya en FP8, el motor `atlas-ingine` evita el coste de conversion en el inicio, lo que resulta util en despliegues con reinicios frecuentes o escalado elastico de instancias.
- Aceleracion de generacion con decodificacion especulativa: el drafter DSpark permite activar `--spec --spec-threshold 0.8` para reducir el numero de pasos de decodificacion en tareas de generacion larga; la tasa de aceptacion no ha sido medida.
- Experimentacion con cuantizacion hibrida: el checkpoint sirve como referencia reproducible para comparar empaquetado EXL3 + FP8 almacenado frente a empaquetado FP8 en tiempo de ejecucion, dado que el autor publica verificacion SHA256 de 15 ficheros y una prueba de paridad numerica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado por el autor es la paridad numerica del empaquetado:

| Metrica | Valor | Condiciones |
|---|---|---|
| Divergencia KL (mean / p50 / p95 / max / prefill) | 0,000000 | Frente a empaquetado FP8 en tiempo de ejecucion, `atlas-ingine` `feat/kvq4-elastic-9g @ a3513b6` |
| Coincidencia top-1 | 129 / 129 | Misma prueba |
| Carga en caliente | 4,4 s | RTX 3090, segun el autor |

Esta prueba mide equivalencia de almacenamiento, no calidad de respuesta. La calidad de recuperacion en contexto largo, la calidad de vision y la tasa de aceptacion de DSpark quedan explicitamente sin medir.

## Requisitos de hardware

- VRAM: el ejemplo de 262.144 tokens apunta a GPUs NVIDIA de 12-24 GB; el rango objetivo amplio es de 6-24 GB con paging y offload de expertos. El pico de VRAM y la capacidad minima requerida no estan verificados.
- GPU recomendadas: NVIDIA con CUDA; el autor cita una RTX 3090 para la medicion de carga. No se especifican modelos como A100, H100 o RTX 4090.
- GPU de consumo: si, segun el rango declarado de 6-24 GB, con offload de expertos para las configuraciones de menor memoria.
- Almacenamiento: aproximadamente 10,27 GB para la descarga completa (18 ficheros); 9,63 GB excluyendo el shard de vision.
- Opciones de despliegue: exclusivamente `atlas-ingine` (compilado con CMake y Ninja, rama `feat/kvq4-elastic-9g`, commit `a3513b6` o posterior). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se reporta el tiempo de carga en caliente de 4,4 s.

## Comparativa con modelos similares

No disponible. La model card solo compara dos formas de empaquetar los mismos pesos (EXL3 + FP8 almacenado frente a FP8 generado en tiempo de ejecucion) y no ofrece comparacion con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Calidad no evaluada: el autor indica explicitamente que la calidad de respuesta y el tiempo de arranque en frio no han sido medidos.
- Contexto largo sin verificar: el limite de 1.048.576 tokens proviene de la configuracion, no de una evaluacion de recuperacion en contexto largo.
- Vision sin verificar: la calidad del codificador de vision no ha sido medida.
- DSpark sin verificar: la tasa de aceptacion del drafter especulativo no ha sido medida.
- Procedencia dudosa de los pesos: el `NOTICE` copiado y la falta de registros de conversion dejan sin aclarar si los pesos base sufrieron abliteration antes de la compresion, lo que puede afectar al comportamiento del modelo.
- Configuracion inconsistente: los ajustes NVFP4 heredados en `config.json` describen un layout distinto del empaquetado real, lo que puede confundir a herramientas que lean esa configuracion.
- Dependencia estricta del motor: los pesos solo son legibles por `atlas-ingine` en una rama concreta (`feat/kvq4-elastic-9g`, commit `a3513b6` o posterior); no hay soporte declarado en otros runtimes.
- Integridad de ficheros: el `SHA256SUMS` registra un `README.md` antiguo y la verificacion debe excluir esa entrada; se esperan 15 ficheros en estado `OK`.
- Documentacion de plataforma incompleta: el repositorio no especifica sistema operativo ni version; los comandos asumen Bash, `hf`, `sha256sum`, `grep`, Git, CMake, Ninja y toolchain CUDA.
- Traccion muy baja: 197 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- Licencia: Apache 2.0, permisiva para uso comercial, pero sujeta a las condiciones del modelo base Inkling-2-Mini, cuya licencia y restricciones no se detallan en la informacion disponible.
- Idiomas: no se especifica cobertura linguistica.

## Enlaces

- Hugging Face: https://huggingface.co/Atlas3D/Inkling-2-Mini-atlas-exl3-9g-fp8-ingine
- Motor `atlas-ingine`: https://github.com/Atlas3DSS/atlas-ingine
- Modelo base: Inkling-2-Mini (sin enlace directo en la informacion disponible)
