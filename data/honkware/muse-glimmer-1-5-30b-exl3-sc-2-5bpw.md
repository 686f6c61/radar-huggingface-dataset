# Honkware/Muse-Glimmer-1.5-30B-exl3-SC-2.5bpw

## Resumen

Muse-Glimmer-1.5-30B-exl3-SC-2.5bpw es una cuantización de 2.5 bits por peso (bpw) del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicada por el usuario Honkware. Emplea el formato EXL3-SC (ExLlamaV3 Self-Calibrated) con asignación de bits sensible a la sensibilidad, calibrada sobre las propias salidas del modelo mediante la herramienta pack-llama. El resultado ocupa 13.1 GB en disco y requiere unos 8.3 GiB de VRAM para inferencia.

El modelo subyacente es un modelo de imagen-texto a texto (pipeline image-text-to-text) con capacidad de visión y conversación, orientado a tareas multimodales. Esta variante cuantizada permite ejecutar un modelo de la clase 30B en GPUs de consumo con 8-12 GB de VRAM, a costa de una degradación medible en perplejidad y divergencia KL frente a la referencia BF16.

La ficha se centra en la variante cuantizada; los datos de arquitectura, entrenamiento y contexto del modelo base no están disponibles en la información proporcionada y se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal de tipo transformer, segun el pipeline image-text-to-text) |
| Parametros totales | 6.519.236.992 (pesos del checkpoint cuantizado segun metadatos del Hub); el modelo base se denomina 30B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3-SC a 2.5 bpw (variante H5); la coleccion del autor incluye 2.0, 3.0, 3.5, 4.0, 5.0 y 6.0 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Muse-Glimmer-1.5-30B ni sobre su proceso de entrenamiento (datos, tokens, RLHF/DPO, innovaciones tecnicas). El pipeline declarado es image-text-to-text, lo que indica que el modelo acepta imagenes y texto como entrada y genera texto como salida.

En cuanto a la cuantizacion, esta variante EXL3-SC aplica una calibracion autoconsciente (self-calibrated) con asignacion de bits sensible a la sensibilidad, usando como conjunto de calibracion las propias generaciones del modelo en lugar de un corpus generico. Segun la model card, la evaluacion con `qbench` de ExLlamaV3 frente a la referencia BF16 (PPL `wiki2` de 6.56 y PPL `self-gen` de 1.55) arroja para esta variante 2.5 bpw una KL de 0.1019 y una PPL de 7.08 (+7.90%) en `wiki2`, y una KL de 0.0874 con PPL 1.68 (+8.73%) en `self-gen`. La cuantizacion admite decodificacion especulativa emparejandose con drafters DFlash-2 del mismo autor (2.8, 3.0 y 4.0 bpw), con factores de aceleracion tau de 3.74 a 4.13 segun el drafter y la temperatura.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline conversational).
- Entrada multimodal de imagen y texto (image-text-to-text) con salida de texto.
- Capacidad de vision declarada en los tags del repositorio.
- Compatible con decodificacion especulativa mediante drafters DFlash-2 en ExLlamaV3 >= 1.7.5 o TabbyAPI.
- Soporte de tool calling, agentes, razonamiento multi-paso y modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente multimodal de bajo coste en GPU de consumo: con 8.3 GiB de VRAM, el modelo puede atender consultas sobre imagenes (descripcion, extraccion de informacion, preguntas visuales) en equipos con RTX 3060/4060 de 12 GB o superiores.
- Prototipado de aplicaciones vision-lenguaje en local: permite validar pipelines image-text-to-text sin acceso a GPUs de datacenter, con una degradacion de perplejidad del 7.9% frente a BF16.
- Despliegue en entornos con restricciones de memoria: el footprint de 13.1 GB en disco facilita distribuir el modelo en contenedores o nodos edge con VRAM limitada.
- Generacion de descripciones y etiquetado de imagenes en lote: el modelo puede procesar imagenes acompanadas de texto para producir descripciones o respuestas, aprovechando la ventana de contexto del modelo base (longitud no disponible).
- Chat conversacional con soporte de imagenes en aplicaciones de escritorio: integrable via ExLlamaV3 o TabbyAPI, con decodificacion especulativa mediante drafters DFlash-2 para reducir latencia.
- Evaluacion comparativa de cuantizaciones: la coleccion del autor (2.0 a 6.0 bpw) permite seleccionar el punto de equilibrio calidad/memoria segun el presupuesto de VRAM disponible.
- Aceleracion de inferencia en produccion: el emparejamiento con drafters DFlash-2 (1.3-1.6 GB adicionales) ofrece factores tau de hasta 4.13, util para reducir latencia en servicios interactivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas de calidad de cuantizacion frente a la referencia BF16:

| Build | Footprint | KL (wiki2) | PPL wiki2 (delta) | KL (self-gen) | PPL self-gen (delta) |
|---|---|---|---|---|---|
| SC 2.0 bpw (H4) | 11.4 GB / 6.7 GiB VRAM | 0.2161 | 7.78 (+18.47%) | 0.1855 | 1.86 (+20.00%) |
| SC 2.5 bpw (H5, esta) | 13.1 GB / 8.3 GiB VRAM | 0.1019 | 7.08 (+7.90%) | 0.0874 | 1.68 (+8.73%) |
| SC 3.0 bpw (H5) | 14.6 GB / 9.7 GiB VRAM | 0.0518 | 6.81 (+3.74%) | 0.0442 | 1.61 (+4.34%) |
| SC 3.5 bpw (H6) | 16.2 GB / 11.2 GiB VRAM | 0.0263 | 6.68 (+1.82%) | 0.0230 | 1.58 (+2.15%) |
| SC 4.0 bpw (H6) | 17.8 GB / 12.7 GiB VRAM | 0.0151 | 6.63 (+0.97%) | 0.0127 | 1.56 (+1.12%) |
| SC 5.0 bpw (H6) | 20.9 GB / 15.6 GiB VRAM | 0.0049 | 6.59 (+0.40%) | 0.0045 | 1.55 (+0.44%) |
| SC 6.0 bpw (H6) | 24.1 GB / 18.5 GiB VRAM | 0.0013 | 6.58 (+0.20%) | 0.0013 | 1.55 (+0.10%) |

Referencia BF16: PPL `wiki2` 6.56 y PPL `self-gen` 1.55 (evaluado con ExLlamaV3 `qbench`, `wiki2` 32x2048 sin plantilla).

Rendimiento de decodificacion especulativa con drafters DFlash-2:

| Drafter | Tamano | Greedy tau (% BF16) | t=0.6 tau (% BF16) |
|---|---|---|---|
| 2.8 bpw | 1.3 GB | 4.13 (100.3%) | 3.74 (97.9%) |
| 3.0 bpw | 1.3 GB | 4.12 (100.1%) | 3.79 (99.2%) |
| 4.0 bpw | 1.6 GB | 4.11 (99.9%) | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: 8.3 GiB segun la model card (footprint de 13.1 GB en disco).
- GPU recomendadas: no se especifican modelos concretos; por el perfil de memoria, GPUs con 10-12 GB o mas de VRAM pueden alojar el modelo (p. ej. RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, en GPUs con al menos ~8.3 GiB de VRAM disponible; con drafters DFlash-2 se anaden 1.3-1.6 GB.
- Opciones de despliegue: ExLlamaV3 (libreria nativa del formato EXL3), TabbyAPI (soporte de drafters DFlash-2 en versiones recientes). No aplica llama.cpp, Ollama ni TGI, al ser un formato EXL3.
- Latencia y throughput: no disponibles de forma absoluta; los factores tau de decodificacion especulativa (3.74-4.13) indican la aceleracion relativa frente a la generacion sin drafter.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de la misma categoria (multimodales de ~30B) en la informacion recibida. La unica comparativa interna es entre las variantes de cuantizacion de la coleccion del mismo autor (2.0 a 6.0 bpw), recogida en la tabla de benchmarks.

## Limitaciones y advertencias

- La cuantizacion a 2.5 bpw introduce una degradacion medible: KL de 0.1019 y aumento de perplejidad del 7.90% en `wiki2` respecto a BF16. Para tareas sensibles a la precision, considerar variantes de 3.0 bpw o superiores.
- La calibracion es autoconsciente (self-calibrated), optimizada sobre las propias salidas del modelo; el comportamiento en dominios muy distintos al de calibracion puede diferir.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; aplica el riesgo general de los modelos generativos, agravado potencialmente por la cuantizacion agresiva.
- Limitaciones de contexto o idioma: no disponibles; los idiomas soportados no se declaran en la informacion.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribucion y sin garantias; revisar las condiciones del modelo base meta-models/Muse-Glimmer-1.5-30B.
- El repositorio tiene 52 descargas y 0 likes, con creacion en diciembre de 2026; se trata de una publicacion reciente y poco validada por la comunidad.
- Requiere ExLlamaV3 o TabbyAPI; no es compatible con runtimes GGUF (llama.cpp, Ollama).
- El campo `inference: false` en la model card indica que el modelo no esta pensado para inferencia en el Hub.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-2.5bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion EXL3-SC: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-sc-6b273f9fa3e4fc79afbf9046
- Coleccion EXL3 estandar: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-6b25bb4c2d51fcef685abb9c
- Variante SC 2.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-2.0bpw
- Variante SC 3.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-3.0bpw
- Variante SC 3.5 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-3.5bpw
- Variante SC 4.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-4.0bpw
- Variante SC 5.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-5.0bpw
- Variante SC 6.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-6.0bpw
- Drafter DFlash-2 2.8 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-2.8bpw
- Drafter DFlash-2 3.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw
- Drafter DFlash-2 4.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- pack-llama: https://github.com/Honkware/pack-llama
