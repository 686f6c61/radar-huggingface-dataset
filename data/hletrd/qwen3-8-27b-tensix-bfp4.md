# hletrd/Qwen3.8-27B-Tensix-BFP4

## Resumen

Qwen3.8-27B-Tensix-BFP4 es una cuantizacion en formato block floating point de 4 bits del modelo Qwen3.8-27B de Qwen, empaquetada especificamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El trabajo lo firma el usuario hletrd, con pesos generados mediante la herramienta tensix-bfp-gptq de Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc. El repositorio incluye dos variantes empaquetadas: BFP4 (19,414 GB) y BFP8 (32,770 GB), cada una con una precision por carpeta.

El modelo base es un modelo denso de 27.000 millones de parametros con arquitectura hibrida que combina capas Gated DeltaNet con capas Gated Attention, y que incorpora un codificador de vision nativo para comprension de imagen y video. Su relevancia radica en que permite ejecutar un modelo multimodal de 27B en hardware de inferencia alternativo al ecosistema GPU, con un consumo medido de 77,8 W a 231,6 W segun el numero de chips, y con una degradacion de calidad cuantificada frente a BF16 (KL media de 0,02894 para BFP4 y 0,00074 para BFP8).

La ficha se centra en el artefacto cuantizado para Tensix, pero incluye las especificaciones del modelo base alli donde la informacion proporcionada las detalla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido con Gated DeltaNet y Gated Attention, mas codificador de vision |
| Parametros totales | 27B (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el servicio alojado de Qwen anuncia 1M por defecto, pero no se especifica el limite del modelo abierto) |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` y `bfloat8_b`; resto de tensores en `bf16` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados como tiles Tensix (`bfp4-packed/`, `bfp8-packed/`); desempaquetables a BF16 |

Detalles adicionales del modelo base:

| Parametro | Valor |
|---|---|
| Dimension oculta | 5120 |
| Capas | 64 |
| Layout de capas | 16 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)) |
| Embedding de tokens | 248.320 (con padding) |
| Tamano del repo | 47,9 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base emplea un layout hibrido poco convencional: 16 bloques, cada uno compuesto por tres sub-bloques de Gated DeltaNet con FFN seguidos de un sub-bloque de Gated Attention con FFN. Las Gated DeltaNet son mecanismos de atencion lineal con compuertas, lo que reduce el coste cuadratico de la atencion en secuencias largas, mientras que las capas de Gated Attention clasica se intercalan para mantener la precision en tareas que requieren recuperacion exacta de informacion. El modelo es denso, sin mezcla de expertos, e incorpora un codificador de vision para entrada multimodal de imagen y video.

El proceso de cuantizacion, realizado con tensix-bfp-gptq, aplica `bfloat4_b` o `bfloat8_b` a las capas de atencion, DeltaNet y MLP, mantiene la LM head en `bfloat8_b` en la variante BFP4, y deja el resto de tensores en `bf16`. Los pesos se empaquetan como tiles Tensix para su ejecucion directa en TT-NN sobre Wormhole y Blackhole. La calidad de la cuantizacion esta medida: la divergencia KL media frente a BF16 es de 0,02894 para BFP4 y 0,00074 para BFP8. En la variante BFP4 con 1 y 2 chips, la decodificacion greedy de 32 tokens coincide con transformers (32/32) y el PCC por capa es igual o superior a 0,999978.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (thinking mode) activado por defecto y desactivable por peticion.
- Control flexible del razonamiento: profundidad ajustable mediante `reasoning_effort` y retencion del contexto de razonamiento de mensajes historicos con `preserve_thinking`.
- Comprension nativa de imagen y video, incluyendo diagramas tecnicos, documentos y videos de hasta una hora de duracion.
- Programacion y tareas de trabajo profesional, con mejoras declaradas en codigo, investigacion y tareas agenticas de horizonte largo.
- Ejecucion agentica: planificacion autonoma y manejo de retroalimentacion del entorno para completar tareas de extremo a extremo.
- Compatibilidad con harnesses y herramientas de desarrollo populares.
- Inferencia multimodal en Blackhole mediante `tensix-runner` con la opcion `--image` (a partir del commit `75a66da`).
- Soporte de tool calling: no se detalla explicitamente en la informacion proporcionada para el modelo abierto; el servicio alojado de Qwen menciona herramientas integradas oficiales.

## Casos de uso

- Inferencia en NPU Tenstorrent: despliegue del modelo en TT-QuietBox 2 con Blackhole p300c, donde la variante BFP4 con 4 chips alcanza 2.231 tok/s en prefill pp512 y 51,56 tok/s en decode tg128 con un consumo de 231,6 W. Es el caso de uso principal del artefacto.
- Analisis de documentos y diagramas tecnicos: el codificador de vision nativo permite procesar figuras de articulos cientificos o esquemas de ingenieria junto con texto, extrayendo informacion estructurada en una sola pasada.
- Procesamiento de video de larga duracion: la capacidad declarada de entender videos de hasta una hora encaja con resumenes de reuniones, analisis de grabaciones de vigilancia o revision de material formativo.
- Asistentes de programacion integrados en el IDE: el modelo base declara mejoras en codigo y compatibilidad con harnesses de desarrollo, lo que permite usarlo como backend de autocompletado y refactorizacion dentro de herramientas existentes.
- Agentes autonomos de multiples pasos: la planificacion autonoma y el manejo de retroalimentacion del entorno lo hacen adecuado para tareas que requieren iterar sobre el estado de un sistema, como automatizacion de pruebas o gestion de incidencias.
- Despliegue con restricciones de consumo energetico: con 3,550 J/tok en configuracion de un chip y 4,781 J/tok en cuatro chips, el modelo resulta viable en entornos donde el limite termico o electrico es el factor dominante.
- Experimentacion en investigacion con hardware alternativo: la disponibilidad de dos niveles de cuantizacion con metricas KL publicadas permite estudiar el compromiso entre calidad y eficiencia en aceleradores no GPU.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de placa de 180 W, batch 1, decode trazado sin MTP, TT-NN 0.83.0):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.007,73 | 21,26 | 18,08 | 21,93 | 77,8 | 3,550 |
| `bfp4-packed/` | 2 | 1.600,89 | 31,92 | 31,42 | 33,60 | 142,9 | 4,251 |
| `bfp4-packed/` | 4 | 2.231,02 | 51,56 | 48,89 | 48,45 | 231,6 | 4,781 |
| `bfp8-packed/` | 4 | 2.054,60 | 38,72 | 38,07 | 38,53 | 252,9 | 6,564 |

Calidad de cuantizacion frente a BF16:

| Carpeta | Tamano empaquetado (GB) | KL media a BF16 |
|---|---:|---:|
| `bfp4-packed/` | 19,414 | 0,02894 |
| `bfp8-packed/` | 32,770 | 0,00074 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tensix de Tenstorrent, arquitecturas Wormhole y Blackhole. No es un artefacto para GPU convencional en su formato empaquetado.
- Memoria requerida: 19,414 GB para la variante BFP4 empaquetada y 32,770 GB para BFP8; el repositorio completo ocupa 47,9 GB.
- Configuraciones validadas: 1, 2 y 4 chips Blackhole p300c en TT-QuietBox 2, con paralelismo de tensor TP2 y TP4.
- Consumo: de 77,8 W con un chip a 252,9 W con cuatro chips en BFP8.
- Despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0; descarga con `hf download` filtrando por carpeta.
- Conversion a BF16: `python -m tensix_bfp.packed unpack` con tensix-bfp-gptq, tras lo cual el modelo puede cargarse en el ecosistema transformers.
- VRAM estimada en GPU: no disponible para el artefacto cuantizado; el modelo base en BF16 requeriria del orden de 54 GB solo en pesos, pero la informacion proporcionada no incluye requisitos de GPU.
- Latencia y throughput: los valores de la tabla de benchmarks anteriores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3.8-27B-Tensix-BFP4 | 27B | No disponible | BFP4 / BFP8 empaquetado | Apache 2.0 | Tensix (Wormhole, Blackhole) |
| Qwen3.8-27B (base) | 27B | No disponible | BF16 en transformers | Apache 2.0 | GPU y otros aceleradores |
| Qwen3.5 / Qwen3.6 (generaciones previas) | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa con alternativas de otros fabricantes no esta disponible en la informacion proporcionada. La diferencia principal frente al modelo base es el formato de pesos: el artefacto de Tensix no es directamente consumible por transformers, vLLM o SGLang sin desempaquetar a BF16, y a cambio ofrece un tamano reducido a 19,414 GB en BFP4 con una KL de 0,02894.

## Limitaciones y advertencias

- Dependencia de hardware: el formato empaquetado solo es utilizable en NPU Tensix; fuera de ese ecosistema hay que desempaquetar a BF16, con lo que se pierde la ventaja de tamano.
- Perdida de calidad en BFP4: la KL media de 0,02894 frente a BF16 es aproximadamente 39 veces mayor que la de BFP8 (0,00074), por lo que tareas sensibles a la precision pueden degradarse.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el aviso de marcas indica que el proyecto es comunitario y no esta afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas.
- Idiomas soportados no documentados en la informacion disponible, lo que impide garantizar cobertura multilingue.
- Longitud de contexto no especificada para el modelo abierto; el dato de 1M corresponde al servicio alojado de Qwen Cloud, no al artefacto descargable.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o tasas de alucinacion en la informacion disponible.
- Inferencia multimodal en Blackhole requiere `tensix-runner` en el commit `75a66da` o posterior; versiones anteriores no soportan la opcion `--image`.
- Los resultados de rendimiento se han medido con batch 1 y decode trazado sin MTP; cargas con lotes mayores o con MTP activado no estan cubiertas por los datos publicados.
- El recuento de parametros del repositorio aparece sin verificar; no debe inferirse el tamano de los pesos ni la VRAM a partir de ese campo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hletrd/Qwen3.8-27B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- README del modelo base (version referenciada): https://huggingface.co/Qwen/Qwen3.8-27B/blob/37561816e66b5b9153b1b64c10968c18c1e6f4a0/README.md
- Herramienta de cuantizacion tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner de inferencia tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Kernels tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Documento de benchmarks del repositorio: ./BENCHMARKS.md
- Servicio alojado Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-27b
