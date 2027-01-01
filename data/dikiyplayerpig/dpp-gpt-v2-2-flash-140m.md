# dikiyplayerpig/dpp-gpt-V2.2-flash-140m

## Resumen

dpp-gpt V2.2 flash 140M es un modelo de lenguaje multilingue de 140 millones de parametros (119 millones unicos, con embeddings de entrada y salida atados) desarrollado por el usuario dikiyplayerpig y entrenado integramente desde cero en una unica GPU domestica RTX 4060 de 8 GB. Cubre ruso, ingles y frances y sigue la arquitectura de Llama (`LlamaForCausalLM`) con 21 capas, atencion con GQA (10 cabezas de consulta y 5 de clave/valor), FFN SwiGLU de 1792 y una ventana de contexto de 8192 tokens.

El modelo parte de un base preentrenado con 34.000 millones de tokens (`dpp-gpt-V2.2-flash-base-140m`) y se afina en dos fases: SFT con pesos maestros en fp32 y posteriormente GRPO on-policy v4 durante 480 pasos con SFT Replay. El resultado es un modelo especializado en razonamiento aritmetico digito a digito, generacion de JSON a partir de descripciones, tool calling en formato etiqueta `tool_call`, funciones simples de Python y dialogo basico, con velocidades de inferencia muy altas para su tamano.

Su relevancia reside en que demuestra un pipeline completo de pretraining, SFT y RL (GRPO) reproducible en hardware de consumo, y supera en su propia suite de 13 benchmarks (24,57 % de media) a modelos el doble de grandes como dpp-gpt 2.2 Pro (260M, 24,22 %) y a Falcon-H1-Tiny (100M, 24,40 %). Los pesos se publican en GGUF, safetensors y `.pth`, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (`LlamaForCausalLM`), transformer con GQA y SwiGLU |
| Parametros totales | 140M (119M unicos, embeddings de entrada y salida atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (`rope_theta = 50000`, `rms_norm_eps = 1e-6`) |
| Tipos de cuantizacion | GGUF: `f16`, `Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`, `Q3_K_M`, `Q2_K` |
| Idiomas soportados | ruso, ingles y frances |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), GGUF (llama.cpp y derivados), `.pth` (solo pesos) |

Detalles adicionales de configuracion: 21 capas, dimension oculta 640, 10 cabezas de atencion y 5 cabezas KV, FFN de 1792 y vocabulario BPE propio de 32.768 tokens con numeros de un solo digito. El tamano del repositorio es de 2,9 GB.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de tipo Llama con atencion agrupada (GQA) y activacion SwiGLU. El preentrenamiento se realizo desde cero sobre 34.000 millones de tokens con vocabulario BPE propio disenado para separar digitos individuales, lo que habilita la aritmetica digito a digito. Durante el desarrollo se detectaron dos fallos en el pipeline de entrenamiento: una tasa de aprendizaje de preentrenamiento demasiado baja (0,0001), que al subirse cinco veces a 0,0005 en el token 26.700 millones (seguido de extension de contexto a 8192 y decaimiento WSD hasta 0,000003) redujo la BPB de validacion de 1,16 a 0,903 y elevo la aritmetica del base del 42,7 % al 57,6 %; y el uso de `bf16` puro sin pesos maestros en `fp32`, que al corregirse en el SFT elevo la precision de esa fase del 15,90 % al 22,02 % con los mismos datos.

La fase de postentrenamiento combina el dataset SFT 2.2 con pesos maestros en `fp32` y 480 pasos de GRPO on-policy v4 con SFT Replay. El autor documenta una comparativa entre recetas de postentrenamiento sobre este mismo modelo: DPO off-policy v1 con `sum_logp` y pares de DeepSeek colapso la longitud de las respuestas (1-5 tokens, 10,6 % en la suite); DPO off-policy v2 con `mean_logp` y LR 0,000003 evito el colapso pero penalizo las tareas de matematicas y JSON (13,97 %); DPO on-policy v3 con Best-of-8 y SFT Replay alcanzo 22,09 %; GRPO sin SFT Replay subio codigo y matematicas pero degradon `instr` y `poem` (20,6 %); y GRPO v4 con SFT Replay fue el mejor resultado (24,57 % en la suite de 13). El prompt de chat usa ChatML con etiquetas `[NOTHINK]` por defecto o `[THINK]` para activar razonamiento (etiquetas think), con temperatura recomendada de 0,1 a 0,3, penalizacion de repeticion 1,0 y cuantizaciones `Q8_0` o `F16`.

