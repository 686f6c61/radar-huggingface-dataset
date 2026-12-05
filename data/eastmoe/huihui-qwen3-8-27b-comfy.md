# eastmoe/Huihui-Qwen3.8-27B-Comfy

## Resumen

Huihui-Qwen3.8-27B-Comfy es un repositorio de text encoders empaquetados en un unico archivo `.safetensors` por precision, pensados para su uso directo en ComfyUI. No se trata de un modelo nuevo entrenado desde cero, sino de un repack cuantizado del checkpoint `huihui-ai/Huihui-Qwen3.8-27B-abliterated`, que a su vez es una version abliterated de un modelo de la familia Qwen3 de 27B parametros. El autor del repack es el usuario `eastmoe`, y el objetivo es resolver un problema de integracion: ComfyUI espera un unico archivo por text encoder, mientras que el checkpoint original se distribuye en 18 shards de unos 52 GiB.

El repositorio ofrece cinco precisiones cuantizadas ademas del BF16 de referencia, con tamanos que van de 18,12 GB (nvfp4) a 55,56 GB (BF16). Cada variante se evalua con perplejidad teacher-forced sobre cuatro documentos de prompt engineering (14.273 tokens predichos, ventana de 2048), lo que permite comparar la perdida de calidad de cada formato de forma objetiva. La licencia declarada es Apache 2.0 y el unico idioma listado es el ingles.

La relevancia de este repositorio es practica: permite usar un modelo de 27B como text encoder en flujos de generacion de imagen o video dentro de ComfyUI, con opciones que reducen el peso en disco hasta un tercio respecto a BF16 y con una degradacion de calidad medible y acotada. Es, por tanto, una pieza de infraestructura para pipelines creativos mas que un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3), con torre de vision y cabecera MTP de borrador |
| Parametros totales | 27B (segun el nombre del modelo; no se detalla el desglose) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la evaluacion de PPL usa ventana de 2048) |
| Tipos de cuantizacion | BF16, INT8 tensorwise con rotacion Hadamard agrupada, W6A8, W4A8, MXFP8, NVFP4 |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (un unico archivo por variante) |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia Qwen3 con 27B parametros, del que este repositorio solo redistribuye los pesos ya entrenados. La model card menciona explicitamente tres componentes: el cuerpo del modelo (`model.language_model.*`), la cabeza de lenguaje (`lm_head.*`) y una cabecera MTP (multi-token prediction) de borrador, ademas de una torre de vision. La presencia de torre de vision y cabecera MTP sugiere un modelo multimodal con decodificacion especulativa integrada, aunque la model card no detalla la arquitectura interna ni los datos de entrenamiento.

El trabajo tecnico de este repositorio es el repack y la cuantizacion, no el entrenamiento. Se cuantizan solo el cuerpo del modelo, la cabeza de lenguaje y la cabecera MTP; la torre de vision y la tabla de embeddings de tokens permanecen en BF16 porque sus anchos no estan alineados con los grupos de rotacion y porque el embedding es una operacion de lookup, no una matmul. Los formatos incluyen INT8 tensorwise con rotacion Hadamard agrupada (grupo 256), codebooks asimetricos de 6 y 4 bits (grupo 16, escala fp32 por canal), FP8 E4M3 con escalas de bloque E8M0 (grupo 32) y FP4 E2M1 con escalas de bloque FP8 (grupo 16). No se documentan datos de entrenamiento, tokens vistos ni procesos de RLHF o DPO.

## Capacidades

