# nabshah/Gemma-4-31B-it-GGUF-9.5G-MCKP-QAD

## Resumen

Gemma-4-31B-it-GGUF-9.5G-MCKP-QAD es una cuantizacion GGUF de precision mixta y destilacion posterior a la cuantizacion del modelo denso google/gemma-4-31B-it, publicada por el usuario nabshah en Hugging Face. Reduce un modelo de 30.697.345.596 parametros (61,4 GB en BF16) a un archivo de 9,40 GiB (10,09 GB) con 2,625 bits por peso (bpw), es decir, unas 6,1 veces menos peso, pensado para ejecutarse en equipos con presupuestos de memoria muy ajustados.

El objetivo es conservar capacidad de razonamiento matematico competitivo (el autor reporta 76,67% de acierto en AIME 2026, 23/30, con 0 truncamientos) mientras el modelo cabe en GPUs discretas de 12-16 GB o en Macs de Apple Silicon. La model card recomienda 24 GB o mas de RAM en Mac para velocidad interactiva, aunque el modelo carga y responde en un Mac de 16 GB.

Es relevante ahora porque demuestra que metodos de cuantizacion guiada por sensibilidad combinados con destilacion post-cuantizacion pueden recuperar buena parte del rendimiento del modelo original a aproximadamente un sexto de su tamano. El repo es solo texto: se omite la torre de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 60 capas (modelo base Gemma-4-31B-it) |
| Parametros totales | 30.697.345.596 (segun metadatos del Hub) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de ejecucion usa `-c 16384`) |
| Tipos de cuantizacion | GGUF en formatos iq2_xxs, iq2_xs, iq2_s, iq3_xxs y q4_k; el archivo publicado se construye con precision mixta a 2,625 bpw |
| Idiomas soportados | en (ingles) |
| Licencia | gemma |
| Formato de pesos | GGUF (compatible con llama.cpp) |

Datos adicionales del repo: tamano del repo 10,1 GB, archivo principal de 9,40 GiB / 10,09 GB, biblioteca `gguf`, pipeline `text-generation`, creado el 2026-12-29 y actualizado el 2026-12-31. Descargas registradas: 1394; likes: 1.

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-31B-it, un transformer denso de 60 capas y unos 30.700 millones de parametros. Esta publicacion no reentrena el modelo: aplica un proceso de cuantizacion de precision mixta guiada por sensibilidad (repartiendo los bits disponibles segun la importancia de cada tensor, con matriz de importancia imatrix) y anade una fase de destilacion posterior a la cuantizacion para recuperar precision. Segun el autor, la divergencia KL (KLD de top-64 en un conjunto WT2 reservado) pasa de 2,75736 antes de la destilacion a 1,21533 despues, una reduccion del 55,9%. El informe tecnico esta anunciado como proximo, por lo que no hay detalle publico de la composicion exacta del dataset de destilacion ni del esquema de bits por capa.

El resultado es un archivo de 2,625 bits por peso, 660-740 MB mas pequeno que las alternativas de terceros del mismo rango: unsloth UD-IQ2_M (10,75 GB) y bartowski IQ2_XXS (10,83 GB). La model card indica que el modelo usa plantilla de chat y de razonamiento de Gemma-4 y que debe invocarse con `--jinja` en llama.cpp para aplicar esa plantilla correctamente; no se detalla en la informacion disponible el uso de decodificacion especulativa ni mecanismos de atencion alternativos. La vision queda fuera de este GGUF.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de plantilla de chat y de etiquetas think para razonamiento (la model card menciona la plantilla de chat/thinking de Gemma-4).
- Razonamiento matematico competitivo: el autor declara 76,67% en MathArena AIME 2026 (23/30) sin truncamientos.
- Razonamiento de multiples pasos y cadenas de pensamiento, segun las etiquetas y la plantilla usada; los casos concretos de tool calling no estan documentados en la informacion disponible.
- Generacion de codigo: no documentada explicitamente en esta model card; el modelo base pertenece a la familia Gemma-4-it, pero aqui solo se acredita el resultado en matematicas.
- Multilingue: el campo `language` declara unicamente `en`.
- Sin capacidad de vision: es un GGUF solo de texto, la torre de vision se ha omitido.
- Ejecutable en Apple Silicon y en GPU discretas mediante llama.cpp (se verifica con `llama-completion -ngl 99`).

