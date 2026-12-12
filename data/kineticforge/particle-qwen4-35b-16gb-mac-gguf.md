# kineticforge/Particle-Qwen4-35B-16GB-Mac-GGUF

## Resumen

Particle Qwen4 35B — 16GB Mac Edition es una cuantizacion GGUF experimental del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) desarrollado por el equipo Qwen de Alibaba. La publica el usuario kineticforge bajo el identificador kineticforge/Particle-Qwen4-35B-16GB-Mac-GGUF. El objetivo declarado es permitir ejecutar un modelo MoE de gran tamano en Macs con 16 GB de memoria unificada, algo inviable con las cuantizaciones convencionales de 4 bits o incluso de 1 bit estandar.

La innovacion principal es la sustitucion de la tabla de embeddings por capa (PLE, per-layer embedding) del modelo base por una version binaria Q1_0, manteniendo el cuerpo principal en el formato UD-IQ1_S de Unsloth. El resultado es un unico fichero GGUF de 12,63 GB que, segun el autor, ahorra 8,64 GB en disco frente al UD-IQ1_S original de 21,27 GB. Esta pensado para usarse con llama.cpp y Metal en Apple Silicon, y tambien se ha probado en LM Studio y en una RTX 5090.

El modelo base declara 56.376.690.560 parametros totales en safetensors, aunque el nombre comercial indica 35B y una variante A3B (probablemente 3B activos). La licencia es Apache 2.0. La relevancia actual radica en que demuestra que es posible servir un MoE de este tamano en hardware de consumo con memoria muy limitada, a costa de velocidad de procesamiento de contexto y de una calidad ligeramente inferior en algunas tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), transformer; cuantizacion GGUF con tabla PLE binaria Q1_0 |
| Parametros totales | 56.376.690.560 (segun safetensors del modelo base) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | 16.384 tokens probados; 65.536 configurable, ventana completa no testeada |
| Tipos de cuantizacion | IQ1_S para el cuerpo + Q1_0 binaria para la tabla PLE (un unico GGUF de 12,63 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), compatible con Metal y LM Studio |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura mixture-of-experts. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO. El autor de la cuantizacion no aporta informacion sobre el entrenamiento original; su contribucion se limita al proceso de cuantizacion.

La innovacion tecnica de esta build es concreta: se conserva el cuerpo del modelo en UD-IQ1_S de Unsloth y se reemplaza unicamente la tabla de embeddings por capa (PLE) por una version binaria Q1_0. Solo esa tabla de lookup es binaria. El runner estandar de llama.cpp ya puede leer ambas tablas de forma lazy, de modo que el ahorro de disco no se traduce directamente en ahorro de RAM. El autor indica que el modelo usa etiquetas think y admite el parametro reasoning_effort en la plantilla de chat. La build requiere llama.cpp b12977 o superior con soporte Metal.

## Capacidades

- Generacion de texto conversacional multi-turno con etiquetas think y modo de razonamiento configurable mediante reasoning_effort.
- Razonamiento y resolucion de preguntas tipo MMLU-Pro (38/50 en el subset probado por el autor).
- Generacion de codigo Python, evaluada con LiveCodeBench (27/50 en la prueba del autor).
- Recuperacion de informacion en documentos largos: el autor reporta respuestas con citas correctas en 39/50 casos sinteticos.
- Soporte de plantilla Jinja y chat template con preservacion de contexto de razonamiento (preserve_thinking).
- Compatibilidad con endpoints OpenAI a traves de llama-server (flag endpoints_compatible).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio y tool calling: no disponibles en la informacion proporcionada.

## Casos de uso

- Consulta de documentos largos en local: con -c 65536 y unos 53K tokens de entrada, el autor midio 224 segundos para la primera respuesta y 2,64 segundos para la siguiente reutilizando cache. Adecuado para buscar y citar pasajes en contratos, informes o manuales en un Mac de 16 GB.
- Asistente de codigo en Python para prototipado: la build obtiene 27/50 en LiveCodeBench, superior al UD-IQ1_S de Unsloth (24/50) en la misma prueba, lo que la hace util para autocompletar y explicar codigo en un portatil Apple Silicon.
- Chat local con razonamiento explicito: el modo reasoning_effort alto y las etiquetas think permiten obtener cadenas de razonamiento auditables en tareas de analisis, util en entornos donde no se puede enviar datos a la nube.
- Servidor de inferencia domestico con llama-server: el flag endpoints_compatible permite exponer una API compatible con OpenAI en 127.0.0.1:8080 para integrarla en scripts o interfaces propias.
- Procesamiento por lotes de preguntas cortas en GPU de consumo: en una RTX 5090 el autor midio 8,52 segundos por respuesta correcta en MMLU-Pro con 13.591 MiB de VRAM pico, viable para evaluaciones y clasificacion.
- Despliegue en LM Studio para pruebas de concepto: el autor verifico comparaciones de precios con valores correctos y 11,14 GiB de RSS pico, util para validar flujos antes de moverlos a produccion.
- Analisis de documentos con memoria limitada: al mantenerse por debajo de 11,4 GiB de RSS sin incremento de swap en el M4 de 16 GB, sirve para tareas de extraccion y resumen en equipos de gama de entrada.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card. Cada subset es una unica pasada, por lo que las diferencias no establecen ventaja de calidad segun el propio autor.

| Prueba (RTX 5090) | Particle 12,63 GB | Unsloth IQ1_S 21,27 GB |
|---|---:|---:|
| MMLU-Pro subset | 38/50 | 39/50 |
| LiveCodeBench Python | 27/50 | 24/50 |
| Respuestas con citas correctas (ledger sintetico) | 39/50 | 39/50 |

