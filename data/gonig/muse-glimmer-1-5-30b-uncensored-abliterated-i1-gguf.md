# gonig/Muse-Glimmer-1.5-30B-Uncensored-abliterated-i1-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-abliterated-i1-GGUF es un conjunto de cuantizaciones GGUF del modelo multimodal Muse-Glimmer-1.5-30B en su variante "Uncensored", obtenida mediante una abliteration de rango 1 sobre el modelo base meta-models/Muse-Glimmer-1.5-30B. El repositorio lo publica el usuario gonig y los ficheros referenciados en la model card apuntan al espacio de Abiray; el pipeline declarado es image-text-to-text, por lo que el modelo procesa texto e imagen (y, segun la model card, tambien video mediante el proyector nativo).

El modelo base tiene 27.854.794.240 parametros (unos 27,9 mil millones) y una arquitectura de tipo transformer denso, no MoE. La relevancia de esta publicacion es practica: ofrece variantes de 2 a 6 bits con imatrix, pensadas para ejecutarse en llama.cpp, LM Studio, Ollama y KoboldCpp en GPU de consumo, con un proyector de vision BF16 separado de 3,85 GB que se puede omitir para ahorrar VRAM en modo solo texto.

La variante "Uncensored" aplica una ablacion direccional de rango 1 en la capa 28 con compensacion post-norm (1 + w) sobre 104 escritores, reduciendo los rechazos de 99/100 a 5/100 segun la model card, con un 87,7 % de MMLU sin cambios y una divergencia KL de 0,017 en prompts inocuos. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (vision-language), con proyector ViT-G/14 BF16 |
| Parametros totales | 27.854.794.240 (aprox. 27,9 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (los ejemplos de uso emplean `-c 32768`) |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, IQ3_XS, IQ2_M (GGUF con imatrix); proyector mmproj en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero unico), mas mmproj GGUF para vision |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base mas alla de su naturaleza vision-language y del proyector de vision, descrito como un encoder ViT-G/14 en BF16 con `clip.vision.projector_type = muse-glimmer-1.5` y 810 tensores. El modelo tiene 52 capas segun la seccion de cuantizacion, donde se indica que `attn_k` y `attn_v` quedan fijados a Q8_0 en las 52 capas, y que `token_embd` y `output` se fijan a Q8_0 (en IQ4_XS–Q6_K) o Q6_K (en IQ3_XS–IQ2_M). No se proporcionan datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

La innovacion destacable de esta variante es la abliteration: una ablacion direccional de rango 1 en la capa 28 con compensacion post-norm (1 + w) aplicada sobre 104 escritores, que segun el autor reduce los rechazos de 99/100 a 5/100 manteniendo el 87,7 % de MMLU y una KL de 0,017 en prompts inocuos, sin tocar la parte de vision. Ademas, la model card menciona soporte opcional de decodificacion especulativa DFlash-2 emparejando un drafter de aproximadamente 1,88 GB del repositorio meta-models/Muse-Glimmer-1.5-30B-GGUF, con `--spec-type draft-dflash` y hasta 15 tokens de borrador.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat Jinja (`--jinja`).
- Razonamiento configurable mediante el parametro `reasoning_effort` en la plantilla de chat (valores `high` y `low` en los ejemplos).
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el proyector mmproj-BF16; la model card indica que el proyector nativo cubre vision y video.
- Generacion de codigo, segun las etiquetas del repositorio (`coding`).
- Capacidades de vision sin alterar por la abliteration, segun la model card.
- Compatibilidad con endpoints y con el ecosistema llama.cpp (llama-server, llama-mtmd-cli), LM Studio, Ollama y KoboldCpp.
- Soporte de decodificacion especulativa DFlash-2 opcional.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente conversacional local sin filtros de rechazo: el modelo puede mantener dialogos multi-turno con contexto de hasta 32 K tokens en los ejemplos de la model card, usando Q4_K_M en una GPU de 24 GB; la abliteration reduce los rechazos a 5/100, lo que resulta util en entornos de investigacion sobre seguridad y jailbreaks.
- Analisis de imagenes en local: con el mmproj-BF16 y una cuantizacion IQ3_XS (12,60 GB) o IQ4_XS (16,34 GB) cabe en GPU de 16-24 GB y permite describir, clasificar o extraer informacion de imagenes sin enviar datos a la nube.
- Generacion de codigo asistida en estaciones de trabajo: la model card recomienda IQ3_XS o superior para codigo y herramientas; con Q4_K_M (18,01 GB) y `reasoning_effort: high` se puede integrar en un servidor llama-server local expuesto como endpoint compatible.
- Procesamiento de video y vision por computador: el proyector nativo `muse-glimmer-1.5` soporta video, por lo que el modelo sirve para resumir o anotar clips en pipelines de investigacion, siempre que se disponga de VRAM para el proyector (3,85 GB adicionales).
- Evaluacion de robustez y red-teaming: la comparativa de la model card entre la version stock (99/100 rechazos) y la abliterada (5/100) convierte este modelo en una referencia para medir el efecto de la ablacion sobre la tasa de rechazo y el rendimiento (MMLU 87,7 %).
- Despliegue en hardware de consumo con presupuesto ajustado: IQ2_M (10,66 GB) permite ejecutar el modelo en GPU de 12 GB para chat y creatividad, aceptando una perdida notable de calidad (PPL 8,8872 frente a 7,4240 del BF16).
- Inferencia acelerada con decodificacion especulativa: emparejando IQ4_XS con el drafter DFlash-2 de 1,88 GB se puede reducir la latencia en generacion larga en entornos con dos GPU o con memoria suficiente.

