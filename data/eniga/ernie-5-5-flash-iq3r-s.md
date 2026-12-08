# eniga/ernie-5.5-flash-iq3r-s

## Resumen

ERNIE-5.5-Flash IQ3R-S es una cuantización del modelo `baidu/ERNIE-5.5-Flash-Preview-BF16` publicada por el usuario eniga, empaquetada en un contenedor propietario del servidor de inferencia Radiance, orientado exclusivamente a GPUs AMD con ROCm. No se trata de un modelo nuevo ni de un ajuste fino, sino de una conversión de pesos con calibración GPTQ que reduce el peso de 129 GB en BF16 a un contenedor de 129 GB con expertos en 3,17 bits medios (códigos trellis IQR) y tronco en int8. Sustituye a la versión anterior `eniga/ernie-5.5-flash-iqr-v4`, que se había generado sin calibración a partir de la release MXFP4.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 43 capas, 512 expertos enrutados y 10 activos por token, tamaño oculto de 4096, seis capas de atención DSA y un drafter especulativo DSpark de 7 tokens. Solo soporta inglés y chino, y se distribuye bajo licencia Apache 2.0.

Su relevancia es acotada pero concreta: demuestra que es posible servir un MoE de gran tamaño en dos GPUs de consumo profesional AMD (R9700 de 32 GB) con expertos paginados en memoria de host, a costa de depender de un stack de software muy específico (Radiance 2.6.0 con dos pull requests pendientes de integrar) y de renunciar a transformers, vLLM y llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 6 capas de atencion DSA y drafter especulativo DSpark |
| Parametros totales | no disponible (peso del contenedor: 129,0 GB / 120,1 GiB) |
| Parametros activos | 10 expertos enrutados por token de 512 totales |
| Longitud de contexto | 131.072 tokens (max-model-len configurado en Radiance) |
| Tipos de cuantizacion | Expertos IQR trellis 3 bits (u3) y 4 bits (u4) selectivo, media 3,17 bits/peso; tronco IQ8R int8 grupo 256; MLA kv_b y rope en bf16; mixers f32; cabeza DSpark en bf16 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor Radiance `.rad` (no compatible con safetensors, GGUF ni transformers) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer MoE de 43 capas con 512 expertos enrutados, de los cuales 10 se activan por token, tamaño oculto de 4096, seis capas con atención DSA (atención dispersa latente) y un drafter especulativo DSpark de 7 tokens integrado en el contenedor. El modelo incluye cabezas de mezcla de hiperconexión, proyecciones MLA kv_b y rope, y una cabeza Markov para el drafter.

El proceso de cuantización documentado por el autor es el siguiente: corpus de calibración de 150 prompts y unos 1,6 millones de caracteres (chat de no_robots y código fuente de la biblioteca estándar); Hessianos del tronco obtenidos en una pasada completa sobre el modelo (687 gramos); Hessianos de expertos registrados como flujos de activación en dos pasadas (capas 1-22 y 23-45) y reducidos por capa, de modo que los expertos con al menos 8192 filas reciben Hessiano propio y el resto usa el agrupado de su capa (56-86 expertos por rango y capa). La conversión se ejecutó en dos R9700 y tardó 7,5 horas. Los pesos del tronco del drafter (capas 43-45) no se calibraron porque el proceso de calibración rechaza la decodificación especulativa, y quedaron redondeados a vecino más cercano (31 pesos marcados como `radiance.rtn-without-calib`).

