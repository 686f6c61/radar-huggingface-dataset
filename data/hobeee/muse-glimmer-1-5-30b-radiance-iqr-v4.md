# hobeee/Muse-Glimmer-1.5-30B-Radiance-IQR-V4

## Resumen

Muse Glimmer 1.5 30B Radiance IQR-V4 es una distribucion cuantizada de los pesos del modelo multimodal Muse Glimmer 1.5 30B de meta-models, publicada por el usuario hobeee en Hugging Face. El paquete contiene contenedores `.rad` calibrados para el runtime Radiance, con el tronco cuantizado en IQR-V4 (trellis), el `lm_head` en int8, la torre de vision en int8 y un asistente especulativo DFlash-2 acoplado. El pipeline declarado es `image-text-to-text`, es decir, entrada de imagen y texto con salida de texto.

La relevancia de esta publicacion es de tipo practico: reduce el peso en disco y en VRAM de 58,61 GiB en BF16 a 29,57 GiB en la variante recomendada (`muse15-iq7r-obf16.rad`), una reduccion del 49,5 %, manteniendo una fidelidad medida frente a la referencia BF16 de KLD 0,00156 y Top-1 del 98,99 % sobre un corpus de evaluacion de 143.791 tokens puntuados. Ademas, conserva las 52 matrices `attn_output` en BF16 plano, que segun la model card es el principal cuello de botella de cuantizacion en esta arquitectura.

El modelo base tiene 30.000 millones de parametros y el repositorio ocupa 58,8 GB. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con torre de vision; detalles internos no disponibles |
| Parametros totales | 30B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 262K en TP1 y hasta 1M en TP2/TP4, segun las configs de servicio incluidas |
| Tipos de cuantizacion | IQR-V4 trellis `u7` y `u6` (grupo de rotacion 128), `attn_output` en BF16 plano, `lm_head` en int8, torre de vision en int8, draft DFlash-2 en `u4` con cabeza `u2`; recetas alternativas `iq8r` (GPTQ y RTN) como referencia |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedores `.rad` (Radiance); recetas `rad-convert` y configs YAML en el repositorio |

## Arquitectura y entrenamiento

El modelo base, Muse Glimmer 1.5 30B, es un modelo multimodal de 30B parametros que acepta imagenes y texto. La model card de esta distribucion no detalla la arquitectura interna del tronco (tipo de atencion, numero de capas, dimensiones), aunque si revela un dato estructural relevante: `n_ff = 19968`, lo que obliga a un reparto alineado a 256 desigual en TP4 (`5120 / 5120 / 4864 / 4864`). Tambien menciona 52 matrices `attn_output` con activaciones `attn * sigmoid(gate)`, lo que indica atencion con compuerta.

La cuantizacion IQR-V4 se calibro con un conjunto Hessiano multi-dominio y on-distribution de 2,33 millones de tokens (`hobeee/Muse-Glimmer-1.5-30B-Radiance-Calib`). Se evaluaron 9 configuraciones en una frontera de Pareto entre 25,18 y 32,40 GiB. La innovacion tecnica destacada es mantener `attn_output` en BF16 plano: sobre Muse Glimmer 1.5 esta proyeccion es el mayor cuello de botella de cuantizacion, y conservarla en BF16 reduce el KLD en contexto profundo de 158K en un 46 % (de 0,00622 a 0,00336). El asistente DFlash-2 actua como modelo borrador para decodificacion especulativa (`--max-spec 15`), lo que eleva el throughput de decodificacion en caliente a 190,3 tok/s en TP2 con 2x Radeon AI PRO R9700. No se indican datos sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF o DPO).

## Capacidades

