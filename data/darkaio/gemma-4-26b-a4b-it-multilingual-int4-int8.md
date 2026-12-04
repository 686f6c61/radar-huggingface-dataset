# darkaIO/gemma-4-26B-A4B-it-multilingual-int4-int8

## Resumen

Este repositorio contiene una cuantizacion de precision mixta INT4/INT8 del modelo google/gemma-4-26B-A4B-it, publicada por el usuario darkaIO. El modelo base es un transformer de tipo mixture-of-experts (MoE) multimodal con aproximadamente 26 mil millones de parametros totales y unos 4 mil millones de parametros activos por token, disenado para generacion de texto, vision y audio, con una ventana de contexto que en esta configuracion se sirve a 32.768 tokens en vLLM.

El objetivo de esta version es ofrecer una alternativa de despliegue eficiente en vLLM sin la perdida de calidad que sufren las cuantizaciones INT4 convencionales en idiomas europeos de menor recursos (letón, lituano, estonio, hungaro, fines, esloveno, croata y eslovaco). El autor reporta que la cuantizacion se mantiene a 0,1 puntos COMET del modelo sin cuantizar en FLORES+ y que conserva mejor la calidad que una build AWQ INT4 popular en esos idiomas.

La relevancia practica es doble: por un lado, el checkpoint ocupa 20,7 GB y cabe con holgura en una GPU de 24 GB como la RTX 3090, manteniendo el rendimiento de un MoE con unos 4 mil millones de parametros activos; por otro, al estar empaquetado en compressed-tensors, vLLM lo sirve de forma nativa sin pasos de conversion adicionales. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) multimodal (texto, imagen, audio), modelo base google/gemma-4-26B-A4B-it |
| Parametros totales | 6.475.767.754 en el checkpoint safetensors del repo; el modelo base se denomina 26B-A4B (26B totales, ~4B activos) |
| Parametros activos | ~4B (segun la nomenclatura A4B del modelo base) |
| Longitud de contexto | 32.768 tokens servidos en vLLM con `--max-model-len 32768`; el autor reporta que 65.536 cabe en 24 GB y 131.072 no |
| Tipos de cuantizacion | Precision mixta INT4/INT8 (W4A16 / W8A16); INT4 simetrico grupo 32 en expertos MoE de capas 3-26; INT8 simetrico grupo 704 en expertos de capas 0-2 y 27-29; INT8 simetrico por canal en atencion y MLP denso; router, embeddings, LM head y encoders de vision y audio en BF16 |
| Idiomas soportados | 38 idiomas: ar, bg, bn, cs, da, de, el, en, es, et, fa, fi, fr, he, hi, hr, hu, id, it, ja, ko, lt, lv, ms, nb, nl, pl, pt, ro, ru, sk, sl, sr, th, tl, tr, uk, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors (GPTQ), libreria vLLM |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts con aproximadamente 26B de parametros totales y unos 4B activos por token, con capacidades multimodales de imagen y audio ademas de texto. Esta version no reentrena el modelo: aplica una cuantizacion post-entrenamiento con precision mixta usando llm-compressor 0.15 y el `oneshot` con `GPTQModifier` (dampening 0,01, longitud maxima de secuencia 2048) y `moe_calibrate_all_experts=True`, de modo que todos los expertos ven todos los tokens de calibracion. Los expertos fusionados se desempaquetaron previamente con `load_quantizable_moe`.

La estrategia de precision asigna 8 bits donde la cuantizacion penaliza mas la calidad (capas de atencion, MLP denso y expertos de las capas extremas 0-2 y 27-29) y 4 bits en los expertos de las capas intermedias 3-26. Los encoders de vision y audio, el router, los embeddings y el LM head quedan en BF16. El conjunto de calibracion consta de 4.108 muestras de chat, unos 600.000 tokens en 38 idiomas y en ambas direcciones con el ingles, con un 35% de texto no ingles y doble peso para letón, lituano, estonio, hungaro, fines, esloveno, croata y eslovaco. Las fuentes son mensajes sinteticos de atencion al cliente traducidos por el propio autor (no publicados) y pares de frases de Tatoeba (CC BY 2.0 FR) agrupados en conversaciones multiturno.

## Capacidades

