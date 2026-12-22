# AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-GGUF es una edicion cuantizada en formato GGUF del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicada por AtomicChat. Se trata de una variante "uncensored" a la que se ha aplicado una edicion de la direccion de rechazo (abliteration) mediante un LoRA de rango 1 a fuerza 1.1, con el objetivo de reducir las negativas del modelo base ante determinadas peticiones.

El repositorio ofrece un amplio abanico de cuantizaciones: desde ficheros de 2 bits optimizados con tecnicas GSQ-RCO (por debajo de 8 GB) hasta Q8_0 de casi 30 GB, pasando por Q4_K_M como opcion equilibrada. El modelo base tiene 27.854.794.240 parametros (aproximadamente 27,85 mil millones) y soporta entrada de imagen y texto, segun el pipeline declarado (image-text-to-text).

Su relevancia actual radica en que permite ejecutar localmente un modelo de casi 28B con capacidades multimodales en hardware de consumo mediante llama.cpp y cuantizaciones agresivas, ademas de incluir soporte declarado para decodificacion especulativa (etiqueta dflash2). El repositorio acumula mas de 1,3 millones de descargas y 742 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer multimodal; detalles no especificados en la informacion proporcionada) |
| Parametros totales | 27.854.794.240 (~27,85B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS (variantes RXS, S, RM, RL con GSQ-RCO), IQ3_S_RCO, Q4_K_M, Q6_K, Q8_0; cuantizacion mixta con imatrix |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp); proyector de vision BF16 de 3,85 GB para imagen en CUDA |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base Muse-Glimmer-1.5-30B (tipo de transformer, atencion, datos de entrenamiento, tokens vistos o si hubo RLHF/DPO). Lo que si se documenta es el proceso de cuantizacion: AtomicChat emplea cuantizacion mixta de precision con imatrix y las tecnicas propietarias GSQ y RCO, orientadas a minimizar la divergencia KL respecto al modelo BF16 original en cuantizaciones de 2 y 3 bits.

La edicion "uncensored" consiste en un LoRA de rango 1 aplicado con fuerza 1.1 sobre la direccion de rechazo del modelo, integrado en todos los ficheros principales de esta pagina. Se ofrece ademas el adaptador LoRA por separado para usar con los GGUF estandar (publicados en otra pagina del mismo autor). El modelo declara soporte de decodificacion especulativa mediante la etiqueta dflash2.

## Capacidades

- Generacion de texto conversacional en formato chat.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con proyector de vision BF16 para CUDA.
- Razonamiento y generacion de codigo (se evalua la prediccion de siguiente token sobre muestras de codigo).
- Edicion de rechazo integrada para reducir negativas ante peticiones que el modelo base rechazaria.
- Soporte de decodificacion especulativa en llama.cpp (etiqueta dflash2).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Ejecucion local en equipos con poca VRAM: las cuantizaciones IQ2_XXS de 7,46 a 9,80 GB permiten cargar un modelo de casi 28B en GPUs de 8-12 GB, manteniendo entre un 76,9 % y un 88,5 % de coincidencia top-1 con el BF16 en texto.
- Asistente conversacional sin filtros editoriales: la edicion de rechazo permite usar el modelo en investigacion sobre seguridad, red-teaming y evaluacion de sesgos, donde se necesita observar respuestas sin rechazo previo.
- Analisis de imagenes en local: combinando el GGUF con el proyector de vision BF16 (3,85 GB) en CUDA se pueden procesar imagenes y texto en un flujo image-text-to-text sin depender de APIs externas.
- Generacion de codigo asistida: las cuantizaciones de mayor tamano (Q6_K, Q8_0) alcanzan mas del 96 % de acuerdo top-1 con BF16, adecuadas para autocompletado y explicacion de codigo en entornos de desarrollo locales.
- Despliegue en servidores con llama.cpp: el formato GGUF y el soporte de decodificacion especulativa permiten servir el modelo con throughput de generacion de 53,1 tok/s en Q8_0 sobre A100 (segun la tabla del autor).
- Evaluacion comparativa de cuantizaciones: el repositorio incluye metricas de top-1 y KL por fichero, util para investigar el impacto de la cuantizacion mixta en modelos multimodales de ~28B.
- Prototipado de pipelines multimodales offline: en entornos sin conexion o con requisitos de privacidad, el modelo puede ejecutarse integramente en local con llama.cpp.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion (acuerdo top-1 y divergencia KL frente al BF16) y velocidad de inferencia en A100:

