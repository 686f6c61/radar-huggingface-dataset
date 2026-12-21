# hletrd/Qwen2.5-7B-Instruct-Tensix-BFP4-MLP

## Resumen

Qwen2.5-7B-Instruct-Tensix-BFP4-MLP es una cuantizacion del modelo Qwen2.5-7B-Instruct de Alibaba Qwen, empaquetada en tiles Tensix por el autor hletrd para su ejecucion en aceleradores NPU de Tenstorrent (Wormhole y Blackhole). El modelo base es un transformer denso de 7.000 millones de parametros con 128.000 tokens de contexto, orientado a generacion de texto, razonamiento y codigo, y ampliamente utilizado como referencia en despliegues de 7B.

La particularidad de esta version es el formato de pesos: block floating point (BFP) con precision mixta por bloque. En la variante BFP4, las capas MLP usan `bfloat4_b`, la atencion usa `bfloat8_b` y el resto se mantiene en `bf16`; en la variante BFP8, atencion y MLP usan `bfloat8_b` y el resto `bf16`. Los pesos se entregan como tiles Tensix empaquetados, con un directorio por nivel de precision (`bfp4-packed/` y `bfp8-packed/`).

Es relevante porque demuestra cuantizacion agresiva (4 bits en MLP) con una perdida de fidelidad medida y publicada (KL medio de 0,0470 frente a BF16 en el caso BFP4 y 0,00158 en BFP8), junto con metricas de rendimiento y consumo energetico sobre Blackhole TT-QuietBox 2. El repositorio tiene 13,2 GB y 50 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen2.5-7B-Instruct) |
| Parametros totales | 7,6 mil millones (modelo base; el recuento del repo no esta verificado) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (modelo base) |
| Tipos de cuantizacion | BFP4 (`bfloat4_b` en MLP, `bfloat8_b` en atencion, `bf16` en el resto) y BFP8 (`bfloat8_b` en atencion y MLP, `bf16` en el resto) |
| Idiomas soportados | Ingles declarado en la etiqueta del repo; el modelo base Qwen2.5-7B-Instruct es multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados en safetensors; desempaquetables a BF16 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-7B-Instruct, un transformer denso con normalizacion RMSNorm, atencion por cabezas agrupadas (GQA) y RoPE, entrenado por Alibaba Qwen sobre un corpus multilingue de gran escala (el modelo base declara soporte para mas de 29 idiomas) y afinado con instrucciones y preferencias. Esta ficha no dispone de los detalles exactos de composicion del dataset ni del proceso de alineamiento del modelo base, que deben consultarse en la model card original de Qwen.

La innovacion de esta version es la cuantizacion post-entrenamiento en block floating point: cada bloque de pesos comparte un exponente y los valores se almacenan en 4 u 8 bits, lo que reduce la huella de memoria a 6,269 GB (BFP4) y 9,121 GB (BFP8) en formato empaquetado. La fidelidad se evalua con divergencia KL media frente a BF16 sobre 16.104 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), obteniendo 0,0470 para BFP4 y 0,00158 para BFP8. Los pesos se empaquetan como tiles Tensix compatibles con las pilas `tt-metal`, `ttnn` y `tt-forge`, y se ejecutan con el runner `tensix-runner` y los kernels `tensix-kernels`. La coincidencia con transformers en decodificacion greedy de 32 tokens es de 31+1/32 en BFP4 y 32/32 en BFP8, con PCC minimo por capa de 0,999813.

## Capacidades

- Generacion de texto en ingles y en los idiomas soportados por el modelo base.
- Razonamiento y resolucion de problemas de matematicas y logica, heredados de Qwen2.5-7B-Instruct.
- Generacion y edicion de codigo en multiples lenguajes.
- Soporte de instrucciones y conversacion multi-turno con plantilla de chat de Qwen.
- Capacidad de seguir formatos estructurados (JSON, tablas, listas) y de responder con salida larga dentro de la ventana de contexto.
- Ejecucion en hardware Tenstorrent Wormhole y Blackhole mediante `tensix-runner`.
- No se declaran capacidades de vision, audio ni tool calling especificas en la informacion disponible; deben verificarse en la documentacion del modelo base.
- No se menciona modo de razonamiento explicito ni etiquetas think en esta version.

## Casos de uso

- Inferencia de bajo consumo energetico en NPU Tenstorrent: el modelo BFP4 consume 75,6 W y 1,305 J/token con un solo chip Blackhole p300c, lo que lo hace adecuado para despliegues en el borde o en entornos con restricciones termicas donde no se quiere depender de GPU.
- Servicio de chat y asistencia tecnica en ingles: la ventana de 128.000 tokens del modelo base permite mantener conversaciones largas con historial extenso y documentos de referencia, y la variante BFP8 mantiene una KL de 0,00158 frente a BF16, practicamente indistinguible.
- Generacion de codigo en pipelines internos: el modelo base rinde bien en tareas de programacion y puede integrarse en flujos de revision o autocompletado siempre que el despliegue se haga sobre hardware Tensix.
- Prototipado de cuantizacion: el repositorio sirve como referencia para comparar BFP4 y BFP8 en terminos de KL, throughput y consumo, y para validar el pipeline `tensix-bfp-gptq` de empaquetado y desempaquetado.
- Evaluacion de escalado multi-chip: las tablas publicadas con 1, 2 y 4 chips Blackhole (de 57,32 a 99,10 tok/s en decodificacion tg128 para BFP4) permiten dimensionar despliegues en TT-QuietBox 2.
- Investigacion en formatos block floating point: los datos de KL sobre 16.104 posiciones en ingles y coreano permiten estudiar el impacto de la precision en MLP frente a atencion.
- Desempaquetado a BF16 para uso en transformers: mediante `tensix_bfp.packed unpack` se obtiene un checkpoint BF16 que puede cargarse en la libreria transformers para tareas de evaluacion o fine-tuning ligero.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), batch 1, decodificacion trazada sin MTP, segun la model card:

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4.277,98 | 57,32 | 54,28 | 57,98 | 75,6 | 1,305 |
| `bfp4-packed/` | 2 | 6.781,93 | 77,46 | 71,05 | 79,50 | 122,5 | 1,540 |
| `bfp4-packed/` | 4 | 9.213,78 | 99,10 | 88,21 | 102,11 | 214,9 | 2,104 |
| `bfp8-packed/` | 1 | 3.901,02 | 44,58 | 41,66 | 44,11 | 68,0 | 1,542 |
| `bfp8-packed/` | 2 | 6.129,51 | 62,56 | 58,91 | 65,72 | 132,7 | 2,019 |
| `bfp8-packed/` | 4 | 7.534,28 | 86,60 | 76,21 | 87,88 | 225,2 | 2,562 |