- Generacion de texto a partir de imagenes y texto (pipeline `image-text-to-text`).
- Razonamiento y generacion sobre contexto largo: las configs incluidas cubren 262K tokens en TP1 y 1M tokens en TP2 y TP4.
- Codigo: la evaluacion incluye generaciones de codigo auto-generadas por el BF16 (`sg_code`), con Top-1 del 99,30 % en la variante recomendada.
- Matematicas: evaluado en el conjunto de evaluacion (`sg_math` implicito en las slices reportadas) con resultados dentro del corpus de 143.791 tokens puntuados.
- Documentos legales y prosa larga: slices `legal_cases`, `sg_legal`, `sg_long` y `prose` con KLD entre 0,00084 y 0,00211.
- Decodificacion especulativa mediante asistente DFlash-2 integrado.
- Capacidad de vision: torre de vision cuantizada en int8 incluida en el contenedor.
- Soporte de tool calling, function calling, agentes o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos legales con contexto largo: el modelo soporta ventanas de hasta 262K tokens en TP1 y 1M en TP2, y la evaluacion especifica de `legal_cases` y `sg_legal` muestra KLD de 0,00080 y 0,00211 en la variante recomendada, lo que lo hace adecuado para revision de contratos o expedientes de cientos de paginas en una sola pasada.
- Generacion de codigo asistida en produccion: la slice `sg_code` alcanza Top-1 del 99,30 % frente a la referencia BF16, y el peso de 29,57 GiB cabe en una GPU de 32 GiB, lo que permite desplegar el modelo en un nodo unico para autocompletado y generacion de codigo.
- Procesamiento de documentos escaneados con descripcion de imagenes: al ser un modelo image-text-to-text con torre de vision en int8, puede extraer y razonar sobre el contenido de capturas, formularios o diagramas junto con texto de acompanamiento.
- Servicio de chat con contexto muy largo en memoria: las configs TP2 (1M de contexto) permiten mantener conversaciones o sesiones de analisis con historiales de cientos de miles de tokens sin truncado agresivo.
- Evaluacion reproducible de cuantizaciones en pipelines de investigacion: el repositorio incluye las 9 recetas, los informes KLD en JSON y el mecanismo `--reuse-only`, que permite recombinar capas en unos 25 segundos en CPU sin GPU ni Hessianos.
- Despliegue en hardware AMD de gama profesional: el rendimiento reportado de 190,3 tok/s en 2x Radeon AI PRO R9700 con DFlash-2 lo hace viable para entornos con GPUs AMD de 32 GiB.
- Reescritura y resumen de prosa larga: la slice `prose` con KLD 0,00084 y Top-1 99,03 % respalda tareas de resumen y reescritura de textos extensos.

## Benchmarks y rendimiento

Evaluacion de fidelidad frente a la referencia BF16 sobre un corpus retenido de 62 documentos (143.791 tokens puntuados en 6 slices, incluyendo posiciones de contexto profundo de 137K-158K). La tabla siguiente muestra las variantes incluidas y las de referencia:

| Build | Tamano | KLD limpio | Top-1 limpio | Ratio PPL global | `sg_code` | `128k_depth` |
|---|---:|---:|---:|---:|---|---|
| `iq6r-base` | 25,18 GiB | 0,00238 | 98,69 % | x1,0011 | 0,00095 / 99,06 % | 0,00495 / 98,84 % |
| `iq6r-obf16` | 26,81 GiB | 0,00227 | 98,75 % | x0,9981 | 0,00083 / 99,16 % | 0,00516 / 98,78 % |
| `iq7r-o6g` | 27,95 GiB | 0,00204 | 98,89 % | x0,9986 | 0,00066 / 99,26 % | 0,00555 / 98,98 % |
| `iq67r-obf16` | 28,19 GiB | 0,00196 | 98,85 % | x1,0000 | 0,00068 / 99,23 % | 0,00476 / 98,82 % |
| `iq7r-obf16` (recomendada) | 29,57 GiB | 0,00156 | 98,99 % | x0,9999 | 0,00058 / 99,30 % | 0,00336 / 99,04 % |
| `iq8r-rtn` (ref.) | 31,08 GiB | 0,00221 | 98,70 % | x0,9973 | 0,00092 / 99,15 % | 0,00471 / 98,93 % |
| `iq8r-gptq` (ref.) | 31,08 GiB | 0,00189 | 98,94 % | x0,9984 | 0,00061 / 99,28 % | 0,00526 / 99,00 % |
| `iq8r-gptq-obf16` (ref.) | 32,40 GiB | 0,00159 | 99,02 % | x1,0007 | 0,00055 / 99,38 % | 0,00400 / 99,04 % |

