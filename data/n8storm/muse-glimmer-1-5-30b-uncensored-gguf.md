# N8STORM/Muse-Glimmer-1.5-30B-Uncensored-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-GGUF es una edicion cuantizada en formato GGUF del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por N8STORM (cuantizacion atribuida a AtomicChat). Se trata de una variante "uncensored" que incorpora una edicion de direccion de rechazo (rank-1 LoRA de abliteration aplicado a fuerza 1.1) sobre el modelo base de 30B parametros nominales, con metadatos del Hub que registran 27.854.794.240 parametros en pesos completos.

El modelo resuelve el problema de ejecutar localmente, en hardware de consumo, un modelo multimodal de ~28B con capacidades conversacionales y de imagen-texto-a-texto, ofreciendo cuantizaciones desde 7,21 GB (2 bits) hasta 29,61 GB (Q8_0). Es relevante ahora por sus cuantizaciones optimizadas GSQ-RCO e imatrix, que buscan acercarse al modelo BF16 original en prediccion de siguiente token con un coste de memoria reducido, ademas de incluir soporte declarado para speculative decoding y dflash2 en llama.cpp.

La licencia declarada es Apache 2.0, el pipeline es image-text-to-text y el repositorio ocupa 259,4 GB. La model card no detalla idiomas soportados, arquitectura interna ni resultados de benchmarks estandar (MMLU, HumanEval, etc.).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base multimodal image-text-to-text; detalles internos no especificados) |
| Parametros totales | 27.854.794.240 (metadatos del Hub; el ID indica 30B nominales) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con IQ2_XXS, IQ3_S, Q4_K_M, Q6_K, Q8_0, cuantizacion mixta imatrix, GSQ y RCO |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector de vision BF16 de 3,85 GB para imagenes en CUDA |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base meta-models/Muse-Glimmer-1.5-30B (revision 4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa): no se especifica si es transformer denso, MoE o hibrido, ni el numero de capas, dimensiones o mecanismo de atencion. Lo que si consta es que el pipeline es image-text-to-text, con un proyector de vision separado en BF16 (3,85 GB) necesario para el procesamiento de imagenes en CUDA.