Como innovación técnica destacable, el contenedor incluye decodificación especulativa con el drafter DSpark (7 tokens) y usa una rotación de Walsh-Hadamard de 128 puntos previa a los códigos trellis IQR, con GPTQ ajustado por capa o por experto. La calibración se realizó sobre los expertos en BF16, no sobre la release MXFP4, lo que según el autor mejora la perplejidad frente a la versión anterior.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento con modo de pensamiento nativo: la plantilla de chat de ERNIE incluye etiquetas think y etiquetas tool_call, y Radiance devuelve el bloque de razonamiento como `reasoning_content`.
- Llamada a herramientas (tool calling) mediante la plantilla nativa `<ernie:tool_call>`.
- Razonamiento multi-paso y uso como agente, apoyado en el modo de pensamiento y en la ventana de 131.072 tokens.
- Generación de código: el corpus de calibración incluye código fuente de la biblioteca estándar y el autor reporta resultados en GSM8K.
- Decodificación especulativa integrada (DSpark, 7 tokens) para acelerar la generación.
- No se documentan capacidades de visión, audio ni multimodalidad en la información disponible.

## Casos de uso

- Servicio de chat en producción sobre hardware AMD: el contenedor está pensado para desplegarse en dos R9700 con Radiance, con expertos paginados en memoria de host, lo que permite atender conversaciones multi-turno con 131.072 tokens de contexto en un rig de 64 GB de VRAM más 90 GB de RAM.
- Asistente de código en pipelines internos: el modelo maneja inglés y chino y tiene modo de pensamiento, útil para revisión de parches y generación de tests en entornos donde el hardware es AMD y no se quiere depender de CUDA.
- Agentes con tool calling: la plantilla nativa de ERNIE permite integrar el modelo en orquestadores de agentes que necesiten invocar funciones externas y encadenar pasos de razonamiento.
- Procesamiento de documentos largos en chino e inglés: la ventana de 131.072 tokens y el caché KV en int8 permiten resumir o extraer información de contratos, informes técnicos o documentación extensa.
- Evaluación comparativa de cuantizaciones: el autor publica métricas de perplejidad, KL y acuerdo top-1 frente a la referencia IQ8R, lo que lo hace útil como banco de pruebas para estudiar el impacto de la cuantización IQR en MoE.
- Despliegue en clústeres ROCm: al requerir Radiance y ROCm, encaja en infraestructuras AMD ya existentes donde no se dispone de GPUs NVIDIA.
- Inferencia de bajo presupuesto con decodificación especulativa: el drafter integrado de 7 tokens reduce la latencia en cargas interactivas sin necesidad de un modelo draft separado.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. La referencia de KL es el contenedor IQ8R con expertos MXFP4 de Baidu (`gostar77/ernie-5.5-flash-iq8r-dspark-radiance`), sobre 248 documentos y 102.296 posiciones de código, GSM8K y prosa técnica.

| Metrica | IQ3R-S (desde BF16) | IQR-V4 u3 (desde MXFP4) |
|---|---|---|
| Perplejidad (referencia 3,931) | 3,935 (x1,001) | 4,005 (x1,019) |
| KL media / mediana | 0,071 / 0,0076 | 0,055 / 0,0079 |
| KL p99 / p99,9 | 1,24 / 4,54 | 0,89 / 3,13 |
| Acuerdo top-1 | 93,0 % | 93,4 % |
| GSM8K, 100 preguntas, temperatura 0 | 99 | 98 |

El autor advierte que la comparación de KL favorece a la versión u3 porque la referencia usa expertos MXFP4 y el contenedor u3 se generó a partir de esos mismos expertos, mientras que IQ3R-S parte de BF16. En perplejidad, que no depende de la referencia, IQ3R-S queda a menos del 0,1 % de la referencia. En rendimiento de servicio, el autor afirma que IQ3R-S sirve entre un 30 % y un 50 % más de tokens por segundo que IQR-V4 en la misma configuración, aunque la tabla de rendimiento detallada está truncada en la información disponible.

## Requisitos de hardware

- VRAM: dos GPUs de 32 GB (el autor usa dos AMD Radeon AI PRO R9700 con límite de potencia de 210 W y sin peer-to-peer por PCIe). Con la configuración indicada, cada tarjeta aloja 15,3 GiB de expertos y el resto se sirve desde el pool de host por PCIe.
- RAM de host: unos 90 GB libres; el pool de host reserva 86.016 MiB y cada rango usa aproximadamente 39 GiB de expertos fijados en memoria.
- GPU recomendadas: AMD Radeon AI PRO R9700. No se documenta soporte para GPUs NVIDIA ni para GPUs de consumo AMD de gama baja.
- No cabe en una única GPU de consumo convencional; el requisito mínimo documentado es de dos tarjetas de 32 GB más memoria de host.
- Software: Radiance 2.6.0 o superior, con el parche de encadenamiento de ERNIE (PR #967) y el parche de conversión (PR #968) aplicados. El contenedor no carga en transformers, vLLM ni llama.cpp.
- Opciones de despliegue: exclusivamente el servidor Radiance con configuración YAML (tp: 2, placement: expert_tiered, kv-cache-dtype: i8, max-num-seqs: 4, max-model-len: 131072, num-speculative-tokens: 7).
- Latencia y throughput: el autor reporta entre un 30 % y un 50 % más de tokens por segundo que IQR-V4 con los mismos ajustes, pero no se incluyen cifras absolutas en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| ERNIE-5.5-Flash IQ3R-S (este) | 512 expertos, 10 activos, 43 capas | 131.072 | IQR trellis 3,17 bits medios + tronco int8 | Apache 2.0 | Solo Radiance en AMD ROCm |
| eniga/ernie-5.5-flash-iqr-v4 | Mismo modelo base | no disponible | IQR u3 desde MXFP4 | Apache 2.0 | Solo Radiance en AMD ROCm |
| gostar77/ernie-5.5-flash-iq8r-dspark-radiance | Mismo modelo base | no disponible | IQ8R con expertos MXFP4 | no disponible | Radiance en AMD ROCm |
| baidu/ERNIE-5.5-Flash-Preview-BF16 | Mismo modelo base | no disponible | BF16 | Apache 2.0 | transformers, vLLM y otros segun el autor |

Las alternativas comparables son las otras cuantizaciones del mismo modelo base, ya que no se dispone de datos de modelos de otros fabricantes con los que contrastar parámetros, contexto y rendimiento en la información proporcionada.

## Limitaciones y advertencias

- El contenedor solo carga en el servidor Radiance; no es utilizable en transformers, vLLM ni llama.cpp, lo que limita drásticamente su portabilidad.
- Requiere Radiance 2.6.0 o superior y dos pull requests concretos (#967 y #968). Sin el parche de encadenamiento, el servidor se bloquea en pocas peticiones con tp: 2 y colectivos por memoria de host.
- Solo soporta inglés y chino; no se documentan otros idiomas.
- El corpus de calibración es pequeño (150 prompts, unos 1,6 millones de caracteres), lo que puede sesgar la cuantización hacia dominios de chat y código.
- Los pesos del tronco del drafter (capas 43-45) no están calibrados y usan redondeo a vecino más cercano, lo que puede degradar la calidad de las sugerencias especulativas.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones de seguridad ni de sesgo.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del software Radiance, ya que el contenedor depende de un servidor de terceros.
- El rendimiento medido por el autor se obtuvo en un rig concreto (dos R9700, 210 W, sin P2P) y no necesariamente se reproduce en otras configuraciones.
- La información sobre benchmarks de rendimiento absoluto está truncada en la model card disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eniga/ernie-5.5-flash-iq3r-s
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview-BF16
- Version anterior: https://huggingface.co/eniga/ernie-5.5-flash-iqr-v4
- Referencia IQ8R: https://huggingface.co/gostar77/ernie-5.5-flash-iq8r-dspark-radiance
- Servidor Radiance: https://codeberg.org/StillDeadcode/radiance
- Pull request #967 (encadenamiento ERNIE): https://codeberg.org/StillDeadcode/radiance/pulls/967
- Pull request #968 (conversion): https://codeberg.org/StillDeadcode/radiance/pulls/968