Rendimiento de inferencia: 190,3 tok/s en decodificacion en caliente con TP2 y DFlash-2 sobre 2x Radeon AI PRO R9700, frente a 144,1 tok/s de `iq8r-gptq-obf16` en el mismo hardware (32 % mas rapido). No se reportan resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: 25,18 GiB (`iq6r-base`) a 29,57 GiB (`iq7r-obf16`) de pesos; el modelo BF16 de referencia ocupa 58,61 GiB. Hay que anadir la memoria de cache KV para el contexto, que no se cuantifica en los datos proporcionados.
- Configuraciones de servicio validadas: TP1 con 1 GPU de 32 GiB y contexto de 262K; TP2 con 2 GPUs de 32 GiB y contexto de 1M; TP4 con 4 GPUs y contexto de 1M (requiere el parche `museglimmer-iqr-v4-tp4.patch` incluido).
- GPUs recomendadas: Radeon AI PRO R9700 de 32 GiB es el hardware usado en las mediciones; no se dan datos de rendimiento para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, la variante de 29,57 GiB encaja en GPUs de 32 GiB (por ejemplo RTX 5090 de 32 GiB), aunque no se reportan mediciones en ese hardware. En GPUs de 24 GiB solo encajarian las variantes mas pequenas (25,18 GiB) con margen muy justo y Sin cache KV extensa.
- Opciones de despliegue: runtime Radiance v2.13.0 con las configs YAML incluidas (`tp1.yaml`, `tp2.yaml`); la conversion se hace con `rad-convert`. No se mencionan soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 190,3 tok/s en decodificacion en caliente con TP2 y DFlash-2 en 2x Radeon AI PRO R9700.

## Comparativa con modelos similares

No se dispone de datos de modelos alternativos de la misma categoria en la informacion proporcionada. La comparativa interna entre variantes de cuantizacion del mismo modelo es la siguiente:

| Variante | Tamano | KLD limpio | Top-1 | Notas |
|---|---:|---:|---:|---|
| `iq7r-obf16` | 29,57 GiB | 0,00156 | 98,99 % | Recomendada; 190,3 tok/s en TP2 |
| `iq8r-gptq-obf16` | 32,40 GiB | 0,00159 | 99,02 % | 2,83 GiB mayor y 32 % mas lenta |
| `iq6r-base` | 25,18 GiB | 0,00238 | 98,69 % | Base para recombinacion `--reuse-only` |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base ni del proceso de cuantizacion.
- Riesgo de alucinacion: no se reportan tasas de alucinacion; la evaluacion de fidelidad KLD mide la divergencia respecto a BF16, no la veracidad de las salidas.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `meta-models/Muse-Glimmer-1.5-30B` y del asistente, ya que la ficha solo declara la del repositorio de cuantizacion.
- El despliegue depende del runtime Radiance, que no es un estandar de la comunidad como vLLM o llama.cpp; la portabilidad a otros motores no esta documentada.
- El contexto de 1M requiere TP2 o TP4; en TP1 el maximo validado es 262K.
- TP4 necesita aplicar el parche incluido, ya que el reparto de `n_ff = 19968` no es divisible de forma uniforme entre 4 GPUs.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 2026-12-25, por lo que no existe validacion independiente de la comunidad.
- La model card aparece truncada en la seccion de TP4; parte de la documentacion de servicio puede faltar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hobeee/Muse-Glimmer-1.5-30B-Radiance-IQR-V4
- Dataset de calibracion: https://huggingface.co/datasets/hobeee/Muse-Glimmer-1.5-30B-Radiance-Calib
- Runtime Radiance: https://radiance.stilldeadco.de/
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Asistente especulativo DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
