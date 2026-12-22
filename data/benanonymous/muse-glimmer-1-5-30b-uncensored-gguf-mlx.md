# benANONYMOUS/Muse-Glimmer-1.5-30B-Uncensored-GGUF.MLX

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-GGUF.MLX es una edición cuantizada en formato GGUF del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicada por benANONYMOUS y cuantizada por AtomicChat. Se trata de una variante "uncensored" obtenida mediante una edición de dirección de rechazo (*abliteration*) implementada como un adaptador LoRA de rango 1 a fuerza 1.1, que se aplica sobre el modelo base para reducir la tasa de negativas a peticiones. El pipeline declarado es `image-text-to-text`, por lo que el modelo acepta entradas de imagen y texto.

El modelo cuenta con aproximadamente 27.850 millones de parámetros según los metadatos del Hub y se distribuye en un repositorio de 259,4 GB que agrupa múltiples niveles de cuantización, desde ficheros IQ2_XXS de 7,46 GB hasta Q8_0 de 29,61 GB. La cuantización emplea técnicas de imatrix, GSQ (quantization search) y RCO (refinement de cuantización), con precisión mixta y soporte para decodificación especulativa en llama.cpp. La licencia declarada es Apache 2.0.

Su relevancia radica en que permite ejecutar un modelo multimodal de ~28B en hardware de consumo mediante cuantizaciones agresivas de 2 y 3 bits, con métricas publicadas de fidelidad frente al modelo BF16 original (acuerdo top-1 y divergencia KL), algo poco habitual en este tipo de publicaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; detalles de arquitectura no publicados en la informacion disponible) |
| Parametros totales | 27.854.794.240 (~27,85B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: IQ2_XXS (variantes RXS, S, RM, RL), IQ3_S_RCO, Q4_K_M, Q6_K, Q8_0; con imatrix, GSQ y RCO, precision mixta |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria `gguf`, compatible con llama.cpp); proyector de vision BF16 de 3,85 GB para CUDA |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la informacion proporcionada. Los metadatos indican que el pipeline es `image-text-to-text`, lo que implica un modelo multimodal con codificador de vision y decodificador de lenguaje, pero no se especifica si el decodificador es un transformer denso, MoE o hibrido. Tampoco se detallan los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion: se emplean matrices de importancia (imatrix), busqueda de cuantizacion GSQ y refinamiento RCO con precision mixta, lo que permite ficheros de 2 bits con acuerdo top-1 frente al BF16 del 76,9% al 88,5% segun variante. Ademas, la edicion "uncensored" se implementa como un adaptador LoRA de rango 1 a fuerza 1.1, aplicado en todos los ficheros principales; se ofrece tambien el adaptador independiente para usar con los GGUF estandar. La model card menciona soporte de decodificacion especulativa (`speculative-decoding`, `dflash2`) en llama.cpp.

## Capacidades

- Generacion de texto conversacional multi-turno (etiqueta `conversational`).
- Comprension de imagen y texto combinados (`image-text-to-text`), con proyector de vision BF16 para CUDA.
- Edicion "uncensored" mediante abliteration: reduccion de la direccion de rechazo, orientada a disminuir negativas del modelo.
- Soporte de decodificacion especulativa en llama.cpp (`dflash2`).
- Compatibilidad con endpoints (`endpoints_compatible`).
- Capacidades de codigo: la model card publica metricas de prediccion de siguiente token sobre muestras de codigo fuente.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, modo de razonamiento explicito, audio ni multilingueismo.

## Casos de uso

- Ejecucion local en equipos con 8-16 GB de VRAM: las cuantizaciones IQ2_XXS de 7,46-9,80 GB permiten cargar el modelo en GPUs de consumo, manteniendo un acuerdo top-1 con el BF16 del 76,9-88,5%, adecuado para prototipado y uso personal.
- Asistente conversacional sin filtros editoriales: la edicion abliterated reduce las negativas a peticiones, util en entornos de investigacion sobre seguridad, red teaming y evaluacion de sesgos, donde se necesita observar el comportamiento sin capas de rechazo.
- Analisis de imagenes con descripcion textual: el pipeline image-text-to-text permite tareas de captioning, respuesta a preguntas sobre imagenes y extraccion de informacion visual, siempre que se cargue el proyector de vision BF16 (3,85 GB) en CUDA.
- Generacion y autocompletado de codigo en local: las metricas publicadas sobre muestras de codigo (acuerdo top-1 del 79,4-90,0% segun cuantizacion) indican que el modelo puede usarse como asistente de codigo en IDE mediante llama.cpp, aunque no se han evaluado programas generados completos.
- Despliegue en pipelines de inferencia con llama.cpp: la compatibilidad con decodificacion especulativa y con endpoints permite integrar el modelo en servicios internos con latencias reducidas (hasta 53,1 tok/s de generacion en Q8_0 segun la model card).
- Investigacion sobre cuantizacion de modelos multimodales: el repositorio publica metricas comparativas de fidelidad (top-1, KL) entre niveles de cuantizacion, lo que lo convierte en un banco de pruebas para estudiar el impacto de GSQ/RCO en modelos de ~28B.
- Evaluacion de riesgos de modelos abliterated: util para equipos de seguridad que quieran medir tasas de rechazo, alucinacion y comportamiento en dominios sensibles antes de decidir si desplegar variantes sin censura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo publica metricas de fidelidad de cuantizacion frente al modelo BF16 original:

| Fichero GGUF | GB en disco | Text top-1 ↑ | Text KL ↓ | Code top-1 ↑ | Code KL ↓ |
|---|---:|---:|---:|---:|---:|
| RCO · IQ2_XXS_RXS | 7,46 | 76,882% | 0,463859 | 79,399% | 0,433517 |
| GSQ-RCO · IQ2_XXS_S | 7,95 | 80,663% | 0,330077 | 81,953% | 0,326984 |
| RCO · IQ2_XXS_RM | 8,70 | 84,806% | 0,197388 | 85,264% | 0,220786 |
| RCO · IQ2_XXS_RL | 9,80 | 88,526% | 0,122957 | 88,404% | 0,142820 |
| RCO · IQ3_S_RCO | 10,65 | 89,950% | 0,090141 | 89,974% | 0,103758 |
| Q8_0 | 29,61 | 96,896% | 0,00821 | no disponible | no disponible |

Rendimiento de inferencia declarado para Q8_0: 2.648,7 tok/s de prompt y 53,1 tok/s de generacion. La model card advierte que no se probaron tasas de rechazo, MMLU, velocidad, vision ni contextos largos en los cinco ficheros pequenos.

## Requisitos de hardware

- VRAM estimada: desde ~7,5 GB para IQ2_XXS_RXS hasta ~30 GB para Q8_0, mas memoria adicional para contexto, buffers del runtime y sistema operativo. La model card no verifica que los ficheros pequenos funcionen en dispositivos de 8 GB.
- Vision: para imagenes en CUDA se requiere ademas el proyector BF16 de 3,85 GB.
- GPU recomendadas: no se especifican modelos concretos; la model card menciona pruebas realizadas en A100 para las metricas de fidelidad. Por tamano, las cuantizaciones IQ2/IQ3 caben en GPUs de consumo de 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080); Q4_K_M (~18-20 GB estimados) requiere RTX 4090 o GPUs de 24 GB; Q8_0 (~30 GB) requiere A100 40 GB, H100 o dos GPUs de 24 GB.
- Despliegue: llama.cpp (soporte nativo GGUF, decodificacion especulativa `dflash2`), Atomic Chat (cliente recomendado por el autor de la cuantizacion) y endpoints compatibles. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 2.648,7 tok/s de prompt y 53,1 tok/s de generacion para Q8_0 en el hardware de prueba no especificado.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para comparar con modelos alternativos concretos (no se conocen parametros, contexto ni rendimiento de los modelos base ni de otras cuantizaciones). La unica comparacion disponible es interna al repositorio:

| Variante | GB en disco | Text top-1 | Notas |
|---|---:|---:|---|
| IQ2_XXS_RXS | 7,46 | 76,882% | La mas compacta |
| GSQ-RCO IQ2_XXS_S | 7,95 | 80,663% | Mejora de +5 puntos frente a IQ2_XXS estandar a casi el mismo tamano |
| IQ3_S_RCO | 10,65 | 89,950% | La mas cercana al BF16 entre las cinco pequenas |
| Q8_0 | 29,61 | 96,896% | Maxima fidelidad |

## Limitaciones y advertencias

- La edicion "uncensored" mediante abliteration elimina o reduce la direccion de rechazo, lo que puede aumentar la generacion de contenido danino, sesgado o inseguro; no se han medido tasas de rechazo ni evaluaciones de seguridad en la informacion disponible.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni benchmarks estandar; las metricas publicadas solo miden fidelidad de cuantizacion, no calidad del modelo.
- Las cuantizaciones de 2 bits (IQ2_XXS) degradan la fidelidad (hasta ~23% de desacuerdo top-1 con el BF16 en la variante de 7,46 GB), lo que puede afectar a tareas sensibles a la precision.
- No se han probado vision, contextos largos ni velocidad en los ficheros pequenos; el soporte multimodal en CUDA requiere el proyector BF16 adicional de 3,85 GB.
- No se dispone de informacion sobre longitud de contexto, idiomas soportados ni arquitectura interna, lo que limita la evaluacion para produccion.
- Aunque la licencia declarada es Apache 2.0, el modelo base es de meta-models y la edicion abliterated es experimental; conviene verificar las condiciones del modelo base antes de uso comercial.
- El repositorio ocupa 259,4 GB; descargar el conjunto completo no es necesario, pero requiere seleccionar un unico fichero.
- La model card incluye enlaces promocionales a Atomic Chat y a una API de pago; no constituyen documentacion tecnica neutral.

## Enlaces

- Hugging Face: https://huggingface.co/benANONYMOUS/Muse-Glimmer-1.5-30B-Uncensored-GGUF.MLX
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF estandar (sin edicion uncensored): https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-GGUF
- Atomic Chat: https://atomic.chat/
- Repositorio Atomic Chat en GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
- API no censurada: https://aimlapi.com/uncensored-ai-api
