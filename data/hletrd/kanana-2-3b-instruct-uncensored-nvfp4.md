# hletrd/kanana-2-3b-instruct-Uncensored-NVFP4

## Resumen

kanana-2-3b-instruct-Uncensored-NVFP4 es una cuantizacion en formato NVFP4 (FP4 E2M1 con escalas FP8 E4M3) del modelo hletrd/kanana-2-3b-instruct-Uncensored, una variante "abliterated" (sin rechazos) del modelo base kakaocorp/kanana-2-3b-instruct, de arquitectura Qwen3 y 3.000 millones de parametros. La cuantizacion la publica el usuario hletrd y reduce el peso de los archivos a 2,26 GB, lo que permite servir el modelo en una unica GPU con vLLM.

El modelo resuelve el problema de desplegar un modelo de 3B en infraestructura con VRAM limitada manteniendo una fidelidad alta respecto al BF16 original: la divergencia KL media frente a BF16 es de 0,0673 y la concordancia top-1 es del 87,90% sobre ventanas de 512 tokens. Es relevante ahora porque el formato NVFP4 esta pensado para acelerar la inferencia en GPUs Blackwell (como la NVIDIA DGX Spark), y esta ficha documenta los efectos reales de cuantizar solo los pesos (W4A16) frente a cuantizar tambien las activaciones.

El modelo esta orientado a generacion de texto conversacional en coreano e ingles, con soporte de etiquetas think (modo de razonamiento) y plantilla de chat de Qwen3. Su licencia es la Kanana Open License Agreement, no una licencia open source estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (32 capas, 224 capas lineales) |
| Parametros totales | 3B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la evaluacion usa max_len=8192) |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, group size 16, escalas FP8 E4M3); embed_tokens, lm_head y normas en BF16 |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Kanana Open License Agreement (license: other) |
| Formato de pesos | safetensors (compressed-tensors), 2,26 GB; repo de 4,5 GB |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint hletrd/kanana-2-3b-instruct-Uncensored, que a su vez deriva de kakaocorp/kanana-2-3b-instruct, un transformer de 3B parametros con arquitectura Qwen3 (32 capas y 224 capas lineales). La variante "Uncensored" se obtuvo mediante tecnicas de abliteration (eliminacion de direcciones de rechazo en los pesos), lo que reduce la tendencia a negarse a responder peticiones.

La cuantizacion NVFP4 aplica FP4 E2M1 a las 224 capas lineales de las 32 capas, con escalas FP8 E4M3 y group size 16, manteniendo embed_tokens, lm_head y las capas de normalizacion en BF16. Segun la model card, la version del 22 de diciembre de 2026 reemplazo los pesos: las capas que vLLM fusiona comparten una unica escala y se eliminaron las escalas de activacion porque redondear las activaciones penalizaba demasiado la precision en GPUs Blackwell. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en coreano e ingles, con plantilla de chat de Qwen3.
- Modo de razonamiento con etiquetas think (la evaluacion se hizo con la plantilla por defecto no_think).
- Razonamiento y conocimiento general: MMLU 59,48% en 5-shot (BF16).
- Matematicas: GSM8K 7,28% estricto / 42,99% flexible en 5-shot (BF16).
- Seguimiento de instrucciones: IFEval 72,09% prompt strict / 79,62% instruction strict en 0-shot (BF16).
- Comprension de sentido comun y lectura: HellaSwag 69,59% y ARC-Challenge 58,62% (BF16).
- Respuestas sin rechazos por contenido (variante abliterated/uncensored).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Atencion al cliente en coreano e ingles: el modelo puede gestionar conversaciones multi-turno con la plantilla de chat de Qwen3 y un contexto de evaluacion de hasta 8192 tokens, desplegado en vLLM con una sola GPU.
- Generacion de texto en produccion con VRAM limitada: al ocupar solo 2,26 GB en NVFP4, cabe en GPUs de gama media y en hardware Blackwell como la DGX Spark, con una perdida de perplejidad de 0,9 puntos en WikiText-2 (18,7 frente a 17,8 en BF16).
- Asistentes conversacionales sin filtros de rechazo: la variante abliterated es adecuada para aplicaciones donde se necesita que el modelo responda a peticiones que el modelo base rechazaria, como simulacion de personajes o generacion creativa.
- Evaluacion de tecnicas de cuantizacion: el repo incluye BENCHMARKS.md y accuracy-by-size.csv con divergencias KL y perplejidades por tamano de archivo, utiles para comparar NVFP4 frente a otras cuantizaciones del mismo modelo.
- Prototipado de pipelines de inferencia con vLLM: el modelo se sirve con `vllm serve hletrd/kanana-2-3b-instruct-Uncensored-NVFP4` en vLLM 0.35.0 y es compatible con text-generation-inference y endpoints.
- Clasificacion y extraccion de informacion en textos coreanos: con 3B parametros y un rendimiento MMLU de ~59% en 5-shot, es viable para tareas acotadas de extraccion y resumen en ese idioma.
- Investigacion sobre alineacion y seguridad: permite estudiar el efecto de la abliteration comparando los resultados de MMLU, IFEval y HellaSwag del modelo base frente a la variante uncensored (deltas de -0,42, +1,11 y -0,46 puntos porcentuales respectivamente).