## Casos de uso

- Inferencia local en Mac de 16 GB con cuantizacion agresiva: el modelo carga en 9,40 GiB y responde correctamente (`27 * 26 + 15` devuelve 717), por lo que sirve para asistentes de razonamiento offline en equipos de memoria limitada, aceptando velocidad baja durante el decode.
- Razonamiento matematico en portatiles con GPU de 12-16 GB: para resolver problemas de competicion o ejercicios simbolicos sin depender de la nube, con el respaldo de un 76,67% en AIME 2026 en configuracion greedy.
- Despliegue en GPU de un solo nodo con presupuesto de VRAM ajustado: por ejemplo, una RTX 4080/4090 o una L4 si se cuantiza a nivel mas bajo, donde un modelo denso de 31B en BF16 seria inviable.
- Evaluacion comparativa de tecnicas de cuantizacion: el repo documenta trazas por problema (benchmarks/aime2026_gemma4_31b_9.5g_mckp_qad_gguf.json) y KLD antes y despues de la destilacion, lo que lo hace util como referencia reproducible en estudios de compresion de modelos.
- Generacion de codigo y texto en entornos de desarrollo con restricciones de memoria: un unico proceso llama.cpp consume unos 10 GB de pesos y puede compartir maquina con IDE y herramientas, sin necesidad de servidor dedicado.
- Prototipado rapido de pipelinas de razonamiento en CI: al ser un GGUF unico de 10 GB y con formato estable, se puede cachear en runners y lanzar pruebas deterministicas (`--temp 0`) sin descargar un checkpoint de 60 GB.
- Aplicaciones educativas de matematicas en local: un tutor basado en este prompt de chat/thinking para estudiantes, con la ventaja de no requerir conexion y de mantener la privacidad de los enunciados.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y en la model card. El resultado de AIME 2026 esta marcado como `verified: false`.

| Modelo / build | Tamano | bpw | Metodo | AIME 2026 | Truncamientos |
|---|---:|---:|---|---:|---:|
| google/gemma-4-31B-it (referencia BF16) | 61,4 GB | 16,0 | Referencia | 89,2% | — |
| Este GGUF (precision mixta + destilacion) | 10,09 GB (9,40 GiB) | 2,625 | Precision mixta destilada | 76,67% (23/30) | 0 |
| unsloth UD-IQ2_M | 10,75 GB | ~2,8 | Zero-shot Dynamic 2.0 | no publicado | — |
| bartowski IQ2_XXS | 10,83 GB | ~2,8 | Zero-shot imatrix | no publicado | — |

