# Honkware/Muse-Glimmer-1.5-30B-exl3-SC-3.5bpw

## Resumen

Muse-Glimmer-1.5-30B-exl3-SC-3.5bpw es una cuantizacion EXL3-SC (ExLlamaV3, auto-calibrada) a 3,5 bits por peso del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, realizada por Honkware. El modelo base es un modelo de 30.000 millones de parametros de la familia Muse-Glimmer 1.5 de meta-models, orientado a tareas de imagen-texto-a-texto (image-text-to-text) y conversacion multimodal. Esta variante concreta ocupa 16,2 GB en disco y requiere aproximadamente 11,2 GiB de VRAM para inferencia, segun la model card.

La cuantizacion emplea calibracion auto-generada («self-calibrated»): el conjunto de calibracion se construye a partir de las propias salidas del modelo, con asignacion de bits sensible a la sensibilidad, mediante la herramienta pack-llama. Frente a la referencia BF16 (PPL 6,56 en wiki2 y 1,55 en self-gen), esta version a 3,5 bpw obtiene una PPL de 6,68 (+1,82 %) en wiki2 y 1,58 (+2,15 %) en self-gen, con una divergencia KL de 0,0263 y 0,0230 respectivamente. Es relevante porque permite desplegar un modelo multimodal de 30B en GPUs de consumo de 16 GB o en GPUs profesionales con un coste de calidad muy contenido.

El repositorio se publico el 20 de diciembre de 2026 y se actualizo el 25 de diciembre de 2026. En el momento de redactar esta ficha acumula 129 descargas y 1 «like», y su licencia es Apache 2.0. La libreria declarada es exllamav3 y el formato de pesos es safetensors en formato EXL3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 30.000 millones (modelo base); 8.107.039.104 parametros segun metadatos de pesos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3-SC a 3,5 bpw (H6); la coleccion del autor incluye variantes de 2,0, 2,5, 3,0, 4,0, 5,0 y 6,0 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato EXL3 (exllamav3); 16,2 GB en disco |

## Arquitectura y entrenamiento

El modelo base, meta-models/Muse-Glimmer-1.5-30B, es un modelo multimodal de tipo image-text-to-text, tal y como indica el pipeline tag de Hugging Face. No se dispone de informacion detallada sobre su arquitectura interna (atencion, capas, mecanismos de vision, token de imagen, etc.) ni sobre los datos de entrenamiento (numero de tokens, composicion, uso de RLHF/DPO), ya que la model card proporcionada corresponde unicamente a la cuantizacion.

La innovacion destacable de esta version es el proceso de cuantizacion: se trata de una cuantizacion EXL3-SC (self-calibrated) a 3,5 bits por peso con perfil H6, realizada con pack-llama mediante asignacion de bits sensible a la sensibilidad de cada capa. El calibrado se realiza sobre las salidas generadas por el propio modelo, lo que segun el autor reduce la degradacion en dominios propios del modelo. La evaluacion se hizo con la herramienta qbench de ExLlamaV3 frente a la referencia BF16. Ademas, la model card documenta la compatibilidad con borradores especulativos DFlash-2 de Honkware (de 1,3 a 1,6 GB) para decodificacion especulativa en ExLlamaV3 >= 1.7.6 o TabbyAPI, con factores de aceleracion tau en torno a 4,11-4,13 en modo greedy y 3,74-3,79 con temperatura 0,6, respecto al 97,9-100,3 % de la referencia BF16.

## Capacidades

