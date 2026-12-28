# Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-2.5bpw-H5

## Resumen

Muse-Glimmer-1.5-30B-Unbound-exl3-2.5bpw-H5 es una cuantizacion EXL3 (ExLlamaV3) a 2,5 bits por peso del modelo nokeepai/Muse-Glimmer-1.5-30B-Unbound, generada por Honkware con la herramienta pack-llama. El pipeline declarado es image-text-to-text, por lo que el modelo base es multimodal (vision e imagen-texto), aunque no se detalla su arquitectura interna ni su configuracion de vision en la informacion disponible.

La cuantizacion permite ejecutar un modelo nominal de 30.000 millones de parametros en un espacio de 12,9 GB en repo (8,1 GiB de VRAM), lo que lo hace util para entornos con GPUs de consumo alto (24 GB) o GPUs de datacenter con margen de sobra. El build usa calibracion general (`wiki2`), asignacion sensible a la sensibilidad de capas y YAQA bilateral completo, con una deriva de perplejidad de +5,40 % frente al BF16 de referencia en `wiki2` y de 0,0778 de KL.

Publicado el 25 de diciembre de 2026 con licencia Apache 2.0, es un artefacto de interes para quien necesite inferencia local economica de un VLM de 30B con ExLlamaV3, aceptando el compromiso de calidad inherente a 2,5 bpw.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer multimodal (image-text-to-text); arquitectura interna no detallada |
| Parametros totales | 6.429.886.848 en los pesos cuantizados; modelo base nominal de 30B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 2,5 bpw (H5), calibracion general con YAQA bilateral |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato EXL3 (exllamav3) |

## Arquitectura y entrenamiento

El artefacto es una cuantizacion post-entrenamiento del checkpoint nokeepai/Muse-Glimmer-1.5-30B-Unbound. Se ha generado con pack-llama sobre ExLlamaV3, a 2,5 bits por peso con perfil H5, empleando calibracion general (`wiki2`), asignacion de bits sensible a la sensibilidad y YAQA bilateral completo. El repositorio ocupa 12,9 GB y se estima en 8,1 GiB de VRAM para inferencia.

No se dispone de informacion sobre el entrenamiento del modelo base (datos, tokens, RLHF/DPO) ni sobre innovaciones propias. La model card solo aporta metricas de calidad de la cuantizacion frente al BF16 de referencia: KL 0,0778 y perplejidad 6,87 (+5,40 %) en `wiki2`, y KL 0,1449 y perplejidad 1,85 (+14,81 %) en `self-gen`.

## Capacidades

- Generacion de texto conversacional en formato multimodal image-text-to-text.
- Procesamiento de imagen junto con texto (vision), segun el pipeline declarado.
- Cuantizacion EXL3 compatible con ExLlamaV3 para inferencia local.
- Capacidades de razonamiento, codigo, matematicas, tool calling o agentes: no disponibles en la informacion.

## Casos de uso

- Inferencia local de un VLM de 30B en GPU de 24 GB: gracias a los 8,1 GiB de VRAM estimados a 2,5 bpw, cabe en tarjetas como RTX 4090 con margen para contexto y cache KV.
- Analisis de imagenes en entornos sin conexion: despliegue con ExLlamaV3 en estaciones de trabajo con una unica GPU para tareas de descripcion o consulta sobre imagenes.
- Prototipado de pipelines multimodales en investigacion: permite evaluar el comportamiento del modelo base sin requerir el checkpoint BF16 completo.
- Servicio de chat multimodal de bajo coste: conversaciones imagen-texto en entornos con restricciones de memoria, asumiendo la perdida de calidad del cuantizado.
- Evaluacion comparativa de cuantizaciones: util como punto de referencia a 2,5 bpw frente a los builds de 3,0 y 4,0 bpw del mismo autor.
- Generacion asistida en aplicaciones de escritorio: integracion via ExLlamaV3 en herramientas locales con requisitos de huella reducida.