## Benchmarks y rendimiento

Fidelidad de la cuantizacion NVFP4 frente a BF16 (80 ventanas WikiText-2, 35 de chat y 39 held-out de 512 tokens, con las escalas que aplica vLLM):

| Cuantizacion | Tamano | KL WikiText-2 | KL Chat | KL Held-out | KL medio | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| hletrd NVFP4 (W4A16) | 2,26 GB | 0,05521 | 0,07869 | 0,06810 | 0,06733 | 87,90% | 6/7 (BF16 6/7) |

Perplejidad por hardware:

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| hletrd NVFP4, NVIDIA H200 | solo pesos | 18,7 | 28,6 |
| BF16, NVIDIA H200 | - | 17,8 | 27,4 |
| hletrd NVFP4, NVIDIA DGX Spark | solo pesos | 18,7 | 28,5 |
| BF16, NVIDIA DGX Spark | - | 17,8 | 27,3 |

Con activaciones tambien en 4 bits, la perplejidad en la DGX Spark sube a 31,5 y 50,1 en lugar de 18,7 y 28,5.

Capacidad frente al modelo base kakaocorp/kanana-2-3b-instruct (evaluado en BF16, vLLM, plantilla no_think, decodificacion greedy, max_len=8192):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 59,90% | 59,48% | -0,42 pp |
| GSM8K (5-shot) | Strict / Flex | 7,13% / 46,17% | 7,28% / 42,99% | +0,15 / -3,18 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 59,81% | 58,62% | -1,19 pp |
| HellaSwag (10-shot) | Acc (norm) | 70,05% | 69,59% | -0,46 pp |
| IFEval (0-shot) | Prompt / Inst strict | 70,98% / 79,26% | 72,09% / 79,62% | +1,11 / +0,36 pp |

## Requisitos de hardware

- VRAM estimada para inferencia: 2,26 GB de pesos en NVFP4; con overhead de KV cache y runtime, el modelo cabe holgadamente en GPUs de 8 GB o menos.
- GPU recomendadas: NVIDIA H200 y NVIDIA DGX Spark (Blackwell) estan verificadas en la model card; el formato NVFP4 esta orientado a GPUs Blackwell.
- Cabe en GPU de consumo: si, por tamano de pesos (2,26 GB), aunque la model card solo documenta ejecucion en H200 y DGX Spark y no confirma compatibilidad con GPUs consumer.
- Opciones de despliegue: vLLM 0.35.0 (`vllm serve hletrd/kanana-2-3b-instruct-Uncensored-NVFP4`), text-generation-inference y endpoints compatibles; el uso de llama.cpp, Ollama o TGI con NVFP4 no esta documentado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/kanana-2-3b-instruct-Uncensored-NVFP4 | 3B | no disponible (evaluado a 8192) | MMLU 59,48%; perplejidad WikiText-2 18,7 (NVFP4) | Kanana Open License Agreement | Hugging Face, safetensors NVFP4 |
| hletrd/kanana-2-3b-instruct-Uncensored | 3B | no disponible | MMLU 59,48%; perplejidad WikiText-2 17,8 (BF16) | Kanana Open License Agreement | Hugging Face, BF16 |
| kakaocorp/kanana-2-3b-instruct | 3B | no disponible | MMLU 59,90%; GSM8K flex 46,17% | Kanana Open License Agreement | Hugging Face, BF16 |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; la abliteration puede alterar el comportamiento en temas sensibles y no hay evaluacion de seguridad publicada.
- Riesgo de alucinacion: el rendimiento en GSM8K estricto es muy bajo (7,28%), lo que indica poca fiabilidad en matematicas y calculo exacto.
- Limitaciones de contexto e idioma: solo coreano e ingles; la longitud de contexto no esta documentada y las evaluaciones se limitaron a 8192 tokens.
- Restricciones de licencia: la Kanana Open License Agreement es una licencia "other" con terminos propios (archivos LICENSE y NOTICE); no es una licencia open source estandar y debe revisarse antes de uso comercial.
- Caveat de cuantizacion: con activaciones en 4 bits ademas de los pesos, la perplejidad en DGX Spark empeora de 18,7/28,5 a 31,5/50,1; el archivo solo redondea pesos y depende de las escalas que aplica vLLM.
- El recuento de parametros no esta verificado y el modelo tiene 0 likes y 391 descargas, por lo que la validacion de la comunidad es escasa.
- La model card indica que los pesos se reemplazaron el 2026-12-22; versiones anteriores pueden dar resultados distintos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-NVFP4
- Modelo base (Uncensored): https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored
- Modelo original: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- BENCHMARKS.md: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-NVFP4/blob/main/accuracy-by-size.csv
- Grafica de KL medio: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-NVFP4/resolve/main/accuracy-mean-kl-dark.png
- Grafica de concordancia top-1: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-NVFP4/resolve/main/accuracy-top1-dark.png
- Licencia: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-NVFP4/blob/main/LICENSE
- NOTICE: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-NVFP4/blob/main/NOTICE
