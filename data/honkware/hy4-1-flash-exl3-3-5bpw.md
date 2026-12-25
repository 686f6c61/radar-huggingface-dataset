# Honkware/Hy4.1-flash-exl3-3.5bpw

## Resumen

Hy4.1-flash-exl3-3.5bpw es una cuantizacion en formato EXL3 (ExLlamaV3) del modelo tencent/Hy4.1-flash, realizada por Honkware con su herramienta pack-llama. El modelo base es un MoE multimodal de 155B de parametros totales (mas 63,5B de tablas Engram y una torre ViT de vision) orientado a tareas image-text-to-text y conversacionales. Esta version concreta comprime los pesos a 3,5 bits por peso (3,64 bpw efectivos, cabecera a 6 bits) para reducir el espacio en disco a 105,8 GB y el uso de VRAM a unos 65,6 GiB.

La relevancia de esta ficha radica en que permite ejecutar un MoE multimodal de gran tamano en hardware de gama alta pero no de datacenter, mediante cuantizacion sensible a la sensibilidad de cada capa y un pulido posterior a la cuantizacion. Segun las mediciones del autor con qbench, la perdida de calidad frente a BF16 es de un +2,38% de perplejidad en wiki2 (PPL 8,04 frente a 7,85 de referencia) y un +2,05% en self-gen.

Es importante senalar que la model card indica explicitamente `inference: false` y que la cuantizacion omite la cabeza MTP DFly2-LC (`dfly_num_hidden_layers: 0`) porque exllamav3 v1.7.5 aun no la soporta; el texto y la vision cargan con exllamav3 >= 1.7.5, pero la tabla Engram cuantizada (K=4) reside en RAM del sistema y se transmite desde ahi.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (transformer MoE + torre ViT de vision + tablas Engram) |
| Parametros totales | 36.322.286.669 segun metadatos del Hub; la model card describe el base como 155B MoE + 63,5B Engram + ViT |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 (mul1), 3,5 bpw (3,64 efectivos), cabecera a 6 bits, vision a 6 bits, Engram K=4 en CPU |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (formato EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4.1-flash combina una arquitectura MoE con una torre de vision ViT y tablas Engram, lo que le permite procesar entradas image-text-to-text ademas de texto puro. La cuantizacion EXL3 de Honkware emplea asignacion de bits sensible a la sensibilidad de cada capa, cabecera a 6 bits y un pulido posterior (`pack-llama --effort max --polish ridge --out-scales auto`) para minimizar la degradacion de calidad. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

Una innovacion tecnica destacable es la omision de la cabeza MTP DFly2-LC (`dfly_num_hidden_layers: 0`), que exllamav3 v1.7.5 no soporta, de modo que el modelo carga texto y vision sin modificaciones en esa version del runtime. Las tablas Engram cuantizadas con K=4 permanecen en RAM del sistema y ExLlamaV3 las transmite desde ahi, por lo que el uso de VRAM indicado (65,6 GiB) no las incluye.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline image-text-to-text, tag conversational).
- Procesamiento de imagenes y texto conjunto mediante la torre ViT de vision.
- Razonamiento y generacion de codigo: no hay datos especificos en la informacion disponible sobre benchmarks de codigo o matematicas.
- Soporte de tool calling y function calling: no confirmado en la model card.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la model card.
- Capacidades multilingues: no disponibles (idiomas no especificados).
- Modo thinking: no disponible.
- Carga en exllamav3 >= 1.7.5 con texto y vision operativos; la cabeza MTP DFly2-LC no esta incluida.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imagenes adjuntas (capturas, fotos de producto) gracias a la torre ViT y al pipeline image-text-to-text, aunque la longitud de contexto no esta documentada.
- Analisis de documentos con imagenes: extraccion de informacion de capturas, graficos o formularios combinando vision y generacion de texto en un unico modelo.
- Asistentes locales de escritorio: despliegue en una workstation con 80 GiB de VRAM mediante TabbyAPI con API compatible con OpenAI, sin depender de servicios en la nube.
- Generacion de codigo asistida: el modelo base es MoE de gran tamano, pero al no haber datos de benchmarks de codigo en la informacion disponible, su idoneidad para este caso debe validarse empiricamente antes de llevarlo a produccion.
- Investigacion sobre cuantizacion: comparar la calidad de EXL3 a 3,5 bpw frente a 2,0, 3,0 y 4,0 bpw (datos de KL y PPL publicados por el autor) para estudiar el compromiso entre tamano y fidelidad.
- Prototipado de agentes multimodales: usar la API Python de ExLlamaV3 para integrar el modelo en pipelines propios que combinen texto e imagen, teniendo en cuenta que las tablas Engram se transmiten desde RAM del sistema.

