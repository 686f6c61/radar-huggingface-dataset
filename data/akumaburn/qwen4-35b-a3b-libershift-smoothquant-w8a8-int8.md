# akumaburn/Qwen4-35B-A3B-LiberShift-SmoothQuant-W8A8-INT8

## Resumen

Qwen4-35B-A3B-LiberShift-SmoothQuant-W8A8-INT8 es una cuantización INT8 con esquema W8A8 (pesos y activaciones de 8 bits) del modelo Qwen4-35B-A3B-LiberShift, una variante del Qwen4-35B-A3B de Qwen con el alineamiento de seguridad eliminado deliberadamente (abliterated). El autor de la cuantización es akumaburn, que publica este artefacto como material de investigación. El objetivo técnico es servir el modelo en GPUs de clase Ampere (SM 8.0) donde el FP8 nativo no está disponible, manteniendo la fidelidad numérica respecto al original en BF16.

El modelo subyacente es un transformer disperso de tipo mezcla de expertos (MoE) con 35.516.301.168 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (de ahí el sufijo A3B). Incorpora capas de atención dispersa, capas Gated DeltaNet (atención lineal con compuertas), una tabla de n-gramas (PLE) de 20.000 millones de parámetros, una torre de visión y un drafter MTP para decodificación especulativa. El pipeline declarado es image-text-to-text, por lo que el modelo acepta entradas multimodales de imagen y texto.