| Modelo | Total GB | Correctas /50 | Capped | Tokens generados | Segundos por correcta | VRAM pico MiB |
|---|---:|---:|---:|---:|---:|---:|
| Particle IQ1_S + Q1 | 12,63 | 38 | 2 | 61.208 | 8,52 | 13.591 |
| Unsloth UD-IQ1_S | 21,27 | 39 | 4 | 84.322 | 11,10 | 13.367 |
| Particle IQ2_M + Q1 | 17,97 | 36 | 0 | 23.035 | 3,62 | 18.344 |
| Unsloth UD-Q4_K_M | 35,18 | 40 | 0 | 31.800 | 4,43 | 26.251 |

Rendimiento en M4 Mac mini (16 GB, Metal):

| Prueba | Tokens de entrada | Primera respuesta | Respuesta completa | tok/s decodificacion | RSS pico |
|---|---:|---:|---:|---:|---:|
| Documento nuevo | 52.863 | 222,20 s | 223,94 s | 30,68 | 11,38 GiB |
| Mismo chat | 52.995 | 0,94 s | 2,64 s | 30,76 | 11,38 GiB |
| Prueba 16K, primera peticion | 10.245 | — | 40,85 s | — | 10,15 GiB |
| Prueba 16K, seguimiento | 10.377 | — | 2,20 s | — | 10,15 GiB |

Arranque del servidor: 6,89 a 7,17 segundos. Sin incremento de swap en ninguna prueba. No se han publicado resultados de benchmarks estandarizados (MMLU completo, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: unos 11,4 GiB de RSS pico en Mac de 16 GB; 13.591 MiB de VRAM pico en RTX 5090 con la build IQ1_S.
- GPU recomendadas: Apple Silicon M4 (16 GB unificados) probado; RTX 5090 probada. Otras GPU no documentadas.
- Cabe en GPU de consumo: si, en RTX 5090 (24 GB) y en Macs de 16 GB de memoria unificada. En GPU con menos de 16 GB no hay datos.
- Opciones de despliegue: llama.cpp b12977 con Metal (recomendado), LM Studio con motor Metal 2.86.1 (contexto 8K, un slot). Ollama 0.40.22 importa el fichero pero el autor reporta presion de memoria elevada y la prueba se detuvo antes de responder; no recomendado en 16 GB.
- Throughput: 30,68 tok/s de decodificacion en M4 para contexto de 53K; 8,52 s por respuesta correcta en RTX 5090 en MMLU-Pro.
- Latencia de procesamiento de contexto: 37,81 s para 10.245 tokens de entrada en M4; 222 s para 52.863 tokens. La cache reutiliza 52.964 tokens en la segunda peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Particle Qwen4 35B 16GB Mac (esta ficha) | 56,4B totales (MoE) | 16K probado / 64K configurable | Apache 2.0 | GGUF en HF | PLE binaria, 12,63 GB |
| Unsloth UD-IQ1_S (Qwen4-35B-A3B) | 56,4B totales (MoE) | no disponible | Apache 2.0 | GGUF en HF | 21,27 GB, sin PLE binaria |
| Particle IQ2_M + Q1 | 56,4B totales (MoE) | no disponible | Apache 2.0 | GGUF en HF | 17,97 GB, mejor latencia en GPU, peor MMLU-Pro |
| Unsloth UD-Q4_K_M | 56,4B totales (MoE) | no disponible | Apache 2.0 | GGUF en HF | 35,18 GB, 40/50 en MMLU-Pro, requiere mas VRAM |

## Limitaciones y advertencias

- Build experimental: el autor la recomienda solo si el espacio en disco es limitado y se puede mantener el servidor en marcha entre preguntas. Para codigo en Python sugiere IQ2 o Q4 si caben.
- Calidad: las diferencias frente a UD-IQ1_S (38 vs 39 en MMLU-Pro) no son estadisticamente concluyentes segun el propio autor, con una sola pasada por subset.
- Contexto: la ventana completa de 65.536 tokens no ha sido testeada; solo se probaron unos 53K tokens de entrada con un unico usuario.
- Rendimiento de contexto largo: procesar 52.863 tokens de entrada tarda 222 segundos en M4, lo que limita su uso interactivo con documentos nuevos.
- Formato de salida: en las pruebas con LM Studio el modelo anadio bloques Markdown pese a una instruccion de JSON estricto.
- Ollama en 16 GB: el autor reporta presion de memoria elevada y prueba abortada; usar llama.cpp o LM Studio.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; aplican los del modelo base Qwen4-35B-A3B.
- Idiomas: no se especifican los idiomas soportados.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base y la build deben verificarse por separado; la model card no detalla restricciones adicionales.
- El ahorro de disco (8,64 GB) no implica ahorro proporcional de RAM, ya que ambas tablas se leen de forma lazy.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kineticforge/Particle-Qwen4-35B-16GB-Mac-GGUF
- GGUF principal: https://huggingface.co/kineticforge/Particle-Qwen4-35B-16GB-Mac-GGUF/resolve/main/Particle-Qwen4-35B-A3B-BinaryPLE-IQ1_S.gguf
- Script de arranque: https://huggingface.co/kineticforge/Particle-Qwen4-35B-16GB-Mac-GGUF/raw/main/run-mac.sh
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion IQ2 alternativa: https://huggingface.co/kineticforge/Particle-Qwen4-35B-A3B-IQ2-Q1-PLE
- Cuerpo UD-IQ1_S de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/85a51187d937d87d799be9a10fa30732ee31432c/UD-IQ1_S
- Release de llama.cpp b12977: https://github.com/ggml-org/llama.cpp/releases/tag/b12977
- Documentacion de importacion en LM Studio: https://lmstudio.ai/docs/cli/local-models/import
