# Abiray/Muse-Glimmer-1.5-30B-Uncensored-abliterated-i1-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-abliterated-i1-GGUF es una coleccion de cuantizaciones GGUF de un modelo multimodal vision-lenguaje de 30B (27.854.794.240 parametros segun los metadatos del Hub), derivado de `meta-models/Muse-Glimmer-1.5-30B` mediante una ablacion direccional de rango 1 sobre la capa 28. El modelo base fue modificado por `OpenUncensored` para reducir los rechazos del modelo original (`5/100` rechazos frente a `99/100` del modelo de serie, con `87.7%` de MMLU sin cambios y `0.017` de KL en prompts inocuos), y esta ficha corresponde a la conversion GGUF realizada por el usuario Abiray con `llama.cpp` (`commit 79513e8`, PR `#35153`), con cuantizacion imatrix y un proyector de vision nativo `mmproj-BF16`.

El modelo procesa texto e imagenes (pipeline `image-text-to-text`) y esta orientado a generacion de codigo, conversacion y razonamiento con etiquetas think y un parametro de esfuerzo de razonamiento (`reasoning_effort`). Su interes practico es que ofrece un modelo de 30B multimodal en archivos GGUF de un solo fichero, ejecutable en GPUs de consumo de 12 a 24 GB segun la cuantizacion elegida, con compatibilidad con llama.cpp, LM Studio, Ollama y KoboldCpp.

La relevancia actual radica en la combinacion de tres factores: soporte multimodal con proyector ViT-G/14, cuantizaciones con proteccion de tensores criticos (`attn_k`, `attn_v`, `token_embd` y `output` fijados a Q8_0 o Q6_K) y la eliminacion del sesgo de rechazo, lo que permite su uso en tareas de analisis de contenido sensible que el modelo original declinaba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) con proyector ViT-G/14; 52 capas segun los detalles de cuantizacion |
| Parametros totales | 27.854.794.240 (aprox. 27,85B; etiquetado como 30B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32768 tokens (valor usado en los comandos de ejemplo de la model card) |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, IQ3_XS, IQ2_M; proyector de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo unico) + `mmproj` GGUF para vision |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de 52 capas con un codificador de vision ViT-G/14 en BF16 (`clip.vision.projector_type = muse-glimmer-1.5`, 810 tensores) que se acopla al modelo de lenguaje mediante un proyector nativo. La variante "Uncensored" proviene de `OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored`, que aplica una ablacion direccional de rango 1 en la capa 28 con compensacion post-norm `(1 + w)` sobre 104 escritores. Segun la model card, esta intervencion reduce los rechazos de `99/100` a `5/100` manteniendo el `87.7%` de MMLU y un KL de `0.017` en prompts inocuos, sin afectar a la vision.

La cuantizacion se realizo con imatrix y proteccion selectiva de tensores: `attn_k` y `attn_v` quedan fijados en Q8_0 en las 52 capas, y `token_embd` y `output` en Q8_0 (para IQ4_XS a Q6_K) o Q6_K (para IQ3_XS e IQ2_M). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. Si se documenta soporte opcional de decodificacion especulativa DFlash-2 emparejando un drafter de aproximadamente 1,88 GB procedente de `meta-models/Muse-Glimmer-1.5-30B-GGUF`.

## Capacidades

- Generacion de texto conversacional multi-turno con etiquetas think y control de esfuerzo de razonamiento (`reasoning_effort`: `low`, `high`).
- Comprension de imagenes mediante el proyector ViT-G/14 (`mmproj-BF16`), con soporte de entrada image-text-to-text.
- Generacion de codigo, segun los tags del repositorio (`coding`).
- Razonamiento multi-paso, con modo de razonamiento configurable.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no documentado explicitamente en la model card; el uso de `--jinja` sugiere soporte de plantillas de chat con herramientas, pero no se confirma.
- Modo sin censura: el abliterado reduce drasticamente los rechazos, lo que habilita respuestas sobre contenido que el modelo original declinaba.
- Inferencia solo texto posible desactivando el proyector (`--no-mmproj`), con un ahorro de 3,85 GB de VRAM.

## Casos de uso

- Analisis de imagenes en local: con `mmproj-BF16` y una cuantizacion IQ4_XS o superior, el modelo puede describir, clasificar o extraer informacion de imagenes sin enviar datos a servicios externos, algo util en entornos con requisitos de privacidad.
- Generacion de codigo asistida en IDE: el tag `coding` y la ventana de 32K permiten integrar el modelo en asistentes de codigo locales mediante llama.cpp o LM Studio, con la cuantizacion Q4_K_M como opcion por defecto en GPUs de 24 GB.
- Atencion al cliente automatizada: la ventana de 32768 tokens y el formato conversacional permiten mantener dialogos largos con historial extenso, y el abliterado evita rechazos en consultas legitimes pero sensibles (salud, legal, seguridad).
- Investigacion sobre seguridad de IA: el modelo sirve como caso de estudio de ablacion direccional, ya que permite comparar el comportamiento del modelo de serie frente al abliterado con metricas publicadas (rechazos, MMLU, KL).
- Procesamiento de documentos con imagenes: capturas de pantalla, formularios escaneados o graficos pueden enviarse al modelo junto con instrucciones de extraccion, aprovechando la entrada image-text-to-text.
- Despliegue en equipos de gama consumer: con IQ3_XS (12,60 GB) o IQ2_M (10,66 GB) el modelo cabe en GPUs de 12 GB, lo que permite prototipado y uso personal en hardware asequible.
- Generacion creativa sin restricciones: el abliterado y el tag `uncensored` lo hacen adecuado para escritura creativa o roleplay donde el modelo original rechazaria ciertos temas.

