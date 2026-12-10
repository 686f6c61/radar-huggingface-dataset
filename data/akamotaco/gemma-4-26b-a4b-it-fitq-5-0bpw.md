# akamotaco/gemma-4-26B-A4B-it-FITQ-5.0bpw

## Resumen

Gemma 4 26B-A4B-it-FITQ-5.0bpw es un checkpoint cuantizado a 5.0 bits por peso del modelo multimodal google/gemma-4-26B-A4B-it, publicado por el usuario akamotaco. Se trata de una arquitectura MoE multimodal (image-text-to-text) de 30 capas con 128 expertos enrutados, de los cuales 8 se activan por token, y una ventana de contexto nativa de 256K tokens. La cuantizacion emplea el formato FITQ (Fewest-Instruction Trellis Quantization, version 1.0), un esquema de trellis con asignacion mixta de anchos guiada por Hessiano.

El interes de esta ficha radica en que reduce el peso en disco hasta 17.440 GB (16.24 GiB), aproximadamente 9 GiB menos que una cuantizacion Q8_0 equivalente (~25 GiB), manteniendo una calidad cercana a la del modelo BF16 original. Segun la model card, la divergencia media (Forward KL A8) es de 0.5341 nats/tok, solo 1.16 veces el ruido de enrutamiento propio del profesor BF16 (0.4596 nats/tok), con un 94.22% de acuerdo Top-5.

