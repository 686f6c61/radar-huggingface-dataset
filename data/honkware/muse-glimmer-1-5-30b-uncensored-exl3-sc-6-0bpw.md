# Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-6.0bpw

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-6.0bpw es una cuantizacion en formato EXL3 a 6,0 bits por peso publicada por Honkware sobre el modelo base OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, un modelo multimodal de 30.000 millones de parametros (denominacion comercial) orientado a generacion de texto con entrada de imagen, codigo agentico y uso de herramientas. La cuantizacion se ha realizado con ExLlamaV3 y un codebook `mul1` de tasas semifraccionarias, con atencion Q/K/V/G fusionada y un suelo de atencion completa NoPE de al menos 4 bits.

El repositorio ocupa 24,1 GB en disco y la model card declara un requisito de 18,6 GiB de VRAM para la carga en formato EXL3, lo que permite ejecutar un modelo de esta escala en GPU de consumo de gama alta (24 GB) y en GPU de centro de datos de gama media. Frente al modelo sin cuantizar, la evaluacion en `wiki2` (10x2048) reporta una perplejidad de 6,03 frente a la referencia de 6,09 (-1,00%), con un KL medio de 0,0149 y un p95 de 0,0342.

La relevancia de esta publicacion radica en que combina una cuantizacion de alta fidelidad con un ecosistema de inferencia concreto (TabbyAPI, text-generation-webui y la API Python de ExLlamaV3 >= 1.7.6), ademas de un borrador DFlash-2 dedicado para decodificacion especulativa. El autor mantiene una coleccion de variantes desde 2,0 hasta 6,0 bpw, lo que permite ajustar el compromiso entre VRAM y fidelidad segun el hardware disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (etiqueta `muse_glimmer`); detalles internos de capas no disponibles |
| Parametros totales | 12.018.850.176 parametros en pesos del Hub; el nombre comercial indica 30B (discrepancia no explicada en la model card) |
| Parametros activos | no disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 (ExLlamaV3), 6,0 bits por peso en modo SC, codebook `mul1`, tasas semifraccionarias, atencion Q/K/V/G fusionada, suelo de atencion completa NoPE >= 4 bits; coleccion completa de 2,0 a 6,0 bpw en pasos de 0,5-1,0 bits |
| Idiomas soportados | no disponible (campo de idiomas vacio en el Hub) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3), libreria `exllamav3`; tamano del repo 24,1 GB; 18,6 GiB de VRAM declarados |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer multimodal de la familia `muse_glimmer`, etiquetado en el Hub con el pipeline `image-text-to-text` y con las etiquetas `multimodal`, `agentic-coding` y `tool-use`. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, mecanismo de atencion (mas alla de la mencion a atencion completa NoPE y a la fusion Q/K/V/G mencionada en la receta de cuantizacion), ni sobre el encoder visual. Tampoco se documentan los datos de entrenamiento, la composicion del dataset, el numero de tokens ni si hubo fases de RLHF o DPO.

El proceso de cuantizacion aplicado por Honkware si esta documentado: EXL3 con codebook `mul1` y tasas semifraccionarias, atencion Q/K/V/G fusionada y un suelo de 4 bits para la atencion completa NoPE. Los parametros completos de la receta estan incrustados en `quantization_config.json`. La evaluacion de perdida se realizo con `wiki2, 10x2048` frente a la referencia sin cuantizar (PPL 6,09), obteniendo PPL 6,03 en el punto de 6,0 bpw, KL mediana 0,0005, KL media 0,0149 y KL p95 0,0342. El autor demuestra que el punto de 6,0 bpw no presenta degradacion medible frente al BF16 en esta metrica.

## Capacidades

- Generacion de texto conversacional multi-turno (`conversational`).
- Comprension de imagen y texto combinados (`image-text-to-text`, `multimodal`).
- Programacion agentica (`agentic-coding`) y uso de herramientas (`tool-use`).
- Integracion con clientes OpenAI mediante TabbyAPI (servidor HTTP compatible con la API de OpenAI).
- Compatibilidad con decodificacion especulativa DFlash-2 usando borradores dedicados de 1,4 a 5,5 GB.
- Ejecucion local en GPU de consumo mediante ExLlamaV3 y text-generation-webui.
- No se documentan capacidades de audio, modo de razonamiento explicito ni etiquetas think en la informacion disponible.

## Casos de uso

- Asistente de programacion agentico en local: el modelo admite tool-use y agentic-coding, por lo que puede integrare en un bucle de agente que invoque herramientas (ejecucion de codigo, lectura de ficheros, consultas a APIs) con el servidor TabbyAPI como backend compatible con OpenAI.
- Revision de capturas y diagramas en un flujo de desarrollo: al aceptar entrada image-text-to-text, puede recibir una captura de una interfaz o un diagrama de arquitectura y generar texto descriptivo o codigo asociado.
- Servidor de inferencia interno para un equipo de desarrollo: con 18,6 GiB de VRAM y TabbyAPI, se puede desplegar un endpoint OpenAI-compatible en una sola GPU de 24 GB para prototipado y pruebas de integracion.
- Chat local con contexto multimodal: text-generation-webui con el loader ExLlamaV3 permite conversaciones con imagen adjunta en un entorno sin salida a internet.
- Aceleracion de latencia con decodificacion especulativa: emparejando el modelo con un borrador DFlash-2 de 6,0 bpw (2,4 GB) en exllamav3 >= 1.7.6 o TabbyAPI, se reduce la latencia de generacion en GPU con margen de VRAM.
- Ajuste del compromiso VRAM/fidelidad para entornos restringidos: la coleccion del autor permite usar variantes de 2,5 a 4,0 bpw en GPUs de 12-16 GB cuando no se dispone de 24 GB, aceptando un aumento de perplejidad documentado (+0,49% en 4,0 bpw; +8,72% en 2,5 bpw).
- Evaluacion comparativa de cuantizaciones: los datos de KL y PPL por punto de bpw publicados por el autor sirven como referencia para estudios de degradacion por cuantizacion en modelos multimodales de 30B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Unicamente se reportan metricas de fidelidad de la cuantizacion:

| Metrica | Valor |
|---|---|
| Perplejidad en `wiki2, 10x2048` (referencia sin cuantizar) | 6,09 |
| Perplejidad en `wiki2, 10x2048` (este repo, 6,0 bpw) | 6,03 (-1,00%) |
| KL mediana | 0,0005 |
| KL media | 0,0149 |
| KL p95 | 0,0342 |

## Requisitos de hardware

- VRAM declarada para este repo: 18,6 GiB (EXL3, 6,0 bpw, 24,1 GB en disco).
- GPU de centro de datos: A100 40 GB, H100 80 GB y L40S 48 GB ejecutan el modelo con holgura; A100 40 GB deja margen para contexto largo y borradores DFlash-2.
- GPU de consumo: cabe en tarjetas de 24 GB (RTX 4090, RTX 3090) con 18,6 GiB de pesos, aunque el cabeza de contexto y la cache KV deben dimensionarse con cuidado; en tarjetas de 16 GB no cabe este punto de bpw y se recomienda la variante de 4,0 bpw (12,7 GiB) o inferior.
- Borradores DFlash-2: 1,4 GB (3,0 bpw), 1,7 GB (4,0 bpw), 2,4 GB (6,0 bpw, recomendado por el autor) y 3,0 GB (8,0 bpw); la referencia BF16 del borrador ocupa 5,5 GB.
- Opciones de despliegue documentadas: TabbyAPI (servidor HTTP compatible con OpenAI), text-generation-webui (loader ExLlamaV3) y API Python de ExLlamaV3 >= 1.7.6. No se menciona soporte de llama.cpp, Ollama ni TGI para este formato EXL3.
- Latencia y throughput: no disponibles. El autor no publica cifras de tokens por segundo, aunque indica que el borrador de 6,0 bpw iguala la tasa de aceptacion de BF16 con menos de la mitad de VRAM.

## Comparativa con modelos similares

No se dispone de datos suficientes de modelos comparables de la misma categoria en la informacion proporcionada. Se ofrece como referencia la propia familia de cuantizaciones del autor:

| Variante | Tamano | VRAM | PPL | Delta PPL | Licencia |
|---|---:|---:|---:|---:|---|
| 2,0 bpw (SC) | 11,4 GB | 6,8 GiB | 7,52 | +23,38% | Apache-2.0 |
| 2,5 bpw (SC) | 13,1 GB | 8,3 GiB | 6,63 | +8,72% | Apache-2.0 |
| 3,0 bpw (SC) | 14,6 GB | 9,8 GiB | 6,33 | +3,90% | Apache-2.0 |
| 3,5 bpw (SC) | 16,2 GB | 11,4 GiB | 6,20 | +1,79% | Apache-2.0 |
| 4,0 bpw (SC) | 17,8 GB | 12,7 GiB | 6,12 | +0,49% | Apache-2.0 |
| 5,0 bpw (SC) | 20,9 GB | 15,7 GiB | 6,12 | +0,34% | Apache-2.0 |
| 6,0 bpw (SC) | 24,1 GB | 18,6 GiB | 6,03 | -1,00% | Apache-2.0 |

## Limitaciones y advertencias

- El modelo base se anuncia como "Uncensored"; no se documenta que filtros de seguridad aplica el modelo ni en que medida se han relajado, por lo que en produccion publica habria que anadir moderacion externa.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de fidelidad factual en la informacion disponible.
- La longitud de contexto no esta declarada; es imprescindible consultar la model card del modelo base antes de dimensionar la cache KV y el troceado de documentos.
- Discrepancia entre el nombre comercial (30B) y los parametros reportados por el Hub (12.018.850.176); no se explica en la documentacion.
- Idiomas soportados no documentados; el rendimiento en castellano no se ha verificado.
- Licencia Apache-2.0 declarada en el Hub: permite uso comercial siempre que se cumplan los avisos de la licencia, sin garantia de idoneidad para un proposito concreto.
- Formato EXL3 atado a hardware NVIDIA y al ecosistema ExLlamaV3: no hay pesos GGUF ni safetensors para otros cargadores, lo que limita la portabilidad frente a cuantizaciones GGUF de uso general.
- No se documenta el preprocesador de imagen ni los requisitos de preprocesado del encoder visual; la integracion multimodal en produccion requiere verificacion propia.
- El campo `inference: false` aparece en la model card, aunque la misma card detalla tres vias de inferencia; interpretar como ausencia de demo alojada en el Hub.

## Enlaces

- [Repositorio en Hugging Face](https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-6.0bpw)
- [Modelo base OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored](https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored)
- [ExLlamaV3 (GitHub)](https://github.com/turboderp-org/exllamav3)
- [TabbyAPI (GitHub)](https://github.com/theroyallab/tabbyAPI)
- [text-generation-webui (GitHub)](https://github.com/oobabooga/text-generation-webui)
- [Coleccion SC de cuantizaciones](https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-uncensored-exl3-sc-6b273fa211a248fd09b9e3ba)
- [Coleccion base SC](https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-sc-6b273f9fa3e4fc79afbf9040)
- Borradores DFlash-2: [3,0 bpw](https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw), [4,0 bpw](https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw), [6,0 bpw](https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw), [8,0 bpw](https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw)
- [Borrador de referencia BF16](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant)