- Generacion de texto conversacional en formato multimodal y texto.
- Procesamiento de imagenes (entrada image-text-to-text): el pipeline declarado es image-text-to-text, por lo que acepta imagenes junto a texto.
- Razonamiento multiturno en conversaciones (tag conversational).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Decodificacion especulativa mediante borradores DFlash-2 de Honkware en ExLlamaV3 >= 1.7.6 o TabbyAPI.
- Modo de pensamiento (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imagenes adjuntas (capturas, tickets, productos) gracias a su pipeline image-text-to-text; su licencia Apache 2.0 facilita el despliegue comercial.
- Analisis de documentos e imagenes en produccion: extraccion de informacion de imagenes y texto combinados en un flujo conversacional, con un consumo de VRAM de unos 11,2 GiB que permite ejecutarlo en una unica GPU de 16 GB.
- Asistentes de escritorio y aplicaciones locales de vision: al caber en GPUs de consumo de 16 GB (por ejemplo, RTX 4080/4090 o similares), es adecuado para aplicaciones de escritorio con inferencia local.
- Generacion de descripciones y resumenes de imagenes: uso directo del pipeline image-text-to-text para tareas de captioning y respuesta visual a preguntas.
- Prototipado e investigacion con modelos de 30B en un solo equipo: la cuantizacion a 3,5 bpw permite experimentar con un modelo multimodal de 30B con una perdida de calidad medida de solo +1,82 % de PPL en wiki2 y +2,15 % en self-gen.
- Despliegue con decodificacion especulativa: combinado con los borradores DFlash-2 (1,3-1,6 GB), se obtiene una aceleracion de aproximadamente 4x en la generacion greedy respecto a la referencia BF16, util en servicios de chat de baja latencia.
- Evaluacion comparativa de cuantizaciones: la coleccion del autor ofrece variantes de 2,0 a 6,0 bpw con metricas KL y PPL publicadas, lo que permite seleccionar el punto de equilibrio entre VRAM y calidad para un caso concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas de calidad de cuantizacion (KL y PPL) frente a la referencia BF16:

| Build | Huella | VRAM | KL wiki2 | PPL wiki2 (Δ) | KL self-gen | PPL self-gen (Δ) |
|---|---|---|---|---|---|---|
| SC 2,0 bpw (H4) | 11,4 GB | 6,7 GiB | 0,2161 | 7,78 (+18,47 %) | 0,1855 | 1,86 (+20,00 %) |
| SC 2,5 bpw (H5) | 13,1 GB | 8,3 GiB | 0,1019 | 7,08 (+7,90 %) | 0,0874 | 1,68 (+8,73 %) |
| SC 3,0 bpw (H5) | 14,6 GB | 9,7 GiB | 0,0518 | 6,81 (+3,74 %) | 0,0442 | 1,61 (+4,34 %) |
| SC 3,5 bpw (H6) | 16,2 GB | 11,2 GiB | 0,0263 | 6,68 (+1,82 %) | 0,0230 | 1,58 (+2,15 %) |
| SC 4,0 bpw (H6) | 17,8 GB | 12,7 GiB | 0,0151 | 6,63 (+0,97 %) | 0,0127 | 1,56 (+1,12 %) |
| SC 5,0 bpw (H6) | 20,9 GB | 15,6 GiB | 0,0049 | 6,59 (+0,40 %) | 0,0045 | 1,55 (+0,44 %) |
| SC 6,0 bpw (H6) | 24,1 GB | 18,5 GiB | 0,0013 | 6,58 (+0,20 %) | 0,0013 | 1,55 (+0,10 %) |

Referencia BF16: PPL 6,56 en wiki2 (32x2048, sin plantilla) y 1,55 en self-gen (traza multidominio). Evaluado con ExLlamaV3 qbench.

## Requisitos de hardware

- VRAM estimada: 11,2 GiB para esta variante de 3,5 bpw (16,2 GB en disco), segun la model card.
- GPU recomendadas: cualquier GPU con al menos 12 GB de VRAM efectiva; el autor no especifica modelos concretos.
- Cabe en GPU de consumo: si, en GPUs con 12 GB o mas de VRAM (por ejemplo, RTX 4070 Ti Super/4080/4090 o equivalentes); la variante de 2,0 bpw baja a 6,7 GiB.
- Opciones de despliegue: ExLlamaV3 (libreria declarada), TabbyAPI y, segun la model card, borradores DFlash-2 para decodificacion especulativa en ExLlamaV3 >= 1.7.6 o TabbyAPI. Otros motores (vLLM, llama.cpp, Ollama, TGI) no estan confirmados para el formato EXL3 en la informacion disponible.
- Latencia y throughput: no disponibles. La unica referencia de aceleracion es la de los borradores DFlash-2, con factores tau de 4,11-4,13 (greedy) y 3,74-3,79 (t=0,6) respecto a BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-exl3-SC-3,5bpw (este) | 30B (8,1B segun metadatos de pesos) | no disponible | PPL wiki2 6,68 (+1,82 % vs BF16) | Apache 2.0 | Hugging Face, 129 descargas |
| Muse-Glimmer-1.5-30B-exl3-SC-4,0bpw | 30B | no disponible | PPL wiki2 6,63 (+0,97 %) | Apache 2.0 | Hugging Face (coleccion del autor) |
| Muse-Glimmer-1.5-30B-exl3-SC-3,0bpw | 30B | no disponible | PPL wiki2 6,81 (+3,74 %) | Apache 2.0 | Hugging Face (coleccion del autor) |
| Muse-Glimmer-1.5-30B-exl3-SC-2,5bpw | 30B | no disponible | PPL wiki2 7,08 (+7,90 %) | Apache 2.0 | Hugging Face (coleccion del autor) |

No se dispone de datos de modelos comparables de otros autores (mismo tamano, misma tarea) en la informacion proporcionada. El autor menciona ademas una coleccion «Standard EXL3» con calibracion general, pero no se aportan metricas de esas variantes en esta ficha.

## Limitaciones y advertencias

- La model card corresponde a la cuantizacion; no documenta sesgos, datos de entrenamiento ni idiomas del modelo base, por lo que estos extremos deben verificarse en la ficha de meta-models/Muse-Glimmer-1.5-30B.
- Riesgo de alucinacion inherente a los modelos generativos: no se han publicado evaluaciones de factualidad para esta variante.
- Perdida de calidad por cuantizacion: +1,82 % de PPL en wiki2 y +2,15 % en self-gen respecto a BF16; en tareas sensibles a la precision puede ser mayor que la medida en perplejidad.
- La longitud de contexto no esta disponible en la informacion proporcionada, por lo que no se puede garantizar el rendimiento en ventanas largas.
- Idioma: no se especifican los idiomas soportados; el uso en castellano debe validarse empiricamente.
- Licencia Apache 2.0: permite uso comercial con atribucion; sin embargo, la model card de la cuantizacion no incluye los terminos de la licencia del modelo base (deben consultarse en meta-models/Muse-Glimmer-1.5-30B).
- El formato EXL3 esta ligado a ExLlamaV3/TabbyAPI; no es portable a otros motores sin reconversion.
- Ambiguedad en el numero de parametros: la model card anuncia 30B, pero los metadatos del Hub indican 8.107.039.104 parametros en los pesos; conviene verificar el tamano real del modelo base antes de dimensionar despliegues.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-3.5bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion EXL3-SC: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-sc-6b273f9fa3e4fc79afbf9046
- Coleccion Standard EXL3: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-6b25bb4c2d51fcef685abb9c
- ExLlamaV3 (GitHub): https://github.com/turboderp-org/exllamav3
- pack-llama (GitHub): https://github.com/Honkware/pack-llama
- Variante SC 2,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-2.0bpw
- Variante SC 2,5 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-2.5bpw
- Variante SC 3,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-3.0bpw
- Variante SC 4,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-4.0bpw
- Variante SC 5,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-5.0bpw
- Variante SC 6,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-6.0bpw
- Borrador DFlash-2 2,8 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-2.8bpw
- Borrador DFlash-2 3,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw
- Borrador DFlash-2 4,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw
