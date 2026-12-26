# Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-2.5bpw

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-2.5bpw es una cuantizacion en formato EXL3 (ExLlamaV3) a 2,5 bits por peso del modelo multimodal Muse-Glimmer-1.5-30B-Uncensored, publicado por el usuario Honkware. El modelo base, de 30.000 millones de parametros, esta orientado a tareas de codigo agentico, uso de herramientas y conversacion multimodal imagen-texto. Esta version comprimida reduce el peso a 13,1 GB y unos 8,3 GiB de VRAM, lo que permite ejecutar un modelo de 30B en GPUs de consumo.

La relevancia de esta ficha radica en que demuestra que es posible servir un modelo de 30B multimodal en GPUs de 8-12 GB mediante cuantizacion extrema (2,5 bpw) con una perdida de perplejidad del +8,72% respecto al modelo sin cuantizar. La cuantizacion incluye receta mixta (codebook mul1, tasas semi-enteras, atencion Q/K/V/G fusionada y piso de >=4 bits en atencion completa NoPE), y el autor ofrece variantes desde 2,0 hasta 6,0 bpw, ademas de drafters para decodificacion especulativa DFlash-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con atencion fusionada Q/K/V/G; detalles finos no disponibles |
| Parametros totales | 30B segun nombre del modelo; metadatos del Hub indican 6.511.782.272 parametros de pesos |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 2,5 bpw (SC, codebook mul1); variantes 2,0/3,0/3,5/4,0/5,0/6,0 bpw en la coleccion del autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo base es Muse-Glimmer-1.5-30B-Uncensored, un transformer multimodal de 30.000 millones de parametros con entrada imagen-texto y salida de texto, disenado para codigo agentico y uso de herramientas. La model card no detalla la arquitectura interna (numero de capas, tipo de atencion, vision encoder), por lo que esos datos quedan como no disponibles.

El proceso de cuantizacion aplicado por Honkware emplea ExLlamaV3 v1.7.5 con un codebook mul1, tasas semi-enteras, fusion Q/K/V/G en atencion y un piso minimo de 4 bits en las capas de atencion completa NoPE. Los datos de calibracion y entrenamiento del modelo base no se detallan; la cuantizacion se evalua sobre wiki2 con 10x2048 tokens frente a la referencia sin cuantizar (PPL 6,09). El repo 2,5 bpw obtiene PPL 6,63 (+8,72%), mediana KL 0,0395 y p95 KL 0,4812.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes en combinacion con texto (pipeline image-text-to-text).
- Codigo agentico y razonamiento multi-paso.
- Uso de herramientas / function calling (tag tool-use).
- Capacidades multilingues: no disponibles en la informacion.
- Modo "uncensored": el modelo base elimina o relaja las restricciones de contenido del modelo original.

## Casos de uso

- Asistente de codigo agentico en local: el modelo soporta tool-use y codigo agentico; con 8,3 GiB de VRAM puede desplegarse en una RTX 4070 o superior y usarse como backend de un agente de programacion.
- Atencion al cliente con entrada multimodal: al aceptar imagen y texto, puede gestionar consultas donde el usuario adjunta capturas o fotos.
- Automatizacion de pipelines CI/CD con llamadas a herramientas: el tag tool-use permite integrarlo en flujos que invocan comandos o APIs.
- Chat local en estaciones de trabajo sin GPU de datacenter: el tamano de 13,1 GB cabe en GPUs de consumo de 12 GB con cuantizacion 2,5 bpw.
- Investigacion sobre cuantizacion extrema: los datos de KL y PPL permiten evaluar el impacto de 2,5 bpw frente a 3,0-6,0 bpw del mismo autor.
- Servidor OpenAI-compatible ligero: mediante TabbyAPI puede exponerse como endpoint HTTP compatible con clientes OpenAI.
- Decodificacion especulativa en produccion: emparejado con un drafter DFlash-2 (por ejemplo 6,0 bpw, 2,4 GB) para aumentar throughput en GPUs de 12-16 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica publicada es la evaluacion de cuantizacion sobre wiki2:

| Version | Tamano | VRAM | med KL | mean KL | p95 KL | PPL | Delta PPL |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2,0 bpw SC | 11,4 GB | 6,8 GiB | 0,1015 | 0,2701 | 1,0544 | 7,52 | +23,38% |
| 2,5 bpw SC (esta) | 13,1 GB | 8,3 GiB | 0,0395 | 0,1217 | 0,4812 | 6,63 | +8,72% |
| 3,0 bpw SC | 14,6 GB | 9,8 GiB | 0,0195 | 0,0626 | 0,2333 | 6,33 | +3,90% |
| 4,0 bpw SC | 17,8 GB | 12,7 GiB | 0,0057 | 0,0249 | 0,1017 | 6,12 | +0,49% |
| 6,0 bpw SC | 24,1 GB | 18,6 GiB | 0,0005 | 0,0149 | 0,0342 | 6,03 | -1,00% |

Referencia sin cuantizar: PPL 6,09.

## Requisitos de hardware

- VRAM estimada: 8,3 GiB para la variante 2,5 bpw (13,1 GB en disco).
- GPU recomendadas: RTX 4070 Ti / RTX 4080 / RTX 4090 (16-24 GB) para margen comodo; cabe en GPUs de 10-12 GB con contexto reducido.
- Cabe en consumer GPU: si, en RTX 3080 10 GB, RTX 4070 12 GB o superiores.
- Opciones de despliegue: TabbyAPI (servidor OpenAI-compatible), text-generation-webui con loader ExLlamaV3, API Python directa de exllamav3 >= 1.7.6.
- Decodificacion especulativa: drafters DFlash-2 de 1,4-3,0 GB (variantes 3,0 a 8,0 bpw) permiten emparejarlo en GPUs de 12-16 GB.
- Latencia y throughput: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-2.5bpw | 30B | no disponible | EXL3 | 2,5 bpw | Apache 2.0 | HF (80 descargas) |
| Muse-Glimmer-1.5-30B-Uncensored (base) | 30B | no disponible | safetensors | sin cuantizar | no disponible | HF |
| Honkware Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-3.0bpw | 30B | no disponible | EXL3 | 3,0 bpw | Apache 2.0 | HF |
| Otros modelos multimodales 30B abiertos | no disponible | no disponible | - | - | - | no disponible |

## Limitaciones y advertencias

- La cuantizacion a 2,5 bpw degrada la perplejidad en un +8,72% y el KL p95 hasta 0,4812; para tareas sensibles conviene usar 3,5 bpw o superior.
- El modelo es "Uncensored": no se aplican filtros de contenido, lo que implica riesgos legales y de seguridad si se expone a usuarios finales sin moderacion externa.
- No se dispone de informacion sobre los datos de entrenamiento ni sobre sesgos del modelo base; el riesgo de alucinacion no esta documentado.
- La longitud de contexto, los idiomas soportados y el rendimiento en benchmarks son desconocidos; no se deben asumir capacidades no verificadas.
- El formato EXL3 requiere exllamav3 >= 1.7.5/1.7.6; no es compatible con llama.cpp, Ollama ni vLLM.
- El numero de descargas (80) y likes (0) indica un modelo muy poco validado por la comunidad.
- La licencia Apache 2.0 es del repositorio cuantizado; el modelo base podria tener condiciones adicionales no documentadas.

## Enlaces

- Repositorio HF: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-2.5bpw
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Coleccion completa: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-uncensored-exl3-sc-6b273fa211a248fd09b9e3ba
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