- Generacion de texto y conversacion multiturno en 38 idiomas, con enfasis declarado en traduccion bidireccional con el ingles.
- Traduccion automatica de calidad alta segun el autor: COMET-22 de 89,13 en FLORES+ devtest (media de 76 direcciones) y chrF++ de 60,2.
- Procesamiento de imagen y audio a traves de los encoders multimodales sin cuantizar (BF16); el autor no los evaluo.
- Razonamiento y generacion de codigo heredados del modelo base Gemma 4, aunque no se aportan benchmarks especificos en la informacion disponible.
- Capacidad de servir en vLLM con decodificacion de pesos cuantizados de forma nativa (compressed-tensors), sin conversion previa.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Traduccion automatica multilingue en produccion: el checkpoint esta calibrado especificamente para 38 idiomas y mantiene la calidad en idiomas europeos de bajos recursos donde las cuantizaciones INT4 genericas pierden varios puntos COMET, lo que lo hace adecuado para pipelines de localizacion con presupuesto de VRAM limitado.
- Atencion al cliente automatizada multilingue: el autor valido el modelo con un test ciego de chat de soporte (63 traducciones malas de 1.900 frente a 88 de una build AWQ INT4), lo que respalda su uso en conversaciones multiturno con contexto de hasta 32.768 tokens.
- Despliegue en una unica GPU de 24 GB: con 17,3 GiB de pesos en memoria y unos 63.000 tokens de cache KV a 32.768 de contexto en una RTX 3090, permite servir un MoE de 26B en hardware de consumo o en instancias cloud economicas.
- Traduccion por lotes de documentacion tecnica: el modelo alcanza 26 traducciones/s con 8 peticiones en paralelo en una A100 80 GB y 13/s en una RTX 3090, cifras suficientes para procesar volumenes medios de contenido sin recurrir a GPUs de gama alta.
- Asistente conversacional con entradas de imagen: los encoders de vision y audio se mantienen en BF16, de modo que el modelo puede recibir imagenes en el prompt aunque el autor no haya evaluado esa ruta; util para soporte con capturas de pantalla o extraccion de texto de imagenes.
- Servicio de inferencia con vLLM en cluster: al integrarse en vLLM 0.35.0rc1 con `--limit-mm-per-prompt` para desactivar modalidades, se puede desplegar como endpoint OpenAI-compatible con control fino de memoria y contexto.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para estudiar el impacto de la precision mixta frente a AWQ INT4 y BF16 en tareas multilingues, con datos de calibracion y esquema documentados.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en FLORES+ devtest, 1.012 frases, 38 idiomas, 76 direcciones con el ingles, 76.912 traducciones por modelo, temperatura 0:

| Metrica | Este modelo | AWQ INT4 | BF16 sin cuantizar |
|---|---|---|---|
| COMET-22 x100 (media de 76 direcciones) | 89,13 | 88,78 | 89,19 |
| COMET-22 x100 hacia lv/lt/et/hu/fi/sl/hr/sk | 87,82 | no disponible (el autor indica 2,33 puntos de perdida) | no disponible (el autor indica 0,37 de perdida de este modelo) |
| chrF++ (media por frase) | 60,2 | no disponible | no disponible |

Prueba de chat de soporte con juez LLM ciego: 63 traducciones malas de 1.900 en este modelo, frente a 88 de una build AWQ INT4, 65 del BF16 sin cuantizar y 61 de un GGUF de 5 bits en llama.cpp.

Rendimiento en A100 80 GB con vLLM 0.35.0rc1, contexto de 8k, 380 traducciones de prompts de ~270 tokens, temperatura 0:

| Modelo | Pesos en GPU | 1 peticion (p50) | 8 en paralelo | 16 en paralelo |
|---|---|---|---|---|
| Este modelo | 17,3 GiB | 0,17 s | 26 trad./s (p50 0,28 s) | 37/s (p50 0,40 s) |
| AWQ INT4 (cyankiwi QAT) | 15,6 GiB | 0,16 s | 34/s (p50 0,22 s) | 48/s (p50 0,30 s) |
| EuroLLM-22B-Instruct-2512 (BF16) | 42,2 GiB | 0,82 s | 6,7/s (p50 0,91 s) | 8,6/s (p50 1,07 s) |
| EuroLLM-9B-Instruct-2512 (BF16) | 17,1 GiB | 0,38 s | 18/s (p50 0,38 s) | 22/s (p50 0,44 s) |

En una RTX 3090 con prompts de ~270 tokens: 0,20 s por traduccion en solitario, 13 traducciones/s con 8 peticiones paralelas (p50 0,55 s) y 17/s con 16 (p50 0,84 s).

