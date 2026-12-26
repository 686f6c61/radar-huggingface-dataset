# Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-4.0bpw

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-4.0bpw es una cuantizacion en formato EXL3 de 4.0 bits por peso (receta SC, codebook `mul1`) del modelo multimodal OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, realizada por Honkware. El modelo base es un modelo de lenguaje y vision de 30B orientado a generacion de codigo agentico, uso de herramientas y conversacion, con la censura habitual eliminada por el autor original. Esta version cuantizada ocupa 17,8 GB en disco y requiere unos 12,7 GiB de VRAM en inferencia, lo que permite ejecutarlo en GPUs de consumo de 16 GB con margen.

La relevancia de esta ficha radica en que ofrece una via practica para desplegar un modelo de 30B multimodal en hardware modesto mediante ExLlamaV3, con una perdida de perplejidad de solo +0,49% respecto al modelo sin cuantizar (PPL 6,12 frente a 6,09 en `wiki2, 10x2048`). El repositorio incluye el archivo `quantization_config.json` con la receta completa y se integra con TabbyAPI, text-generation-webui y la API Python de ExLlamaV3, ademas de soportar decodificacion especulativa con drafters DFlash-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), detalles internos no disponibles |
| Parametros totales | 8.873.384.320 (segun metadatos del Hub; el nombre del modelo indica 30B, discrepancia no aclarada) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3, 4.0 bits por peso (receta SC, codebook `mul1`); existen versiones hermanas de 2.0, 2.5, 3.0, 3.5, 5.0 y 6.0 bpw |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato EXL3 (requiere ExLlamaV3) |

| Parametro adicional | Valor |
|---|---|
| Tamano del repositorio | 17,8 GB |
| VRAM estimada | 12,7 GiB |
| Libreria de inferencia | exllamav3 (>= 1.7.5 / 1.7.6) |
| Pipeline | image-text-to-text |
| Modelo base | OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored |
| Descargas / likes | 190 / 1 |
| Fecha de creacion | 2026-12-20 |

## Arquitectura y entrenamiento

La informacion disponible solo describe la cuantizacion: formato EXL3 con 4.0 bits por peso, codebook `mul1` con tasas semi-enteras, atencion con tying fusionado de Q/K/V/G y un suelo de `>= 4` bits para la atencion completa NoPE. El modelo es multimodal (image-text-to-text) y esta etiquetado para codigo agentico y uso de herramientas. No se detallan la arquitectura interna (tipo de transformer, atencion, capas), el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. El autor original es OpenUncensored, que publica la variante "Uncensored" del modelo Muse-Glimmer 1.5.

La innovacion practica de esta publicacion es la receta de cuantizacion calibrada: segun la tabla del autor, a 4.0 bpw la perplejidad apenas cambia (+0,49%) y la KL media es 0,0249, con KL p95 de 0,1017, medido en `wiki2, 10x2048` frente a la referencia sin cuantizar (PPL 6,09). El repositorio tambien documenta el uso de decodificacion especulativa DFlash-2 con drafters assistant de distintos tamanos.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline image-text-to-text).
- Comprension de imagenes y texto combinados (entrada multimodal).
- Generacion de codigo en contexto agentico (`agentic-coding`).
- Uso de herramientas y function calling (`tool-use`).
- Razonamiento multi-paso para agentes.
- Modelo "uncensored": el autor original ha reducido las restricciones de contenido, lo que afecta al comportamiento en prompts sensibles.
- Capacidades multilingues: no disponibles en la informacion.
- Modo thinking u otras capacidades especiales: no disponibles.

## Casos de uso

- Asistente de programacion local: el modelo puede generar y revisar codigo con tool calling integrado, ejecutandose en una GPU de 16 GB gracias a sus 12,7 GiB de VRAM, lo que permite mantener el codigo dentro de la maquina del desarrollador.
- Agentes autonomos de resolucion de tareas: el etiquetado `agentic-coding` y `tool-use` lo hace adecuado para pipelines donde el modelo invoca herramientas externas en varios pasos.
- Analisis de capturas y documentos con imagenes: al ser image-text-to-text, puede procesar pantallazos, diagramas o imagenes junto con texto en un mismo flujo conversacional.
- Servidor compatible con OpenAI: mediante TabbyAPI se expone una API HTTP compatible con clientes OpenAI, util para sustituir llamadas a la nube en prototipos internos.
- Chat local en estacion de trabajo: text-generation-webui con el loader ExLlamaV3 permite usar el modelo como interfaz de chat sin salir del equipo.
- Experimentacion con cuantizacion: la coleccion de versiones de 2.0 a 6.0 bpw permite medir el compromiso entre VRAM y calidad (KL y PPL documentados) para elegir el punto adecuado.
- Despliegue con decodificacion especulativa: combinado con un drafter DFlash-2 de 1,4 a 2,4 GB se puede reducir la latencia en GPUs de 16-24 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor proporciona metricas de calidad de cuantizacion frente al modelo sin cuantizar (evaluadas en `wiki2, 10x2048`, PPL de referencia 6,09):