## Benchmarks y rendimiento

La model card publica mediciones de perplejidad con `llama-perplexity` sobre WikiText-2 (`wiki.test.raw`, 8 chunks, `n_ctx = 512`) frente al BF16 sin cuantizar (PPL base = `7.4240`). No se publican resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) para esta variante cuantizada; el unico dato de MMLU mencionado es el `87.7%` del modelo abliterado frente al original, sin valor absoluto del original.

| Cuantizacion | Tamano | PPL | Diff | Mean KLD | 99.9% KLD | Top-1 | RMS dp |
|---|---|---|---|---|---|---|---|
| Q6_K | 23,56 GB | 7,4550 | +0,0310 | 0,00386 | 0,1081 | 97,75% | 1,53% |
| Q5_K_M | 20,70 GB | 7,4620 | +0,0380 | 0,00690 | 0,1936 | 96,67% | 2,31% |
| Q4_K_M | 18,01 GB | 7,4820 | +0,0580 | 0,01788 | 0,4438 | 94,90% | 3,72% |
| IQ4_XS | 16,34 GB | 7,5417 | +0,1177 | 0,02430 | 0,8307 | 94,07% | 4,28% |
| IQ3_XS | 12,60 GB | 7,8830 | +0,4590 | 0,09148 | 2,2543 | 87,99% | 8,58% |
| IQ2_M | 10,66 GB | 8,8872 | +1,4632 | 0,22703 | 5,3502 | 81,42% | 13,51% |

## Requisitos de hardware

- VRAM estimada para inferencia: 18,01 GB (Q4_K_M), 16,34 GB (IQ4_XS), 12,60 GB (IQ3_XS), 10,66 GB (IQ2_M), 20,70 GB (Q5_K_M) y 23,56 GB (Q6_K), mas 3,85 GB adicionales si se carga el proyector de vision BF16.
- GPU recomendadas segun la model card: 24 GB (RTX 3090/4090) para Q4_K_M; 32 GB para Q6_K o Q5_K_M; 16 GB para IQ4_XS en modo texto o IQ3_XS con vision; 12 GB para IQ2_M como opcion economica.
- Cabe en GPU de consumo: si, desde 12 GB con IQ2_M o IQ3_XS; en Mac de 32 GB con Q4_K_M y de 48 GB o mas con Q6_K.
- Opciones de despliegue: llama.cpp (b13436+), llama-server, LM Studio, Ollama y KoboldCpp; el proyector se verifica con `llama-mtmd-cli`.
- Latencia y throughput: no disponibles. Se documenta la opcion de decodificacion especulativa DFlash-2 con un drafter de aproximadamente 1,88 GB y `--spec-draft-n-max 15` para acelerar la generacion, pero sin cifras de rendimiento.
- Ajustes de muestreo recomendados: `temperature = 1.0`, `top-p = 0.95`, `top-k = 64`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tareas para establecer una comparativa cuantitativa con modelos de la misma categoria. La informacion disponible permite comparar solo variantes del mismo modelo:

| Variante | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (GGUF abliterado) | 27,85B | 32768 | Apache 2.0 | GGUF + mmproj | Cuantizaciones de 10,66 a 23,56 GB; rechazos reducidos |
| meta-models/Muse-Glimmer-1.5-30B | 27,85B | no disponible | no disponible | no disponible | Modelo base original, con rechazos (`99/100`) |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 27,85B | no disponible | no disponible | no disponible | Fuente de la ablacion de rango 1 en la capa 28 |
| meta-models/Muse-Glimmer-1.5-30B-GGUF | 27,85B | no disponible | no disponible | GGUF | Incluye drafter DFlash-2 de aproximadamente 1,88 GB |

## Limitaciones y advertencias

- El abliterado elimina la mayor parte de los rechazos, lo que implica que el modelo puede generar contenido danino, ilegal o inseguro; no es adecuado para despliegues publicos sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual para esta variante; como todo modelo de lenguaje, puede inventar datos, especialmente en modo sin censura donde no hay salvaguardas.
- La cuantizacion IQ2_M degrada notablemente la calidad (PPL +1,4632, Top-1 81,42%, RMS dp 13,51%); la propia model card la recomienda solo como respaldo para chat o creacion, no para codigo o herramientas.
- El proyector de vision no debe mezclarse con proyectores de la version 1.0; hay que usar el `mmproj-BF16` especifico de esta version.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento multilingue fuera del ingles sin evaluacion previa.
- La licencia Apache 2.0 se hereda del modelo base, pero el autor no detalla si la modificacion abliterada introduce restricciones adicionales; conviene verificar los terminos del modelo base antes de uso comercial.
- El repositorio tiene 0 descargas y 7 likes en el momento de la consulta, por lo que no existe validacion comunitaria extensa de los archivos publicados.
- El contexto de 32768 tokens es el valor usado en los ejemplos de la model card; no se especifica si es el maximo nativo del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Abiray/Muse-Glimmer-1.5-30B-Uncensored-abliterated-i1-GGUF
- Modelo fuente abliterado: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF del modelo base (drafter DFlash-2): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Repositorio llama.cpp (PR #35153, commit 79513e8): no disponible como enlace directo en la informacion proporcionada
