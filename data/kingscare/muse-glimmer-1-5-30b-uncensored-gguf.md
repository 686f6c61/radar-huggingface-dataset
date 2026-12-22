# KingScare/Muse-Glimmer-1.5-30B-Uncensored-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-GGUF es una edicion cuantizada en formato GGUF del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario KingScare a partir del trabajo de cuantizacion de AtomicChat. El modelo base es un modelo de 27.854.794.240 parametros con pipeline image-text-to-text (entrada de imagen y texto, salida de texto) y licencia Apache 2.0. Esta variante concreta incorpora una edicion de tipo "abliteration" (eliminacion de la direccion de rechazo) aplicada como un adaptador LoRA de rango 1 con fuerza 1.1, orientada a reducir las negativas del modelo.

La relevancia de esta ficha radica en que ofrece una via para ejecutar un modelo multimodal de ~27,9 mil millones de parametros en hardware de consumo mediante cuantizaciones de 2 y 3 bits (archivos desde 7,21 GB hasta 29,61 GB), con tecnicas de cuantizacion mixta denominadas GSQ y RCO, y soporte de decodificacion especulativa en llama.cpp. El repositorio ocupa 259,4 GB e incluye multiples variantes de cuantizacion, un proyector de vision en BF16 de 3,85 GB para uso con imagenes en CUDA y un adaptador LoRA independiente para aplicar la edicion sobre los GGUF estandar.

No se dispone de informacion sobre la longitud de contexto, los idiomas soportados ni la composicion del dataset de entrenamiento del modelo base en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; detalles de arquitectura no publicados en la informacion disponible) |
| Parametros totales | 27.854.794.240 (~27,9 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con cuantizacion mixta: IQ2_XXS (variantes RXS, S, RM, RL), IQ3_S_RCO, Q4_K_M, Q6_K, Q8_0; tecnicas GSQ, RCO e imatrix |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector de vision en BF16 (3,85 GB) para imagenes en CUDA |

## Arquitectura y entrenamiento

El modelo base, meta-models/Muse-Glimmer-1.5-30B, es un modelo multimodal de tipo image-text-to-text con 27,9 mil millones de parametros. La informacion disponible no detalla la arquitectura interna (transformer denso, MoE o hibrida), el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documenta la ventana de contexto nativa.

La variante publicada en este repositorio anade dos elementos tecnicos destacables. En primer lugar, una edicion de rechazo ("uncensored") implementada como un LoRA de rango 1 a fuerza 1.1, integrada en todos los archivos principales de modelo de la pagina; el adaptador LoRA independiente se distribuye para aplicarlo sobre los GGUF estandar y debe permanecer desactivado al cargar un archivo ya editado. En segundo lugar, un esquema de cuantizacion mixta con calibracion imatrix y las variantes GSQ y RCO, que asignan precision distinta por capa para preservar la fidelidad respecto al BF16 original en tamanos muy reducidos. Los tags indican soporte de decodificacion especulativa y de la tecnica dflash2 en llama.cpp.

## Capacidades

- Generacion de texto conversacional en formato chat (tag conversational y atomic-chat).
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text), con proyector de vision BF16 para inferencia con imagenes en CUDA.
- Razonamiento y generacion de codigo: la model card reporta metricas de acuerdo de siguiente token sobre muestras de texto y de codigo, lo que indica cobertura de ambos dominios.
- Ejecucion local en llama.cpp con cuantizaciones desde 2 bits.
- Decodificacion especulativa y dflash2 (segun los tags del repositorio).
- Comportamiento "uncensored": la edicion de direccion de rechazo reduce las negativas del modelo base.
- Soporte de tool calling, agentes, modo de razonamiento explicito (etiquetas think) o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia multimodal local en equipos de consumo: con las variantes IQ2_XXS de 7,21 a 9,80 GB se puede ejecutar un modelo de ~27,9 mil millones de parametros y entrada de imagen en GPUs de 8-12 GB de VRAM, usando llama.cpp como runtime.
- Analisis de documentos e imagenes en entornos sin conexion: el pipeline image-text-to-text permite describir, resumir o extraer informacion de capturas, diagramas y fotos sin enviar datos a servicios externos, con el proyector de vision BF16 cargado en CUDA.
- Asistencia conversacional con contenido sensible: la edicion de rechazo esta pensada para escenarios donde el modelo base rechaza peticiones legitimas (por ejemplo, redaccion creativa con temas dificiles o analisis de seguridad ofensiva autorizado), aunque requiere revision previa de riesgos.
- Generacion y revision de codigo en local: las metricas de acuerdo de siguiente token sobre muestras de codigo (79,4 % en IQ2_XXS_RXS y hasta 89,97 % en IQ3_S_RCO) indican que las cuantizaciones de 2-3 bits conservan buena fidelidad para autocompletado y asistencia de codigo en editores.
- Servicio de chat autoalojado con API compatible: el tag endpoints_compatible sugiere despliegue detras de servidores compatibles con la API de OpenAI, util para prototipos internos con control total de los datos.
- Experimentacion en investigacion sobre alineacion y seguridad: el par formado por el modelo base y esta edicion con LoRA de rango 1 permite estudiar el efecto de la ablacion de la direccion de rechazo sobre el comportamiento y la calidad (la model card menciona pruebas de rechazo y MMLU, aunque no publica los resultados completos).
- Evaluacion de tecnicas de cuantizacion mixta: las tablas de top-1 y divergencia KL frente al BF16 original convierten este repositorio en un banco de pruebas para comparar GSQ, RCO e imatrix en modelos multimodales grandes.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion (acuerdo de siguiente token top-1 y divergencia KL frente al BF16 original) y de velocidad de inferencia para algunas variantes. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