| BPW (SC) | Tamano | VRAM | med KL | mean KL | p95 KL | PPL | Delta PPL |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2.0 | 11,4 GB | 6,8 GiB | 0,1015 | 0,2701 | 1,0544 | 7,52 | +23,38% |
| 2.5 | 13,1 GB | 8,3 GiB | 0,0395 | 0,1217 | 0,4812 | 6,63 | +8,72% |
| 3.0 | 14,6 GB | 9,8 GiB | 0,0195 | 0,0626 | 0,2333 | 6,33 | +3,90% |
| 3.5 | 16,2 GB | 11,4 GiB | 0,0101 | 0,0350 | 0,1347 | 6,20 | +1,79% |
| **4.0** | **17,8 GB** | **12,7 GiB** | **0,0057** | **0,0249** | **0,1017** | **6,12** | **+0,49%** |
| 5.0 | 20,9 GB | 15,7 GiB | 0,0018 | 0,0082 | 0,0316 | 6,12 | +0,34% |
| 6.0 | 24,1 GB | 18,6 GiB | 0,0005 | 0,0149 | 0,0342 | 6,03 | -1,00% |

## Requisitos de hardware

- VRAM estimada: 12,7 GiB para esta version de 4.0 bpw, segun el autor. El repositorio ocupa 17,8 GB en disco.
- GPU recomendadas: GPUs NVIDIA con al menos 16 GB de VRAM (RTX 4080, RTX 4090, RTX 5080, A4000, L4). Con 24 GB (RTX 3090, RTX 4090, A10) hay margen para contexto largo y un drafter especulativo de hasta 2,4-3,0 GB.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o superiores; para 12 GB habria que bajar a 3.0 bpw (9,8 GiB) o 2.5 bpw (8,3 GiB), con la perdida de calidad correspondiente.
- Opciones de despliegue: TabbyAPI (servidor HTTP compatible con OpenAI), text-generation-webui con loader ExLlamaV3, API Python de ExLlamaV3 (>= 1.7.6). No es compatible con llama.cpp, Ollama ni TGI, ya que el formato EXL3 requiere ExLlamaV3.
- Latencia y throughput: no disponibles en la informacion proporcionada. La decodificacion especulativa DFlash-2 con drafters assistant (1,4-3,0 GB EXL3 o 5,5 GB BF16) es la via documentada para reducir latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-4.0bpw (este) | 8.873.384.320 (metadatos Hub; nombre 30B) | no disponible | EXL3 4.0 bpw, 12,7 GiB VRAM | Apache 2.0 | Hugging Face (Honkware) |
| Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-2.0bpw | misma base | no disponible | EXL3 2.0 bpw, 6,8 GiB VRAM, delta PPL +23,38% | Apache 2.0 | Hugging Face (Honkware) |
| Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-6.0bpw | misma base | no disponible | EXL3 6.0 bpw, 18,6 GiB VRAM, delta PPL -1,00% | Apache 2.0 | Hugging Face (Honkware) |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | modelo base sin cuantizar | no disponible | BF16 (repositorio base) | Apache 2.0 | Hugging Face (OpenUncensored) |

No se dispone de datos de benchmarks para comparar el rendimiento del modelo con alternativas de la misma categoria; la comparacion se limita a parametros, VRAM, calidad de cuantizacion y licencia.

## Limitaciones y advertencias

- Modelo "uncensored": el autor original ha eliminado o reducido las restricciones de seguridad, por lo que puede generar contenido sensible, ilegal o inapropiado sin los filtros habituales. Es responsabilidad del desplegador aplicar moderacion.
- Riesgo de alucinacion: no hay datos publicados sobre tasas de alucinacion; como todo modelo generativo, puede inventar hechos o codigo.
- Discrepancia de parametros: los metadatos del Hub indican 8.873.384.320 parametros mientras el nombre del modelo indica 30B; conviene verificar la arquitectura real en el repo del modelo base antes de planificar el despliegue.
- Idiomas y longitud de contexto no documentados: no se puede asumir un contexto largo ni un soporte multilingue solido.
- Compatibilidad restringida: el formato EXL3 solo funciona con ExLlamaV3 y sus derivados (TabbyAPI, text-generation-webui); no es portable a llama.cpp, Ollama, vLLM ni TGI.
- Cuantizacion a 4 bits: aunque la perdida de PPL es baja (+0,49%), puede degradar tareas sensibles a precision como matematicas o generacion de codigo; los datos de KL solo se midieron en texto (`wiki2`), no en modalidad imagen.
- Licencia Apache 2.0 en este repo: conviene verificar la licencia del modelo base OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, ya que la cuantizacion hereda las obligaciones del original.
- `inference: false` en la model card: el repo no esta pensado para cargarse con la libreria `transformers` del Hub, sino con el loader ExLlamaV3.
- Poca traccion: 190 descargas y 1 like en el momento de la consulta; no hay informes de la comunidad sobre estabilidad en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-4.0bpw
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Coleccion de cuantizaciones SC: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-uncensored-exl3-sc-6b273fa211a248fd09b9e3ba
- Coleccion Base SC: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-sc-6b273f9fa3e4fc79afbf9046
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
- Versiones hermanas: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-2.0bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-2.5bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-3.0bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-3.5bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-5.0bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-6.0bpw
- Drafters DFlash-2: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw, https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