El proceso de cuantizacion es el elemento tecnico mejor documentado. Se emplean cuantizaciones mixtas con imatrix y tecnicas GSQ y RCO, ademas de un proceso de abliteration mediante un adaptador LoRA de rango 1 aplicado a fuerza 1.1 para eliminar la direccion de rechazo. La model card indica que todos los ficheros principales de la pagina incluyen esa edicion y que el adaptador standalone esta pensado para los GGUF estandar, no para estas variantes. No hay informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, la composicion de datos ni sobre si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno (etiquetas de chat conversacional, `conversational`).
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text): entrada de imagenes junto con prompts textuales mediante el proyector de vision BF16.
- Generacion y prediccion de codigo: la cuantizacion se evalua con una muestra de codigo (top-1 y KL sobre texto fuente de codigo), aunque la model card aclara que no se midio la generacion de programas completos.
- Salida "uncensored": comportamiento con menor tasa de rechazo como consecuencia de la edicion de abliteration, aunque no se reportan mediciones de tasa de rechazo.
- Compatibilidad con llama.cpp y con speculative decoding (tags `speculative-decoding` y `dflash2`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Razonamiento, matematicas, vision detallada, tool calling, agentes y capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Ejecucion local en equipos de 8-12 GB de VRAM: las variantes RCO y GSQ-RCO de 7,21-10,65 GB permiten cargar un modelo de ~28B en GPUs de consumo (por ejemplo, RTX 3060/4060 de 12 GB) para chat conversacional, sacrificando fidelidad al BF16 (89-90% de acuerdo top-1 en el mejor caso de 10,65 GB). La model card advierte de que no se ha verificado su funcionamiento en dispositivos de 8 GB.
- Asistencia de codigo offline: las cuantizaciones de 7,5-10 GB mantienen entre el 76,9% y el 90% de acuerdo top-1 con el BF16 en muestras de codigo, lo que las hace utilizables en entornos aislados sin conexion con llama.cpp, aunque sin garantias medidas sobre generacion de programas completos.
- Aplicaciones imagen-texto en CUDA: con Q4_K_M o superior mas el proyector de vision BF16 (3,85 GB) se obtiene un pipeline de descripcion de imagenes o preguntas sobre imagenes ejecutado localmente.
- Flujos de chat con contenido sensible o creativo: la edicion de abliteration reduce los rechazos, orientada a casos donde el filtrado estandar bloquea respuestas legitimas; requiere revision propia porque no hay metricas publicadas de tasa de rechazo ni de calidad tras la edicion.
- Despliegue en estaciones de trabajo con 24-32 GB de VRAM: con Q4_K_M o Q6_K, llama.cpp reporta 2648,7 tok/s de procesamiento de prompt y 53,1 tok/s de generacion en Q8_0 segun la tabla de la model card.
- Servidores con endpoints compatibles: el tag `endpoints_compatible` permite integrarlo detras de APIs OpenAI-like, aunque no se detalla el soporte en servidores concretos como vLLM o TGI para GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card aporta unicamente metricas de fidelidad a la cuantizacion frente al BF16 y velocidad de llama.cpp:

| GGUF | GB en disco | Text top-1 | Text KL | Code top-1 | Code KL |
|---|---:|---:|---:|---:|---:|
| RCO IQ2_XXS_RXS | 7,46 | 76,882% | 0,463859 | 79,399% | 0,433517 |
| GSQ-RCO IQ2_XXS_S | 7,95 | 80,663% | 0,330077 | 81,953% | 0,326984 |
| RCO IQ2_XXS_RM | 8,70 | 84,806% | 0,197388 | 85,264% | 0,220786 |
| RCO IQ2_XXS_RL | 9,80 | 88,526% | 0,122957 | 88,404% | 0,142820 |
| RCO IQ3_S_RCO | 10,65 | 89,950% | 0,090141 | 89,974% | 0,103758 |
| Q8_0 | 29,61 | 96,896% | 0,00821 | — | — |

Para Q8_0 la model card indica 2648,7 tok/s de prompt y 53,1 tok/s de generacion (hardware y contexto no especificados; la prueba de IQ2_XXS se realizo en una A100). No se midieron tasa de rechazo, MMLU, velocidad, vision ni contextos largos en los cinco ficheros IQ2_XXS/IQ3_S.

## Requisitos de hardware

- VRAM estimada: desde ~7,2 GB en las variantes 2-bit compactas hasta ~29,6 GB en Q8_0; hay que anadir memoria para contexto, buffers del runtime y el sistema operativo (la model card no verifica ejecucion en dispositivos de 8 GB).
- Para imagenes en CUDA se necesita ademas el proyector de vision BF16 de 3,85 GB.
- GPUs: la prueba de IQ2_XXS se ejecuto en A100; las cuantizaciones de 7,5-10,65 GB son candidatas a RTX 3060/4060 12 GB y superiores, y Q8_0 cabe en GPUs de 40-80 GB como A100 o H100. No hay recomendaciones oficiales de GPU en la informacion disponible.
- Despliegue: llama.cpp (libreria declarada), con soporte de speculative decoding y dflash2; tambien aparece Atomic Chat como cliente recomendado y compatibilidad con endpoints. No se mencionan vLLM, Ollama ni TGI para estos ficheros.
- Latencia y throughput: unicos datos publicados, Q8_0 con 2648,7 tok/s de prompt y 53,1 tok/s de generacion; el resto de cuantizaciones sin mediciones de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Uncensored GGUF, IQ2_XXS/IQ3_S) | 27,85B (metadatos) | No disponible | Top-1 76,9-90,0% frente a BF16 (texto y codigo) | Apache 2.0 | Hugging Face, GGUF/llama.cpp |
| Este modelo (Q8_0) | 27,85B | No disponible | Top-1 96,9% frente a BF16; 53,1 tok/s generacion | Apache 2.0 | Hugging Face, GGUF/llama.cpp |
| GGUF estandar de AtomicChat (Muse-Glimmer-1.5-30B-GGUF) | 30B nominales | No disponible | No disponible | Apache 2.0 (presumible, no verificado) | Pagina separada de Hugging Face |
| Modelo base meta-models/Muse-Glimmer-1.5-30B (BF16) | 30B nominales | No disponible | Referencia de fidelidad (100% top-1) | No disponible | Hugging Face |

No se dispone de datos publicados para comparar con otras familias de modelos de tamano equivalente.

## Limitaciones y advertencias

- La edicion de abliteration cambia el comportamiento del modelo; no hay metricas publicadas de tasa de rechazo ni de posible degradacion de calidad o coherencia tras la edicion.
- Sesgos conocidos: no disponibles; al tratarse de un modelo "uncensored", es esperable una menor moderacion de contenidos, lo que exige filtros propios en produccion (no verificado con datos).
- Riesgo de alucinacion: no cuantificado; las cuantizaciones de 2 bits (76,9-88,5% de acuerdo top-1) introducen divergencia respecto al BF16, con mayor riesgo en IQ2_XXS_RXS.
- No se han medido tasa de rechazo, MMLU, vision, velocidad ni contextos largos en las cuantizaciones IQ2_XXS e IQ3_S.
- La generacion de codigo no fue evaluada: las metricas de codigo miden prediccion del siguiente token sobre texto fuente, no programas generados.
- Idiomas soportados y contexto maximo no estan documentados.
- Licencia Apache 2.0 declarada en el Hub, pero la model card no detalla restricciones adicionales ni la licencia del modelo base.
- Los 259,4 GB del repositorio implican descargar ficheros individuales concretos, no el repositorio completo; los tamanos en GB son decimales y no incluyen contexto, buffers ni sistema operativo.
- No se ha verificado el funcionamiento en dispositivos de 8 GB.

## Enlaces

- Hugging Face: https://huggingface.co/N8STORM/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B (revision 4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa)
- GGUF estandar: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-GGUF
- Atomic Chat: https://atomic.chat/?utm_source=huggingface&utm_medium=referral&utm_campaign=hf_muse_glimmer_1_5_30b_uncensored&utm_content=btn_atomic
- Discord: https://discord.gg/8wGSsvmg4V
- GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- X: https://x.com/atomic_chat_hq
- API sin censura: https://aimlapi.com/uncensored-ai-api