## Capacidades

- Aritmetica digito a digito: 52,9 % de acierto en 2.200 tareas aritmeticas del benchmark propio.
- Generacion de JSON a partir de una descripcion: 65,6 % en el subconjunto `json`.
- Tool calling en el formato `tool_call` entrenado: 57,8 % en el subconjunto `tools`.
- Generacion de funciones simples de Python: 25,5 % en `pysmall` y 3,8 % en `pyopen`.
- Dialogo basico y poemas en ruso, ingles y frances.
- Modo de razonamiento opcional mediante las etiquetas think y el prefijo `[THINK]` en ChatML.
- Instrucciones basicas en ingles con IFEval: 14,97 % / 25,06 % (prompt strict / inst strict) tras GRPO v4, frente a 12,75 % / 24,58 % antes.
- Razonamiento aritmetico tras el SFT: 57,6 % en `bench_math` para el base.
- No soporta vision, audio ni modalidades distintas de texto.

## Casos de uso

- Calculo aritmetico automatizado en servicios locales: el modelo resuelve operaciones digito a digito con un 52,9 % de acierto en tareas aritmeticas y ventana de 8192 tokens, adecuado para previsualizaciones o verificaciones rapidas en entornos sin conexion.
- Generacion de JSON estructurado a partir de texto: el 65,6 % en `json` lo hace util para extraccion de campos en formularios y pipelines internos donde no se requiere maxima precision y prima la velocidad.
- Agentes con tool calling en formato `tool_call`: 57,8 % en `tools`, util para prototipos de agentes que invocan funciones o APIs definidas en el prompt.
- Generacion de funciones simples de Python en scripts de scraping o procesado: 25,5 % en `pysmall` permite completar utilidades cortas en local y a baja temperatura.
- Educacion y practica linguistica en ruso, ingles y frances: el modelo produce dialogos y poemas basicos con una latencia muy baja, apto para aplicaciones interactivas de bajo coste.
- Experimentacion academica con pipelines GRPO y SFT Replay: el modelo y su base se publican junto con el dataset SFT 2.2, lo que facilita reproducir las comparativas DPO frente a GRPO documentadas por el autor.
- Despliegue en dispositivos domesticos y edge con GGUF cuantizado: la disponibilidad de `Q2_K` a `f16` permite ejecutar el modelo en portatiles o mini-PCs con llama.cpp y LM Studio.

## Benchmarks y rendimiento

Los resultados del autor provienen de una suite propia de 13 benchmarks (2.450 preguntas en ruso, ingles y frances con 2 pasadas, mas 2.200 tareas aritmeticas) que, segun el propio autor, usa formatos de prompt nativos que favorecen a dpp-gpt.

| Modelo | Parametros | Avg (13) | suite (12) | math | instr | read | wmath | json | tools | know | mcq | pysmall | pyopen | poem | essay | chat |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2.2 flash (GRPO v4) | 140M | 24,57 | 22,21 | 52,9 | 20,1 | 25,2 | 13,0 | 65,6 | 57,8 | 3,3 | 23,9 | 25,5 | 3,8 | 21,6 | 5,4 | 1,2 |
| Falcon-H1-Tiny | 100M | 24,40 | 25,18 | 15,0 | 19,7 | 52,0 | 35,3 | 69,4 | 0,0 | 13,1 | 25,8 | 45,6 | 9,6 | 6,7 | 17,7 | 7,1 |
| 2.2 Pro (260M, 9x GRPO) | 260M | 24,22 | 21,96 | 51,3 | 30,5 | 25,2 | 12,3 | 53,3 | 59,7 | 3,5 | 24,8 | 22,3 | 4,4 | 19,2 | 6,9 | 1,6 |
| 2.2 flash-lite (SFT fp32) | 60M | 17,31 | 14,77 | 47,8 | 14,7 | 18,5 | 6,0 | 37,9 | 43,8 | 1,6 | 26,0 | 10,8 | 2,2 | 12,8 | 1,9 | 1,0 |