Fidelidad frente a BF16:

| Variante | Tamano empaquetado (GB) | KL medio |
|---|---:|---:|
| BFP4 | 6,269 | 0,0470 |
| BFP8 | 9,121 | 0,00158 |

No se han publicado en la informacion disponible resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) para esta version cuantizada. Deben consultarse los del modelo base Qwen2.5-7B-Instruct en su model card original.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Wormhole y Blackhole; las metricas publicadas corresponden a Blackhole p300c (180 W TDP) en configuraciones de 1, 2 y 4 chips.
- Huella de pesos empaquetados: 6,269 GB en BFP4 y 9,121 GB en BFP8; el repo completo ocupa 13,2 GB.
- No es un modelo ejecutable en GPU consumer mediante llama.cpp, Ollama o vLLM en su formato actual: los pesos son tiles Tensix y requieren `tensix-runner` y `tensix-kernels` sobre TT-NN 0.83.0.
- Para uso en GPU o CPU es necesario desempaquetar a BF16 con `tensix-bfp-gptq`; en ese caso el checkpoint BF16 de un 7B requiere aproximadamente 15 GB de VRAM, por lo que cabe en RTX 4090 (24 GB) o A100/H100, pero pierde la ventaja de cuantizacion.
- Opciones de despliegue: `tensix-runner` sobre Blackhole/Wormhole; transformers tras desempaquetar a BF16.
- Throughput medido en Blackhole: entre 44,58 y 99,10 tok/s en decodificacion tg128 segun variante y numero de chips; prefill pp512 entre 3.901 y 9.213 tok/s.
- Eficiencia energetica: 1,305 J/token en BFP4 con un chip, frente a 1,542 J/token en BFP8 con un chip.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-Tensix-BFP4-MLP (esta ficha) | 7,6B | 128.000 | BFP4/BFP8 en tiles Tensix | Apache 2.0 | Hugging Face, 50 descargas |
| Qwen2.5-7B-Instruct (base) | 7,6B | 128.000 | BF16 original | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-7B-Instruct-GGUF (cuantizaciones comunitarias) | 7,6B | 128.000 | Q4_K_M, Q5_K_M, Q8_0, etc. | Apache 2.0 | Hugging Face, ejecutable en llama.cpp/Ollama |
| Llama 3.1 8B Instruct | 8B | 128.000 | BF16 y cuantizaciones GGUF/AWQ | Llama 3.1 Community License | Hugging Face |

La comparativa con cuantizaciones GGUF es la mas directa en terminos de objetivo (reducir huella y acelerar inferencia), pero el publico de esta version es distinto: solo es directamente ejecutable en hardware Tenstorrent, mientras que las GGUF funcionan en CPU y GPU convencionales. Frente al modelo base, esta version reduce el tamano de 15 GB aproximados a 6,269 GB (BFP4) con una KL media de 0,0470.

## Limitaciones y advertencias

- Dependencia de hardware: los pesos solo son ejecutables en NPU Tenstorrent con `tensix-runner`; no hay soporte declarado para vLLM, llama.cpp, Ollama o TGI en el formato empaquetado.
- La cuantizacion BFP4 introduce una divergencia medible (KL 0,0470) que puede afectar a tareas sensibles a la precision, como calculo numerico o generacion de codigo con dependencias finas; BFP8 es la opcion conservadora (KL 0,00158).
- El idioma declarado en el repo es solo ingles, aunque el modelo base es multilingue; el comportamiento en castellano no esta verificado en esta version.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion puede amplificarlo en contextos largos.
- Sesgos heredados del corpus de entrenamiento de Qwen2.5, no evaluados especificamente en esta version.
- La licencia Apache 2.0 permite uso comercial, pero las modificaciones deben documentarse en un archivo NOTICE, tal como indica el autor.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Las metricas de rendimiento proceden de una configuracion concreta (TT-NN 0.83.0, commits especificos de `tensix-runner` y `tensix-kernels`, batch 1, sin MTP); no deben extrapolarse sin validacion propia.
- El recuento de parametros del repositorio no esta verificado; no inferir tamano de pesos ni VRAM a partir de el.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hletrd/Qwen2.5-7B-Instruct-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-7b-instruct-tenstorrent-tensix/
- Runner Tensix: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion y empaquetado BFP: https://github.com/XylolabsInc/tensix-bfp-gptq
- Kernels Tensix: https://github.com/XylolabsInc/tensix-kernels
- Benchmarks detallados: BENCHMARKS.md en el repositorio del modelo