Esta pensado para despliegue en sistemas de memoria unificada o GPU unica, ya que se construyo sin soporte de tensor parallelism (TP=1). No se dispone de informacion sobre benchmarks de tareas estandar (MMLU, HumanEval, GSM8K) en la informacion proporcionada; los unicos datos de rendimiento son metricas de fidelidad de cuantizacion y un benchmark de runtime en hardware AMD Strix Halo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), 30 capas, 128 expertos enrutados con 8 activos por token |
| Parametros totales | 26B (segun nombre del modelo base) |
| Parametros activos | A4B (aproximadamente 4B activos por token, segun nomenclatura del modelo base) |
| Longitud de contexto | 256K tokens nativos |
| Tipos de cuantizacion | FITQ 1.0 a 5.0 bpw; proyecciones densas en plain8 (8 bits); expertos enrutados en trellis mixto t3p5-t6; embeddings y torre de vision en int8row; vision tower en INT8 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | model.fitq (contenedor FITQ 1.0, unico archivo de 17.440 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de 30 capas con 128 expertos enrutados y 8 activos por token, disenado para tareas image-text-to-text con 256K tokens de contexto nativo. Incluye una torre de vision que en este checkpoint se mantiene en INT8. La cuantizacion se realizo con el conversor oficial `fitq` sobre los pesos BF16 del modelo original, en una NVIDIA RTX PRO 6000 Blackwell con 96 GB de VRAM.

El esquema FITQ 1.0 aplica asignacion mixta de anchos guiada por Hessiano: las 206 matrices densas (proyecciones de atencion q/k/v/o y MLP compartida en las 30 capas) se mantienen en 8 bits (plain8), los expertos enrutados usan anchos trellis mixtos (t3p5: 406 tensores, t4: 2.207, t5: 3.147, t6: 1.920), y embeddings y torre de vision usan int8row (192 tensores). La calibracion cubre 6 dominios (chat, code, math, multilingual, structured, tools) con 832 filas de 2.048 tokens, redondeo unilateral en expertos enrutados y LDLQ sobre el Hessiano de la cabeza de salida. El contenedor incluye 12.625 tensores verificados con `fitq verify`, 17.682.912 escalas FP16 finitas y 0 reejecuciones por truncamiento del codificador.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden a la model card original de google/gemma-4-26B-A4B-it, no incluida en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 256K tokens.
- Procesamiento multimodal image-text-to-text gracias a la torre de vision (mantenida en INT8 en este checkpoint).
- Razonamiento y matematicas: el dominio `math` muestra el mejor acuerdo con el profesor (Top-1 95.88%, KL 0.0951).
- Generacion de codigo: Top-1 85.85% en el dominio `code` de la evaluacion de fidelidad.
- Soporte de tool calling / function calling: el dominio `tools` alcanza Top-1 91.42% y KL 0.2829.
- Salidas estructuradas: dominio `structured` con Top-1 82.56%.
- Capacidades multilingues: dominio `multilingual` evaluado con Top-1 68.18%, el mas bajo de los seis dominios.
- Decodificacion especulativa mediante MTP (Multi-Token Prediction) con drafter Q8_0 opcional, que aproximadamente duplica el throughput de decodificacion.
- No se mencionan modos de razonamiento extendido ni capacidades de audio en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historial largo gracias a sus 256K tokens de contexto, manteniendo coherencia en sesiones extensas sin truncar el dialogo previo.
- Asistentes con acceso a herramientas: el alto acuerdo en el dominio `tools` (Top-1 91.42%) lo hace adecuado para agentes que invocan APIs mediante function calling en flujos multi-paso.
- Generacion de codigo en pipelines: el dominio `code` muestra Top-1 85.85% y una mejora de perplejidad del 12.31% frente al original, por lo que es util para autocompletado y generacion de parches en integracion continua.
- Analisis de documentos con imagenes: al conservar la torre de vision en INT8, puede procesar capturas, diagramas o formularios escaneados junto con texto en una misma peticion.
- Razonamiento matematico asistido: el dominio `math` presenta la mayor fidelidad (KL 0.0951, 0.51% de flips de alta confianza), adecuado para tutoria o resolucion paso a paso de problemas.
- Extraccion de datos estructurados: el dominio `structured` (Top-1 82.56%) permite convertir texto libre o imagenes en JSON u otros formatos tabulares con formato controlado.
- Despliegue en estaciones de trabajo con memoria unificada: con 26.20 GiB de VRAM dedicada a 262K de contexto y 45.2 tok/s en decodificacion autoregresiva (98.8 tok/s con MTP), es viable en equipos como AMD Ryzen AI Max+ 395 sin GPU discreta de datacenter.
- Prototipado e investigacion: al ser un unico archivo de 17.440 GB con licencia Apache 2.0, facilita la experimentacion local con modelos MoE multimodales de gran contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos publicados son metricas de fidelidad de cuantizacion frente al profesor BF16 y un benchmark de runtime.

Fidelidad de cuantizacion (A8, acumulacion FP32, 48 documentos, 33.087 tokens evaluados):

| Modo | Forward KL (media) | Ratio vs suelo BF16 | Top-1 | Top-5 | Flips HC (p>=0.90) | Delta PPL |
|---|---:|---:|---:|---:|---:|---:|
| Suelo profesor BF16 (bs=1 vs 16) | 0.4596 | 1.00x | 85.07% | no disponible | no disponible | -2.32% |
| FITQ 5.0 bpw A8 | 0.5341 | 1.16x | 81.04% | 94.22% | 2.85% | -2.72% |

Desglose por dominio (A8, FP32, 48 documentos):

| Dominio | Documentos | Tokens | KL media | Top-1 | Flips HC | Delta PPL |
|---|---:|---:|---:|---:|---:|---:|
| chat | 8 | 8.931 | 0.7923 | 72.93% | 5.46% | +1.24% |
| code | 8 | 5.513 | 0.4191 | 85.85% | 2.68% | -12.31% |
| math | 8 | 6.415 | 0.0951 | 95.88% | 0.51% | -1.30% |
| multilingual | 8 | 6.093 | 0.9172 | 68.18% | 7.84% | +0.45% |
| structured | 8 | 3.910 | 0.3725 | 82.56% | 0.89% | -1.74% |
| tools | 8 | 2.225 | 0.2829 | 91.42% | 0.78% | -7.44% |

Runtime en AMD Ryzen AI Max+ 395 (gfx1151, 96 GB de VRAM, Windows 11, contexto 262K):

| Configuracion | Carga | VRAM dedicada | Prefill (2.5K / 10.5K) | Decodificacion (corto / 2.5K / 10.5K) |
|---|---:|---:|---:|---:|
| FITQ 5.0 bpw (AR) | 12.3 s | 26.20 GiB | 3.159 / 3.071 tok/s | 45.2 / 43.3 / 42.4 tok/s |
| FITQ 5.0 bpw (+ MTP) | 10.8 s | 26.68 GiB | 3.145 / 3.041 tok/s | 98.8 / 86.2 / 78.1 tok/s (55-67% de aceptacion) |

## Requisitos de hardware

- VRAM estimada: 26.20 GiB dedicados con contexto de 262K en memoria unificada; los pesos de texto ocupan 15.681 GiB y el contenedor completo en disco son 16.24 GiB.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GB) fue la usada para la conversion; cualquier GPU con al menos 32 GB de VRAM puede alojar el modelo con contexto reducido. No se especifican requisitos para A100 o H100.
- Cabe en GPU de consumo: si, en GPUs con 24-32 GB o mas (por ejemplo RTX 4090 de 24 GB podria requerir reducir el contexto por debajo de 262K, aunque no se aportan datos de esa configuracion). El benchmark publicado se realizo en un APU con memoria unificada de 96 GB, no en una GPU discreta de consumo.
- Despliegue: el formato FITQ requiere el runtime `fitq`/`gufo` con la extension `gemma4-fitq-ext`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Tensor parallelism: TP=1 nativo (construido sin `--tp-safe`), pensado para GPU unica o memoria unificada; no soporta despliegue multi-GPU con TP.
- Latencia y throughput medidos: 45.2 tok/s en decodificacion corta sin MTP y 98.8 tok/s con MTP; prefill de 3.159 tok/s a 2.5K de contexto.