Resultados del base en benchmarks estandar 0-shot en ingles (`lm-eval`): HellaSwag 27,50 %, ARC-Easy 35,94 %, PIQA 58,22 %, BoolQ 56,57 % y `bench_math` 57,6 %, con `avg5 BPB = 0,903` y `avg9 = 0,877`. Tras GRPO v4, IFEval THINK subio de 12,75 % / 24,58 % a 14,97 % / 25,06 % (prompt strict / inst strict) y MBPP paso de 1,17 % a 2,33 %.

## Requisitos de hardware

- El modelo tiene 140 millones de parametros (119 millones unicos), por lo que su huella de memoria es muy reducida: con cuantizacion `Q4_K_M` ronda aproximadamente 90 MB de pesos y en `f16` alrededor de 380 MB. No se han publicado cifras oficiales de VRAM por cuantizacion.
- Cabe en cualquier GPU de consumo con 4 GB o mas de VRAM, e incluso en CPU via llama.cpp con cuantizaciones `Q4_K_M` y `Q3_K_M`.
- GPU recomendadas: cualquier RTX 30/40/50 de gama media o baja, GTX 16xx, Apple Silicon, o GPUs profesionales A100/H100 para lotes grandes; el propio entrenamiento se realizo en una RTX 4060 de 8 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, `transformers` con Python (`AutoModelForCausalLM`) y servidores compatibles con la API de OpenAI si se usa GGUF.
- Velocidades de entrenamiento: 21.000 tokens por segundo aproximados en RTX 4060 durante el preentrenamiento. No se han publicado cifras de latencia ni throughput en inferencia; la velocidad de generacion no esta cuantificada en la informacion disponible.
- Recomendacion del autor: cuantizaciones `Q8_0` o `F16` para preservar la precision, temperatura 0,1-0,3 y penalizacion de repeticion 1,0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Avg (13) suite propia | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| dpp-gpt V2.2 flash 140M | 140M | 8192 | 24,57 | Apache 2.0 | GGUF, safetensors y `.pth` en Hugging Face |
| dpp-gpt 2.2 Pro 260M | 260M | no disponible | 24,22 | no disponible en la informacion | no disponible en la informacion |
| Falcon-H1-Tiny | 100M | no disponible | 24,40 | no disponible en la informacion | no disponible en la informacion |
| dpp-gpt 2.2 flash-lite 60M | 60M | no disponible | 17,31 | no disponible en la informacion | no disponible en la informacion |

La comparativa se limita al benchmark propio del autor, que usa formatos nativos y favorece a dpp-gpt; los datos de modelos alternativos como Falcon-H1-Tiny provienen de la misma suite, pero no se dispone de sus configuraciones de contexto ni de sus licencias en la informacion proporcionada.

## Limitaciones y advertencias

- Conocimiento factual muy bajo (3,3 % en `know`): el modelo alucina hechos y no es fiable como fuente de informacion.
- Chat abierto deficiente (1,2 %) y ensayos largos debiles (5,4 %): el uso conversacional debe limitarse a intercambios cortos y guiados en el formato ChatML entrenado.
- La aritmetica es digito a digito; los errores se acumulan y no es apto para calculos de precision.
- El tool calling solo funciona en el formato `tool_call` entrenado; exige prompts estrictos y falla con otras convenciones.
- Su peso de 140M limita el razonamiento multi-paso y el uso como agente autonomo.
- Los benchmarks propios usan formatos de prompt nativos que favorecen a dpp-gpt; las comparaciones directas con modelos generaless deben interpretarse con cautela.
- El tokenizador es BPE propio de 32.768 tokens; algunos prompts con tokens fuera del vocabulario o formatos no vistos pueden degradar resultados.
- No tiene capacidades multimodales ni de vision.
- Licencia Apache 2.0: permite uso comercial con atribucion, sin restricciones adicionales conocidas.
- No se han publicado evaluaciones independientes ni de seguridad; en produccion conviene validar con el formato ChatML exacto y temperatura baja (0,1-0,3) y repetir las pruebas con las cuantizaciones `Q8_0` o `F16`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dikiyplayerpig/dpp-gpt-V2.2-flash-140m
- Modelo base: https://huggingface.co/dikiyplayerpig/dpp-gpt-V2.2-flash-base-140m
- Dataset SFT 2.2: https://huggingface.co/datasets/dikiyplayerpig/dpp-gpt-2.2-sft-dataset
