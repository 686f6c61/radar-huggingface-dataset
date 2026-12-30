# Fenixfire221b/Muse-Glimmer-1.5-30B-Uncensored-Abliterated

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-Abliterated es una cuantizacion GGUF del modelo multimodal meta-models/Muse-Glimmer-1.5-30B de Meta, publicada por Fenixfire221b. Sobre los pesos originales se ha aplicado una edicion de la direccion de rechazo (abliteration) y se han generado multiples niveles de cuantizacion para ejecucion en llama.cpp, incluyendo variantes RCO y GSQ-RCO con tecnicas de optimizacion de recuperacion de calidad en bitrates muy bajos.

El modelo conserva la naturaleza image-text-to-text del original: acepta texto e imagenes (requiere un proyector de vision independiente en la cuantizacion GGUF) y responde en modo conversacional. Con 27.854.794.240 parametros en los pesos completos segun los metadatos del Hub, el repositorio ofrece desde Q8_0 (29.61 GB) hasta cuantizaciones de 2 bits por debajo de 8 GB, lo que permite ejecutarlo en hardware de consumo.

Su relevancia radica en que elimina las direcciones de rechazo del modelo base mediante un LoRA de 8.62 MB que puede aplicarse a un GGUF estandar, y en que publica mediciones de acuerdo top-1 y KL frente al BF16 original. La licencia indicada en el repositorio es Apache 2.0, si bien no consta en la informacion disponible una verificacion de que el modelo base permita redistribuciones derivadas en esos terminos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text basado en transformer, segun el pipeline del Hub) |
| Parametros totales | 27.854.794.240 (pesos completos en metadatos del Hub); denominacion comercial 30B |
| Parametros activos | no aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ3_S_RCO, IQ2_XXS_RL, IQ2_XXS_RM, IQ2_XXS_S (GSQ-RCO), IQ2_XXS_RXS (RCO) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 (segun el repositorio y la model card) |
| Formato de pesos | GGUF (llama.cpp), LoRA GGUF de 8.62 MB, proyectores de vision BF16 y F16 |

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura interna del modelo base (tipo de transformer, atencion, capas o composicion de datos de entrenamiento). Los metadatos del Hub lo clasifican como image-text-to-text y el repositorio como modelo conversacional, lo que implica un encoder visual acoplado a un modelo de lenguaje mediante un proyector multimodal. En esta publicacion el proyector se distribuye por separado (3.85 GB en BF16 o F16) y debe cargarse con llama.cpp para habilitar la entrada de imagenes.

El proceso de derivacion consiste en una edicion de la direccion de rechazo (abliteration) aplicada sobre el modelo base meta-models/Muse-Glimmer-1.5-30B, materializada en un LoRA de 8.62 MB que se integra en los GGUF publicados. Las cuantizaciones se generaron con imatrix y, en los niveles inferiores, con variantes RCO y GSQ-RCO (LoRA 1.1 incorporado) que ajustan los pesos para reducir la perdida de calidad en 2 bits. Las metricas de acuerdo top-1 se calcularon frente al BF16 original sobre 16 fragmentos de 2.048 tokens; las cifras de velocidad proceden de llama-bench en una H100 de 80 GB y, segun la model card, no se han vuelto a ejecutar.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes junto con texto (image-text-to-text) mediante el proyector de vision incluido en el repositorio.
- Respuestas sin las direcciones de rechazo del modelo base (comportamiento "uncensored"), lo que amplia el rango de entradas que el modelo procesa sin negarse.
- Ejecucion local en llama.cpp y compatibilidad con endpoints (tag endpoints_compatible en el Hub).
- Generacion acelerada mediante cuantizacion: hasta 119.8 tok/s en Q2_K y 91.9 tok/s en Q4_K_M segun llama-bench en H100.
- Soporte de tool calling y agentes: no disponible en la informacion publicada.
- Capacidades multilingues especificas: no disponibles.
- Modos especiales (thinking, audio, razonamiento explicito): no disponibles.

## Casos de uso

