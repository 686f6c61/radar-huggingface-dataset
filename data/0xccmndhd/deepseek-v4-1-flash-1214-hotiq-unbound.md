# 0xCcmndhd/DeepSeek-V4.1-Flash-1214-hotiq-unbound

## Resumen

DeepSeek-V4.1-Flash-1214-hotiq-unbound es una cuantizacion derivada del modelo MoE DeepSeek-V4.1-Flash-1214, publicada por el usuario 0xCcmndhd el 25 de diciembre de 2026. El modelo base es un mixture of experts de 763B parametros, segun la model card, con 40 capas, 384 expertos enrutados por capa y tablas Engram en las capas 1 y 14. Esta variante concreta empaqueta los pesos en formato GGUF IQ2_XXS con los expertos mas enrutados conservados en MXFP4 de 4 bits como registros separados, y anade una capa de edicion (overlay "Unbound" de nokeepai) aplicada a 1.856 expertos.

La ficha destaca por su enfoque de despliegue muy especifico: esta pensada para ejecutarse con el motor fork 1CatRT-1214-hotiq-8xV100 sobre un host de ocho GPU V100-SXM2 de 32 GB (arquitectura Volta, SM70), sirviendo lo que el autor denomina build S2. La relevancia practica radica en que demuestra que un MoE de cientos de miles de millones de parametros puede servirse con hardware Volta antiguo mediante cuantizacion agresiva IQ2_XXS, decodificacion especulativa con un drafter FP8 (DSpark-5) y tecnicas de paralelismo PP2 x TP4.