## Benchmarks y rendimiento

Metricas de cuantizacion publicadas por el autor frente al BF16 de referencia (`wiki2`, 32x2048, PPL ref. 6,51; `self-gen`, PPL ref. 1,61):

| Build | Huella | KL wiki2 | PPL wiki2 (Δ) | KL self-gen | PPL self-gen (Δ) |
|---|---|---|---|---|---|
| 2,5 bpw H5 (este) | 12,9 GB | 0,0778 | 6,87 (+5,40 %) | 0,1449 | 1,85 (+14,81 %) |
| 3,0 bpw H5 | 14,5 GB | 0,0408 | 6,68 (+2,49 %) | 0,0646 | 1,70 (+5,67 %) |
| 4,0 bpw H6 | 17,8 GB | 0,0096 | 6,55 (+0,51 %) | 0,0150 | 1,64 (+1,49 %) |
| SC 2,5 bpw H6 | 13,0 GB | 0,1214 | 7,17 (+9,99 %) | 0,0971 | 1,78 (+10,06 %) |
| SC 3,0 bpw H6 | 14,6 GB | 0,0583 | 6,81 (+4,54 %) | 0,0439 | 1,68 (+3,95 %) |
| SC 3,5 bpw H6 | 16,2 GB | 0,0275 | 6,63 (+1,80 %) | 0,0245 | 1,65 (+2,14 %) |
| SC 4,0 bpw H6 | 17,8 GB | 0,0149 | 6,58 (+1,05 %) | 0,0115 | 1,63 (+0,91 %) |
| SC 4,0 bpw H5 | 17,6 GB | 0,0158 | 6,58 (+1,04 %) | 0,0118 | 1,63 (+1,12 %) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 8,1 GiB para el build de 2,5 bpw H5; el repo ocupa 12,9 GB en disco.
- GPU recomendadas: GPUs consumer de 12-24 GB (RTX 4090, RTX 3090) y GPUs de datacenter (A100, H100) con margen amplio.
- Cabe en GPU consumer: si, en tarjetas con al menos ~10 GB de VRAM libre para pesos, mas cache KV y overhead.
- Despliegue: ExLlamaV3 (libreria declarada); otras opciones no indicadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Huella | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este build (2,5 bpw H5) | 30B nominales | EXL3 | 12,9 GB | Apache 2.0 | Hugging Face |
| Honkware 3,0 bpw H5 | 30B nominales | EXL3 | 14,5 GB | Apache 2.0 | Hugging Face |
| Honkware 4,0 bpw H6 | 30B nominales | EXL3 | 17,8 GB | Apache 2.0 | Hugging Face |
| nokeepai/Muse-Glimmer-1.5-30B-Unbound | 30B nominales | safetensors BF16 | no disponible | no disponible | Hugging Face |

No se dispone de modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2,5 bpw introduce degradacion medible: +5,40 % de perplejidad en `wiki2` y +14,81 % en `self-gen`; KL de 0,0778 y 0,1449 respectivamente.
- Sesgos, alucinacion y comportamiento multilingue del modelo base: no disponibles.
- Requiere ExLlamaV3 para cargar los pesos EXL3; no es compatible con otros runtimes sin conversion.
- El campo `inference: false` en la model card indica que no esta habilitado el widget de inferencia en el Hub.
- La longitud de contexto y los idiomas soportados no estan documentados; conviene verificarlos en la model card del modelo base antes de produccion.
- Uso comercial permitido por Apache 2.0, sujeto a las condiciones de la licencia del modelo base.

## Enlaces

- Repositorio: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-2.5bpw-H5
- Modelo base: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Herramienta de cuantizacion: https://github.com/Honkware/pack-llama
- Runtime: https://github.com/turboderp-org/exllamav3
- Coleccion de variantes: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-unbound-6b2c564d858bf807cc120ab2
- Build 3,0 bpw H5: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-3.0bpw-H5
- Build 4,0 bpw H6: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-4.0bpw