Otros datos reportados: 10/10 (100%) de acierto en el arranque de la evaluacion y 0 truncamientos en los 30 problemas; KLD de top-64 (WT2 reservado) de 2,75736 antes de la destilacion frente a 1,21533 despues (-55,9%). Prueba de humo en Metal (Apple Silicon) con `llama-completion -ngl 99 -c 2048 --temp 0`: salida exacta `717` para `27 * 26 + 15`, carga en 23,77 s y 4,55 tok/s de prefill en un M1 Pro de 16 GB.

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: unos 10 GB de pesos (9,40 GiB), mas margen para caché KV; con `-c 16384` el consumo adicional depende de la arquitectura de atencion del modelo base, no detallada aqui.
- GPU recomendadas: el autor recomienda 24 GB o mas de RAM unificada en Mac o GPUs discretas de 12-16 GB para velocidad interactiva. GPUs de 16 GB como RTX 4080/4090, L4 o A4000 encajan; A100/H100 son sobradamente suficientes si se busca throughput alto.
- En consumer GPU: cabe en tarjetas de 12-16 GB discretas y en Apple Silicon; en un Mac de 16 GB carga y responde, pero se acerca al limite de memoria wired de Metal durante el decode.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-completion`) con `--jinja`, `-ngl 99` y la plantilla de chat/thinking de Gemma-4; tambien es compatible con endpoints de la plataforma de Hugging Face, segun la etiqueta `endpoints_compatible`. No se documenta compatibilidad con vLLM, Ollama o TGI en la informacion disponible.
- Latencia y throughput: en un M1 Pro de 16 GB, carga en 23,77 s y 4,55 tok/s de prefill en la prueba de humo. El autor remite a un modelo hermano (Gemma-4-26B-A4B, 8,8 GB) que alcanza 26,86 tok/s en el mismo equipo; el throughput del 31B denso no esta publicado.
- Alternativas recomendadas por el autor para 16 GB: Gemma-4-26B-A4B-it-GGUF-8.8G-MCKP-QAD (mismo 76,67% en AIME 2026) y Muse-Glimmer-1.5-30B-GGUF-8.2G-MCKP-QAD (90,00% en AIME 2026 con 8,15 GiB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AIME 2026 | Licencia | Tamano en disco |
|---|---|---:|---:|---|---:|
| Gemma-4-31B-it (BF16) | 30,7B | no disponible | 89,2% | gemma | 61,4 GB |
| Este GGUF (MCKP-QAD) | 30,7B (cuantizado a 2,625 bpw) | no disponible | 76,67% | gemma | 9,40 GiB |
| unsloth UD-IQ2_M (misma base) | 30,7B | no disponible | no publicado | gemma | 10,75 GB |
| bartowski IQ2_XXS (misma base) | 30,7B | no disponible | no publicado | gemma | 10,83 GB |
| Gemma-4-26B-A4B-it-GGUF-8.8G-MCKP-QAD | no disponible en detalle | no disponible | 76,67% | gemma | 8,8 GB |
| Muse-Glimmer-1.5-30B-GGUF-8.2G-MCKP-QAD | no disponible en detalle | no disponible | 90,00% | no disponible | 8,2 GB |

La comparativa con modelos de otra familia queda limitada a los datos que el propio autor cita; no hay numeros publicados de los GGUF de unsloth ni de bartowski para AIME 2026, por lo que no es posible comparar rendimiento real entre las tres cuantizaciones de 2,6-2,8 bpw.

## Limitaciones y advertencias

- Cuantizacion muy agresiva (2,625 bpw): la model card reporta una perdida de 12,5 puntos porcentuales en AIME 2026 frente a la referencia BF16 (89,2% -> 76,67%), por lo que no debe asumirse el rendimiento del modelo original.
- El resultado de AIME 2026 es `verified: false` y procede del propio autor; no hay evaluacion independiente ni verificacion externa.
- Solo ingles: el campo `language` declara unicamente `en`, sin soporte multilingue documentado.
- Sin vision: la torre de vision se ha omitido; el modelo no sirve para tareas con imagenes.
- Licencia `gemma`: conlleva las condiciones de uso de la familia Gemma, no es una licencia permisiva tipo Apache-2.0; conviene revisar las restricciones de uso comercial antes de producción.
- Riesgo de alucinacion: no documentado en la informacion disponible, pero es una cuantizacion de 2 bits que degrada el modelo base y puede provocar incoherencias en cadenas de razonamiento largas.
- Memoria en Apple Silicon: en Mac de 16 GB el decode se acerca al limite de memoria wired de Metal, con velocidades de prefill de 4,55 tok/s en la prueba publicada; para uso interactivo se recomiendan 24 GB o mas.
- El informe tecnico del metodo (precision mixta + destilacion) esta anunciado como proximo, por lo que no se puede auditar la composicion exacta del dataset de destilacion.
- No se documenta soporte de tool calling, function calling ni de agentes en esta model card, aunque el modelo base pueda ofrecerlo; no debe darse por disponible sin validar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nabshah/Gemma-4-31B-it-GGUF-9.5G-MCKP-QAD
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Alternativa hermanada (26B-A4B, 8,8 GB): https://huggingface.co/nabshah/Gemma-4-26B-A4B-it-GGUF-8.8G-MCKP-QAD
- Alternativa hermanada (Muse-Glimmer-1.5-30B, 8,2 GB): https://huggingface.co/nabshah/Muse-Glimmer-1.5-30B-GGUF-8.2G-MCKP-QAD
- Traza de evaluacion AIME 2026 (ruta relativa en el repo): benchmarks/aime2026_gemma4_31b_9.5g_mckp_qad_gguf.json
- Dataset de referencia: MathArena/aime_2026 (tipo `MathArena/aime_2026`)