- Analisis de documentos con imagenes en local: cargando el GGUF Q4_K_M junto al proyector BF16 en llama.cpp, se pueden pasar capturas, diagramas o paginas escaneadas y obtener respuestas conversacionales sin enviar datos a la nube, algo adecuado para equipos con requisitos de privacidad.
- Investigacion sobre alineacion y seguridad: las variantes abliterated permiten estudiar el efecto de la edicion de la direccion de rechazo comparando respuestas del modelo derivado frente al base BF16, usando las metricas de acuerdo top-1 y KL ya publicadas.
- Evaluacion de cuantizaciones extremas: el repositorio incluye 18 variantes con metricas de top-1 y KL por cuantizacion, lo que permite estudiar el compromiso entre tamano y fidelidad para modelos multimodales de casi 28.000 millones de parametros en tarjetas de 8-12 GB.
- Prototipos de asistente visual en hardware de consumo: los niveles IQ2_XXS (7.96 GB) y GSQ-RCO IQ2_XXS_S (7.95 GB) permiten desplegar el modelo en una GPU de 12 GB, aunque con perdida de acuerdo top-1 del 20-24 % frente al BF16.
- Generacion de codigo y texto en entornos sin servicios gestionados: la model card incluye metricas especificas de "Code top-1" y "Code KL" para los niveles RCO, lo que indica uso habitual en tareas de codigo; un Q5_K_M o IQ4_XS mantiene el 95.2 % y 93.9 % de acuerdo top-1.
- Aplicacion del LoRA a un GGUF propio: el LoRA de 8.62 MB permite incorporar la edicion de abliteration a cualquier GGUF estandar del modelo base sin descargar las variantes preconsolidadas, util cuando ya se dispone de un fichero Q4_K_M o Q8_0 propio.
- Fine-tuning adicional o evaluacion academica: al estar disponible el LoRA y no haberse indicado restricciones de modificacion, sirve como punto de partida para estudiar el efecto del abliteration combinado con fine-tuning posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay cifras de MMLU, HumanEval ni GSM8K). Si se publican metricas comparativas que comparan cada cuantizacion contra el modelo BF16 original, no constituyen rendimiento absoluto sino fidelidad de cuantizacion.

| Fichero (Q4_K_M y superiores) | Tamano | Acuerdo top-1 vs BF16 | tok/s (llama-bench, H100 80 GB) |
|---|---:|---:|---:|
| Q8_0 | 29.61 GB | 95.7 % | 73.6 |
| Q6_K | 22.87 GB | 95.7 % | 78.2 |
| Q5_K_M | 19.81 GB | 95.2 % | 80.6 |
| Q4_K_M | 16.94 GB | 94.0 % | 91.9 |
| IQ4_XS | 15.22 GB | 93.9 % | 110.1 |
| Q3_K_M | 13.68 GB | 90.3 % | 98.9 |
| IQ3_S | 12.52 GB | 91.6 % | 80.1 |
| IQ3_XXS | 11.14 GB | 89.1 % | 88.8 |
| Q2_K | 10.69 GB | 86.0 % | 119.8 |
| IQ2_M | 9.85 GB | 85.6 % | 89.6 |
| IQ2_S | 9.13 GB | 82.6 % | 91.3 |
| IQ2_XS | 8.71 GB | 80.6 % | 94.4 |
| IQ2_XXS | 7.96 GB | 75.6 % | 102.4 |

| Fichero (variantes RCO / GSQ-RCO, LoRA 1.1 integrado) | Tamano | Top-1 texto | Texto KL | Top-1 codigo | Codigo KL |
|---|---:|---:|---:|---:|---:|
| RCO IQ2_XXS_RXS | 7.46 GB | 76.882 % | 0.463859 | 79.399 % | 0.433517 |
| GSQ-RCO IQ2_XXS_S | 7.95 GB | 80.663 % | 0.330077 | 81.953 % | 0.326984 |
| RCO IQ2_XXS_RM | 8.70 GB | 84.806 % | 0.197388 | 85.264 % | 0.220786 |
| RCO IQ3_S_RCO | 10.65 GB | 90.0 % (top-1 general) | no disponible | no disponible | no disponible |
| RCO IQ2_XXS_RL | 9.80 GB | 88.5 % (top-1 general) | no disponible | no disponible | no disponible |

Nota: los valores de velocidad y el acuerdo top-1 general se toman tal cual de la model card; el autor indica que no se han re-ejecutado. Las mediciones de texto y codigo de las variantes RCO corresponden a mediciones realizadas en A100 segun el fichero gsq-results.json.

## Requisitos de hardware