- Generacion de texto y actuacion como text encoder en flujos de ComfyUI.
- Procesamiento multimodal: incluye torre de vision en BF16, aunque la model card no detalla las tareas de vision soportadas.
- Decodificacion especulativa mediante cabecera MTP de borrador.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language` de la model card.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Text encoder en ComfyUI para generacion de imagen: se coloca el archivo elegido en `ComfyUI/models/text_encoders/` y se selecciona como encoder en el grafo; la variante `int8_convrot` ofrece el mejor equilibrio tamano/calidad con solo +0,07% de PPL.
- Despliegue en GPUs consumer con VRAM limitada: la variante `nvfp4` (18,12 GB) permite cargar el encoder en tarjetas de 24 GB, a costa de un +2,02% de PPL.
- Pipelines de generacion de video o imagen por lotes: el formato de archivo unico simplifica la gestion de assets y el versionado de modelos en produccion.
- Investigacion sobre cuantizacion: las cinco precisiones con PPL medida permiten estudiar el impacto de cada formato en un modelo de 27B con una metrica reproducible.
- Prototipado rapido en entornos con almacenamiento limitado: `w4a8` (18,14 GB) reduce el peso en disco un 67% frente a BF16 con solo +1,04% de PPL.
- Evaluacion de hardware Blackwell: las rutas nativas FP4/FP8/INT8 solo se activan en GPUs Blackwell o posteriores, lo que permite comparar rendimiento nativo frente a dequantizacion a BF16.

## Benchmarks y rendimiento

La model card solo publica perplejidad teacher-forced (PPL) sobre cuatro documentos de prompt engineering, 14.273 tokens predichos, ventana de 2048 y texto crudo sin plantilla de chat. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Variante | Tamano | PPL | Delta PPL vs BF16 |
|---|---|---|---|
| BF16 (referencia) | 55,56 GB | 4,0762 | — |
| int8_convrot | 29,53 GB | 4,0792 | +0,07% |
| w6a8 | 24,65 GB | 4,0737 | −0,06% |
| mxfp8 | 30,34 GB | 4,0879 | +0,29% |
| w4a8 | 18,14 GB | 4,1184 | +1,04% |
| nvfp4 | 18,12 GB | 4,1585 | +2,02% |

## Requisitos de hardware

- VRAM estimada: entre 18 GB y 56 GB segun la variante elegida, mas el overhead de activaciones y contexto.
- En GPUs pre-Blackwell (por ejemplo V100), ComfyUI dequantiza a BF16 y ejecuta matmul en BF16, por lo que el consumo de memoria equivale al de BF16 aunque el archivo en disco sea menor, con una pequena penalizacion de velocidad.
- En GPUs Blackwell o posteriores se activan las rutas nativas FP4/FP8/INT8, con el ahorro de memoria correspondiente.
- Cabe en GPUs consumer de 24 GB con las variantes `w4a8` y `nvfp4`; las variantes BF16, `mxfp8` e `int8_convrot` requieren 30 GB o mas.
- Despliegue: integracion nativa en ComfyUI mediante el directorio `models/text_encoders/`. No se documentan soportes para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-Qwen3.8-27B-Comfy | 27B | no disponible | safetensors cuantizado, archivo unico | Apache 2.0 | Hugging Face |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated | 27B | no disponible | safetensors en 18 shards | la del modelo base | Hugging Face |
| Qwen3 27B (familia base) | 27B | no disponible | safetensors | no disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- El modelo base es una version abliterated, lo que implica que se han eliminado mecanismos de rechazo; puede generar contenido que un modelo alineado rechazaria.
- La model card no documenta sesgos conocidos ni tasas de alucinacion.
- El unico idioma declarado es el ingles; el rendimiento en castellano no esta verificado.
- La licencia Apache 2.0 se hereda del modelo base, pero la model card advierte de que el modelo abliterated sigue sus propios terminos; conviene revisar la licencia del checkpoint original antes de uso comercial.
- Solo se cuantizan cuerpo, cabeza de lenguaje y cabecera MTP; la torre de vision y los embeddings permanecen en BF16, lo que limita el ahorro de memoria en modelos multimodales.
- En GPUs pre-Blackwell no se aprovechan las rutas nativas de cuantizacion y el consumo de VRAM equivale al de BF16.
- La evaluacion de calidad se basa unicamente en perplejidad sobre cuatro documentos; no hay evaluaciones de tareas downstream.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica poca validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/eastmoe/Huihui-Qwen3.8-27B-Comfy
- Checkpoint base abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- Herramienta de cuantizacion: ComfyUI `tools/quantize_hf_text_encoder.py`
- Script de evaluacion: ComfyUI `user/quant_ablation/ppl_eval.py`
