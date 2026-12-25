# Honkware/Muse-Glimmer-1.5-30B-exl3-3.25bpw

## Resumen

Muse-Glimmer-1.5-30B-exl3-3.25bpw es una cuantizacion EXL3 de 3,25 bits por peso del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicada por Honkware. El modelo base es un modelo de vision-lenguaje (pipeline image-text-to-text) de 30.000 millones de parametros nominales, y esta version comprimida reduce el peso en disco a 15,4 GB (10,5 GiB de VRAM) mediante asignacion de bits sensible a la sensibilidad y un pulido posterior a la cuantizacion, generada con la herramienta pack-llama.

El formato EXL3 esta disenado para el motor de inferencia ExLlamaV3 (y TabbyAPI), lo que permite ejecutar un modelo de 30B con capacidades de vision en GPUs de consumo de gama alta con 12-16 GB de VRAM. La cuantizacion a 3,25 bpw presenta una divergencia KL de 0,0297 y un incremento de perplejidad del 2,17 % frente a la referencia BF16 en el conjunto wiki2, lo que la sitúa en un punto de compromiso razonable entre huella de memoria y fidelidad.

La relevancia actual radica en que permite desplegar localmente un modelo multimodal de 30B en hardware asequible, algo impracticable en BF16 (unos 60 GB de pesos). La licencia Apache 2.0 del modelo base facilita el uso comercial, aunque el formato EXL3 impone dependencias especificas de software.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; el repo no detalla la arquitectura interna) |
| Parametros totales | 30B nominales (modelo base); 7.694.047.616 parametros segun metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 (ExLlamaV3), 3,25 bpw, configuracion H6 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors cuantizados en EXL3 (biblioteca exllamav3) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Muse-Glimmer-1.5-30B en la documentacion proporcionada. Los metadatos indican que es un modelo multimodal de tipo image-text-to-text, con capacidad de vision, y que la version cuantizada emplea el formato EXL3 de ExLlamaV3 con 3,25 bits por peso en configuracion H6.

El proceso de cuantizacion, realizado con pack-llama, utiliza asignacion de bits sensible a la sensibilidad y un pulido posterior a la cuantizacion. Se ofrecen variantes desde 2,5 bpw hasta 6,0 bpw, con metricas de divergencia KL y perplejidad frente a la referencia BF16 (perplejidad wiki2 de 6,56 y self-gen de 1,55). No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en formato chat.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text), con soporte de vision.
- Razonamiento multimodal a partir de entradas de imagen y texto.
- Capacidades de codigo y matematicas: no confirmadas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Decodificacion especulativa mediante drafters DFlash-2 de Honkware (modelos auxiliares de 1,3 GB a 2,8 bpw), compatible con ExLlamaV3 >= 1.7.6 y TabbyAPI.

## Casos de uso

- Asistente multimodal local en estacion de trabajo: el modelo procesa imagenes y texto en una GPU de consumo con 12-16 GB de VRAM gracias a la cuantizacion a 3,25 bpw, permitiendo describir imagenes, responder preguntas sobre capturas o extraer informacion de documentos escaneados sin enviar datos a la nube.
- Analisis de documentos con imagenes: integrado en un pipeline de extraccion de informacion de facturas, formularios o graficos, el modelo puede recibir la imagen y el texto de consulta y devolver respuestas conversacionales.
- Prototipado de aplicaciones de vision-lenguaje: para desarrolladores que necesitan evaluar un modelo de 30B en tareas de image-text-to-text antes de invertir en infraestructura de servidor, esta version cuantizada reduce el coste de experimentacion.
- Generacion de descripciones y alt-text: el modelo puede generar descripciones textuales de imagenes para accesibilidad o catalogacion de contenidos, ejecutandose en local con la latencia de un modelo cuantizado en ExLlamaV3.
- Chat conversacional con contexto visual: en aplicaciones de soporte donde el usuario adjunta capturas de pantalla o fotos de productos, el modelo mantiene conversaciones multi-turno combinando imagen y texto.
- Inferencia acelerada con decodificacion especulativa: emparejado con un drafter DFlash-2 de Honkware, el modelo puede emplearse en escenarios de baja latencia donde se requiere throughput elevado, con tasas de aceptacion de tokens de hasta 4,13 tokens por paso en modo greedy.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye metricas de KL y perplejidad para ocho niveles de bpw, lo que permite a investigadores seleccionar el punto de compromiso calidad/memoria adecuado para su caso de uso.

## Benchmarks y rendimiento

Los datos disponibles son metricas de cuantizacion (divergencia KL y perplejidad frente a BF16) evaluadas con ExLlamaV3 qbench, no benchmarks de tareas estandar como MMLU o HumanEval.