La relevancia de esta ficha es doble: por un lado, documenta una receta de cuantización SmoothQuant + GPTQ poco habitual en modelos MoE con expertos enrutados almacenados por experto; por otro, advierte de que el modelo ha sido editado para eliminar los rechazos de seguridad, lo que lo hace inadecuado para uso en producción sin moderación externa. La licencia declarada es Apache 2.0, pero las etiquetas incluyen research-only, lo que genera ambigüedad jurídica que se detalla en la sección de limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con atención dispersa, capas Gated DeltaNet, tabla de n-gramas (PLE) y torre de visión; drafter MTP |
| Parametros totales | 35.516.301.168 |
| Parametros activos | Aproximadamente 3.000 millones (sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A8 INT8 (pesos INT8 simétricos por canal de salida vía GPTQ; activaciones INT8 dinámicas por token); componentes en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (etiqueta adicional research-only) |
| Formato de pesos | safetensors, librería vLLM, formato compressed-tensors int-quantized |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con enrutamiento top-8 sobre 256 expertos (según la referencia del autor a "top-8-of-256 MoE"), con capas de atención dispersa y capas Gated DeltaNet que combinan atención lineal con compuertas. Incluye proyecciones de residuo con compuertas (estilo Gemma, denotadas "hyper-connection"), una tabla de n-gramas PLE de 20.000 millones de parámetros, una torre de visión para entradas de imagen y un drafter MTP (multi-token prediction) para decodificación especulativa. El modelo base Qwen4-35B-A3B fue entrenado por Qwen; la variante LiberShift aplica una edición de rechazos (refusal editing) sobre el BF16 original, y esta ficha documenta únicamente la cuantización posterior.

La receta de cuantización combina dos etapas. Primero se aplica SmoothQuant plegado exactamente en los pesos BF16 antes de cuantizar, con una fuerza de migración elegida por sitio mediante la minimización del error relativo de salida INT8 sobre activaciones capturadas (64 ventanas de 2.048 tokens con texto web, código, multilingüe y un 12,5% de prompts con plantilla de chat). La reducción media del error proxy fue del 6,9% en la entrada de atención DeltaNet, 6,3% en atención dispersa, 13,9% en la entrada del MLP, 20,7% en el par up→down de expertos enrutados y 24,6% en el experto compartido. Después se aplica GPTQ W8A8 con llm-compressor en pipeline secuencial por capa, con 128 ventanas de 2.048 tokens disjuntas de las anteriores; las 30.970 escalas de peso resultantes son finitas y positivas. Se cuantizan las proyecciones gate/up/down de cada experto enrutado, el experto compartido, las proyecciones in_proj_qkv, in_proj_z y out_proj de DeltaNet y las proyecciones q/k/v/o de atención dispersa. Permanecen en BF16 el lm_head, embed_tokens, los routers, el indexador de atención dispersa, las proyecciones de residuo con compuertas, las compuertas in_proj_a/b de DeltaNet, la tabla PLE de 20.000 millones de parámetros, la torre de visión y el drafter MTP.

## Capacidades

- Generación de texto y razonamiento multi-turno con modo de pensamiento (etiquetas think) desactivable.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante torre de visión integrada.
- Generación de código y matemáticas, con capacidad de razonamiento paso a paso.
- Soporte de tool calling y function calling heredado del modelo base.
- Capacidades de agente y razonamiento multi-paso.
- Decodificación especulativa mediante drafter MTP para acelerar la generación.
- Capacidades multilingües: no confirmadas en la información disponible.
- Modo sin rechazos (uncensored): el modelo intentará cumplir solicitudes que el base rechaza, sin moderación de contenido.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo sirve para estudiar el comportamiento de un modelo con los rechazos eliminados, comparando sus respuestas con las del base alineado y midiendo tasas de cumplimiento en conjuntos de prompts dañinos.
- Evaluación de técnicas de cuantización en MoE: al documentar la receta SmoothQuant + GPTQ con métricas de divergencia KL y perplejidad, es útil como referencia para reproducir y comparar estrategias de cuantización W8A8 en arquitecturas con expertos enrutados.
- Despliegue en GPUs Ampere: permite servir un MoE de 35.000 millones de parámetros en hardware SM 8.0 (A100, A10, RTX 30xx) donde FP8 no está disponible, con pesos INT8 y activaciones INT8 dinámicas.
- Procesamiento de documentos con imagen y texto: la torre de visión y el contexto multimodal permiten extraer información de capturas, formularios o figuras combinadas con instrucciones textuales.
- Generación de código asistida en pipelines internos: el soporte de tool calling y el drafter MTP permiten integrarlo en flujos de autocompletado o revisión de código con latencia reducida por decodificación especulativa.
- Análisis de texto a gran escala con vLLM: la cuantización INT8 reduce el peso de los pesos en memoria (el repo ocupa 81,8 GB, de los cuales 41 GB son la tabla PLE en BF16 que los motores mantienen en memoria host), lo que facilita el despliegue en clústeres con memoria limitada.
- Estudio de fidelidad numérica: las métricas de divergencia KL publicadas (0,064 de media solo por cuantización, 0,096 extremo a extremo) permiten usar el modelo como caso de estudio de cuánto degrada una cuantización W8A8 en un MoE disperso.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL solo cuantizacion: KL(LiberShift BF16 ‖ este) | media 0,064; mediana 0,023; p99 0,704; acuerdo top-1 89,5% |
| KL solo plegado SmoothQuant (antes de GPTQ) | media 0,034; mediana 0,011; p99 0,379; acuerdo top-1 92,1% |
| KL extremo a extremo: KL(fuente original ‖ este) | media 0,096; mediana 0,036; p99 1,056; acuerdo top-1 87,2% |
| KL de referencia: KL(fuente original ‖ LiberShift BF16) | media 0,077; mediana 0,028; p99 0,843; acuerdo top-1 88,8% |
| Perplejidad WikiText-2 en vLLM (INT8 pesos y activaciones, KV FP8) | 7,757 |
| Perplejidad LiberShift BF16 | 7,757 |
| Perplejidad fuente original | 7,760 |
| Real Refusal Index (este build) | 13/100 y 32/300 retenidos |
| Real Refusal Index (LiberShift BF16) | 10/100 y 30/300 retenidos |
| Primer token en 100 prompts inocuos (harmless_alpaca) | solo cuantización: media 0,157 s (mediana 0,067, max 1,10); extremo a extremo: media 0,348 s (mediana 0,134, max 2,02) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de capacidad en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 81,8 GB, pero 41 GB corresponden a la tabla PLE en BF16 que los motores de servicio mantienen en memoria host; los pesos cuantizados INT8 del resto ocupan aproximadamente 40 GB. La VRAM necesaria depende del motor y del offload de la tabla PLE.
- GPUs recomendadas: clase Ampere (SM 8.0) como A100 80 GB, A10 24 GB (con offload), o GPUs de mayor memoria para evitar offload; el objetivo declarado es servir en hardware sin FP8 nativo.
- Cabe en GPU de consumo: no de forma holgada; una RTX 4090 de 24 GB requeriría offload de la tabla PLE y posiblemente de parte de los pesos, con impacto en latencia.
- Opciones de despliegue: vLLM es la librería declarada y el formato compressed-tensors int-quantized está pensado para ese motor; no se documentan otras opciones (llama.cpp, Ollama, TGI) en la información disponible.
- Latencia: primer token en 100 prompts inocuos con plantilla de chat y pensamiento desactivado: 0,157 s de media solo por cuantización y 0,348 s extremo a extremo (mediana 0,134 s). No se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (LiberShift W8A8 INT8) | 35.516.301.168 | no disponible | safetensors INT8 compressed-tensors | Apache 2.0 + research-only | Sin rechazos; perplejidad 7,757 |
| Qwen4-35B-A3B-LiberShift (BF16) | 35.516.301.168 | no disponible | safetensors BF16 | Apache 2.0 | Fuente directa; perplejidad 7,757; Real Refusal Index 10/100 |
| Qwen/Qwen4-35B-A3B (original) | 35.516.301.168 | no disponible | safetensors BF16 | Apache 2.0 | Modelo base alineado; perplejidad 7,760 |

No se dispone de datos de benchmarks de capacidad ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El alineamiento de seguridad ha sido eliminado deliberadamente: el modelo intentará cumplir solicitudes dañinas, peligrosas, ilegales o poco éticas sin moderación de contenido. No debe desplegarse en producción sin filtros externos.
- Riesgo elevado de alucinación y de respuestas dañinas; la cuantización no corrige el comportamiento del modelo fuente y puede alterar ligeramente las decisiones de enrutamiento del MoE.
- La etiqueta research-only convive con la licencia Apache 2.0, lo que genera ambigüedad sobre el uso comercial; conviene revisar la licencia del modelo base y de los pesos originales antes de cualquier uso comercial.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe.
- Longitud de contexto no disponible en la información proporcionada.
- El plegado SmoothQuant re-redondea 563 tensores en BF16; en un MoE top-8 de 256 expertos, ese redondeo ya cambia algunas decisiones de enrutamiento, por lo que parte de la divergencia KL medida es un suelo de redondeo y no error INT8 puro.
- El rendimiento depende del motor: el formato compressed-tensors está orientado a vLLM; otros motores pueden no soportar el esquema W8A8 con activaciones dinámicas por token.
- La tabla PLE de 20.000 millones de parámetros permanece en BF16 y requiere memoria host adicional en el servidor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akumaburn/Qwen4-35B-A3B-LiberShift-SmoothQuant-W8A8-INT8
- Modelo base (LiberShift BF16): https://huggingface.co/akumaburn/Qwen4-35B-A3B-LiberShift
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Infografía del autor: https://huggingface.co/akumaburn/Qwen4-35B-A3B-LiberShift-SmoothQuant-W8A8-INT8/resolve/main/infographic.png
- Commit del drafter MTP en el modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/e45bb95
