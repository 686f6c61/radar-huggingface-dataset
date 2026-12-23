# Morrowmake/Qwen4-35B-A3B-FITQ2-2.75bpw

## Resumen

Morrowmake/Qwen4-35B-A3B-FITQ2-2.75bpw es una cuantizacion de terceros del modelo base Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de la familia Qwen4 con capacidad de entrada imagen-texto (pipeline `image-text-to-text`). La cuantizacion emplea el formato FITQ 2.0 (desarrollado por Morrowmake, con version `2.0-dev` y 17 shards) con una precision media de 2,75 bits por peso (bpw), asignando codigos de cuantizacion heterogeneos entre 1,50 y 8,00 bpw segun la sensibilidad de cada tensor.

El objetivo es reducir el peso en GPU a 12,77 GB (11,84 GB de pesos de texto mas 0,32 GB de vision y 0,61 GB de drafter MTP), manteniendo tablas de host de 38,15 GB en precision exacta y un tamano total en disco de 50,94 GB. El repo de Hugging Face ocupa 54,7 GB y los metadatos del Hub reportan 24.603.964.808 parametros en los pesos completos. La licencia es Apache 2.0.

La relevancia de esta ficha es limitada: se trata de una cuantizacion publicada por un tercero, sin descargas ni likes, sin model card tecnica detallada del modelo base y sin resultados de benchmarks. No se dispone de informacion sobre arquitectura interna, datos de entrenamiento ni evaluaciones del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag `qwen4_moe`); detalles internos no disponibles |
| Parametros totales | 24.603.964.808 (metadatos del Hub); el nombre del repo indica 35B-A3B, discrepancia no aclarada |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 2.0 (`2.0-dev`), media 2,75 bpw; codigos `fq1p5` a `plain8` (1,50-8,00 bpw); activaciones en `A8` dinamico con bloques de 128 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (17 shards); 54,7 GB en el repo |

Datos de la cuantizacion proporcionados por el autor:

| Propiedad | Valor |
|---|---|
| Pesos de texto en GPU | 11,84 GB |
| Pesos totales en GPU | 12,77 GB (0,32 GB vision + 0,61 GB drafter MTP) |
| Tablas de host | 38,15 GB (`exact`) |
| Tamano total en disco | 50,94 GB |
| Compatibilidad TP nativa | TP=1, TP=2, TP=4 |

Distribucion de codigos por peso:

| Codigo | Bits/peso | Tensores | Cuota de peso |
|---|---:|---:|---:|
| `fq1p5` | 1,50 | 139 | 0,7% |
| `fq1p75` | 1,75 | 505 | 2,6% |
| `fq2` | 2,00 | 3.352 | 14,9% |
| `fq2p5` | 2,50 | 8.700 | 38,6% |
| `fq3` | 3,00 | 6.731 | 29,0% |
| `fq3p5` | 3,50 | 1.026 | 4,0% |
| `fq4` | 4,00 | 43 | 0,6% |
| `fq4p5` | 4,50 | 71 | 1,3% |
| `fq5` | 5,00 | 101 | 2,5% |
| `fq5p5` | 5,50 | 40 | 0,5% |
| `fq6` | 6,00 | 664 | 4,1% |
| `plain8` | 8,00 | 169 | 1,1% |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Qwen4-35B-A3B en la documentacion proporcionada. Los metadatos indican que pertenece a la familia Qwen4 y que es un modelo MoE (etiqueta `qwen4_moe`), con una nomenclatura que sugiere 35B parametros totales y unos 3B activos, aunque los metadatos del Hub reportan 24.603.964.808 parametros en los pesos. Esta discrepancia no se aclara en la model card.

La model card de la cuantizacion menciona la presencia de un drafter MTP (multi-token prediction) de 0,61 GB, lo que apunta a soporte de decodificacion especulativa en la arquitectura base. Tambien incluye un modulo de vision de 0,32 GB, coherente con el pipeline `image-text-to-text`. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras.

La cuantizacion FITQ 2.0 aplica codigos de precision heterogeneos por tensor, con la mayor parte del peso concentrada en `fq2p5` (38,6%), `fq3` (29,0%) y `fq2` (14,9%), y una cola de tensores en `fq6` y `plain8` para capas sensibles. Las activaciones se cuantizan a 8 bits de forma dinamica en bloques de 128. Las tablas de host (38,15 GB) se almacenan en precision exacta, lo que implica que la inferencia requiere tanto memoria de GPU como memoria de sistema.

## Capacidades