| Build | Huella | VRAM | KL (wiki2) | PPL wiki2 (delta) | KL (self-gen) | PPL self-gen (delta) |
|---|---|---|---|---|---|---|
| 2,5 bpw H6 | 13,1 GB | 8,3 GiB | 0,0655 | 6,89 (+4,98 %) | 0,1234 | 1,75 (+12,99 %) |
| 3,0 bpw H6 | 14,6 GB | 9,7 GiB | 0,0333 | 6,72 (+2,38 %) | 0,0633 | 1,64 (+5,95 %) |
| 3,25 bpw H6 (este) | 15,4 GB | 10,5 GiB | 0,0297 | 6,71 (+2,17 %) | 0,0568 | 1,63 (+5,32 %) |
| 3,5 bpw H8 | 16,5 GB | 11,5 GiB | 0,0187 | 6,65 (+1,32 %) | 0,0334 | 1,59 (+2,97 %) |
| 4,0 bpw H8 | 18,1 GB | 13,0 GiB | 0,0102 | 6,61 (+0,69 %) | 0,0185 | 1,53 (-1,44 %) |
| 4,5 bpw H6 | 19,3 GB | 14,1 GiB | 0,0080 | 6,60 (+0,48 %) | 0,0153 | 1,57 (+1,55 %) |
| 5,0 bpw H6 | 20,9 GB | 15,6 GiB | 0,0043 | 6,58 (+0,22 %) | 0,0071 | 1,56 (+0,73 %) |
| 6,0 bpw H6 | 24,1 GB | 18,5 GiB | 0,0011 | 6,57 (+0,09 %) | 0,0017 | 1,55 (+0,14 %) |

Referencia BF16: PPL wiki2 de 6,56 (32x2048 sin plantilla) y PPL self-gen de 1,55.

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 10,5 GiB para esta build de 3,25 bpw, segun la model card. El rango completo de variantes va de 8,3 GiB (2,5 bpw) a 18,5 GiB (6,0 bpw).
- GPU recomendadas: no se especifican modelos concretos en la documentacion. Por la VRAM requerida, una GPU de 12 GB (RTX 3060 12GB, RTX 4070) o superior es suficiente para esta build; una RTX 4090 (24 GB) permite ademas cargar la variante de 6,0 bpw o combinar el modelo con un drafter DFlash-2.
- Cabe en GPU de consumo: si, en GPUs con 12 GB o mas de VRAM para esta cuantizacion.
- Opciones de despliegue: ExLlamaV3 (motor de inferencia principal) y TabbyAPI (servidor compatible, con soporte de draft_model desde ExLlamaV3 >= 1.7.6). No se mencionan vLLM, llama.cpp ni Ollama, que no soportan el formato EXL3.
- Latencia y throughput: no disponibles. Se documentan tasas de aceptacion de tokens con drafters DFlash-2 (4,13 tokens por paso en greedy con el drafter de 2,8 bpw, 100,3 % respecto a BF16; 3,74 con temperatura 0,6), pero no valores absolutos de tokens por segundo.

## Comparativa con modelos similares

La informacion disponible solo permite comparar entre variantes de cuantizacion del mismo modelo. No se proporcionan datos de modelos comparables de otros autores.

| Variante | bpw | Huella | VRAM | KL (wiki2) | PPL wiki2 (delta) |
|---|---|---|---|---|---|
| 2,5 bpw H6 | 2,5 | 13,1 GB | 8,3 GiB | 0,0655 | 6,89 (+4,98 %) |
| 3,0 bpw H6 | 3,0 | 14,6 GB | 9,7 GiB | 0,0333 | 6,72 (+2,38 %) |
| 3,25 bpw H6 (este) | 3,25 | 15,4 GB | 10,5 GiB | 0,0297 | 6,71 (+2,17 %) |
| 4,0 bpw H8 | 4,0 | 18,1 GB | 13,0 GiB | 0,0102 | 6,61 (+0,69 %) |
| 6,0 bpw H6 | 6,0 | 24,1 GB | 18,5 GiB | 0,0011 | 6,57 (+0,09 %) |

Comparativa con modelos de otros autores: no disponible.

## Limitaciones y advertencias

- La cuantizacion a 3,25 bpw introduce una perdida de fidelidad medible: divergencia KL de 0,0297 y aumento de perplejidad del 2,17 % en wiki2 y del 5,32 % en self-gen respecto a BF16. Para tareas sensibles a la precision, considerar variantes de 4,0 bpw o superiores.
- Sesgos conocidos: no disponibles en la documentacion del repositorio.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es un riesgo inherente a los modelos de lenguaje y vision-lenguaje.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan declarados, lo que impide evaluar su idoneidad para tareas multilingues o de contexto largo.
- Restricciones de licencia: Apache 2.0 en el modelo base, lo que permite uso comercial; sin embargo, el formato EXL3 requiere ExLlamaV3 o TabbyAPI, con dependencias de software especificas.
- El campo `inference: false` en la model card indica que el repositorio no esta pensado para inferencia directa con la libreria transformers estandar; requiere el motor ExLlamaV3.
- La cuantizacion es de un modelo base de terceros (meta-models); el autor de la cuantizacion es Honkware y no se ofrecen garantias sobre el comportamiento del modelo base.
- No se han publicado evaluaciones de seguridad, sesgo o robustez del modelo base en la informacion proporcionada.
- El numero de parametros reportado en metadatos del Hub (7.694.047.616) no coincide con la denominacion de 30B del modelo base; no se dispone de explicacion en la documentacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-3.25bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Motor ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Herramienta pack-llama: https://github.com/Honkware/pack-llama
- Coleccion de variantes EXL3: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-6b25bb4c2d51fcef685abb9c
- Coleccion EXL3-SC (autocalibradas): https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-sc-6b273f9fa3e4fc79afbf9046
- Variante 2,5 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-2.5bpw
- Variante 3,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-3.0bpw
- Variante 3,5 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-3.5bpw
- Variante 4,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-4.0bpw
- Variante 4,5 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-4.5bpw
- Variante 5,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-5.0bpw
- Variante 6,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-6.0bpw
- Drafter DFlash-2 de 2,8 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-2.8bpw
