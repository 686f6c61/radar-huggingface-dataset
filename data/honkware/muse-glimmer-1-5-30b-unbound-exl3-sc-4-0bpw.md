# Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-4.0bpw

## Resumen

Muse-Glimmer-1.5-30B-Unbound-exl3-SC-4.0bpw es una cuantización de 4,0 bits por peso (bpw) en formato EXL3 del modelo multimodal nokeepai/Muse-Glimmer-1.5-30B-Unbound, publicada por Honkware el 23 de diciembre de 2026. Se construye con ExLlamaV3 (exllamav3) y la herramienta pack-llama, aplicando una calibración autogenerada al 85/15 y asignación por sondas («Self-Calibrated / probe-allocated», SC/P) con cuantización YAQA de dos lados.

El propósito del artefacto es reducir la huella del modelo base de ~30 000 millones de parámetros (en realidad, según los metadatos del Hub, los pesos almacenados suman 8 872 638 848 parámetros en el build cuantizado) a 17,8 GB de repo y unos 12,7 GiB de VRAM, para ejecutarlo en GPUs de consumo con inferencia de imagen y texto a texto (pipeline `image-text-to-text`).

La relevancia radica en que permite desplegar un modelo multimodal de gran tamaño en una única GPU de gama alta para consumidores (24 GB de VRAM) manteniendo una deriva casi nula frente a BF16: KL de 0,0149 en `wiki2` y de 0,0115 en `self-gen`, con PPL de 6,58 (+1,05 %) y 1,63 (+0,91 %) respectivamente, según la evaluación `qbench` del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal de tipo image-text-to-text; el formato EXL3 no implica arquitectura concreta) |
| Parametros totales | 8 872 638 848 de pesos almacenados en este build cuantizado según metadatos del Hub; el nombre del modelo base indica ~30B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 4,0 bpw (`H6`), autocalibrada SC/P, con YAQA de dos lados |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato EXL3 de ExLlamaV3), librería `exllamav3` |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna ni sobre el entrenamiento del modelo base Muse-Glimmer-1.5-30B-Unbound: la model card del build cuantizado no los documenta. El artefacto es exclusivamente una cuantización post-entrenamiento en formato EXL3 (ExLlamaV3) realizada con pack-llama, de tipo «self-calibrated + probe-allocated» (SC/P): la calibración usa una mezcla 85/15 de datos generales y generados por el propio modelo, y la asignación de bits se guía por sondas.

La innovación técnica destacable del build es la diferencia de objetivo de calibración: la variante «Standard» minimiza la deriva general en `wiki2`, mientras que SC/P minimiza la deriva en dominio (`self-gen`, traza generada por BF16). Esa calibración se evalúa contra la misma referencia BF16 en `qbench`: 32×2048 tokens en `wiki2` (PPL de referencia 6,51) y traza `self-gen` (PPL de referencia 1,61). No se documentan datos sobre tokens de entrenamiento, datos de entrenamiento, RLHF ni DPO.

## Capacidades

- Generación de texto e inferencia conversacional multi-turno.
- Procesamiento de imagen y texto a texto (pipeline `image-text-to-text`), es decir, entrada de imágenes y generación de texto.
- Capacidad de razonamiento y generación de contenido general, sin que la model card detalle las tareas concretas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, voz, decodificación especulativa): no disponible en la información proporcionada.

## Casos de uso

- Descripción automática de imágenes: integrar el modelo mediante ExLlamaV3 para generar leyendas y descripciones detalladas de fotografías en pipelines de catálogo o accesibilidad, aprovechando que el build ocupa ~12,7 GiB de VRAM y cabe en una GPU de consumo.
- Asistente conversacional multimodal local: desplegar una interfaz de chat que acepte imágenes y preguntas de seguimiento en equipos con una RTX 4090 o similar, sin depender de servicios en la nube.
- Etiquetado y extracción de información de documentos escaneados: usar la entrada de imagen para transcribir y estructurar contenido en aplicaciones de archivo o facturación, con la ventaja de ejecución privada en local.
- Moderación de contenido con contexto visual: analizar capturas y publicaciones con imágenes para detectar contenido no deseado en un flujo automatizado, dado que la inferencia se puede ejecutar junto al servicio de moderación.
- Evaluación de cuantizaciones y pruebas de calidad: usar los datos de deriva KL/PPL de la ficha para comparar los builds de 2,5, 3,0, 3,5 y 4,0 bpw del mismo modelo y elegir el compromiso entre huella y fidelidad en un experimento de investigación.
- Prototipado de agentes con visión en entornos sin GPU de gama alta: el build de 4,0 bpw H6 (12,7 GiB) permite iterar en estaciones de trabajo de consumo antes de migrar a servidores con más VRAM.

## Benchmarks y rendimiento

Los únicos datos publicados son de fidelidad de la cuantización del propio autor (evaluación `qbench` frente a BF16, sin benchmarks de tareas como MMLU o HumanEval):

