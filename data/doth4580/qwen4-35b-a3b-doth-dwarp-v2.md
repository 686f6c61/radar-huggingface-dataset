# doth4580/Qwen4-35B-A3B-DotH-DWarp-v2

## Resumen

Qwen4-35B-A3B-DotH-DWarp-v2 es un modelo borrador (*draft model*) para decodificacion especulativa, desarrollado por el usuario doth4580 sobre el modelo base Qwen/Qwen4-35B-A3B. No es un modelo generativo autonomo: su funcion es proponer secuencias de tokens candidatas que el modelo grande verifica, acelerando la inferencia sin alterar la distribucion de salida. Se distribuye bajo licencia Apache 2.0 y esta etiquetado para ingles y chino.

El checkpoint contiene 400.706.865 parametros (aproximadamente 400,71 M) en 97 tensores BF16, con un peso total de 801,4 MB. Parte de un calentamiento 1:1 desde RadixArk/Qwen4-35B-A3B-Dflash2 (395,16 M parametros) y anade 5,55 M parametros DWarp (+1,40%) orientados a la decodificacion especulativa con arboles pivote y edicion de sufijos rechazados.

La relevancia del modelo reside en su enfoque de ingenieria de aceptacion: entrena un corpus nativo de 200 M de tokens en seis regimenes, introduce un arbol pivote M=8 de doble rama y calibra una cabeza de confianza para verificación adaptativa multi-horizonte. Segun la model card, el modelo base Qwen4-35B-A3B es un MoE de 35B parametros totales con 3B activos, aunque el checkpoint aqui descrito es unicamente el borrador, no el modelo grande.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador para decodificacion especulativa (DWarp-v2), basado en Dflash2 con arboles pivote |
| Parametros totales | 400.706.865 (400,71 M) |
| Parametros activos | no disponible (no es MoE; el modelo base si lo es) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 sin cuantizar; NVFP4 weight-only (4/6-MSE) en repo separado |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (97 tensores BF16, 801,4 MB) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa construido sobre la arquitectura Dflash2, con cinco capas lineales y una cabeza de confianza (`conf_head`) calibrada. Incorpora un mecanismo DWarp-v2 que anade 5,55 M parametros sobre el checkpoint Dflash2 original, manteniendo compatibilidad total con el contrato de 97 tensores y el `config.json` de `qwen4-dwarp-v1`. El entrenamiento se realizo en 7.702 pasos (2,0 epocas completas) con `FP32MasterAdamW`, `lr_warm=1.0e-4`, `lr_new=2.5e-4`, warmup de 300 pasos y decaimiento coseno hasta `1.0e-5`.

El corpus de entrenamiento consta de 200,00 M de tokens nativos en seis regimenes (code, tools, long_ctx, think_reas, prose, math), generados a partir de 216.780 rollouts con `err=0` y `native=100%`. Destaca el uso de un arbol pivote M=8 de doble rama (`[anchor, A1..A4, B1..B3]`) con supervision 50/50 entre ramas A y B, entrenamiento de edicion on-policy con 35% de sufijos rechazados reales, y calibracion exacta de `conf_head` sobre Top-64 con `ECE = 0.021` en todos los slots. La evaluacion se realizo en bucle cerrado sin fuga de `true_next`, con verificacion SpecInfer/Sequoia sin perdidas.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa sobre Qwen4-35B-A3B.
- Propuesta de arboles pivote M=8 y M=16 con doble rama (A y B) supervisadas.
- Edicion de sufijos rechazados en caliente (Carry-Over Edit) para recuperar aceptacion tras un rechazo.
- Verificación adaptativa multi-horizonte con `M ∈ {5, 8, 12, 16}` mediante cabeza de confianza calibrada.
- Cobertura de seis regimenes de texto: codigo (Rust/C++/Python/TS/Go), herramientas XML `<tool_call>`, contexto largo (multi-documento, multi-needle, revision de codebases), razonamiento con etiquetas think, prosa y matematicas.
- Compatibilidad drop-in con `gb10_inference` / `veloGB10` y con el pipeline `--df2-bake-nvfp4`.
- Soporte de cuantizacion NVFP4 pre-horneada en repo separado (448 MiB) para servir en NVIDIA GB10.
- Idiomas: ingles y chino.

## Casos de uso

