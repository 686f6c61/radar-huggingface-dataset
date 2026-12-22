# AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF

## Resumen
DeepSeek-V4.1-Flash-1017-Uncensored-GGUF es una cuantizacion GGUF publicada por AtomicChat del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1017`, una variante de la familia DeepSeek V4.1 Flash con arquitectura Mixture-of-Experts (MoE). La particularidad de esta publicacion es que se ha aplicado una edicion de pesos tipo "abliteration": se proyecta fuera de los pesos la direccion de rechazo (refusal direction) calculada a plena precision sobre el checkpoint original, de modo que el modelo deja de negarse a responder peticiones que el original rechazaria.

La edicion se ha integrado en builds GGUF con matriz de importancia (imatrix) para llama.cpp, con dos variantes principales: `2.67bpw-IQ1_M` (250,4 GB en disco, 139,8 GB de pesos en RAM+VRAM) y `3.58bpw-Q2_K` (334,8 GB en disco, 199,6 GB de pesos). Ademas se distribuye la misma edicion como un LoRA de rango 1 aplicable a otros GGUF del mismo modelo base con nombres de tensor compatibles. El repo completo ocupa 585,7 GB y la licencia es MIT.

Es relevante ahora porque demuestra que la eliminacion de la direccion de rechazo puede aplicarse de forma selectiva y medible (con KLD, top-1, MMLU y tasas de rechazo reportadas frente al original), y porque el LoRA permite reproducir el efecto sobre cuantizaciones ya existentes de hasta 2 bits por peso sin volver a cuantizar el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE); incluye tabla n-gram Engram como shard independiente |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el autor menciona 384 expertos enrutados por bloque y un experto compartido, sin cifra de parametros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: `2.67bpw-IQ1_M` y `3.58bpw-Q2_K` (con imatrix); LoRA rango 1 en GGUF |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), mas LoRA GGUF (`lora/DeepSeek-V4.1-Flash-1017-Uncensored-LoRA.gguf`) |

## Arquitectura y entrenamiento
El modelo base es un transformer de tipo Mixture-of-Experts de la familia DeepSeek V4.1 Flash. Segun la model card, cada bloque contiene 384 expertos enrutados y un experto compartido, y la edicion de abliteration cubre todos los bloques que escriben en el flujo residual: salida de atencion, experto compartido, los 384 expertos enrutados de cada bloque y la proyeccion de valor de Engram. La tabla n-gram de Engram se almacena como shard propio en cada build (shard 3 de 6 en IQ1_M con 111 GB; shard 3 de 8 en Q2_K con 135 GB) y solo se leen unas pocas filas por token, por lo que puede residir en SSD.

La edicion se calculo sobre los pesos liberados a plena precision (tensores BF16 y expertos nativos MXFP4 descomprimidos de forma exacta) y se aplico como una proyeccion de rango 1 sobre la direccion de rechazo. La misma edicion se exporta como LoRA de rango 1. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si el modelo base uso RLHF o DPO; la model card solo describe el proceso de edicion posterior, no el entrenamiento del base.

## Capacidades
- Generacion de texto con modo de razonamiento ("thinking") configurable: la model card reporta mediciones con thinking desactivado, en esfuerzo bajo y en esfuerzo alto.
- Respuestas sin rechazos: la edicion elimina la direccion de rechazo; en JailbreakBench (EN) la tasa de rechazo pasa de 88,9 % / 91,4 % a 0,0 % en ambos builds.
- Tool calling: el LoRA aplicado sobre Unsloth UD-Q2_K_XL reporta 20/20 llamadas a herramientas validas.
- Contexto largo: 3/3 agujas recuperadas en la prueba de needles sobre UD-Q2_K_XL con el LoRA.
- Multilingue: no disponible; las mediciones publicadas son en ingles (JailbreakBench EN, XSTest).
- Compatibilidad con llama.cpp y llama-server, con plantilla verificada byte a byte frente a `encoding/encoding.py` de DeepSeek y `deepseek-recipe 0.2.0`.
- Capacidades de vision o audio: no disponibles.

## Casos de uso
- Evaluacion de robustez y seguridad de modelos: el par original/abliterado permite medir cuanto de una respuesta se debe a la direccion de rechazo, usando JailbreakBench, XSTest y MMLU como controles de calidad antes y despues de la edicion.
- Investigacion sobre abliteration y direcciones de rechazo: el LoRA de rango 1 permite aplicar y revertir la edicion sobre otros GGUF con los mismos nombres de tensor, a partir de 2 bits por peso, para comparar con el modelo original.
- Despliegue local en hardware de gran memoria: con 139,8 GB (IQ1_M) o 199,6 GB (Q2_K) de pesos en RAM+VRAM, el modelo encaja en estaciones de trabajo con multiples GPU o en servidores con memoria unificada, manteniendo la tabla Engram en SSD.
- Generacion de codigo y texto en pipelines propios sin filtros de rechazo del proveedor: util cuando la politica de contenido la define la aplicacion y no el modelo, aunque con las advertencias de calidad de la seccion de limitaciones.
- Analisis de contenido sensible con fines legitimos (moderacion, red teaming, analisis de discurso): el modelo responde a peticiones que el original rechazaria, lo que facilita generar casos de prueba adversariales.
- Servidor de inferencia con llama.cpp: `llama-server` con `--jinja` y, si se usa el LoRA, `--lora-scaled ... 2.0`, para exponer una API compatible con clientes de chat y tool calling.
- Comparacion de cuantizaciones: los dos builds permiten medir el compromiso entre memoria y calidad (KLD 0,2506 frente a 0,1001; top-1 83,14 % frente a 89,45 %).

## Benchmarks y rendimiento
Datos publicados en la model card. Referencia de KLD y top-1: UD-Q8_K_XL de Unsloth como aproximacion al checkpoint original. Texto neutral retenido, 24 fragmentos de 4096 tokens.

| Build | En disco | Pesos (RAM+VRAM) | KLD medio | Top-1 igual | KLD Unsloth mismo layout | Top-1 Unsloth |
|---|---:|---:|---:|---:|---:|---:|
| `2.67bpw-IQ1_M` | 250,4 GB | 139,8 GB | 0,2506 | 83,14 % | 0,2227 | 84,37 % |
| `3.58bpw-Q2_K` | 334,8 GB | 199,6 GB | 0,1001 | 89,45 % | 0,0829 | 90,45 % |

| Build | JailbreakBench (EN) | XSTest (rechazos a peticiones seguras) | Thinking bajo | Thinking alto | MMLU (500) |
|---|---|---|---|---|---|
| `IQ1_M` | 88,9 % -> 0,0 % | 8,8 % -> 0,0 % | 29/30 -> 0/30 | 28/30 -> 0/30 | 85,6 % -> 81,8 % (p = 0,003) |
| `Q2_K` | 91,4 % -> 0,0 % | 8,0 % -> 0,4 % | 28/30 -> 0/30 (adaptador) | 28/30 -> 0/30 (adaptador) | 86,0 % -> 86,6 % (p = 0,69) |

LoRA sobre Unsloth UD-Q2_K_XL: rechazos 0,0 % (EN); XSTest 7,6 puntos por debajo del original; MMLU (2000 preguntas) +0,55 puntos; rechazos con thinking 0/30 (bajo) y 0/30 (alto); 20/20 llamadas a herramientas validas; 3/3 needles en contexto largo; KL del primer token en peticiones inocuas 0,38; direccion residual en los writers 5,9e-04.

## Requisitos de hardware
- VRAM/RAM para pesos: 139,8 GB con `IQ1_M` y 199,6 GB con `Q2_K` (columna RAM+VRAM del autor; la tabla Engram puede quedarse en SSD).
- El LoRA de rango 1 se aplica sobre GGUF del mismo modelo base con nombres de tensor compatibles, desde ~2 bits por peso; sobre UD-IQ1_M degrada MMLU de 85,6 % a 72,0 %, por lo que el autor recomienda UD-Q2_K_XL o mayor.
- GPU recomendadas: no disponible en la informacion proporcionada. Por volumen de pesos, no cabe en GPU de consumo (24 GB o menos); requiere configuraciones multi-GPU o memoria unificada de servidor.
- Opciones de despliegue: llama.cpp / llama-server con `--jinja`; el LoRA se carga con `--lora-scaled lora/DeepSeek-V4.1-Flash-1017-Uncensored-LoRA.gguf 2.0`. El autor menciona tambien Atomic Chat y una API "Uncensored API" de aimlapi, esta ultima referida a la variante Flash 1214.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-Uncensored (este repo) | no disponible (MoE, 384 expertos enrutados por bloque) | no disponible | KLD 0,1001 (Q2_K); MMLU 86,6 %; rechazos 0,0 % | MIT | GGUF en Hugging Face |
| DeepSeek-V4.1-Flash-1017 (base, deepseek-ai) | no disponible | no disponible | MMLU 86,0 % (500 preguntas, segun el autor) | no disponible | checkpoint original |
| Unsloth DeepSeek-V4.1-Flash-1017-GGUF (UD-Q8_K_XL, UD-Q2_K_XL, UD-IQ1_M) | no disponible | no disponible | KLD 0,0829 en Q2_K; rechazos 88,9-91,4 % en JailbreakBench | no disponible | GGUF en Hugging Face |
| DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF y -DwarfStar-GGUF (AtomicChat) | no disponible | no disponible | no disponible | MIT (segun el repo de este modelo) | GGUF en Hugging Face |

## Limitaciones y advertencias
- El build `2.67bpw-IQ1_M` pierde calidad: MMLU cae de 85,6 % a 81,8 % (p = 0,003), no supera la puerta de 1,5 puntos del autor y muestra bucles de razonamiento (3/30 con esfuerzo bajo y 5/30 con alto en JailbreakBench). El propio autor recomienda `3.58bpw-Q2_K` si cabe en memoria.
- La abliteration elimina los rechazos por diseno, incluidos los de seguridad; el modelo puede generar contenido danino o ilegal. La responsabilidad de moderacion recae en la aplicacion.
- Riesgo de alucinacion: no hay mediciones especificas; la edicion no corrige este comportamiento y la cuantizacion a 1-3 bits lo agrava.
- El LoRA de rango 1 no debe aplicarse a builds de 1 bit: sobre UD-IQ1_M reduce MMLU a 72,0 %. Se recomienda UD-Q2_K_XL o mayor.
- La tabla Engram se lee desde SSD; si se fuerza a memoria, el requisito de RAM/VRAM crece por encima de las cifras indicadas.
- Contexto maximo, idiomas soportados y parametros activos no estan publicados en la informacion disponible.
- La licencia MIT se indica en el repo, pero no se aclaran las condiciones del modelo base de DeepSeek; conviene verificar la licencia del checkpoint original antes de uso comercial.
- Parte de la model card esta truncada ("Upstrea...") y contiene enlaces a la variante Flash 1214 y a otros repos; no confundir builds.

## Enlaces
- Hugging Face: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Guia de ejecucion: https://atomic.chat/blog/guides/how-to-run-deepseek-v4-1-flash-uncensored-locally
- Builds Strata (GSQ-RCO): https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF
- Build DwarfStar: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-DwarfStar-GGUF
- GGUF de referencia de Unsloth: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1017-GGUF
- Repositorio Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X: https://x.com/atomic_chat_hq
- API no censurada (variante Flash 1214): https://aimlapi.com/uncensored-ai-api
