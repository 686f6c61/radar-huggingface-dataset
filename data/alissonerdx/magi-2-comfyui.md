# Alissonerdx/MAGI-2-ComfyUI

## Resumen

MAGI-2-ComfyUI es una version cuantizada en formato W4A8 int del modelo generativo multimodal MAGI-2, desarrollado originalmente por sand-ai y redistribuido por Alissonerdx como un unico archivo safetensors compatible con el nodo de carga de ComfyUI. El repositorio empaqueta 274,98 GB de pesos (256,09 GiB) derivados de un modelo origen de 965,09 GB en BF16 repartido en 41 fragmentos, aplicando la herramienta de conversion LatentFlow al esquema `asym_w4a8_int8` con ConvRot de grupo 256 y tamano de grupo 16.

El modelo resuelve generacion de video a partir de texto (pipeline `text-to-video`) con capacidad declarada de generacion de audio, arquitectura de mezcla de expertos (MoE) y soporte para cuantizacion de 4 bits con activaciones de 8 bits. Su relevancia practica radica en que reduce aproximadamente el peso en disco de 965,09 GB a 274,98 GB, lo que acerca el despliegue a entornos con GPU de gran capacidad y flujos de trabajo locales en ComfyUI, si bien sigue siendo un modelo de muy gran escala.

Se trata de una derivacion del modelo base `sand-ai/MAGI-2`, con 376 tensores convertidos a la cuantizacion y 480 tensores mantenidos en punto flotante para preservar capas sensibles. No se dispone de informacion detallada sobre numero de parametros, longitud de contexto ni idiomas soportados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con capas de norm, embed, patch, modulation, adaln, hyper-connections y routers; tipo exacto de backbone no disponible |
| Parametros totales | No disponible |
| Parametros activos | No disponible (modelo MoE; no se indica cuantos expertos se activan) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4A8 int (`asym_w4a8_int8`, ConvRot group 256, group size 16, layout ComfyUI) |
| Idiomas soportados | No disponible |
| Licencia | MAGI Model Community License Agreement v1.0 (campo `license: other`) |
| Formato de pesos | safetensors en un unico archivo (`magi2_w4a8_int.safetensors`, 274,98 GB / 256,09 GiB) |

Datos adicionales de la cuantizacion: 376 tensores convertidos, 480 mantenidos en flotante, error relativo medio de pesos del 7,3052 %, 364 capas sensibles verificadas en FP32 y 72 bancos MoE verificados.

Capas mantenidas en precision original (skip list): `norm`, `embed`, `patch`, `modulation`, `adaln`, `time_in`, `img_in`, `txt_in`, `final_layer`, `final_linear`, `proj_out`, `lm_head`, `mlp.gate.`, `router`, `shared_expert_gate`, `hyper_connection`, `mhc_`, `linear_g`.

## Arquitectura y entrenamiento

La model card describe una arquitectura de mezcla de expertos con multiples bancos MoE (72 verificados durante la cuantizacion) y componentes propios de modelos generativos condicionados por tiempo y texto: `adaln`, `time_in`, `img_in`, `txt_in`, bloques `patch`, moduladores y capas `hyper_connection` (`mhc_`). Los routers y las compuertas de expertos compartidos se mantienen en su precision original para preservar la seleccion de expertos. No se proporcionan datos sobre el numero total de parametros, la distribucion del MoE, el regimen de atencion ni la naturaleza exacta del backbone.

No se dispone de informacion sobre el corpus de entrenamiento del modelo base `sand-ai/MAGI-2`: numero de tokens o clips, composicion del dataset, uso de RLHF o DPO, ni tecnicas de entrenamiento como decodificacion especulativa. La contribucion tecnica de este repositorio se limita al procedimiento de cuantizacion: conversion a `W4A8 int` con LatentFlow aplicando rotacion de grupos (ConvRot) de tamano 256 y agrupacion de 16, con una lista explicita de capas excluidas de la cuantizacion para limitar la degradacion. El proceso reporta un error relativo medio de pesos del 7,3052 % y un empaquetado final en un unico safetensors con los 41 fragmentos del origen consolidados.

## Capacidades

