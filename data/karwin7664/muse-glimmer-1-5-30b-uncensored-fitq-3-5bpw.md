# karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ-3.5bpw

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-FITQ-3.5bpw es un checkpoint cuantizado del modelo OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, publicado por el usuario karwin7664 el 22 de diciembre de 2026. Se distribuye en el formato FITQ 1.0 (Fewest-Instruction Trellis Quantization), un formato de pesos cuantizados hardware-neutral que, segun la model card, permite ejecutar el mismo fichero en CUDA sm_70+, sm_80+, sm_86, sm_89, sm_90, sm_100, sm_120 y Apple Metal sin reconversion especifica por arquitectura.

El objetivo de esta cuantizacion es encajar el modelo en un presupuesto de 20 GiB de VRAM con KV cache en q8 y una ventana de contexto de 32k, a un bitrate efectivo de 3,50 bits por peso y un tamano de 15,66 GB. El modelo base es de tipo image-text-to-text, por lo que la ficha cubre tanto generacion de texto como entrada multimodal (imagen y texto). El repo ocupa 17,1 GB e incluye, ademas de los pesos, un drafter especulativo DFlash-2 en GGUF.

Su relevancia practica es doble: por un lado, ofrece una ruta de despliegue de un modelo de la familia Muse-Glimmer en GPU de gama profesional con 20 GB (por ejemplo, RTX A4500) en lugar de requerir 40-80 GB; por otro, la cuantizacion mantiene las etiquetas de licencia Apache 2.0 del modelo original, lo que facilita el uso comercial bajo los terminos de dicha licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base image-text-to-text; la model card no detalla la arquitectura interna) |
| Parametros totales | 2.772.159.744 (metadatos del Hub para los pesos del repo); el nombre del modelo base indica 30B, dato no coincidente con los metadatos |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32k (objetivo de calidad de la cuantizacion) |
| Tipos de cuantizacion | FITQ 1.0 / trellis quantization a 3,50 bpw efectivos; KV cache en q8; drafter DFlash-2 en GGUF VTQ_T4 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | FITQ 1.0 (`.fitq`) + GGUF para el drafter especulativo (`muse_glimmer_1_5_30b_dflash2_vtq_t4.gguf`) |

Otros datos de la model card: presupuesto de VRAM objetivo 20 GiB, tamano de pesos 15,66 GB, repo 17,1 GB, verificacion de integridad `fitq verify PASS` con SHA-256 listado en `SHA256SUMS.txt`.

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base (tipo de transformer, atencion, normalizacion, datos de entrenamiento, tokens vistos, uso de RLHF o DPO). La model card de este repositorio solo documenta el proceso de cuantizacion, no el entrenamiento.

Lo que si se detalla es el procedimiento de cuantizacion: conversion automatica mediante EPYC2 FITQ Model Factory, ejecutada de forma oportunista en un servidor con hasta 6 Tesla V100-SXM2 sm_70 en reposo mediante el fork publico `wjsghk7664/fitq-Volta`, derivado de `Morrowmake/fitq` (Apache-2.0). El formato FITQ 1.0 se define como determinista y hardware-neutral: la misma asignacion de cuantizacion se deriva del presupuesto de VRAM (20 GiB), la longitud de contexto (32k) y el dtype de KV (q8), y el fichero resultante se ejecuta sin reconversion en las arquitecturas CUDA y Metal indicadas.

El repo incorpora ademas un drafter especulativo DFlash-2 (`5L`, `B=16`, 1,49 GB / 1,39 GiB, VTQ_T4) pensado para decodificacion especulativa 100% sin perdida (`--no-relax`) con los runtimes AmpereXceed-Dense (`axd`) y VoltaXceed-Dense (`vxd`). El mismo drafter es compatible con los checkpoints original y uncensored de Muse-Glimmer-1.5-30B.

## Capacidades