## Comparativa con modelos similares

La informacion proporcionada solo permite comparar con el propio modelo base BF16 y con una cuantizacion Q8_0 generica. No se dispone de datos de otros modelos comparables.

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Notas |
|---|---|---|---|---|---|
| gemma-4-26B-A4B-it (BF16) | 26B totales, ~4B activos | 256K | no disponible | apache-2.0 | Referencia de calidad; sin cuantizar |
| gemma-4-26B-A4B-it Q8_0 | 26B totales, ~4B activos | 256K | ~25 GiB | apache-2.0 | Menor throughput de decodificacion en memoria unificada segun el autor |
| gemma-4-26B-A4B-it-FITQ-5.0bpw | 26B totales, ~4B activos | 256K | 17.440 GB (16.24 GiB) | apache-2.0 | 1.16x el suelo de ruido BF16; TP=1 |

## Limitaciones y advertencias

- La evaluacion de fidelidad se limita a 48 documentos y 33.087 tokens; no sustituye a una evaluacion de tareas completa (MMLU, HumanEval, GSM8K) que no se ha publicado.
- El dominio `multilingual` es el mas degradado: Top-1 68.18%, KL 0.9172 y 7.84% de flips de alta confianza, por lo que el uso en idiomas distintos del ingles (u otros no especificados) conlleva mayor riesgo.
- El dominio `chat` tambien muestra degradacion apreciable (Top-1 72.93%, 5.46% de flips HC) y un aumento de perplejidad del 1.24%.
- La comparacion contra el profesor BF16 incluye el ruido de enrutamiento propio del MoE (suelo de 0.4596 nats/tok), de modo que parte de la divergencia observada no es atribuible a la cuantizacion.
- Riesgo de alucinacion: no se aportan evaluaciones de veracidad ni de tasas de alucinacion; debe asumirse el comportamiento del modelo base, no caracterizado en esta informacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: el checkpoint se distribuye como apache-2.0, pero es un derivado de google/gemma-4-26B-A4B-it; deben verificarse los terminos de la licencia Gemma del modelo base para uso comercial.
- TP=1 nativo: no soporta tensor parallelism, lo que limita el despliegue a GPU unica o sistemas de memoria unificada y descarta configuraciones multi-GPU convencionales.
- Dependencia de un runtime especifico (`fitq`/`gufo` con `gemma4-fitq-ext`); no hay soporte documentado en vLLM, llama.cpp, Ollama o TGI.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria independiente.
- El uso de MTP con drafter Q8_0 incrementa la VRAM dedicada (26.68 GiB frente a 26.20 GiB) y su tasa de aceptacion es del 55-67%, por lo que la ganancia de throughput no es uniforme.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akamotaco/gemma-4-26B-A4B-it-FITQ-5.0bpw
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