| Build | Huella | KL `wiki2` | PPL `wiki2` (Δ) | KL `self-gen` | PPL `self-gen` (Δ) |
|---|---|---|---|---|---|
| Standard 2,5 bpw H5 | 12,9 GB | 0,0778 | 6,87 (+5,40 %) | 0,1449 | 1,85 (+14,81 %) |
| Standard 3,0 bpw H5 | 14,5 GB | 0,0408 | 6,68 (+2,49 %) | 0,0646 | 1,70 (+5,67 %) |
| Standard 4,0 bpw H6 | 17,8 GB | 0,0096 | 6,55 (+0,51 %) | 0,0150 | 1,64 (+1,49 %) |
| SC/P 2,5 bpw H6 | 13,0 GB | 0,1214 | 7,17 (+9,99 %) | 0,0971 | 1,78 (+10,06 %) |
| SC/P 3,0 bpw H6 | 14,6 GB | 0,0583 | 6,81 (+4,54 %) | 0,0439 | 1,68 (+3,95 %) |
| SC/P 3,5 bpw H6 | 16,2 GB | 0,0275 | 6,63 (+1,80 %) | 0,0245 | 1,65 (+2,14 %) |
| **SC/P 4,0 bpw H6 (este)** | **17,8 GB** | **0,0149** | **6,58 (+1,05 %)** | **0,0115** | **1,63 (+0,91 %)** |
| SC/P 4,0 bpw H5 | 17,6 GB | 0,0158 | 6,58 (+1,04 %) | 0,0118 | 1,63 (+1,12 %) |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~12,7 GiB para los pesos a 4,0 bpw, más el overhead de contexto KV y del codificador de visión; en la práctica, se recomienda una GPU de 16 GB o más.
- GPU recomendadas: RTX 4090 (24 GB), RTX 5090, A100 40/80 GB, H100; también cabe en GPUs de 16 GB (RTX 4060 Ti 16 GB, RTX 4080) con contextos moderados.
- Cabe en GPU de consumo: sí, en RTX 4090 con holgura y en GPUs de 16 GB con margen ajustado.
- Opciones de despliegue: ExLlamaV3 (librería nativa del formato EXL3); no compatible con llama.cpp, Ollama ni TGI al estar en formato EXL3.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Unbound-exl3-SC-4.0bpw | 8 872 638 848 almacenados (~30B nominales) | no disponible | KL 0,0149 / 0,0115; PPL +1,05 % / +0,91 % frente a BF16 | Apache 2.0 | Hugging Face (175 descargas) |
| Muse-Glimmer-1.5-30B-Unbound-exl3-4.0bpw (Standard) | 8 872 638 848 almacenados | no disponible | KL 0,0096 / 0,0150; PPL +0,51 % / +1,49 % | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-Unbound (BF16, base) | ~30B | no disponible | Referencia (PPL 6,51 / 1,61) | no disponible | Hugging Face |
| Muse-Glimmer-1.5-30B-Unbound-exl3-SC-3.5bpw | 8 872 638 848 almacenados (aprox. 16,2 GB) | no disponible | KL 0,0275 / 0,0245; PPL +1,80 % / +2,14 % | Apache 2.0 | Hugging Face |

No se dispone de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El artefacto es una cuantización post-entrenamiento a 4,0 bpw: introduce una deriva medible frente a BF16 (KL de 0,0149 en `wiki2` y 0,0115 en `self-gen`), que puede afectar a tareas sensibles a la precisión numérica.
- La cuantización EXL3 no es compatible con llama.cpp, Ollama ni TGI; requiere ExLlamaV3 y, por tanto, una GPU CUDA o ROCm compatible.
- No se documentan sesgos, idiomas soportados ni rendimiento por tarea; la ficha no puede avalar calidad multilingüe ni conducta en dominios específicos.
- Riesgo de alucinación: no evaluado en la información disponible; debe considerarse en producción como en cualquier modelo generativo.
- Licencia Apache 2.0 en el build, pero la licencia y las condiciones del modelo base Muse-Glimmer-1.5-30B-Unbound no se detallan en la ficha; conviene verificarlas antes de un uso comercial.
- El repositorio tiene solo 175 descargas y 1 like: baja validación comunitaria, por lo que conviene ejecutar evaluaciones propias.
- El campo `inference: false` de la model card indica que el modelo no está habilitado para inferencia hospedada en el Hub; requiere descarga local.
- Los metadatos del Hub indican 8 872 638 848 parámetros en los pesos almacenados, en contradicción nominal con el «30B» del nombre; la discrepancia no queda aclarada en la documentación.

## Enlaces

- Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-4.0bpw
- Modelo base: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Colección de variantes: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-unbound-6b2c564d858bf807cc120ab2
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- pack-llama: https://github.com/Honkware/pack-llama
- Build Standard 4,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-4.0bpw
- Build SC/P 3,5 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-3.5bpw