## Benchmarks y rendimiento

La model card publica mediciones de cuantizacion con qbench frente a BF16 (wiki2 templated 32x2048, PPL de referencia 7,85; self-gen, PPL de referencia 1,72):

| Build | Huella | VRAM | KL wiki2 | PPL wiki2 (delta) | KL self-gen | PPL self-gen (delta) |
|---|---|---|---|---|---|---|
| 2,0 bpw H5 | 60,9 GB | 38,5 GiB | 0,2872 | 8,99 (+14,53%) | 0,1545 | 1,99 (+15,62%) |
| 3,0 bpw H6 | 88,1 GB | 56,4 GiB | 0,1066 | 8,35 (+6,38%) | 0,0440 | 1,79 (+4,05%) |
| 3,5 bpw H6 (esta) | 105,8 GB | 65,6 GiB | 0,0587 | 8,04 (+2,38%) | 0,0231 | 1,75 (+2,05%) |
| 4,0 bpw H6 | 115,5 GB | 74,6 GiB | 0,0399 | 7,84 (-0,19%) | 0,0140 | 1,70 (-1,19%) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 65,6 GiB segun la model card, sin contar las tablas Engram cuantizadas (K=4) que residen en RAM del sistema.
- GPU recomendadas: no especificadas por el autor; por el uso de VRAM, encajan tarjetas de 80 GiB (A100 80GB, H100 80GB) o configuraciones multi-GPU.
- Cabe en consumer GPU: no en tarjetas de 24 GB (RTX 4090) ni de 48 GB; la variante de 2,0 bpw (38,5 GiB de VRAM) tampoco cabe en una unica consumer GPU.
- Opciones de despliegue: TabbyAPI (servidor HTTP compatible con OpenAI), text-generation-webui con loader ExLlamaV3, y la API Python de ExLlamaV3; requiere exllamav3 >= 1.7.5.
- Latencia y throughput estimados: no disponibles.
- Almacenamiento: 105,8 GB para el repositorio completo.

## Comparativa con modelos similares

Dentro de la misma coleccion de cuantizaciones del autor:

| Modelo | bpw | Huella | VRAM | PPL wiki2 (delta) | Licencia |
|---|---|---|---|---|---|
| Hy4.1-flash-exl3-2.0bpw | 2,0 | 60,9 GB | 38,5 GiB | 8,99 (+14,53%) | other |
| Hy4.1-flash-exl3-3.0bpw | 3,0 | 88,1 GB | 56,4 GiB | 8,35 (+6,38%) | other |
| Hy4.1-flash-exl3-3.5bpw (esta) | 3,5 | 105,8 GB | 65,6 GiB | 8,04 (+2,38%) | other |
| Hy4.1-flash-exl3-4.0bpw | 4,0 | 115,5 GB | 74,6 GiB | 7,84 (-0,19%) | other |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La model card marca `inference: false`: el autor no garantiza la inferencia en todas las configuraciones y la carga depende de exllamav3 >= 1.7.5.
- La cabeza MTP DFly2-LC esta omitida (`dfly_num_hidden_layers: 0`), por lo que no hay decodificacion especulativa MTP disponible.
- Las tablas Engram cuantizadas (K=4) residen en RAM del sistema; el sistema necesita RAM suficiente ademas de la VRAM indicada.
- Licencia "other": deben revisarse los terminos del modelo base tencent/Hy4.1-flash antes de cualquier uso comercial.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Idiomas soportados y longitud de contexto: no disponibles, lo que impide garantizar comportamiento multilingue o conversaciones de contexto largo.
- No hay benchmarks de tareas (MMLU, HumanEval, GSM8K) publicados; la unica evaluacion disponible es de perplejidad y KL frente a BF16.
- El delta de perplejidad de +2,38% en wiki2 implica una degradacion medible frente al modelo sin cuantizar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Honkware/Hy4.1-flash-exl3-3.5bpw
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Coleccion de variantes EXL3: https://huggingface.co/collections/Honkware/hy41-flash-exl3-6b2d1b14c9173d0a8bf9cc8d
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- pack-llama: https://github.com/Honkware/pack-llama
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
