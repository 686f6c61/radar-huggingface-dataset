# karwin7664/Muse-Glimmer-1.5-30B-FITQ-5.5bpw

## Resumen

Muse-Glimmer-1.5-30B-FITQ-5.5bpw es una cuantizacion en formato FITQ 1.0 (Fewest-Instruction Trellis Quantization) del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario karwin7664. El objetivo es ofrecer un checkpoint portable a 5,50 bits por peso (bpw) que quepa en una GPU de 24 GiB de VRAM, tomando como referencia una NVIDIA GeForce RTX 3090 (sm_86), con contexto objetivo de 32k y KV cache en q8.

El pipeline declarado en el Hub es image-text-to-text, por lo que el modelo base es un modelo de vision-lenguaje conversacional. El repositorio ocupa 23,4 GB y el checkpoint pesa 21,95 GB. La cuantizacion se genero con la herramienta fitq-Volta y se verifico con `fitq verify PASS`, con hash SHA-256 publicado en `SHA256SUMS.txt`.

Su relevancia actual es practica: permite ejecutar un modelo de 30B con capacidad de imagen y texto en hardware consumer de gama alta (RTX 3090, RTX 4090) sin depender de un runtime propietario, mediante un formato .fitq declarado como neutral respecto al hardware (CUDA sm_70+, sm_80+ y Metal).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; detalles de arquitectura no publicados en la informacion disponible) |
| Parametros totales | 30B segun el nombre del modelo base; los metadatos del Hub declaran 2.772.159.744 parametros de pesos (dato inconsistente con la denominacion 30B) |
| Parametros activos | no disponible |
| Longitud de contexto | 32k (contexto objetivo de la conversion) |
| Tipos de cuantizacion | FITQ 1.0 trellis quantization a 5,50 bpw; KV cache en q8 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (heredada del modelo base) |
| Formato de pesos | .fitq (FITQ 1.0), libreria fitq; el tag gguf aparece en los metadatos del Hub |

## Arquitectura y entrenamiento

No se han publicado detalles de la arquitectura del modelo base en la informacion disponible: no consta si es un transformer denso, un MoE o un modelo hibrido, ni el numero de capas, dimensiones de atencion o mecanismo de fusion de vision. El pipeline declarado (image-text-to-text) indica que acepta imagenes y texto como entrada y genera texto.

Tampoco hay informacion sobre el entrenamiento del modelo base: numero de tokens, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. Lo unico documentado es el proceso de cuantizacion: conversion automatica con FITQ 1.0 en la "EPYC2 FITQ Model Factory", verificacion de integridad con `fitq verify PASS` y perfil `--quality fast`. El formato .fitq se describe como determinista y neutral respecto al hardware, con ejecucion nativa en CUDA sm_70+ y sm_80+ y en Apple Metal.

## Capacidades

- Generacion de texto conversacional (pipeline image-text-to-text).
- Comprension de imagenes combinada con texto: el modelo acepta entradas de imagen y texto.
- Conversaciones multi-turno (tag conversational).
- Capacidades de razonamiento, codigo, matematicas, tool calling o agentes: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento o etiquetas think: no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistente multimodal en local para escritorio: ejecutar el modelo en una RTX 3090 de 24 GiB con contexto de 32k permite mantener conversaciones largas con imagenes adjuntas sin enviar datos a la nube, gracias al presupuesto de VRAM de 24 GiB y KV q8.
- Analisis de capturas y documentos escaneados: el pipeline image-text-to-text permite extraer y resumir informacion de imagenes en un flujo conversacional, util en entornos con requisitos de privacidad.
- Prototipado de aplicaciones de vision-lenguaje en consumer GPU: el formato .fitq portable permite desarrollar y probar en RTX 3090 o RTX 4090 y desplegar el mismo checkpoint en A100, H100 o Apple Metal sin reconvertir.
- Evaluacion comparativa de cuantizaciones: con 5,50 bpw y perfil `--quality fast`, es un candidato para medir la perdida de calidad frente al modelo base de 30B en tareas de descripcion de imagenes y VQA.
- Integracion en pipelines de investigacion academica: la licencia apache-2.0 y la verificacion SHA-256 facilitan la reproducibilidad de experimentos con modelos multimodales cuantizados.
- Despliegue en estaciones de trabajo con una sola GPU: el presupuesto de 24 GiB encaja en GPUs de gama profesional de una sola tarjeta (RTX 3090, L40S, RTX 6000 Ada) mediante los motores CUDAXceed.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 24 GiB para el checkpoint a 5,50 bpw (21,95 GB de pesos) con KV cache en q8 y contexto de 32k.
- GPU de referencia: NVIDIA GeForce RTX 3090 24GB (sm_86).
- GPU compatibles segun el autor: Volta (V100, sm_70), Turing (T4, 2080 Ti, sm_75), Ampere (A100, RTX 30, sm_80/86), Ada (RTX 40, L40S, RTX 6000 Ada, sm_89), Hopper (H100, H200, GH200, sm_90a), Blackwell (B200, RTX 50, RTX PRO 6000, sm_100a/103a/120a/121a) y Apple Metal.
- Cabe en GPU consumer: si, en RTX 3090 (24 GB) y previsiblemente en RTX 4090 (24 GB); no cabe en GPUs de 16 GB o menos a este bpw.
- Opciones de despliegue: motores CUDAXceed (hub unificado y forks por arquitectura: AmpereXceed-Dense, VoltaXceed-Dense, TuringXceed-Dense, AdaXceed-Dense, HopperXceed-Dense, BlackwellXceed-Dense), con toolchain fitq-Volta para cuantizacion y verificacion. Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-FITQ-5.5bpw | 30B (segun nombre; metadatos: 2,77B) | 32k | .fitq (FITQ 1.0) | apache-2.0 | Cuantizacion comunitaria; 21,95 GB; requiere runtime CUDAXceed |
| meta-models/Muse-Glimmer-1.5-30B | 30B | no disponible | no disponible | apache-2.0 | Modelo base sin cuantizar; referencia de calidad |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion a 5,50 bpw con perfil `--quality fast` implica una perdida de calidad frente al modelo base que no esta cuantificada en la informacion disponible.
- Los metadatos del Hub declaran 2.772.159.744 parametros de pesos, incoherente con la denominacion 30B del modelo base; conviene verificar el tamano real antes de planificar despliegues.
- El formato .fitq no es estandar: requiere los motores CUDAXceed o la libreria fitq, y no hay constancia de soporte en vLLM, llama.cpp, Ollama o TGI.
- El repositorio tiene 199 descargas y 0 likes, con publicacion reciente (diciembre de 2026): es un checkpoint comunitario sin validacion externa amplia.
- No hay informacion sobre sesgos, idiomas soportados ni tasas de alucinacion del modelo base.
- La licencia apache-2.0 permite uso comercial, pero se hereda del modelo base y debe revisarse el archivo LICENSE del repositorio.
- El contexto objetivo es de 32k; no hay datos sobre el contexto maximo nativo del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-FITQ-5.5bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (CudaXceed): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Fork AmpereXceed-Dense: https://github.com/wjsghk7664/AmpereXceed-Dense
- Fork VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
- Fork TuringXceed-Dense: https://github.com/wjsghk7664/TuringXceed-Dense
- Fork AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- Fork HopperXceed-Dense: https://github.com/wjsghk7664/HopperXceed-Dense
- Fork BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- Cuantizador fitq-Volta: https://github.com/wjsghk7664/fitq-Volta
- Especificacion FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
