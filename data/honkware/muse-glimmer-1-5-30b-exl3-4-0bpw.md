# Honkware/Muse-Glimmer-1.5-30B-exl3-4.0bpw

## Resumen

Muse-Glimmer-1.5-30B-exl3-4.0bpw es una cuantizacion en formato EXL3 de 4,0 bits por peso del modelo multimodal Muse-Glimmer-1.5-30B, desarrollado por meta-models y cuantizado por Honkware. El modelo original es un modelo de vision-lenguaje (pipeline image-text-to-text) orientado a conversacion, y esta version reduce el peso a 18,1 GB (aproximadamente 13,0 GiB de VRAM) para facilitar su despliegue en GPU de consumo y estaciones de trabajo con 16-24 GB.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 30B con capacidades de vision en hardware mucho mas modesto que el BF16 original, con una perdida de perplejidad medida de solo +0,68 % frente a la referencia BF16 (PPL 6,56), segun la evaluacion del propio cuantizador con `qbench` sobre `wiki2, 32x2048`. Ademas, el ecosistema ExLlamaV3 incluye soporte de decodificacion especulativa mediante drafters DFlash-2, lo que mejora el throughput en inferencia local.

La cuantizacion esta publicada bajo licencia Apache 2.0 y se distribuye en safetensors con la libreria exllamav3, lo que la hace adecuada para servidores compatibles con OpenAI como TabbyAPI o interfaces locales como text-generation-webui.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal de tipo vision-lenguaje; arquitectura interna no detallada en la informacion proporcionada) |
| Parametros totales | 9.041.754.496 segun metadatos del Hub (el nombre comercial indica 30B; discrepancia no aclarada en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 4,0 bits por peso (codebook `mul1`, head bits 8, vision tower 6 bits, out-scales `yaqa`); la coleccion del autor incluye variantes de 2,5, 3,0, 3,25, 3,5, 4,0, 4,5, 5,0 y 6,0 bpw |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Muse-Glimmer-1.5-30B (tipo de transformer, mecanismo de atencion, datos de entrenamiento, numero de tokens o si se aplicaron tecnicas de RLHF o DPO). Lo que si se documenta es que se trata de un modelo multimodal de tipo image-text-to-text con torre de vision, ya que la receta de cuantizacion dedica 6 bits a la torre de vision y el pipeline declarado es image-text-to-text.

La innovacion tecnica destacable de esta publicacion es la propia cuantizacion EXL3: se ha calibrado con 250 filas y 2048 columnas, usando codebook `mul1` y escalas de salida `yaqa`, con ExLlamaV3 1.7.5. El autor reporta metricas de fidelidad frente a BF16 (PPL 6,56): a 4,0 bpw, KL mediana de 0,0032, KL media de 0,0103 y PPL de 6,61 (+0,68 %). Ademas, el ecosistema admite decodificacion especulativa con drafters DFlash-2 (repositorios `assistant` en distintos bpw), lo que acelera la generacion en inferencia local.

## Capacidades

- Generacion de texto conversacional en formato chat (etiqueta `conversational` en el Hub).
- Comprension de imagenes y texto combinados (pipeline image-text-to-text, torre de vision cuantizada a 6 bits).
- Razonamiento multimodal: descripcion de imagenes, preguntas y respuestas sobre contenido visual, extraccion de informacion de capturas o documentos escaneados (segun el pipeline declarado; no se detallan capacidades especificas en la informacion disponible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados en el Hub).
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.
- Aceleracion mediante decodificacion especulativa con drafters DFlash-2 en ExLlamaV3 >= 1.7.5 o TabbyAPI.

## Casos de uso

- Asistente visual local en estacion de trabajo: con 13,0 GiB de VRAM a 4,0 bpw, el modelo cabe en GPU de 16 GB y permite conversaciones image-text-to-text sin enviar imagenes a la nube, util en entornos con requisitos de privacidad.
- Atencion al cliente con soporte de imagenes: el modelo puede gestionar conversaciones multi-turno en las que el usuario adjunta capturas de pantalla o fotos de productos; la ventana de contexto concreta no esta documentada, por lo que habria que validarla antes de produccion.
- Analisis de documentos escaneados y recibos: extraccion y resumen de informacion a partir de imagenes en un pipeline local servido con TabbyAPI, aprovechando la compatibilidad OpenAI para integrarlo con clientes existentes.
- Prototipado rapido de aplicaciones multimodales: mediante la API Python directa de ExLlamaV3 se puede embeber el modelo en notebooks o scripts de investigacion sin infraestructura de servidor.
- Despliegue en servidor interno compatible con OpenAI: TabbyAPI expone un endpoint HTTP compatible con OpenAI, lo que permite sustituir llamadas a APIs externas por inferencia local en aplicaciones ya escritas contra ese formato.
- Evaluacion comparativa de cuantizaciones: la coleccion del autor ofrece variantes de 2,5 a 6,0 bpw con metricas KL y PPL publicadas, lo que permite elegir el punto de equilibrio entre VRAM y fidelidad para un caso concreto (por ejemplo, 3,5 bpw para 11,5 GiB o 5,0 bpw para 15,6 GiB).
- Generacion acelerada en local con decodificacion especulativa: emparejando el modelo con un drafter `assistant` de 1,4-3,0 GB se reduce la latencia en GPUs de 12-32 GB, util para chat interactivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Lo unico que se publica son metricas de fidelidad de la cuantizacion frente a BF16, evaluadas con `qbench` sobre `wiki2, 32x2048`:

| BPW | Tamano | VRAM | KL mediana | KL media | PPL | Delta PPL |
|---|---:|---:|---:|---:|---:|---:|
| 2,5 | 13,1 GB | 8,3 GiB | 0,0208 | 0,0655 | 6,89 | +5,01 % |
| 3,0 | 14,6 GB | 9,7 GiB | 0,0103 | 0,0331 | 6,72 | +2,35 % |
| 3,25 | 15,4 GB | 10,5 GiB | 0,0091 | 0,0297 | 6,71 | +2,18 % |
| 3,5 | 16,5 GB | 11,5 GiB | 0,0058 | 0,0187 | 6,65 | +1,30 % |
| 4,0 (esta ficha) | 18,1 GB | 13,0 GiB | 0,0032 | 0,0103 | 6,61 | +0,68 % |
| 4,5 | 19,3 GB | 14,1 GiB | 0,0026 | 0,0080 | 6,59 | +0,47 % |
| 5,0 | 20,9 GB | 15,6 GiB | 0,0013 | 0,0042 | 6,58 | +0,22 % |
| 6,0 | 24,1 GB | 18,5 GiB | 3,24e-04 | 0,0011 | 6,57 | +0,09 % |

Referencia BF16: PPL 6,56.

## Requisitos de hardware

- VRAM estimada para inferencia: 13,0 GiB a 4,0 bpw segun el autor (el repo ocupa 18,1 GB en disco); la coleccion cubre desde 8,3 GiB (2,5 bpw) hasta 18,5 GiB (6,0 bpw).
- GPU recomendadas: tarjetas con 16 GB o mas para este repo (por ejemplo, RTX 4080/4090, RTX A4000/A5000, L4, A10); en GPUs de 24 GB o mas (RTX 3090, RTX 4090, A5000, L40S, A100, H100) hay margen para contexto largo y drafter.
- Cabe en GPU de consumo: si, en RTX 4080/4090 de 16-24 GB a 4,0 bpw; para GPUs de 12 GB habria que bajar a 3,5 bpw (11,5 GiB) o 3,25 bpw (10,5 GiB), o recurrir a 2,5 bpw (8,3 GiB) en GPUs de 8-10 GB.
- Opciones de despliegue: ExLlamaV3 (API Python directa), TabbyAPI (servidor HTTP compatible con OpenAI), text-generation-webui (loader ExLlamaV3). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato EXL3.
- Decodificacion especulativa: soportada con drafters DFlash-2 (`assistant`) de 1,4 GB (3,0 bpw), 1,7 GB (4,0 bpw), 2,4 GB (6,0 bpw, recomendado por el autor) y 3,0 GB (8,0 bpw); referencia BF16 de 5,5 GB.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a variantes de cuantizacion del mismo modelo:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-exl3-4.0bpw | 9.041.754.496 (metadatos Hub) | no disponible | EXL3 4,0 bpw | apache-2.0 | Hugging Face (Honkware) |
| Muse-Glimmer-1.5-30B-exl3-3.5bpw | idem | no disponible | EXL3 3,5 bpw | apache-2.0 | Hugging Face (Honkware) |
| Muse-Glimmer-1.5-30B-exl3-6.0bpw | idem | no disponible | EXL3 6,0 bpw | apache-2.0 | Hugging Face (Honkware) |
| meta-models/Muse-Glimmer-1.5-30B (BF16) | idem | no disponible | safetensors BF16 | apache-2.0 | Hugging Face (meta-models) |

Comparativa con modelos de otros autores: no disponible.

## Limitaciones y advertencias

- La informacion disponible no documenta sesgos conocidos del modelo base; al ser un modelo multimodal entrenado con datos no descritos, pueden existir sesgos visuales y culturales no evaluados.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual ni de alucinacion visual; en tareas de descripcion de imagenes o extraccion de datos conviene validar las salidas.
- La cuantizacion a 4,0 bpw introduce una degradacion medible frente a BF16 (PPL 6,61 frente a 6,56, +0,68 %; KL media 0,0103), aceptable para uso general pero a considerar en tareas sensibles.
- La torre de vision se cuantiza a 6 bits, por lo que la calidad en tareas visuales finas puede diferir del modelo BF16.
- Longitud de contexto e idiomas soportados no estan documentados; no se puede garantizar el comportamiento en contextos largos ni en castellano sin evaluacion previa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base `meta-models/Muse-Glimmer-1.5-30B` por si anaden terminos adicionales.
- El formato EXL3 solo es utilizable con ExLlamaV3 y sus cargadores (TabbyAPI, text-generation-webui); no es compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita las opciones de despliegue en infraestructura estandar.
- Existe una discrepancia entre el nombre comercial (30B) y los parametros declarados en los metadatos del Hub (9.041.754.496); no se aclara en la informacion disponible y debe verificarse antes de planificar recursos.
- El campo `inference: false` en la model card indica que el repositorio no esta pensado para inferencia directa con la libreria estandar de Transformers, sino a traves de ExLlamaV3.
- El modelo se publico en diciembre de 2026 y cuenta con 452 descargas y 5 likes en el Hub, por lo que la validacion comunitaria es escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-4.0bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion de cuantizaciones EXL3: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-6b25bb4c2d51fcef685abb9c
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
- Drafter 3,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw
- Drafter 4,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw
- Drafter 6,0 bpw (recomendado): https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw
- Drafter 8,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw
- Drafter BF16 de referencia: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