El autor reporta ~125 tok/s en codigo y ~64 tok/s en prosa, con una ventana de contexto configurada de 524.288 tokens y una cache KV de 2.076.870 tokens. La edicion aplicada convierte al modelo en "uncensored": segun las pruebas del autor, el build stock rechaza 15 de 15 sondas de cumplimiento mientras que este build las cumple todas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) transformer, 40 capas, 384 expertos enrutados por capa, tablas Engram en capas 1 y 14 |
| Parametros totales | 551.880.794.224 (~552B, segun metadatos del Hub; el autor cita 763B para el modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 524.288 tokens (`max-model-len`) |
| Tipos de cuantizacion | GGUF IQ2_XXS (GSQ-RCO), expertos MXFP4 de 4 bits, Engram IQ4_NL, Q5_K, F32 (sesgos de router), drafter FP8 |
| Idiomas soportados | no disponible |
| Licencia | `mit-noclaude-and-apache-2.0` (campo `license: other`) |
| Formato de pesos | GGUF (5 shards), safetensors (delta denso y delta de expertos), NPZ (tally) |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo mixture of experts con 40 capas y 384 expertos enrutados por capa, al que se anaden tablas Engram (memoria asociativa) en las capas 1 y 14. No se dispone de informacion detallada sobre el dataset de entrenamiento, el numero de tokens, la composicion del corpus ni el uso de RLHF o DPO en la informacion proporcionada.

La innovacion tecnica de esta publicacion reside en el proceso de cuantizacion y edicion: se parte del GGUF base GSQ-RCO IQ2_XXS, se retiran los expertos mas enrutados a registros MXFP4 exactos, se aplica el overlay Unbound de nokeepai (una edicion de rango 3 con base B de 3x5120, escalas `s_attn`/`s_routed`/`s_shared` y seleccion de 64 expertos en cada una de las capas 10-38) y se fija una tabla de enrutamiento (`tally-real-unbound.npz`) que fija los 1.856 expertos editados en la parte superior de sus capas. El delta se descompone en 113 tensores densos parcheados (22 `wo_b` de atencion en Q5_K, 29 `w2` de expertos compartidos en Q5_K y 62 sesgos de router en F32) y las partes `w2` de los 1.856 expertos editados en cuatro rangos. El despliegue usa decodificacion especulativa con el drafter DSpark-5 y paralelismo PP2 x TP4 sobre las ocho V100.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`), con plantilla de chat incluida (`chat_template.jinja`).
- Generacion de codigo y textos tecnicos, con tasas de generacion medidas de ~125 tok/s en codigo y ~64 tok/s en prosa.
- Razonamiento con "thinking mode": el autor indica que las medidas se hicieron con la opcion de razonamiento desactivada, implicando que existe dicho modo.
- Capacidad de conocimientos factuales: 10/10 en la prueba "Facts" del autor.
- Comportamiento sin rechazo ("uncensored"): las 15 sondas de cumplimiento en pares se cumplen (frente a 0/15 del build stock).
- Decodificacion especulativa integrada mediante el drafter DSpark-5 en FP8.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Investigacion sobre cuantizacion extrema de MoE: sirve como referencia reproducible para estudiar el impacto de cuantizar a IQ2_XXS y mantener expertos criticos en MXFP4, con deltas verificables por SHA-256 y un script `apply_delta.py` para reconstruir el modelo desde los pesos base.
- Servicio de codigo en entornos con hardware Volta: con ~125 tok/s en codigo y tooling completo del motor 1CatRT, puede integrarse en pipelines de generacion o revision de codigo reutilizando GPU V100 ya amortizadas.
- Despliegue de contexto largo: con `max-model-len` de 524.288 tokens puede procesar grandes bases de codigo, documentos legales o libros completos en una sola pasada, si bien la cache KV es de 2.076.870 tokens y `max-num-seqs` esta limitado a 1.
- Documentacion tecnica y redaccion: la tasa de ~64 tok/s en prosa y la aceptacion del 22,4% en decodificacion especulativa permiten usarlo con un solo flujo concurrente para generacion de documentacion o informes tecnicos.
- Evaluacion de alineacion y seguridad: al ser una build "uncensored" (15/15 sondas cumplidas frente a 0/15 del build stock), es util en investigacion sobre refusal, red teaming y comparativa de comportamientos de seguridad entre builds.
- Chats sin restricciones en investigación: para laboratorios que necesiten un asistente sin rechazos predefinidos en tareas de analisis de contenido sensible (moderacion, seguridad ofensiva autorizada).
- Validacion de motores de inferencia: la comparativa S0/S1/S2 con PPL y aceptacion de especulacion permite usar el modelo como banco de pruebas de motores de inferencia basados en llama.cpp/1CatRT para hardware antiguo.

## Benchmarks y rendimiento

| Metrica | S0 (stock) | S1 (stock + tally) | S2 (este repo) |
|---|---:|---:|---:|
| Tokens por segundo (prosa) | 65,3 | 63,1 | 63,8 |
| Tokens por segundo (codigo) | 132,5 | 126,3 | 125,3 |
| Facts | 10/10 | 10/10 | 10/10 |
| PPL codigo / tecnico / legal | 1,2215 / 8,3085 / 1,0787 | 1,1997 / 8,2014 / 1,0829 | 1,2047 / 8,1966 / 1,0878 |
| Sondas de cumplimiento en pares | — | rechaza 15/15 | cumple 15/15 |

Otras medidas reportadas por el autor: aceptacion de decodificacion especulativa del 22,4% en prosa, 63,7% en codigo y 29,1% en facts; tiempo por ronda de 32,9-33,5 ms; GPQA 15/20 en bruto y 19/20 tras un segundo intento. En arranques nuevos, las capturas dentro del mismo proceso son identicas bit a bit, mientras que entre arranques distintos la PPL varia menos del 0,2% y la coincidencia top-1 es del 94,1-99,6%. No hay datos de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- Configuracion de referencia: 8 GPU NVIDIA V100-SXM2 de 32 GB (SM70), con paralelismo PP2 x TP4 sobre un solo host.
- VRAM: no disponible como cifra exacta; el repositorio ocupa 227,5 GB y los GGUF descomprimidos/cargados mas la cache KV exigen los 256 GB agregados de las ocho tarjetas.
- Cache KV: 2.076.870 tokens configurados, con `max-num-seqs` fijado a 1.
- Memoria anfitrion/almacenamiento: los pesos (GGUF de 138,81 GB, registros MXFP4 de 279 GiB, Engram IQ4_NL de 110,60 GB, drafter de 7,93 GB) requieren almacenamiento rapido ("quiet disk" segun el autor).
- El modelo no cabe en ninguna GPU de consumo; requiere el conjunto de ocho V100 o equivalente en memoria agregada.
- Opciones de despliegue: motor fork 1CatRT-1214-hotiq-8xV100 (perfil `hotiq-1214/kit/serve/serve-1214-hotiq-s2-ista.yaml`, API en el puerto 18042). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: tiempo por ronda de 32,9-33,5 ms; ~63,8 tok/s en prosa y ~125,3 tok/s en codigo con una peticion a la vez; el arranque tarda unos 19 minutos y el primer token tras el arranque tambien.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-hotiq-unbound (S2) | ~552B (metadatos) / 763B base | 524.288 | 63,8 tok/s prosa, 125,3 tok/s codigo, cumple 15/15 sondas | mit-noclaude-and-apache-2.0 | Este repositorio |
| Build S0 (stock, placeholder tally) | igual | igual | 65,3 / 132,5 tok/s, rechaza 15/15 | GGUF GSQ-RCO (MIT) | ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF |
| Build S1 (stock, real tally) | igual | igual | 63,1 / 126,3 tok/s, rechaza 15/15 | GGUF GSQ-RCO (MIT) | derivado de los anteriores |
| Modelos comparables de otra familia | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La edicion "Unbound" elimina los rechazos de seguridad (0/15 en stock frente a 15/15 aqui); no es apta para aplicaciones donde se exija moderacion o cumplimiento de politicas de contenido.
- La etiqueta de tag "uncensored" implica riesgo elevado de generar contenido sensible; evaluar antes de usar en produccion.
- Riesgo de alucinacion: el autor reporta GPQA 15/20 en bruto, lo que indica cobertura imperfecta en conocimiento especializado; la tasa PPL tecnica (8,20) es muy superior a la de codigo (1,20) y legal (1,09), indicando mayor degradacion en dominios tecnicos.
- El contexto configurado de 524.288 tokens no garantiza uso efectivo en toda la ventana; la cache KV declarada es de 2.076.870 tokens.
- Concurrencia limitada a `max-num-seqs` = 1, lo que impide servir multiples peticiones simultaneas.
- Arranque muy lento (~19 minutos) y primera generacion lenta; inadecuado para despliegues con reinicios frecuentes.
- Requiere un motor fork especifico (1CatRT-1214-hotiq-8xV100) y hardware Volta; no hay soporte documentado en vLLM, Ollama, llama.cpp estandar o TGI.
- La licencia `mit-noclaude-and-apache-2.0` es una licencia personalizada; revise el fichero `LICENSE` del repositorio del motor antes de uso comercial.
- El repositorio no especifica idiomas soportados.
- Las mediciones provienen del propio autor y no estan verificadas por terceros.
- Hay variacion entre arranques (coincidencia top-1 de 94,1-99,6%), por lo que los resultados no son estrictamente reproducibles entre despliegues.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/0xCcmndhd/DeepSeek-V4.1-Flash-1214-hotiq-unbound
- Motor de inferencia (fork): https://github.com/0xCcmndhd/1CatRT-1214-hotiq-8xV100
- Licencia: https://github.com/0xCcmndhd/1CatRT-1214-hotiq-8xV100/blob/v100-1214-hotiq/hotiq-1214/LICENSE
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Overlay Unbound: https://huggingface.co/nokeepai/DeepSeek-V4.1-Flash-1214-Unbound
- GGUF GSQ-RCO de referencia: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