| Archivo GGUF | GB en disco | Texto top-1 | Texto KL | Codigo top-1 | Codigo KL |
|---|---:|---:|---:|---:|---:|
| RCO · IQ2_XXS_RXS | 7,46 | 76,882 % | 0,463859 | 79,399 % | 0,433517 |
| GSQ-RCO · IQ2_XXS_S | 7,95 | 80,663 % | 0,330077 | 81,953 % | 0,326984 |
| RCO · IQ2_XXS_RM | 8,70 | 84,806 % | 0,197388 | 85,264 % | 0,220786 |
| RCO · IQ2_XXS_RL | 9,80 | 88,526 % | 0,122957 | 88,404 % | 0,142820 |
| RCO · IQ3_S_RCO | 10,65 | 89,950 % | 0,090141 | 89,974 % | 0,103758 |

| GGUF | GB en disco | Top-1 | KL medio | Prompt tok/s | Generacion tok/s |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 29,61 | 96,896 % | 0,00821 | 2648,7 | 53,1 |
| Q6_K | no disponible (tabla truncada en la informacion) | no disponible | no disponible | no disponible | no disponible |

Notas de la model card: las metricas de codigo miden prediccion de siguiente token sobre texto fuente, no programas generados; no se probaron tasas de rechazo, MMLU, velocidad, vision ni contextos largos en los cinco archivos de 2-3 bits. Las pruebas se realizaron en una A100. En el mismo test, GSQ-RCO IQ2_XXS_S (7,95 GB) alcanzo un 80,66 % de acuerdo frente al 75,65 % de la variante Uncensored IQ2_XXS de tamano similar.

## Requisitos de hardware

- VRAM estimada: entre ~8 GB y ~11 GB para las variantes de 2-3 bits (7,21-10,65 GB en disco), mas memoria adicional para contexto, buffers del runtime y sistema operativo; ~30 GB para Q8_0. La model card advierte de que no se ha verificado que los archivos pequenos funcionen en un dispositivo de 8 GB.
- Proyector de vision: 3,85 GB adicionales en BF16 para procesar imagenes en CUDA.
- GPU recomendadas: A100 (entorno de las pruebas publicadas); para las variantes Q4_K_M y superiores se necesita una GPU de 24 GB o mas (RTX 4090, A6000, H100). Las variantes IQ2/IQ3 pueden caber en GPUs de consumo de 8-12 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070), con margen limitado.
- Despliegue: llama.cpp como runtime principal; Atomic Chat como aplicacion de escritorio recomendada por el autor; el tag endpoints_compatible sugiere servidores con API compatible con OpenAI. No se mencionan vLLM, TGI ni Ollama en la informacion.
- Rendimiento: en la prueba con Q8_0 en A100 se midieron 2648,7 tok/s de prompt y 53,1 tok/s de generacion. No hay datos de latencia para las cuantizaciones pequenas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-GGUF (este) | ~27,9 mil millones | no disponible | Apache 2.0 | GGUF multimodal con edicion de rechazo; cuantizaciones de 7,21 a 29,61 GB |
| Muse-Glimmer-1.5-30B-GGUF (AtomicChat, estandar) | ~27,9 mil millones | no disponible | Apache 2.0 | Mismos pesos sin la edicion de rechazo; el LoRA de este repo se aplica sobre estos archivos |
| meta-models/Muse-Glimmer-1.5-30B (base) | ~27,9 mil millones | no disponible | Apache 2.0 | Pesos originales en BF16; referencia para las metricas de fidelidad de cuantizacion |
| Modelos comparables de otros autores | no disponible | no disponible | no disponible | No se proporcionan datos de modelos alternativos en la informacion |

## Limitaciones y advertencias

- La edicion "uncensored" elimina la direccion de rechazo con un LoRA de rango 1 a fuerza 1.1; esto reduce las negativas del modelo pero tambien puede degradar la calidad y aumentar la probabilidad de respuestas inapropiadas o inseguras. La model card no publica los resultados completos de sus pruebas de rechazo y MMLU.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de veracidad ni de tareas de razonamiento en la informacion disponible.
- Las cuantizaciones de 2 bits (IQ2_XXS) presentan una divergencia KL notablemente mayor (hasta 0,464 en texto) y un acuerdo top-1 de solo ~76,9 %; para tareas sensibles a la precision conviene usar IQ3_S_RCO o superiores.
- Las metricas de codigo miden siguiente token sobre texto fuente, no calidad de programas generados; no deben interpretarse como rendimiento en HumanEval o similares.
- No se ha verificado el funcionamiento de los archivos pequenos en dispositivos de 8 GB; los tamanos en disco no incluyen contexto, buffers ni sistema operativo.
- No hay datos sobre vision, contextos largos, idiomas soportados ni sesgos conocidos del modelo base.
- El repositorio ocupa 259,4 GB; descargar el conjunto completo es inviable en muchos entornos, por lo que conviene seleccionar un unico archivo GGUF.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad del contenido generado con una edicion sin rechazo recae en el desplegador.
- Las fechas de creacion y actualizacion del repositorio (2026-12-21) y la ausencia de likes y de informacion de idiomas deben tenerse en cuenta al evaluar su madurez.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KingScare/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B (referencia indicada en los metadatos)
- GGUF estandar de AtomicChat: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-GGUF
- Pagina de cuantizaciones Uncensored de AtomicChat: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Aplicacion Atomic Chat: https://atomic.chat/
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- Perfil en X de Atomic Chat: https://x.com/atomic_chat_hq
- API Uncensored de AIMLAPI: https://aimlapi.com/uncensored-ai-api
