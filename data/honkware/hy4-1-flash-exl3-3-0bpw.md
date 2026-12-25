# Honkware/Hy4.1-flash-exl3-3.0bpw

## Resumen

Hy4.1-flash-exl3-3.0bpw es una cuantizacion en formato EXL3 (ExLlamaV3) del modelo multimodal tencent/Hy4.1-flash, realizada por Honkware mediante su herramienta pack-llama. El modelo base es un MoE de arquitectura Hunyuan con 155.000 millones de parametros en el tronco, una tabla Engram de 63.500 millones y una torre de vision ViT, lo que lo convierte en un modelo image-text-to-text de gran escala.

La cuantizacion reduce el peso a 3,0 bits por peso (3,13 bpw efectivos, configuracion H6) con un footprint de 88,1 GB y unos 56,4 GiB de VRAM en GPU, excluyendo la tabla Engram cuantizada (K=3) que ExLlamaV3 mantiene en RAM del sistema. El objetivo es hacer viable la inferencia local de un modelo de este tamano en hardware de gama alta con una perdida de calidad medida y acotada: KL de 0,1066 en wiki2 y un incremento de perplejidad del 6,38 % frente a BF16.

Es relevante porque demuestra que un MoE multimodal de 155B puede ejecutarse en una unica GPU de 80 GB (o en configuraciones multi-GPU) con una degradacion controlada, y porque la receta de cuantizacion (asignacion de bits sensible a la sensibilidad, polish ridge y escalas automaticas) esta documentada y es reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Hunyuan) + tabla Engram + torre de vision ViT |
| Parametros totales | 31.414.950.989 segun metadatos del Hub (el modelo base se describe como 155B MoE + 63,5B Engram + ViT) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 (mul1), 3,0 bpw (3,13 efectivos), H6, vision tower a 6 bits, Engram K=3 |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4.1-flash es un transformer de mezcla de expertos (MoE) con una tabla Engram de 63,5B parametros y una torre de vision ViT para entrada image-text-to-text. La cuantizacion EXL3 se aplica con asignacion de bits sensible a la sensibilidad y un paso de polish ridge, con escalas generadas automaticamente; la cabeza MTP DFly2-LC del modelo base se omite (`dfly_num_hidden_layers: 0`) porque exllamav3 v1.7.5 no la soporta, de modo que texto y vision cargan de serie en exllamav3 >= 1.7.5.

No se dispone de datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada. La innovacion tecnica destacable de esta ficha es la propia cuantizacion: la tabla Engram se mantiene en RAM del sistema (K=3) y ExLlamaV3 la transmite por streaming, lo que reduce la VRAM necesaria a 56,4 GiB.

## Capacidades

- Generacion de texto conversacional y multimodal image-text-to-text (pipeline declarado: image-text-to-text).
- Razonamiento y codigo: capacidades propias del modelo base, no detalladas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no listados).
- Capacidad especial: torre de vision ViT cuantizada a 6 bits para entrada de imagenes.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local de un MoE multimodal de 155B en una GPU de 80 GB: con 56,4 GiB de VRAM y la tabla Engram en RAM, el modelo cabe en una A100/H100 de 80 GB o en una RTX 5090 de 32 GB no, pero si en configuraciones multi-GPU consumer; se usaria para chat multimodal con privacidad de datos.
- Servidor compatible con OpenAI: mediante TabbyAPI se expone una API HTTP drop-in para clientes OpenAI, util para integrar el modelo en aplicaciones existentes sin cambiar el codigo cliente.
- Asistente de vision por computador en local: la torre ViT a 6 bits permite describir imagenes, extraer texto de capturas o analizar documentos escaneados sin enviar datos a la nube.
- Chat UI local: con text-generation-webui (loader ExLlamaV3) se monta una interfaz de chat para pruebas y evaluacion cualitativa del modelo.
- Embedding en pipelines Python: la API directa de ExLlamaV3 permite integrar el modelo en scripts de procesamiento por lotes de texto e imagen.
- Evaluacion de cuantizaciones: la receta y las metricas KL/PPL publicadas permiten comparar 2,0, 3,0, 3,5 y 4,0 bpw para elegir el punto de equilibrio calidad/VRAM en un despliegue concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Si se publican metricas de cuantizacion frente a BF16:

| Build | Footprint | wiki2 KL | wiki2 PPL (delta) | self-gen KL | self-gen PPL (delta) |
|---|---|---|---|---|---|
| 2,0 bpw (H5) | 60,9 GB / 38,5 GiB VRAM | 0,2872 | 8,99 (+14,53 %) | 0,1545 | 1,99 (+15,62 %) |
| 3,0 bpw (H6, esta) | 88,1 GB / 56,4 GiB VRAM | 0,1066 | 8,35 (+6,38 %) | 0,0440 | 1,79 (+4,05 %) |
| 3,5 bpw (H6) | 105,8 GB / 65,6 GiB VRAM | 0,0587 | 8,04 (+2,38 %) | 0,0231 | 1,75 (+2,05 %) |
| 4,0 bpw (H6) | 115,5 GB / 74,6 GiB VRAM | 0,0399 | 7,84 (-0,19 %) | 0,0140 | 1,70 (-1,19 %) |

Referencias BF16: PPL 7,85 en wiki2 (32x2048) y 1,72 en self-gen, medidas con qbench.

## Requisitos de hardware

- VRAM estimada: 56,4 GiB en GPU para esta cuantizacion de 3,0 bpw, mas la tabla Engram cuantizada (K=3) residente en RAM del sistema.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU que sumen al menos 56,4 GiB de VRAM; en consumer, una RTX 4090 (24 GB) no es suficiente por si sola y requeriria varias GPU o el build de 2,0 bpw (38,5 GiB VRAM), que tampoco cabe en una sola consumer.
- Opciones de despliegue: ExLlamaV3 (API Python), TabbyAPI (servidor HTTP compatible con OpenAI) y text-generation-webui (loader ExLlamaV3). No es compatible con llama.cpp, Ollama ni TGI por el formato EXL3.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-exl3-3.0bpw (esta) | 31,4B en metadatos Hub (base 155B MoE + 63,5B Engram + ViT) | no disponible | KL 0,1066 en wiki2 frente a BF16 | other | Hugging Face, formato EXL3 |
| Hy4.1-flash-exl3-2.0bpw | mismo base | no disponible | KL 0,2872 en wiki2 | other | Hugging Face, 60,9 GB |
| Hy4.1-flash-exl3-3.5bpw | mismo base | no disponible | KL 0,0587 en wiki2 | other | Hugging Face, 105,8 GB |
| tencent/Hy4.1-flash (BF16) | 155B MoE + 63,5B Engram + ViT | no disponible | referencia PPL 7,85 (wiki2) | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3,0 bpw introduce una degradacion medible: +6,38 % de perplejidad en wiki2 y +4,05 % en self-gen respecto a BF16.
- La cabeza MTP DFly2-LC del modelo base se omite (`dfly_num_hidden_layers: 0`), por lo que no se dispone de decodificacion especulativa con esa cabeza.
- Requiere exllamav3 >= 1.7.5; no funciona con llama.cpp, Ollama ni TGI.
- La tabla Engram se mantiene en RAM del sistema, lo que exige memoria host adicional no contabilizada en los 56,4 GiB de VRAM.
- Licencia "other": deben revisarse los terminos del modelo base tencent/Hy4.1-flash antes de uso comercial.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingue.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card; aplican los del modelo base.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/Honkware/Hy4.1-flash-exl3-3.0bpw
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Coleccion de variantes EXL3: https://huggingface.co/collections/Honkware/hy41-flash-exl3-6b2d1b14c9173d0a8bf9cc8d
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- pack-llama: https://github.com/Honkware/pack-llama
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
- Variante 2,0 bpw: https://huggingface.co/Honkware/Hy4.1-flash-exl3-2.0bpw
- Variante 3,5 bpw: https://huggingface.co/Honkware/Hy4.1-flash-exl3-3.5bpw
- Variante 4,0 bpw: https://huggingface.co/Honkware/Hy4.1-flash-exl3-4.0bpw