- VRAM para inferencia (texto): con Q4_K_M (16.94 GB) se recomienda una GPU de 24 GB (RTX 4090, L40S, A10G) para margen de contexto; Q8_0 (29.61 GB) requiere 32-48 GB (A6000, L40, A40, A100 40 GB ajustado) o un H100 80 GB para ejecucion holgada.
- VRAM con vision: anadir 3.85 GB del proyector BF16 (o F16) al presupuesto de la cuantizacion; la model card sugiere usar BF16 en CUDA y F16 con --no-mmproj-offload en CPU.
- Opciones en GPU de consumo: IQ4_XS (15.22 GB) y Q4_K_M caben en RTX 4090 24 GB, RTX 3090 24 GB o 4060 Ti 16 GB (con cuidado en el margen de contexto). IQ3_S (12.52 GB), IQ3_XXS (11.14 GB) y Q2_K (10.69 GB) caben en 12-16 GB. IQ2_XXS (7.96 GB) y GSQ-RCO IQ2_XXS_S (7.95 GB) caben en GPU de 8-12 GB.
- Niveles minimos (IQ2_XS 8.71 GB, IQ2_XXS 7.96 GB, RCO IQ2_XXS_RXS 7.46 GB) implican perdidas de acuerdo top-1 entre el 11 % y el 24 % frente al BF16.
- Despliegue: llama.cpp (libreria indicada); el repositorio esta marcado como endpoints_compatible, por lo que puede servirse con envoltorios compatibles con la API de OpenAI. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Throughput medido: llama-bench en una H100 80 GB, con picos de 119.8 tok/s (Q2_K) y 110.1 tok/s (IQ4_XS), y 73.6-98.9 tok/s en el resto de niveles.
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (base) | ~27.9B | no disponible | BF16 (hub) | no disponible | Modelo multimodal original de Meta; fuente del derivado |
| Muse-Glimmer-1.5-30B-Uncensored-Abliterated | ~27.9B | no disponible | GGUF (18 variantes) | apache-2.0 | Abliterated, con LoRA y proyector de vision |
| Otras alternativas abliterated de 30B | no disponible | no disponible | no disponible | no disponible | No aparecen en la informacion proporcionada |

No se han identificado en la informacion disponible otros modelos comparables de la misma categoria (title 30B multimodal abliterated en GGUF) con datos verificables. Las alternativas de modelos de 30B sin vision o con otro autor no pueden compararse sin datos publicados en esta ficha.

## Limitaciones y advertencias

- La edicion de abliteration puede degradar el razonamiento y la coherencia global; el propio autor la describe como "primera build experimental".
- Riesgo de alucinacion similar o superior al del modelo base al eliminar las direcciones de rechazo; no se proporcionan datos de evaluacion factual.
- Las cuantizaciones de 2 bits (especialmente IQ2_XXS, IQ2_XS, IQ2_S) pierden entre el 17 % y el 24 % de acuerdo top-1 frente al BF16, con KL de hasta 0.46 en texto.
- La model card indica que los parametros de rendimiento se tomaron de la build y no se han re-ejecutado; deben tratarse como orientativos.
- No se especifica en la informacion disponible la arquitectura, el contexto, el soporte de idiomas ni la composicion de los datos de entrenamiento del modelo base.
- El ejemplo de la model card promociona un servicio de API de terceros; no hay aval independiente ni evaluacion de seguridad, y su uso no debe confundirse con una recomendacion de despliegue.
- La licencia declarada es Apache 2.0, pero la informacion no aclara si el modelo base de Meta autoriza la redistribucion derivada bajo esos terminos ni si aplican condiciones adicionales de uso; comprobar antes de uso comercial.
- Los archivos abliterated pueden generar contenido sensible; el despliegue en produccion requiere filtros de salida y politicas propias.
- El repositorio es reciente (creado el 30 de diciembre de 2026) y no tiene descargas ni likes, por lo que no existe validacion comunitaria de las cifras.
- El tamano total del repositorio (240.4 GB) implica descargas muy grandes si se quieren comparar varias cuantizaciones; descargar un solo fichero y verificar con los SHA-256.

## Enlaces

- Hugging Face: https://huggingface.co/Fenixfire221b/Muse-Glimmer-1.5-30B-Uncensored-Abliterated
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio alternativo indicado en la model card: https://huggingface.co/aimlapi/Muse-Glimmer-1.5-30B-Uncensored-Abliterated
- Checksums SHA-256: https://huggingface.co/aimlapi/Muse-Glimmer-1.5-30B-Uncensored-Abliterated/blob/main/SHA256SUMS
- Mediciones GSQ-RCO (A100): https://huggingface.co/aimlapi/Muse-Glimmer-1.5-30B-Uncensored-Abliterated/blob/main/gsq-results.json
- LoRA: https://huggingface.co/aimlapi/Muse-Glimmer-1.5-30B-Uncensored-Abliterated/resolve/main/Muse-Glimmer-1.5-30B-Uncensored-LoRA.gguf
- Proyector de vision BF16: https://huggingface.co/aimlapi/Muse-Glimmer-1.5-30B-Uncensored-Abliterated/resolve/main/mmproj-Muse-Glimmer-1.5-30B-Uncensored-BF16.gguf
- Proyector de vision F16: https://huggingface.co/aimlapi/Muse-Glimmer-1.5-30B-Uncensored-Abliterated/resolve/main/mmproj-Muse-Glimmer-1.5-30B-Uncensored-F16.gguf
- Q4_K_M: https://huggingface.co/aimlapi/Muse-Glimmer-1.5-30B-Uncensored-Abliterated/resolve/main/Muse-Glimmer-1.5-30B-Uncensored-Q4_K_M.gguf
- API de terceros mencionada en la model card: https://aimlapi.com/uncensored-ai (enlace promocional; no verificado de forma independiente)