- Aceleracion de inferencia en produccion sobre Qwen4-35B-A3B: el borrador propone tokens que el modelo grande verifica, logrando hasta +93,1% de velocidad en regimen `tools` a TP4 segun la model card.
- Servicio de agentes con tool calling: el regimen `tools` alcanza `tau=5,90` con `Adapt`, lo que reduce la latencia en pipelines que emiten `<tool_call>` XML de forma repetitiva.
- Razonamiento con cadenas largas: el regimen `think_reas` obtiene +12,0% de speedup a TP4, adecuado para asistentes que generan trazas de razonamiento extensas.
- Generacion de codigo en produccion: el regimen `code` mantiene `tau=3,87` con `Adapt`, permitiendo autocompletado y generacion en IDE con latencia reducida.
- Procesamiento de contexto largo: el regimen `long_ctx` logra +26,6% de speedup a TP4, util para resumen de documentacion tecnica, extraccion multi-needle y revision de codebases.
- Despliegue en hardware NVIDIA GB10: la version NVFP4 pre-horneada (448 MiB) permite servir el borrador con latencia de 1,0-3,5 ms por peticion menos que la BF16.
- Investigacion en decodificacion especulativa: el checkpoint sirve como referencia reproducible para estudiar arboles pivote, edicion on-policy y calibracion de cabezas de confianza.

## Benchmarks y rendimiento

Resultados de evaluacion en bucle cerrado sin fuga (`Step 7.702`, 12 prompts por regimen x 192 tokens), muestreo `T=1.0, top_p=0.95, top_k=20`:

| Regimen | Stock B=8 tau | DWarp-v2 Adapt tau | Stock TP4 (tok/s) | DWarp-v2 Adapt TP4 (tok/s) | Speedup TP4 |
|---|---:|---:|---:|---:|---:|
| code | 4,08 | 3,87 | 222,8 | 224,8 | +0,9% |
| long_ctx | 3,02 | 3,56 | 164,9 | 208,7 | +26,6% |
| math | 5,17 | 5,60 | 282,5 | 301,0 | +6,5% |
| prose | 2,63 | 2,57 | 143,7 | 157,4 | +9,5% |
| think_reas | 3,41 | 3,52 | 186,2 | 208,6 | +12,0% |
| tools | 2,91 | 5,90 | 158,9 | 306,8 | +93,1% |

Datos adicionales de la model card: `ECE` de `conf_head` de 0,036 en slot-0 y 0,021 en todos los slots; tasa de acierto de raiz de rama B del 20,6% con aceptacion de continuacion de 0,53 y acierto combinado A+B del 78,2% a `T=1.0`; ganancia de Carry-Over Edit de +0,09 (`EdAuto`) y +0,11 (`EdOn`) sobre `B=8` en frio a `T=1.0`.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,8 GB en BF16 (801,4 MB de pesos) y aproximadamente 448 MiB en NVFP4 pre-horneada.
- GPU recomendadas: NVIDIA GB10 (objetivo principal, con `veloGB10` / `gb10_inference`); cualquier GPU con al menos 1-2 GB de VRAM libre para el borrador.
- Cabe en GPU consumer: si, dado el reducido tamano del checkpoint (sub-1 GB en BF16).
- Opciones de despliegue: `gb10_inference` / `veloGB10` (entorno de referencia), pipeline `--df2-bake-nvfp4` para cuantizar, y verificacion SpecInfer/Sequoia sobre el modelo grande.
- Latencia medida (model card): TP=1 29,5/34,8/40,5/45,8 ms; TP=4 16,0/18,3/20,6/22,8 ms; TP=8 14,0/16,0/18,0/19,9 ms para `M=5/8/12/16`, con +1,5 ms para arbol pivote de 2 pasadas.
- Throughput: hasta 351,0 tok/s en `tools` a TP8 con `Adapt`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---|---|---|---|
| Qwen4-35B-A3B-DotH-DWarp-v2 | 400,71 M | no disponible | Apache 2.0 | Hugging Face | Borrador con arbol pivote y edicion on-policy |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 395,16 M | no disponible | no disponible | Hugging Face | Borrador origen, sin DWarp |
| doth4580/Qwen4-35B-A3B-DotH-DWarp-v2-NVFP4 | no disponible | no disponible | Apache 2.0 | Hugging Face | Version cuantizada NVFP4 del mismo borrador |

## Limitaciones y advertencias

- No es un modelo generativo autonomo: solo produce tokens candidatos que deben verificarse contra Qwen4-35B-A3B.
- Solo soporta ingles y chino; no hay cobertura declarada de otros idiomas.
- La model card no documenta sesgos especificos ni evaluaciones de sesgo.
- El riesgo de alucinacion recae en el modelo grande verificador, no en el borrador, pero una mala calibracion de `conf_head` podria degradar la aceptacion.
- El rendimiento reportado depende fuertemente del hardware (NVIDIA GB10) y de las curvas de latencia medidas; extrapolar a otras GPUs requiere revalidacion.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B antes de desplegar en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un checkpoint reciente (diciembre de 2026) sin validacion externa publica.
- El contrato de pesos (`qwen4-dwarp-v1`, 97 tensores) debe respetarse; modificaciones del `config.json` rompen la compatibilidad drop-in.

## Enlaces

- Hugging Face (BF16): https://huggingface.co/doth4580/Qwen4-35B-A3B-DotH-DWarp-v2
- Hugging Face (NVFP4): https://huggingface.co/doth4580/Qwen4-35B-A3B-DotH-DWarp-v2-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint origen Dflash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
