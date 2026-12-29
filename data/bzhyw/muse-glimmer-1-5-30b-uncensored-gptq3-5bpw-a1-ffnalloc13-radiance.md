# BZHYW/Muse-Glimmer-1.5-30B-Uncensored-gptq3.5bpw-a1-ffnalloc13-radiance

## Resumen

Muse Glimmer 1.5 30B Uncensored (GPTQ 3.5 bpw, build `a1-ffnalloc13`) es una version cuantizada en formato nativo Radiance `.rad` del modelo OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, creada por el usuario BZHYW y publicada en Hugging Face. El modelo base es un transformer de aproximadamente 30.000 millones de parametros derivado de la linea Muse Glimmer 1.5 30B de Meta (licencia Apache-2.0), sobre el que se aplico una ablacion direccional en los tensores `o_proj` y `down_proj` de las 52 capas (0-51) para eliminar la censura.

El objetivo de esta publicacion es ofrecer una cuantizacion calibrada de 3,5 bits por peso (bpw) con GPTQ y codificacion trellis (TCQ), optimizada para GPUs RDNA4 (gfx1201, como la RX 9070 XT de 16 GB), empleando un drafter especulativo DFlash2 embebido. La receta `ffnalloc13` promueve 13 capas `ffn_down` adicionales de u3 a u4 (17 en total) frente al build `a1` original, a cambio de 0,90 GiB extra de tamano de archivo.

