# eastmoe/Huihui-Qwen3.6-35B-A3B-Comfy

## Resumen

Huihui-Qwen3.6-35B-A3B-Comfy es un conjunto de exportaciones en formato Safetensors de un solo archivo del modelo Huihui-Qwen3.6-35B-A3B-abliterated, que a su vez deriva del Qwen3.6-35B-A3B de Alibaba. Lo publica el usuario eastmoe bajo licencia Apache 2.0 y su proposito es empaquetar el modelo como text encoder para flujos de trabajo de ComfyUI, manteniendo embebido el tokenizer, la cabeza de lenguaje, la torre de vision y la cabeza de borrador MTP.

El modelo subyacente es un transformer de arquitectura MoE con 35B parametros totales y 3B activos por token, segun indica su denominacion. La variante "abliterated" de huihui-ai implica que se han eliminado o atenuado los mecanismos de rechazo del modelo original, lo que afecta directamente a su comportamiento en produccion. La anchura de condicionamiento declarada es de 2.048.

Su relevancia actual es acotada: no es un modelo para inferencia general sino un artefacto de integracion para ComfyUI, con variantes cuantizadas orientadas a reducir huella de memoria en GPU. El repositorio ocupa 323,4 GB e incluye ocho variantes de precision y cuantizacion distintas, desde BF16 hasta NVFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (segun denominacion 35B-A3B), con torre de vision y cabeza MTP |
| Parametros totales | 35B (segun denominacion del modelo) |
| Parametros activos | 3B (segun denominacion del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, FP16, INT8 ConvRot, MXFP8, W6A8, W6A16, NVFP4, W4A8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (archivo unico, tokenizer embebido) |

## Arquitectura y entrenamiento

La informacion disponible no detalla el proceso de entrenamiento del modelo original ni de la variante abliterated. Por la nomenclatura y los tags, se trata de un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos, con 40 capas segun la referencia al loader de ComfyUI para "40-layer Qwen3.5/3.6 35B-A3B MoE text encoder". El modelo incorpora una torre de vision y una cabeza de borrador MTP (multi-token prediction), que en el contexto de ComfyUI se emplea como text encoder para condicionamiento.

El proceso de abliteration aplicado por huihui-ai consiste en modificar los pesos para eliminar direcciones de activacion asociadas a rechazos, lo que altera el comportamiento del modelo respecto al original. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y condicionamiento para modelos generativos en ComfyUI.
- Procesamiento multimodal: el export retiene la torre de vision, por lo que puede procesar entradas de imagen ademas de texto.
- Codificacion de prompts como text encoder con anchura de condicionamiento de 2.048.
- Capacidad de borrador MTP para decodificacion especulativa, segun la cabeza incluida.
- Comportamiento sin rechazos (abliterated): el modelo no aplica las negativas del original ante peticiones sensibles.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Condicionamiento de texto en ComfyUI: colocar una variante en `ComfyUI/models/text_encoders/` y seleccionarla en un CLIP Loader para alimentar flujos de generacion de imagen o video. La anchura de 2.048 y la torre de vision lo hacen adecuado para prompts multimodales.
- Flujos de imagen a imagen o controlnet con prompt textual: el modelo puede codificar simultaneamente instrucciones de texto e imagenes de referencia gracias a la torre de vision retenida.
- Despliegue en GPU con memoria limitada: las variantes NVFP4 (20,16 GiB) y W4A8 (20,28 GiB) permiten ejecutar el text encoder en tarjetas de 24 GB, con un coste de perplejidad de en torno al 6 % frente a BF16.
- Investigacion sobre abliteration: util para estudiar el efecto de la eliminacion de rechazos en un MoE de 35B dentro de un pipeline de generacion visual, comparando variantes cuantizadas con la linea base BF16.
- Prototipado de pipelines generativos con cuantizacion mixta: las variantes W6A8 y W6A16 (28,42 GiB) permiten evaluar el equilibrio entre precision y memoria en un entorno ComfyUI con soporte de banco de expertos cuantizado.
- Evaluacion de perplejidad comparada: el modelo card publica mediciones sobre WikiText-2 que permiten reproducir el analisis de degradacion por cuantizacion en un MoE de este tamano.

## Benchmarks y rendimiento

El model card publica unicamente perplejidad sobre 1.020 predicciones next-token extraidas de cuatro ventanas de 256 tokens del split de test raw de WikiText-2, con computo FP16 en una Tesla V100.

| Variante | Tamano | PPL | Cambio vs. BF16 |
|---|---:|---:|---:|
| BF16 | 66,98 GiB | 10,00382 | linea base |
| FP16 | 66,98 GiB | 10,04033 | +0,36 % |
| INT8 ConvRot | 34,53 GiB | 10,04193 | +0,38 % |
| MXFP8 | 35,43 GiB | 9,99373 | -0,10 % |
| W6A8 | 28,42 GiB | 10,05618 | +0,52 % |
| W6A16 | 28,42 GiB | 10,03604 | +0,32 % |
| NVFP4 | 20,16 GiB | 10,63571 | +6,32 % |
| W4A8 | 20,28 GiB | 10,60708 | +6,03 % |

Los pesos de origen dieron 10,04991 PPL con computo BF16 sobre la misma muestra. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde 20,16 GiB (NVFP4) y 20,28 GiB (W4A8) hasta 66,98 GiB (BF16/FP16), pasando por 28,42 GiB (W6A8/W6A16), 34,53 GiB (INT8 ConvRot) y 35,43 GiB (MXFP8).
- GPU recomendadas: A100 o H100 para BF16/FP16 y variantes de 8 bits; RTX 4090 (24 GB) para NVFP4 y W4A8; tarjetas de 40 GB o mas para INT8 ConvRot y MXFP8.
- Cabe en GPU de consumo: si, en RTX 4090 o similares de 24 GB con las variantes NVFP4 y W4A8; las variantes W6 requieren 32 GB o mas.
- Opciones de despliegue: ComfyUI con build que incluya el loader de text encoder MoE de 40 capas Qwen3.5/3.6 35B-A3B y soporte de banco de expertos cuantizado. No se documentan opciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. La medicion de perplejidad se realizo en una Tesla V100 con dequantizacion de pesos MXFP8, NVFP4 y expertos MoE cuantizados para el computo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3.6-35B-A3B-Comfy | 35B totales / 3B activos | no disponible | Apache 2.0 | Safetensors (8 variantes) | Export para ComfyUI, abliterated |
| huihui-ai/Huihui-Qwen3.6-35B-A3B-abliterated | 35B totales / 3B activos | no disponible | no disponible | no disponible | Modelo base sin empaquetar para ComfyUI |
| Qwen/Qwen3.6-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | no disponible | Modelo original con rechazos intactos |

No se dispone de datos de rendimiento comparado (MMLU, HumanEval u otros) para establecer una comparativa cuantitativa entre estas variantes.

## Limitaciones y advertencias

- Modelo abliterated: se han eliminado los mecanismos de rechazo, por lo que puede generar contenido que el modelo original bloquearia. No es adecuado para aplicaciones de cara al publico sin filtros externos.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; la perplejidad no mide veracidad.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en conversaciones o prompts largos.
- Idiomas soportados no documentados: no se puede confirmar cobertura multilingue.
- Dependencia de una build especifica de ComfyUI con soporte de loader MoE de 40 capas y banco de expertos cuantizado; sin ella, el modelo no es utilizable.
- Las variantes NVFP4 y W4A8 degradan la perplejidad en torno al 6 % frente a BF16, lo que puede afectar a la calidad del condicionamiento.
- Repositorio de 323,4 GB: requiere espacio en disco considerable incluso usando una sola variante.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado por un modelo sin rechazos recae en el desplegador.
- Sin descargas registradas en el momento de la consulta y solo 2 likes: ecosistema de validacion practicamente inexistente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/eastmoe/Huihui-Qwen3.6-35B-A3B-Comfy
- Variantes en `text_encoders`: https://huggingface.co/eastmoe/Huihui-Qwen3.6-35B-A3B-Comfy/tree/main/text_encoders
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen3.6-35B-A3B-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