| Fichero | GB en disco | Text top-1 ↑ | Text KL ↓ | Code top-1 ↑ | Code KL ↓ |
|---|---:|---:|---:|---:|---:|
| RCO · IQ2_XXS_RXS | 7,46 | 76,882 % | 0,463859 | 79,399 % | 0,433517 |
| GSQ-RCO · IQ2_XXS_S | 7,95 | 80,663 % | 0,330077 | 81,953 % | 0,326984 |
| RCO · IQ2_XXS_RM | 8,70 | 84,806 % | 0,197388 | 85,264 % | 0,220786 |
| RCO · IQ2_XXS_RL | 9,80 | 88,526 % | 0,122957 | 88,404 % | 0,142820 |
| RCO · IQ3_S_RCO | 10,65 | 89,950 % | 0,090141 | 89,974 % | 0,103758 |

| GGUF | GB en disco | Top-1 | KL medio | Prompt tok/s | Generacion tok/s |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 29,61 | 96,896 % | 0,00821 | 2648,7 | 53,1 |
| Q6_K | no disponible | no disponible | no disponible | no disponible | no disponible |

Notas del autor: no se probaron programas generados, tasas de rechazo, MMLU, velocidad, vision ni contextos largos en los cinco ficheros de 2-3 bits. No hay benchmarks estandar (MMLU, HumanEval, GSM8K) publicados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre ~7,5 GB (IQ2_XXS_RXS) y ~29,6 GB (Q8_0), mas memoria adicional para contexto, buffers del runtime y sistema operativo. El autor no ha verificado que los ficheros de 2 bits funcionen en dispositivos de 8 GB.
- Vision: requiere el proyector BF16 de 3,85 GB adicional en CUDA.
- GPU recomendadas: A100 para las mediciones publicadas (Q8_0 a 53,1 tok/s de generacion). Las cuantizaciones de 2 bits apuntan a GPUs de consumo de 8-12 GB (RTX 3060, 4060 Ti, 4070), aunque no verificado por el autor.
- Cabe en GPU de consumo: si, con cuantizaciones IQ2_XXS/IQ3_S (7,5-10,65 GB); Q4_K_M y superiores requieren GPUs de 16-24 GB o descarga parcial a RAM.
- Opciones de despliegue: llama.cpp (soporte nativo GGUF y decodificacion especulativa dflash2), Atomic Chat (aplicacion del autor), API "Uncensored" de aimlapi.com. vLLM, Ollama y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: Q8_0 en A100 reporta 2648,7 tok/s de prompt y 53,1 tok/s de generacion. El resto de cuantizaciones no tiene datos de velocidad publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-GGUF | ~27,85B | no disponible | Apache 2.0 | GGUF | Variante uncensored con LoRA rango 1; amplio rango de cuantizaciones |
| Muse-Glimmer-1.5-30B-GGUF (AtomicChat) | ~27,85B | no disponible | Apache 2.0 | GGUF | Version estandar sin edicion de rechazo; mismo autor |
| Muse-Glimmer-1.5-30B (meta-models) | ~27,85B | no disponible | Apache 2.0 | safetensors (BF16) | Modelo base original; referencia de fidelidad para las cuantizaciones |

No se dispone de datos de benchmarks estandar ni de especificaciones de contexto para comparar con modelos de otros autores.

## Limitaciones y advertencias

- La edicion de rechazo (abliteration) puede degradar capacidades generales y aumentar respuestas inapropiadas; el autor no ha medido tasas de rechazo ni MMLU sobre estos ficheros.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Las cuantizaciones de 2 bits tienen divergencia KL notable (hasta 0,46 en IQ2_XXS_RXS) y solo se evaluaron en prediccion de siguiente token, no en generacion completa, vision ni contextos largos.
- No hay datos de longitud de contexto, idiomas soportados, tool calling ni capacidades de agente.
- El autor no ha verificado la ejecucion de los ficheros de 2 bits en dispositivos de 8 GB.
- Licencia Apache 2.0 en el repositorio de cuantizacion; conviene verificar la licencia del modelo base meta-models/Muse-Glimmer-1.5-30B antes de uso comercial.
- El tamano total del repositorio (654,7 GB) implica descargar solo el fichero deseado, no el repositorio completo.
- El modelo esta marcado como experimental por el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- GGUF estandar: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Aplicacion Atomic Chat: https://atomic.chat/
- API Uncensored: https://aimlapi.com/uncensored-ai-api
- GitHub Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