Su relevancia actual radica en que permite ejecutar un modelo de 30B con contexto de 131.072 tokens y decodificacion especulativa en una GPU consumer de 16 GB, aunque a costa de depender exclusivamente del runtime Radiance (incompatible con `transformers`, vLLM o llama.cpp) y de no contar con resultados de benchmarks oficiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (52 capas), con drafter especulativo DFlash2 embebido y torre de vision |
| Parametros totales | ~30B (no se detalla el desglose exacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | GPTQ + TCQ (u4 para atencion y 17 capas `ffn_down`; u3 para `ffn_gate_up`, el resto de `ffn_down` y el drafter); RTN i8 para `output.weight` y torre de vision; RTN u2 para `dflash.draft_head` |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | Radiance RAD2 (`.rad`), 1.261 tensores, tokenizer y plantilla de chat embebidos (202.048 tokens) |

Tamano del archivo: 18.881.759.176 bytes (17,59 GiB).

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de 52 capas construido por Meta con licencia Apache-2.0. Sobre los pesos BF16 originales, el proyecto OpenUncensored aplico una ablacion direccional en los 104 tensores `o_proj` y `down_proj` de las capas 0-51, generando una version "abliterated" sin mezcla con los tensores originales (alpha = 1,0). No se dispone de informacion sobre el dataset de preentrenamiento original ni sobre el proceso de RLHF o DPO aplicado por Meta.

La cuantizacion aqui descrita emplea GPTQ con codificacion trellis (`tcq=16`, `tcq_code=mad`, `tcq_order=1`, `damp=0,01`, `block=1x*`), transformada FWHT-128 y escalas por fila en f32. La calibracion se realizo con gramos de activacion RADGRAM2 de un dataset publicado (`gostar77/muse-glimmer-1.5-30b-iq6r-v4-calibration`, un Gram por capa y proyeccion, TP rank 0), sobre un corpus de 1.243 documentos (~12,9 millones de caracteres) compuesto por `HuggingFaceH4/ultrachat_200k`, `ise-uiuc/Magicoder-OSS-Instruct-75K`, `meta-math/MetaMathQA` y 10 documentos de trazas largas reservados. El proceso de construccion consta de 5 pasadas (una inicial con 689 pesos no troncales diferidos y cuatro pasadas in-place de 13 capas cada una) con comprobacion de gates por pasada (cero lineas `no calibration for`, `radiance.rtn-without-calib == 0`, recuento exacto de tensores y codigos verificados).

La seleccion de las 13 capas adicionales `ffn_down` a u4 (capas 16, 17, 18, 19, 20, 25, 28, 29, 30, 32, 33, 34 y 36) se realizo mediante un escaneo de sensibilidad por capa que midio el error relativo u3 frente a u4 en cada uno de los 52 tensores `ffn_down`. Ademas, el archivo incluye un drafter especulativo DFlash2 con profundidad de arbol 15 y sin acoplamiento (TP 1).

## Capacidades

- Generacion de texto autoregresiva con modo de razonamiento controlable mediante el parametro `reasoning_effort` (`low`, `medium`, `high`, `xhigh`).
- Razonamiento multi-paso de contexto largo (hasta 131.072 tokens) y capacidad de resolver preguntas de opcion multiple complejas (HLE text-only).
- Soporte de entrada multimodal a traves de la torre de vision incluida, con hasta 4096 parches (`mm-max-patches`).
- Decodificacion especulativa mediante drafter DFlash2 (arbol de profundidad 15), pensada para acelerar la generacion.
- Tras la ablacion direccional, el modelo se presenta como "uncensored"/"abliterated": menor rechazo en peticiones que otros modelos rechazarian.
- Conocimiento de codigo y matematicas inferido del corpus de calibracion (Magicoder y MetaMath), aunque no hay validacion formal publicada.
- Capacidades de tool calling, function calling o uso de agentes: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: con 131.072 tokens de ventana pueden mantenerse conversaciones multi-turno muy largas y documentos extensos en contexto, usando KV cache i4r para limitar el consumo de memoria.
- Analisis de documentos largos en local: el modelo permite procesar informes o expedientes completos en una GPU de 16 GB (RX 9070 XT) sin depender de servicios en la nube, gracias a la cuantizacion de 3,5 bpw.
- Razonamiento de alto esfuerzo para cuestiones cientificas o tecnicas: activando `reasoning_effort=xhigh` se obtiene un modo de razonamiento exhaustivo adecuado para preguntas tipo opcion multiple o diagnosticos complejos, dentro de las limitaciones de tiempo y tokens.
- Despliegue experimental en hardware AMD RDNA4: es un caso realista para desarrolladores con gfx1201 que quieran probar inferencia de modelos 30B con decodificacion especulativa sobre ese stack.
- Generacion de codigo asistida en entornos locales sin censura: con el corpus de calibracion orientado a codigo y la menor tasa de rechazos, puede usarse como asistente personal en IDEs con runtime Radiance.
- Investigacion sobre cuantizacion GPTQ+TCQ: el repositorio incluye `recipe.txt` (40 reglas) y configuracion de calibracion detallada, lo que lo convierte en un caso de estudio reproducible para evaluar el impacto de promover capas `ffn_down` a u4.
- Evaluacion comparativa de builds de cuantizacion: la misma receta aplicada con sensibilidad por capa permite a investigadores comparar la relacion calidad/tamano frente a variantes `a1` u otras recetas.

## Benchmarks y rendimiento

Las mediciones publicadas son del autor del repositorio y no son benchmarks oficiales del modelo base.

| Test | Resultado | Condiciones |
|---|---|---|
| HLE text-only, 100 preguntas opcion multiple | 38 / 100 correctas | seed 42, `reasoning_effort=xhigh`, `temperature=0`, `max_tokens=131072`; 1 pregunta alcanzo el limite de tokens y se conto como fallo |
| GPQA Diamond | no ejecutado | — |
| Throughput decode (HLE-100) | media 82,6 tok/s; mediana 78,9; p90 101,2 | DFlash2 profundidad 15, 2 slots, KV i4r |
| Test de 4 preguntas, doble flujo | 128,6 tok/s agregados (4 preguntas en 268,9 s, ~66,9 tok/s por peticion) | misma configuracion, 2 peticiones concurrentes |

No se han publicado resultados de benchmarks oficiales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo de pesos ocupa 17,59 GiB, por lo que en inferencia se necesita gestionar la colocacion de embeddings y torre de vision en RAM (`embedding-placement: ram`, `vision-tower-placement: ram`) y usar KV cache i4r para caber en una GPU de 16 GB; el autor configura `gpu-headroom-mib: 96`.
- GPU recomendadas: RDNA4 con gfx1201 (RX 9070 XT de 16 GB, configuracion del autor) y, en general, cualquier GPU AMD soportada por una compilacion de Radiance con `GPU_TARGETS` adecuado. No se menciona soporte para A100, H100 o RTX 4090 en la informacion proporcionada.
- Cabe en GPU consumer: si, en RX 9070 XT 16 GB con la configuracion descrita (2 slots max, contexto 131k, KV i4r).
- Opciones de despliegue: exclusivamente el runtime Radiance 2.13.0 (servidor en puerto 8001, contenedor WSL2 con podman y `/dev/dxg`); `transformers`, vLLM y llama.cpp no pueden cargar el formato `.rad`.
- Latencia y throughput estimados: 82,6 tok/s de media en decodificacion con un slot y DFlash2; 128,6 tok/s agregados con dos peticiones concurrentes (66,9 tok/s por peticion).
- Configuracion de muestreo recomendada: `temperature=1.0`, `top_p=0.95`, `top_k=64`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | ~30B | no disponible | BF16 (transformers) | no disponible | Apache-2.0 | Hugging Face |
| Este repo (Muse-Glimmer-1.5-30B-Uncensored GPTQ 3.5bpw `a1-ffnalloc13`) | ~30B | 131.072 | `.rad` (Radiance) | HLE 38/100; 82,6 tok/s | Apache-2.0 | Hugging Face (0 descargas al consultar) |
| Meta Muse-Glimmer-1.5-30B | 30B | no disponible | no disponible | no disponible | Apache-2.0 | modelo base de la linea |

No se dispone de datos de otros modelos comparables de igual tamano en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3,5 bpw introduce errores de cuantizacion; el autor mide y mitiga partes con u4, pero no hay evaluacion de degradacion frente al BF16.
- La ablacion "uncensored" reduce los rechazos y puede producir contenido inapropiado o danino; hay que aplicar filtros externos y politicas de uso en produccion.
- Riesgo de alucinacion estandar en modelos de 30B; no hay evaluacion independiente de veracidad en la informacion disponible.
- Idioma: los datos de idiomas no estan disponibles; el corpus de calibracion es mayoritariamente en ingles (ultrachat_200k, Magicoder, MetaMathQA), por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el repositorio no esta afiliado ni respaldado por Meta ni por OpenUncensored.
- Dependencia total del runtime Radiance 2.13.0 y de un target concreto (gfx1201); el despliegue en otras GPUs requiere recompilar.
- El contenedor impone profundidad de arbol del drafter 15, sin acoplamiento y TP 1, limitando el escalado multi-GPU.
- Contexto maximo de 131.072 tokens solo con KV i4r y 2 slots; en el test HLE una pregunta agoto el limite de 131.072 tokens generados y se conto como error.
- Los resultados de HLE (38/100) son del autor, con una unica semilla y 100 preguntas, y no son comparables con cifras oficiales del modelo base.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria del artefacto.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/BZHYW/Muse-Glimmer-1.5-30B-Uncensored-gptq3.5bpw-a1-ffnalloc13-radiance
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Dataset de calibracion: https://huggingface.co/datasets/gostar77/muse-glimmer-1.5-30b-iq6r-v4-calibration
- Repositorio del stack Radiance WSL: https://github.com/bruns20/radiance-wsl
- Meta Muse-Glimmer-1.5-30B: no se ha proporcionado enlace directo.
