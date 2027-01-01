# MrRomzak/Muse-Glimmer-1.5-30B-Uncensored-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-GGUF es una cuantización GGUF de Muse-Glimmer-1.5-30B, un modelo multimodal de tipo imagen-texto desarrollado originalmente por meta-models, distribuida por el usuario MrRomzak y cuantizada por AtomicChat. La versión "Uncensored" incorpora una edición de dirección de rechazo (*abliteration*) mediante un adaptador LoRA de rango 1 aplicado a fuerza 1,1, orientada a reducir la tasa de respuestas negativas del modelo base.

El repositorio pone a disposición múltiples cuantizaciones orientadas a ejecución local con llama.cpp y Atomic Chat: desde ficheros 2 bits de 7,21-10,65 GB basados en esquemas experimentales GSQ y RCO, hasta cuantizaciones Q8_0 de 29,61 GB. Con 27,85 mil millones de parámetros de pesos completos y licencia Apache-2.0, el modelo es relevante para quienes necesitan inferencia local en hardware de consumo con un modelo de ~30B de parámetros y soporte de entrada de imágenes mediante un proyector de visión en BF16 (3,85 GB) de uso independiente en CUDA.

El modelo tan solo cuenta con 0 descargas y 0 likes en el momento de la ficha, por lo que se trata de una publicación reciente y sin validación comunitaria extensa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal de tipo imagen-texto; se desconoce la arquitectura detallada del transformer) |
| Parametros totales | 27.854.794.240 (~27,85B según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con esquemas GSQ y RCO en precisión mixta; IQ2_XXS (RCO y GSQ-RCO), IQ3_S (RCO), Q4_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors solo en el modelo base no cuantizado); proyector de visión BF16 separado de 3,85 GB |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base más allá de que es un modelo multimodal de tipo imagen-texto (pipeline `image-text-to-text`) y que recibe imágenes a través de un proyector de visión independiente en BF16 de 3,85 GB para su uso en CUDA. Tampoco se documentan los datos de entrenamiento, la composición del dataset, el número de tokens ni si el modelo base empleó técnicas de RLHF o DPO.

La contribución técnica relevante de esta publicación reside en la cuantización: AtomicChat aplica esquemas experimentales denominados GSQ y RCO con precisión mixta para comprimir el modelo a tamaños de 7,46 GB, 7,95 GB, 8,70 GB, 9,80 GB y 10,65 GB manteniendo una alta coincidencia de top-1 respecto al BF16 original. Los tags indican soporte para decodificación especulativa y perfiles dflash2 en llama.cpp. Además, la edición "uncensored" consiste en un adaptador LoRA de rango 1 aplicado a fuerza 1,1 sobre la dirección de rechazo del modelo.

## Capacidades

- Generación de texto conversacional (tag `conversational`).
- Comprensión de imagen y texto combinados: entrada de imágenes mediante proyector de visión BF16 independiente (3,85 GB) en CUDA.
- Predicción de código: en las pruebas del cuantizador se evalúa la coincidencia de next-token sobre muestras de código fuente.
- Decodificación especulativa y compatibilidad con perfiles dflash2 de llama.cpp.
- Edición abliterada con todos los ficheros principales del repositorio (rank-1 LoRA a fuerza 1,1), orientada a reducir rechazos.
- Etiquetas `endpoints_compatible` en el Hub, lo que indica compatibilidad con endpoints de inferencia.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multietapa: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).

## Casos de uso

- Despliegue local de un modelo multimodal de ~28B en estaciones de trabajo con una sola GPU: el modelo cabe en tarjetas de 24 GB en cuantizaciones Q4_K_M y puede usarse para descripción de imágenes y conversación con entrada visual usando el proyector de visión separado.
- Asistentes conversacionales sin filtros de contenido en entornos de investigación: la edición abliterada reduce la tasa de rechazo, lo que resulta útil en estudios sobre comportamiento de modelos y en aplicaciones donde los rechazos por defecto son obstáculo.
- Generación asistida de código en local para desarrolladores que priorizan privacidad: las pruebas de next-token sobre código muestran entre un 79,4% y un 89,9% de coincidencia con BF16 según la cuantización, lo que permite elegir tamaño frente a fidelidad.
- Evaluación de técnicas de cuantización experimental: los esquemas GSQ y RCO con métricas de top-1 y KL divulgadas hacen de este repositorio un banco de pruebas directo para estudiar el impacto de la compresión en modelos de ~28B.
- Inferencia en hardware de consumo con presupuesto de VRAM limitado: los ficheros 2 bits de 7,2-10,65 GB permiten probar el modelo en GPUs de 12-16 GB, aunque el autor no ha verificado ejecución en dispositivos de 8 GB.
- Servicios de visión por integración mediante API: la etiqueta `endpoints_compatible` y la referencia a una API de terceros para modelos "uncensored" permiten su uso sin infraestructura propia.
- Experimentación con abliteración de rango 1: el adaptador LoRA independiente incluido permite reproducir el efecto sobre los GGUF estándar y comparar tasas de rechazo antes y después.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la información disponible. El autor publica métricas internas de fidelidad de cuantización frente al BF16:

| Fichero | Tamaño (GB) | Text top-1 ↑ | Text KL ↓ | Code top-1 ↑ | Code KL ↓ |
|---|---:|---:|---:|---:|---:|
| RCO · IQ2_XXS_RXS | 7,46 | 76,882% | 0,463859 | 79,399% | 0,433517 |
| GSQ-RCO · IQ2_XXS_S | 7,95 | 80,663% | 0,330077 | 81,953% | 0,326984 |
| RCO · IQ2_XXS_RM | 8,70 | 84,806% | 0,197388 | 85,264% | 0,220786 |
| RCO · IQ2_XXS_RL | 9,80 | 88,526% | 0,122957 | 88,404% | 0,142820 |
| RCO · IQ3_S_RCO | 10,65 | 89,950% | 0,090141 | 89,974% | 0,103758 |
| Q8_0 | 29,61 | 96,896% | 0,00821 | no disponible | no disponible |

Para Q8_0 se midieron además 2648,7 tokens/s de prompt y 53,1 tokens/s de generación en la prueba del cuantizador. El autor aclara que no se probaron programas generados, tasas de rechazo, MMLU, velocidad, visión ni contextos largos en los cinco ficheros 2-3 bits de GSQ/RCO.

## Requisitos de hardware

- VRAM estimada: 7,2-10,65 GB para las cuantizaciones 2-3 bits GSQ/RCO; aproximadamente 16-18 GB para Q4_K_M (no indicado en la model card, estimado por tamaño); 29,61 GB en disco para Q8_0.
- Memoria adicional: el autor advierte de que hay que reservar memoria adicional para contexto, buffers del runtime y sistema operativo; las cifras de tamaño son GB decimales en disco.
- Proyector de visión: 3,85 GB en BF16 adicionales para entrada de imágenes en CUDA.
- GPUs recomendadas: la prueba de cuantización se realizó en A100; el autor menciona explícitamente la necesidad de añadir el proyector de visión para imagen en CUDA.
- GPU de consumo: el modelo Q8_0 no cabe en tarjetas de 24 GB; las variantes de ~11 GB pueden caber en tarjetas de 12-16 GB, pero el autor no ha verificado ejecución en dispositivos de 8 GB.
- Opciones de despliegue: llama.cpp (con soporte de decodificación especulativa y perfiles dflash2) y Atomic Chat; el Hub marca `endpoints_compatible`.
- Latencia y throughput: Q8_0 reporta 2648,7 tok/s de prompt y 53,1 tok/s de generación en la prueba del cuantizador; no hay cifras para el resto de ficheros.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-GGUF (este) | 27,85B | no disponible | Top-1 vs BF16: 76,9-96,9% según cuantización | Apache-2.0 | Hugging Face, GGUF, llama.cpp, Atomic Chat |
| Muse-Glimmer-1.5-30B (modelo base, meta-models) | 30B (denominación) | no disponible | no disponible | no disponible | Hugging Face (referencia) |
| Muse-Glimmer-1.5-30B-GGUF (AtomicChat, estándar) | 30B (denominación) | no disponible | no disponible | no disponible | Hugging Face, GGUF |

La comparativa con alternativas de otros fabricantes de ~30B multimodales no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Ausencia total de benchmarks estándar: no hay datos de MMLU, HumanEval, GSM8K ni de evaluación de visión en los ficheros GSQ/RCO; el autor lo advierte explícitamente.
- La edición "uncensored" (abliteración con LoRA de rango 1 a fuerza 1,1) elimina o reduce las salvaguardas de rechazo del modelo base: los ficheros principales incluyen la edición y el adaptador LoRA incluido está pensado para los GGUF estándar, no para los "uncensored"; cargar ambos sería incorrecto según la model card.
- El alcance de las pruebas de rechazo y MMLU no está publicado; el autor indica que las pruebas de rechazo no se realizaron sobre los cinco ficheros GSQ/RCO.
- Riesgo de alucinación: no disponible; no hay evaluaciones publicadas.
- Riesgo de derivas por cuantización extrema: en las variantes 2 bits la coincidencia con BF16 baja hasta el 76,9% en texto, con KL de hasta 0,464, lo que implica degradación perceptible.
- La ejecución en dispositivos de 8 GB no está verificada por el autor.
- No hay información sobre sesgos, idiomas soportados ni longitud de contexto.
- Licencia Apache-2.0 declarada en el Hub; sin embargo, la información sobre la licencia del modelo base no se detalla, por lo que conviene verificar las condiciones del modelo original antes de uso comercial.
- La cuantización es obra de un tercero (AtomicChat) y la republicación la firma MrRomzak: no es un lanzamiento oficial de meta-models.
- El repositorio tiene 0 descargas y 0 likes, sin validación comunitaria; el tamaño total del repo es de 259,4 GB.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MrRomzak/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF estándar de AtomicChat: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-GGUF
- Atomic Chat: https://atomic.chat/?utm_source=huggingface&utm_medium=referral&utm_campaign=hf_muse_glimmer_1_5_30b_uncensored&utm_content=btn_atomic
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- Cuenta de X de Atomic Chat: https://x.com/atomic_chat_hq
- API "uncensored" de terceros: https://aimlapi.com/uncensored-ai-api