## Requisitos de hardware

- VRAM estimada: 17,3 GiB de pesos en GPU; el repo completo ocupa 20,7 GB en disco.
- GPU recomendadas: A100 80 GB y H100 para produccion con alta concurrencia; RTX 3090 (24 GB) validada por el autor para servir el modelo con contexto de 32.768.
- Cabe en GPU de consumo: si, en RTX 3090 de 24 GB con `--gpu-memory-utilization 0.95` y entradas multimodales desactivadas; la cache KV admite unos 63.000 tokens a 32.768 de contexto y 91.000 a 65.536, pero 131.072 no cabe.
- Opciones de despliegue: vLLM 0.35.0rc1 (nightly, 2026-12) como opcion probada y nativa; llama.cpp, Ollama o TGI no estan documentados para este checkpoint en la informacion disponible.
- Latencia y throughput: 0,17 s por peticion en A100 y 0,20 s en RTX 3090 en solitario; 26 traducciones/s en A100 con 8 peticiones y 37/s con 16; en RTX 3090, 13/s con 8 y 17/s con 16. El autor senala que bajo carga alta una build AWQ INT4 sirve un 25-30% mas de peticiones por segundo.
- Nota: la cache KV en fp8 no esta disponible en GPUs de la clase RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (gemma-4-26B-A4B-it INT4/INT8) | 26B totales, ~4B activos | 32.768 en vLLM | Apache 2.0 | Hugging Face, vLLM | 17,3 GiB de pesos; COMET-22 89,13 en FLORES+ |
| AWQ INT4 (cyankiwi QAT) del mismo base | 26B totales, ~4B activos | no disponible | no disponible | Hugging Face | 15,6 GiB; COMET-22 88,78; 25-30% mas throughput bajo carga |
| BF16 sin cuantizar (google/gemma-4-26B-A4B-it) | 26B totales, ~4B activos | no disponible | Apache 2.0 | Hugging Face | COMET-22 89,19; requiere mucha mas VRAM |
| EuroLLM-22B-Instruct-2512 | 22B densos | no disponible | no disponible | Hugging Face | 42,2 GiB en BF16; 0,82 s por peticion en A100; no cabe en 24 GB |
| EuroLLM-9B-Instruct-2512 | 9B densos | no disponible | no disponible | Hugging Face | 17,1 GiB en BF16; COMET no reportado en la informacion disponible |

## Limitaciones y advertencias

- Los benchmarks y las pruebas de velocidad son declarados por el autor y no estan verificados de forma independiente; el campo `verified` de los resultados es falso.
- La evaluacion se realizo solo con entrada de texto; las rutas de imagen y audio no fueron evaluadas, aunque los encoders esten presentes en BF16.
- La calibracion esta sesgada hacia traduccion y chat de soporte en 38 idiomas, con doble peso para ocho idiomas europeos; el rendimiento en otros dominios o idiomas no esta medido.
- La cuantizacion introduce una perdida pequena pero real frente al BF16 (0,06 puntos COMET en la media global y 0,37 en los idiomas de bajos recursos), y el checkpoint AWQ INT4 ofrece mayor throughput bajo carga alta.
- El modelo base puede alucinar y arrastrar sesgos de sus datos de entrenamiento; la cuantizacion no corrige esos comportamientos y puede amplificarlos en dominios poco representados.
- La licencia Apache 2.0 se declara en el repo, pero conviene verificar las condiciones de uso del modelo base google/gemma-4-26B-A4B-it antes de un despliegue comercial.
- Requiere vLLM nightly (0.35.0rc1) para el soporte de compressed-tensors; otras herramientas de inferencia no estan documentadas para este checkpoint.
- El contexto maximo practico en 24 GB es de 65.536 tokens; 131.072 no cabe en esa VRAM.
- El modelo tiene solo 8 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente nula.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/darkaIO/gemma-4-26B-A4B-it-multilingual-int4-int8
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset FLORES+: https://huggingface.co/datasets/openlanguagedata/flores_plus
- Metrica COMET-22: https://huggingface.co/Unbabel/wmt22-comet-da
- llm-compressor: https://github.com/vllm-project/llm-compressor
- EuroLLM-22B-Instruct-2512: https://huggingface.co/utter-project/EuroLLM-22B-Instruct-2512
- EuroLLM-9B-Instruct-2512: https://huggingface.co/utter-project/EuroLLM-9B-Instruct-2512
- Tatoeba: https://tatoeba.org