- Generacion de texto y razonamiento: no disponible (sin evaluacion publicada).
- Codigo y matematicas: no disponible.
- Vision: el pipeline declarado es `image-text-to-text` y la cuantizacion incluye 0,32 GB de pesos de vision, lo que indica soporte multimodal imagen-texto.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Decodificacion especulativa: se incluye un drafter MTP de 0,61 GB, lo que sugiere soporte de generacion especulativa.
- Etiquetas think: no se mencionan en la informacion disponible.

## Casos de uso

- Despliegue de un MoE multimodal en una sola GPU de 16-24 GB: los pesos en GPU suman 12,77 GB, por lo que un modelo MoE con vision puede cargarse en GPUs consumer de gama alta (RTX 4090, RTX 5090) o en A10/L4, siempre que el host disponga de al menos 38 GB de RAM para las tablas exactas.
- Inferencia multimodal en entornos con presupuesto de VRAM ajustado: la combinacion de cuantizacion heterogenea y activaciones A8 permite servir tareas de imagen-texto en hardware donde el modelo base en BF16 no cabria.
- Servicio con tensor parallelism: la compatibilidad nativa con TP=1, TP=2 y TP=4 permite escalar la inferencia en configuraciones multi-GPU sin recuantizar.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio sirve como referencia para estudiar el impacto de FITQ 2.0 a 2,75 bpw frente a cuantizaciones uniformes de 2-4 bits.
- Prototipado de pipelines de vision-lenguaje: al incluir modulo de vision y drafter MTP, permite probar flujos de descripcion de imagenes, VQA o extraccion de informacion de documentos.
- Integracion en entornos de investigacion con memoria de sistema abundante: las tablas de host de 38,15 GB en precision exacta hacen viable la experimentacion en estaciones de trabajo con 64 GB o mas de RAM.
- Verificacion de integridad de artefactos cuantizados: la model card documenta el comando `fitq verify .`, util en pipelines de validacion de modelos antes de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 12,77 GB de pesos en GPU (11,84 GB texto + 0,32 GB vision + 0,61 GB drafter MTP). A esto hay que anadir la memoria de activaciones, KV cache y buffers de runtime, no cuantificada en la informacion disponible.
- Memoria de sistema: al menos 38,15 GB de RAM para las tablas de host en precision exacta.
- GPU recomendadas: no se especifican en la model card. Por volumen de pesos, cabria en RTX 4090 (24 GB), RTX 5090 (32 GB), A10 (24 GB), L4 (24 GB), A100 (40/80 GB) y H100 (80 GB), quedando margen para activaciones y KV cache.
- Cabe en GPU consumer: si, en GPUs con 24 GB o mas de VRAM, siempre que el host tenga RAM suficiente.
- Opciones de despliegue: no se indican en la model card. El formato es safetensors con cuantizacion FITQ 2.0, por lo que requiere el runtime FITQ (repositorio github.com/Morrowmake/fitq); no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de otras cuantizaciones comparables en la informacion proporcionada. La comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Morrowmake/Qwen4-35B-A3B-FITQ2-2.75bpw | 24,6B reportados (nombre 35B-A3B) | no disponible | FITQ 2.0, safetensors | apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face (referenciado) |
| Otras cuantizaciones de Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen alternativas comparables con datos verificables en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no hay evaluacion del modelo base ni de la cuantizacion.
- Riesgo de alucinacion: no cuantificado; la cuantizacion a 2,75 bpw media puede degradar la fidelidad respecto al modelo base, pero no hay datos que lo confirmen.
- Limitaciones de contexto o idioma: no disponibles; los idiomas no estan declarados y la longitud de contexto no se indica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen/Qwen4-35B-A3B, no incluida en la informacion.
- Discrepancia de parametros: el nombre del repo indica 35B-A3B y los metadatos del Hub reportan 24.603.964.808 parametros; no se aclara en la model card.
- Dependencia de runtime propietario: el formato FITQ 2.0 (`2.0-dev`) requiere el runtime FITQ; no se confirma soporte en vLLM, llama.cpp, Ollama o TGI.
- Version en desarrollo: la cuantizacion usa `2.0-dev`, lo que sugiere un formato no estabilizado.
- Requisito de memoria de host: las tablas exactas de 38,15 GB impiden el despliegue en maquinas con menos RAM, aunque la GPU tenga VRAM suficiente.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria.
- Sin benchmarks: no hay evidencia publicada de calidad tras la cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/Morrowmake/Qwen4-35B-A3B-FITQ2-2.75bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio FITQ: https://github.com/Morrowmake/fitq