## Benchmarks y rendimiento

La model card publica mediciones de cuantizacion con `llama-perplexity` sobre `wiki.test.raw` (8 chunks, `n_ctx = 512`) frente al BF16 sin cuantizar, con una perplejidad base de 7,4240. No se publican resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) mas alla del dato de MMLU del 87,7 % sin cambios tras la abliteration.

| Cuantizacion | Tamano | PPL | Diferencia | KLD medio | KLD 99,9 % | Top-1 | RMS dp |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q6_K | 23,56 GB | 7,4550 | +0,0310 | 0,00386 | 0,1081 | 97,75 % | 1,53 % |
| Q5_K_M | 20,70 GB | 7,4620 | +0,0380 | 0,00690 | 0,1936 | 96,67 % | 2,31 % |
| Q4_K_M | 18,01 GB | 7,4820 | +0,0580 | 0,01788 | 0,4438 | 94,90 % | 3,72 % |
| IQ4_XS | 16,34 GB | 7,5417 | +0,1177 | 0,02430 | 0,8307 | 94,07 % | 4,28 % |
| IQ3_XS | 12,60 GB | 7,8830 | +0,4590 | 0,09148 | 2,2543 | 87,99 % | 8,58 % |
| IQ2_M | 10,66 GB | 8,8872 | +1,4632 | 0,22703 | 5,3502 | 81,42 % | 13,51 % |

Proyector de vision: `mmproj-Muse-Glimmer-1.5-30B-Uncensored-BF16.gguf`, 3,85 GB, encoder ViT-G/14 BF16 sin modificar, 810 tensores, verificado con `llama-mtmd-cli`. La model card advierte de no mezclarlo con proyectores de la version 1.0.

## Requisitos de hardware

- VRAM estimada para inferencia (solo texto): 10,66 GB (IQ2_M), 12,60 GB (IQ3_XS), 16,34 GB (IQ4_XS), 18,01 GB (Q4_K_M), 20,70 GB (Q5_K_M) y 23,56 GB (Q6_K), segun los tamanos de fichero de la model card.
- VRAM adicional para vision: 3,85 GB del mmproj-BF16, salvo que se use `--no-mmproj`.
- GPU recomendadas segun la tabla "Quick Pick": Q4_K_M para GPU de 24 GB o Mac de 32 GB; IQ4_XS para GPU de 16 GB en texto o 24 GB con vision; IQ3_XS para GPU de 16 GB con vision; Q6_K o Q5_K_M para GPU de 32 GB o Mac de 48 GB o mas; IQ2_M para GPU de 12 GB.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB (IQ2_M), 16 GB (IQ3_XS, IQ4_XS en texto) y 24 GB (Q4_K_M con vision).
- Opciones de despliegue: llama.cpp (b13436 o superior), llama-server, llama-mtmd-cli, LM Studio, Ollama y KoboldCpp; todos los builds son GGUF de fichero unico.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La model card menciona la decodificacion especulativa DFlash-2 con un drafter de 1,88 GB y hasta 15 tokens de borrador como opcion para acelerar la generacion, pero sin cifras de rendimiento.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tareas de modelos comparables en la informacion proporcionada. La unica comparativa interna es entre la version stock y la abliterada del mismo modelo: 99/100 rechazos frente a 5/100, MMLU del 87,7 % sin cambios y KL de 0,017 en prompts inocuos. Como alternativas de la misma categoria (vision-language densos de unos 30 B en GGUF), se pueden considerar modelos como Qwen2.5-VL-32B o Gemma 3 27B, pero no hay datos en la informacion disponible para compararlos con rigor.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored (este) | 27,9 B | No disponible (ejemplos con 32 K) | Apache 2.0 | GGUF en HF |
| Muse-Glimmer-1.5-30B (base stock) | 27,9 B | No disponible | Apache 2.0 | HF (meta-models) |
| Alternativas de ~30 B vision-language | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La abliteration elimina parte de los mecanismos de rechazo: el modelo puede generar contenido que el modelo base rechazaria, lo que exige controles de seguridad propios en produccion.
- La cuantizacion IQ2_M degrada la calidad de forma notable (PPL 8,8872 frente a 7,4240, Top-1 del 81,42 %); la model card la recomienda solo como respaldo para chat y creatividad, no para codigo o herramientas.
- IQ3_XS tambien pierde calidad apreciable (KLD medio 0,09148, Top-1 del 87,99 %); para codigo y tool calling se recomienda IQ3_XS como minimo y Q4_K_M o superior para uso serio.
- El proyector de vision no debe mezclarse con proyectores de la version 1.0; hacerlo puede romper la inferencia multimodal.
- No hay informacion sobre sesgos, idiomas soportados ni longitud de contexto oficial; los 32 K de los ejemplos son una configuracion de uso, no una especificacion confirmada.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de datos sobre el dataset de entrenamiento impide evaluar riesgos de contaminacion o de derechos de terceros.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del build.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como en cualquier modelo de ~30 B, conviene verificar salidas en tareas factuales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gonig/Muse-Glimmer-1.5-30B-Uncensored-abliterated-i1-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante Uncensored de origen: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Repositorio GGUF referenciado en la model card: https://huggingface.co/Abiray/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- GGUF del modelo base (drafter DFlash-2): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