- Generacion de video a partir de texto (`pipeline_tag: text-to-video`).
- Generacion de audio segun las etiquetas declaradas del repositorio (`audio-generation`).
- Modelo de tipo MoE con routers, expertos compartidos y bancos verificados.
- Compatible con flujos de ComfyUI mediante el layout de pesos adaptado (`comfyui` en tags).
- Ejecucion de inferencia cuantizada W4A8 int para reducir requisitos de memoria y disco.
- Soporte de tool calling, agentes, razonamiento multi-paso o modo de pensamiento: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Generacion de video en local en ComfyUI: el archivo unico safetensors de 274,98 GB permite cargar el modelo como nodo de video en un flujo de ComfyUI sin gestionar 41 fragmentos independientes, reduciendo la complejidad de despliegue en estaciones con GPU de gran capacidad.
- Prototipado de clips con audio generado: al declarar capacidades de video y audio, puede emplearse para generar secuencias cortas con pista sonora en investigacion creativa y pruebas de concepto.
- Investigacion academica sobre cuantizacion de modelos generativos: el repositorio documenta el procedimiento W4A8 con ConvRot y las capas preservadas en flotante, sirviendo como material de referencia reproducible para estudiar el impacto de cuantizar bancos MoE y capas de modulacion `adaln`/`time_in`.
- Evaluacion comparativa de degradacion por cuantizacion: con un error relativo medio de pesos del 7,3052 % y 364 capas sensibles verificadas en FP32, es util para medir la perdida de calidad visual/audio frente al modelo BF16 original.
- Integracion en pipelines de generacion de contenido audiovisual controlados por texto: `text-to-video` con etiquetas de audio permite componer escenas a partir de prompts descriptivos en entornos de estudio o publicacion automatizada de clips.
- Demostracion de modelos MoE de gran tamano en entornos con presupuesto de VRAM limitado: la reduccion de 965,09 GB a 274,98 GB hace viable la carga en nodos con GPU de 256 GB o configuraciones de descarga en CPU/offload que no podrian almacenar el original en BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo reportado es el error relativo medio de pesos tras la cuantizacion (7,3052 %).

## Requisitos de hardware

- Peso en disco del artefacto: 274,98 GB (256,09 GiB) en un unico safetensors. Es necesario contar con al menos ese espacio libre mas margen para la carga.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; en funcion de los 274,98 GB de pesos cuantizados, la inferencia completa requiere GPU de muy alta capacidad (clase 256 GB o superior) o estrategias de descarga/offload.
- GPU recomendadas: no disponibles de forma explicita. Por tamano, corresponderia a aceleradores de gama de centro de datos con 192-256 GB de memoria (H200, B200 o similares) o configuraciones multi-GPU.
- GPU de consumo (RTX 4090, 5090): no cabe en una GPU de consumo individual; requeriria offload a CPU o ejecucion parcial, no documentada en la ficha.
- Opciones de despliegue: ComfyUI (layout de pesos preparado para ello); vLLM, llama.cpp, Ollama o TGI no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano de pesos | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| MAGI-2-ComfyUI (este) | Video + audio, MoE, W4A8 int | 274,98 GB | No disponible | MAGI Model Community License v1.0 | Derivado cuantizado para ComfyUI |
| sand-ai/MAGI-2 | Video + audio, MoE, BF16 | 965,09 GB (41 shards) | No disponible | MAGI Model Community License v1.0 | Modelo base original |
| Otros modelos de generacion de video open weight | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion |

La comparativa significativa disponible es frente al modelo base: la derivacion cuantizada reduce aproximadamente un 71,5 % el tamano en disco (de 965,09 GB a 274,98 GB) manteniendo 480 tensores en flotante y documentando un error relativo medio de pesos del 7,3052 %.

## Limitaciones y advertencias

- Error de cuantizacion no despreciable: el error relativo medio de pesos es del 7,3052 %, con 376 tensores convertidos a W4A8 int; la calidad visual y de audio puede degradarse frente al modelo BF16 original.
- Las capas sensibles (routers, `adaln`, `time_in`, `txt_in`, `img_in`, `lm_head`, `mhc_`) se han dejado en precision original; no modificar esa lista sin validar en tareas reales.
- Licencia de tipo comunitario (MAGI Model Community License Agreement v1.0): es necesario revisar `LICENSE` y `NOTICE` antes de cualquier uso comercial o redistribucion, ya que es un campo `license: other` con condiciones propias.
- Tamano muy elevado (274,98 GB) que impide su uso en hardware de consumo y en la mayoria de infraestructuras de inferencia; no se documentan opciones de cuantizacion adicionales ni despliegue con offload.
- No se han publicado resultados de benchmarks (MMLU, HumanEval, VBench, FVD u otros) que permitan valorar el rendimiento real frente al base.
- Riesgo de alucinacion y sesgos conocidos: no hay informacion publicada en el repositorio.
- Idiomas soportados y contexto maximo: no disponibles, lo que impide garantizar el comportamiento multilingue o el manejo de prompts largos.
- Repositorio con 0 descargas y 2 likes en el momento de la consulta: escasa validacion comunitaria del artefacto cuantizado.
- Autor diferentes del desarrollador original: el mantenimiento, los issues y la trazabilidad del proceso de cuantizacion dependen de Alissonerdx, no de sand-ai.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Alissonerdx/MAGI-2-ComfyUI
- Modelo base: https://huggingface.co/sand-ai/MAGI-2
- Licencia (archivo LICENSE dentro del repositorio): https://huggingface.co/Alissonerdx/MAGI-2-ComfyUI/blob/main/LICENSE
- Aviso de atribucion (NOTICE): https://huggingface.co/Alissonerdx/MAGI-2-ComfyUI/blob/main/NOTICE
