# lackonendes/PAW-30B-X3.2-GGUF

## Resumen

PAW-30B-X3.2-GGUF es una coleccion de cuantizaciones GGUF del modelo denso Muse-Glimmer-1.5-30B de Meta, publicada por el usuario lackonendes bajo licencia Apache-2.0. Su objetivo es ejecutar un modelo de 30.000 millones de parametros y 52 capas con una ventana de contexto de 262.144 tokens en una unica GPU de consumo RTX 3090 de 24 GB, algo inviable con cuantizaciones GGUF convencionales. Para lograrlo emplea un codec de cuantizacion propio denominado trellis-codec (etiqueta `m3_trellis`) con factores de 2,5, 3,0, 3,5 y 4,0 bits por peso.

El paquete incluye ademas un drafter DFlash2 (Muse-Glimmer-1.5-30B-assistant) para decodificacion especulativa, con el que el autor reporta entre 100 y 260 tokens por segundo en prompts de chat, codigo y razonamiento, frente a unos 40 tok/s en decodificacion plana. La relevancia practica es alta: demuestra inferencia de contexto largo en hardware asequible, aunque requiere un motor no estandar (TRUSS, fork de llama.cpp) y no soporta vision.

Los pesos son exclusivamente de texto: el codificador visual del modelo base no esta incluido. El repo ocupa 55,4 GB e incluye cuatro packs GGUF, el drafter, tokenizer, plantilla de chat y ficheros de licencia y politica de uso de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 52 capas (modelo base Muse-Glimmer-1.5-30B) |
| Parametros totales | 30B nominales segun el autor; metadatos del Hub: 2.772.159.744 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | trellis-codec a 2,5 / 3,0 / 3,5 / 4,0 bits por peso; drafter en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (aplica la politica de uso de Meta) |
| Formato de pesos | GGUF (`m3_trellis`), requiere TRUSS; drafter GGUF Q8_0 |

## Arquitectura y entrenamiento

El modelo subyacente es Muse-Glimmer-1.5-30B, un transformer denso de 52 capas desarrollado por Meta. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Lo que si documenta el autor es el proceso de cuantizacion: los pesos se comprimen con un codec trellis (`m3_trellis`) que los motores GGUF estandar no pueden leer, y se calibran sin usar WikiText-2, el conjunto empleado para evaluar la degradacion.

La innovacion tecnica principal es la combinacion de cuantizacion trellis de baja tasa de bits con decodificacion especulativa mediante el drafter DFlash2, que propone hasta 15 tokens por ronda y son verificados por el modelo principal. Segun el autor, en las pruebas la salida fue identica a la decodificacion plana. La calidad se mide con KL divergencia media frente a los pesos BF16 oficiales sobre WikiText-2 (32 ventanas de 1.024 tokens, segunda mitad evaluada): 0,0105 para 4,0 bpw, 0,0208 para 3,5 bpw, 0,0421 para 3,0 bpw y 0,0821 para 2,5 bpw, con una perplejidad BF16 de referencia de 6,258.

## Capacidades

- Generacion de texto conversacional, razonamiento y codigo (el autor muestra paginas web generadas por el modelo con un agente de programacion).
- Tool calling y function calling a traves de la API compatible con OpenAI de TRUSS (`/v1/chat/completions`).
- Soporte de modo de razonamiento (reasoning) en la API de servicio.
- Decodificacion especulativa con drafter DFlash2 para acelerar la generacion.
- Contexto largo de 262.144 tokens, apto para sesiones de agente de programacion de 25K a 100K tokens.
- Capacidades multilingues: no disponible.
- Vision: no soportada en estos ficheros (el codificador visual no esta incluido).
- Audio: no disponible.

## Casos de uso

- Agente de programacion con contexto largo: el modelo mantiene sesiones de 25K a 100K tokens a 76-175 tok/s con el drafter, lo que permite trabajar sobre repositorios completos sin truncar el contexto.
- Asistente de chat en local sobre una RTX 3090: con el pack de 4,0 bpw (15,46 GB) y el drafter (2,95 GB) cabe en 24 GB y ofrece 103 tok/s en prompts de chat, adecuado para uso personal o prototipado sin coste de API.
- Generacion de codigo en pipelines: la API compatible con OpenAI con tool calls permite integrarlo en flujos de CI/CD o en editores tipo IDE para autocompletado y refactorizacion.
- Razonamiento multi-paso: el modo reasoning alcanza 145-163 tok/s segun el pack, util para tareas de planificacion o resolucion de problemas donde el modelo necesita cadenas de pensamiento extensas.
- Generacion de texto estructurado (JSON, YAML, plantillas): es el caso mas rapido, con 215-261 tok/s, apropiado para extraccion de datos y rellenado de formularios automatizado.
- Analisis de documentos extensos: los 262.144 tokens de contexto permiten resumir o consultar manuales, contratos o bases de codigo largas en una sola pasada, siempre que el contenido sea solo texto.
- Prototipado de investigacion sobre cuantizacion: los cuatro niveles de bpw con metricas KL publicadas permiten estudiar el compromiso entre tamano, calidad y velocidad en hardware de consumo.