- Generacion de texto conversacional (pipeline declarado: image-text-to-text, con tag `conversational`).
- Procesamiento de entradas multimodal de imagen y texto (image-text-to-text), segun el pipeline tag.
- Generacion de codigo: la propia model card propone como ejemplo la escritura de una busqueda binaria iterativa en Python.
- Decodificacion especulativa sin perdida mediante el drafter DFlash-2 incluido, con los runtimes `axd` y `vxd`.
- Ejecucion portable entre arquitecturas CUDA (sm_80, sm_86, sm_89, sm_90, sm_100, sm_120, ademas de sm_70 segun la nota de portabilidad) y Apple Metal sin reconversion.
- Ventana de contexto de 32k tokens en el presupuesto de cuantizacion documentado.
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible.
- Modo de razonamiento, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Despliegue en GPU profesional de 20 GB: el checkpoint esta dimensionado para caber en 20 GiB de VRAM con KV q8 y 32k de contexto, lo que permite servir el modelo en tarjetas como la RTX A4500 sin necesidad de GPUs de 40-80 GB.
- Inferencia portable entre generaciones de GPU: al ser FITQ hardware-neutral, el mismo fichero sirve en un nodo Ampere, Ada, Hopper o Blackwell y en Apple Metal, lo que simplifica entornos heterogeneos y evita recalibrar la cuantizacion por cluster.
- Generacion de codigo asistida con baja latencia: el drafter DFlash-2 incluido habilita decodificacion especulativa sin perdida con `axd`/`vxd`, adecuada para completado de codigo interactivo con prompts cortos y `--max-tokens` moderado (el ejemplo de la model card usa 256 tokens).
- Prototipado de asistentes conversacionales multimodales: al declararse pipeline image-text-to-text, el modelo puede alimentarse con imagenes y texto en flujos de preguntas y respuestas sobre documentos o capturas, siempre que se acepte la naturaleza del modelo base y su falta de documentacion sobre idiomas.
- Evaluacion comparativa de cuantizaciones: con verificacion SHA-256 y `fitq verify PASS`, el repo sirve como referencia reproducible para medir la degradacion de calidad de 3,50 bpw frente a otros formatos de cuantizacion del mismo modelo base.
- Puntos de partida para fine-tuning o destilacion: al mantener la licencia Apache 2.0 del upstream y un formato de pesos abierto y portable, puede usarse como base de experimentos o para generar variantes cuantizadas adicionales con las mismas herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 20 GiB segun el presupuesto de cuantizacion de la model card, con KV cache q8 y contexto de 32k; los pesos ocupan 15,66 GB.
- GPU de referencia: NVIDIA RTX A4500 20 GB (sm_86), indicada explicitamente como hardware de referencia.
- GPU compatibles segun la model card: arquitecturas CUDA sm_80, sm_86, sm_89, sm_90, sm_100 y sm_120 (Ampere, Ada, Hopper, Blackwell), Volta sm_70 (via fork `fitq-Volta`) y Apple Metal.
- GPU de consumo: no disponible en la informacion proporcionada; el presupuesto de 20 GiB excede las GPUs de consumo habituales de 16 GB y no se documenta una configuracion para 12 GB o 16 GB.
- Opciones de despliegue: runtimes AmpereXceed-Dense (`axd`) y VoltaXceed-Dense (`vxd`), con ejemplo en la model card de `axd run --model ./model.fitq --drafter ./muse_glimmer_1_5_30b_dflash2_vtq_t4.gguf --ctx 8192 --max-tokens 256 --temp 0.0 --no-relax --device 0`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-FITQ-3.5bpw (este) | 30B segun nombre; 2.772.159.744 en metadatos del Hub | 32k | FITQ 1.0 + GGUF (drafter) | Apache-2.0 | Hugging Face, 199 descargas |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B segun nombre | No disponible | No disponible | Apache-2.0 | Hugging Face |
| Modelo original Muse-Glimmer-1.5-30B (referido en la card) | 30B segun nombre | No disponible | No disponible | No disponible | No disponible |

No hay informacion sobre alternativas de la misma categoria en la documentacion proporcionada; la unica comparacion directa posible es frente al modelo base del que deriva esta cuantizacion.

## Limitaciones y advertencias

- Inconsistencia en el numero de parametros: el nombre del modelo indica 30B, mientras que los metadatos del Hub registran 2.772.159.744 parametros. Debe comprobarse antes de dimensionar despliegues o presupuestos de memoria.
- Modelo "uncensored" derivado de un upstream ya modificado: no hay evaluacion de seguridad ni de alineacion publicada, por lo que puede producir contenido no filtrado o inapropiado en produccion.
- No se indican idiomas soportados ni evaluaciones multilingues; el rendimiento fuera de los idiomas del modelo base es desconocido.
- No hay benchmarks publicados: no es posible afirmar la degradacion de calidad de 3,50 bpw frente al modelo sin cuantizar.
- La model card combinada en coreano e ingles no documenta arquitectura, datos de entrenamiento ni limitaciones del modelo base.
- La licencia Apache-2.0 heredada permite uso comercial, pero cualquier obligacion adicional del modelo base debe verificarse en el repositorio upstream.
- Requiere runtimes especificos (`axd`, `vxd`) para el fichero `.fitq` y el drafter; el soporte directo en vLLM, llama.cpp u Ollama no esta documentado.
- La decodificacion especulativa del ejemplo fija `--no-relax` para ser 100% sin perdida; el uso de modo relajado no esta caracterizado en la informacion disponible.
- La cuantizacion se realizo en un servidor compartido con V100 en reposo (fork Volta), lo que puede implicar diferencias frente a conversiones hechas en el hardware final.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ-3.5bpw
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Especificacion FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
- Proyecto FITQ: https://github.com/Morrowmake/fitq
- Fork Volta de FITQ: https://github.com/wjsghk7664/fitq-Volta
- Runtime AmpereXceed-Dense (`axd`): https://github.com/wjsghk7664/AmpereXceed-Dense
- Runtime VoltaXceed-Dense (`vxd`): https://github.com/wjsghk7664/VoltaXceed-Dense