## Benchmarks y rendimiento

El autor no ha ejecutado benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Los unicos datos publicados son metricas de fidelidad de cuantizacion frente a BF16 sobre WikiText-2:

| Pack | Tamano | KL (int8 prefill) | KL (fp16) | Top-1 (fp16) | PPL (fp16) |
|---|---:|---:|---:|---:|---:|
| 4,0 bpw (recomendado) | 15,46 GB | 0,0134 | 0,0105 | 95,92 % | 6,304 |
| 3,5 bpw | 13,89 GB | 0,0237 | 0,0208 | 94,22 % | 6,326 |
| 3,0 bpw | 12,31 GB | 0,0450 | 0,0421 | 92,23 % | 6,429 |
| 2,5 bpw | 10,74 GB | 0,0849 | 0,0821 | 89,12 % | 6,661 |

Referencia BF16: PPL 6,258. Velocidad medida en una RTX 3090 a 275 W, greedy, tok/s:

| Pack | Plana | Razonamiento | Chat | Codigo | Texto estructurado |
|---|---:|---:|---:|---:|---:|
| 4,0 bpw | 40,4 | 145,5 | 103,3 | 100,8 | 251,6 |
| 3,5 bpw | 39,1 | 141,3 | 117,3 | 99,4 | 261,6 |
| 3,0 bpw | 42,1 | 163,5 | 115,1 | 85,0 | 249,4 |
| 2,5 bpw | 41,4 | 148,7 | 114,3 | 116,2 | 215,7 |

Prefill de 1.430-1.590 tok/s en prompts de 7K-44K tokens. El contexto completo de 262.144 tokens con drafter ocupa 22,4 GB.

## Requisitos de hardware

- VRAM: entre 10,74 GB (2,5 bpw) y 15,46 GB (4,0 bpw) para los pesos; el drafter anade 2,95 GB. El contexto completo con drafter consume 22,4 GB.
- GPU recomendada: RTX 3090 (24 GB), arquitectura sm_86, que es la unica probada por el autor.
- Cabe en GPU de consumo: si, en RTX 3090 y previsiblemente en tarjetas con 24 GB o mas; no se han medido otros modelos.
- Despliegue: exclusivamente TRUSS (fork de llama.cpp, rama `main`), con servidor compatible con OpenAI. llama.cpp estandar, Ollama, vLLM o TGI no pueden leer los tensores `m3_trellis`.
- Latencia y throughput: 40 tok/s en decodificacion plana y 100-260 tok/s con drafter segun el tipo de prompt; prefill de 1.430-1.590 tok/s en prompts de 7K-44K tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Notas |
|---|---|---|---|---|---|
| PAW-30B-X3.2 (4,0 bpw) | 30B denso | 262.144 | GGUF trellis / TRUSS | Apache-2.0 | 15,46 GB, drafter DFlash2 |
| Muse-Glimmer-1.5-30B (BF16) | 30B denso | 262.144 | safetensors / estandar | Apache-2.0 | Referencia de calidad, no cabe en 24 GB |
| Cuantizacion ExLlamaV3 3,5 bpw del mismo modelo | 30B denso | 262.144 | EXL3 / ExLlamaV3 | Apache-2.0 | KL 0,0205 frente a 0,0208 del pack 3,5 bpw (dentro del ruido) |

No se dispone de comparativas con otros modelos de 30B de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Solo texto: imagenes y video requieren el codificador visual, que TRUSS no ejecuta para este modelo.
- Dependencia de TRUSS: no funciona con llama.cpp estandar ni con otras herramientas GGUF habituales, lo que limita la portabilidad.
- Hardware probado limitado a RTX 30 series (sm_86); el rendimiento en otras arquitecturas no esta medido.
- El prefill estuvo limitado por el limite de 275 W de la tarjeta de pruebas; no se midieron otros limites.
- No hay benchmarks de tareas publicados, solo metricas de fidelidad de cuantizacion; el rendimiento real en MMLU, HumanEval o GSM8K es desconocido.
- Riesgo de alucinacion y sesgos: no documentados por el autor; al ser una derivada de Muse-Glimmer-1.5-30B, hereda los del modelo base.
- Licencia: Apache-2.0, pero aplica la politica de uso de Meta (`USAGE_POLICY.md`) al ser una derivada; el proyecto no esta respaldado por Meta.
- Los packs de 2,5 y 3,0 bpw muestran una degradacion notable (top-1 de 89,12 % y 92,23 %), por lo que el autor recomienda 4,0 bpw para uso general.
- Idiomas soportados no disponibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lackonendes/PAW-30B-X3.2-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Motor TRUSS: https://github.com/irawanw/truss
- Avisos de terceros de TRUSS: https://github.com/irawanw/truss/blob/main/THIRD_PARTY_NOTICES.md
- Paper referenciado en tags (arXiv:2406.11235): https://arxiv.org/abs/2406.11235
- Perfil del autor en X: https://x.com/nawariokra
- Ko-fi del autor: https://ko-fi.com/lackonendes
