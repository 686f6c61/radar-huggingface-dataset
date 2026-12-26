# AtomicChat/Qwen3.8-27B-GGUF

## Resumen

AtomicChat/Qwen3.8-27B-GGUF es una coleccion de cuantizaciones GGUF del modelo Qwen/Qwen3.8-27B, generada por AtomicChat con matrices de importancia (imatrix) propias y un esquema de asignacion de tipos de cuantizacion por tensor que el autor denomina Atomic Dynamic. El modelo base es un transformer multimodal de 27.320.697.856 parametros (27,3 mil millones) desarrollado por Qwen, capaz de procesar texto e imagenes (pipeline `image-text-to-text`), con un cabezal de prediccion multi-token (MTP) incluido en todos los archivos para decodificacion especulativa.

La relevancia practica de este repositorio es que permite ejecutar un modelo de 27B en GPUs de consumo y estaciones de trabajo mediante llama.cpp, con 16 niveles de cuantizacion documentados y medidos (KL divergence y top-1 frente a los pesos originales) en un rango que va de 9,0 GB (`AD-IQ2_XXS`) a 28,9 GB (`Q8_0`). El repositorio ocupa 253,3 GB en total y acumula 79.559 descargas y 181 likes en el Hub.

El paquete incluye tambien el proyector de vision (`mmproj-Qwen3.8-27B-F16.gguf` y `mmproj-Qwen3.8-27B-BF16.gguf`), necesario para las capacidades de lectura de imagenes y video, y el autor publica las metricas brutas y el corpus de calibracion para que cualquiera pueda reproducir las mediciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), con cabezal de prediccion multi-token (MTP) |
| Parametros totales | 27.320.697.856 (27,3B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible explicitamente; la model card documenta configuraciones de ejecucion de 8k, 16k, 24k y 32k tokens, con "full context" en tarjetas de 48 GB o superiores |
| Tipos de cuantizacion | 16 variantes: Q8_0, AD-Q6_K, AD-Q6_K-Q5_K, AD-Q5_K_M, AD-Q5_K_M-Q4_K_M, AD-Q4_K_M, AD-IQ4_XS, AD-IQ4_XS-IQ3_S, AD-IQ3_S, AD-IQ3_S-IQ3_XXS, AD-IQ3_XXS, AD-IQ2_S, AD-IQ2_S-IQ2_XS, AD-IQ2_XS, AD-IQ2_XXS, AD-IQ1_M |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (para llama.cpp) |
| Modelo base | Qwen/Qwen3.8-27B |
| Metodo de cuantizacion | imatrix + esquema Atomic Dynamic (`AD-<ffn_down>-<ffn_up>`) |
| Cache de atencion | 256 KB por token (2 GB a 8k, 8 GB a 32k) |
| Modo thinking | Si (segun la model card, con etiquetas think en el formato de prompt) |
| Vision | Si, mediante proyector `mmproj-Qwen3.8-27B-F16.gguf` o `BF16` |

## Arquitectura y entrenamiento

De la informacion disponible se desprende que el modelo es un transformer multimodal del que solo consta su identificador (Qwen3.8-27B) y el tag de pipeline `image-text-to-text`. La model card confirma que incorpora un cabezal de prediccion multi-token integrado en cada archivo GGUF, activable mediante el parametro `--spec-type draft-mtp` de `llama-cli`, lo que permite decodificacion especulativa sin descargar un modelo borrador aparte. El modelo base Qwen3.8-27B lo desarrolla el equipo de Qwen (Alibaba); el numero de tokens de entrenamiento, la composicion del dataset, la presencia de fases de RLHF o DPO y cualquier otra innovacion arquitectonica no estan documentados en la informacion proporcionada.

El trabajo de AtomicChat se concentra en la cuantizacion: recalibran una matriz de importancia con su propio corpus de calibracion (`AtomicChat/calib-corpora`) y aplican un esquema de cuantizacion mixta donde las dos mayores agrupaciones de tensores, `ffn_down` y `ffn_up`, reciben tipos distintos en las variantes de nombre compuesto (por ejemplo, `AD-Q5_K_M-Q4_K_M`). Las metricas por archivo se obtienen comparando las predicciones de cada cuantizacion con los pesos originales sobre el mismo texto reservado, y se reportan como KL divergence y porcentaje de aciertos top-1.

## Capacidades

- Generacion de texto conversacional y de proposito general en un modelo de 27,3B parametros.
- Razonamiento con modo thinking activable, mediante etiquetas think insertadas al inicio de la respuesta en el formato de chat.
- Comprension de imagenes y video: el pipeline declarado es `image-text-to-text`, y la model card documenta el uso de `llama-mtmd-cli` con proyector `mmproj` y `--image-min-tokens 1024`.
- Decodificacion especulativa nativa mediante el cabezal MTP incluido en todos los archivos GGUF (`--spec-type draft-mtp`).
- Integracion con el stack llama.cpp: `llama-server`, `llama-cli` y `llama-mtmd-cli`.
- Endpoints compatibles con API (`endpoints_compatible` en los tags del Hub).
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- **Asistente conversacional local en estacion de trabajo**: con `AD-Q5_K_M-Q4_K_M` (18,6 GB) en una GPU de 24 GB y unos 16k tokens de contexto, el modelo puede mantener hilos multi-turno largos sin salir de la maquina, lo que resulta adecuado para entornos con requisitos de privacidad y sin coste por token.
- **Analisis de documentos con imagenes**: combinando un quant `AD-IQ4_XS` (16,5 GB) con `mmproj-Qwen3.8-27B-F16.gguf` en `llama-mtmd-cli`, se pueden describir capturas, diagramas o fotografias dentro de un flujo de trabajo tecnico. El parametro `--image-min-tokens 1024` fija un suelo de resolucion para el analisis visual.
- **Generacion de codigo en IDE o CI**: con 27,3B parametros y decodificacion especulativa MTP, un servidor `llama-server` local puede servir sugerencias de codigo o revisiones de parches a un equipo pequeno sin depender de API externas; la decodificacion MTP reduce el coste por token generado.
- **Atencion al cliente multimodal**: el modelo puede recibir capturas de errores o imagenes de producto junto con texto en una conversacion, y con 8k-16k tokens de ventana gestionar hilos de soporte con historial, aunque la cache de atencion limita el contexto a 2 GB (8k) u 8 GB (16k).
- **Pipelines de extraccion de informacion sobre PDF escaneados o fotos**: procesando la imagen con el proyector `mmproj` y un prompt estructurado, el modelo puede devolver campos de formularios o descripciones de entidades visuales; el coste de vision es manejable en GPUs de 24 GB con quantizaciones Q4/IQ4.
- **Despliegue en portatiles o equipos con 12-16 GB de VRAM**: con `AD-IQ2_S` (11,1 GB) o `AD-IQ3_S` (13,8 GB) el modelo se puede usar en tarjetas de gama de consumo, aceptando algo mas de deriva (KL 0,098 y 0,032 respectivamente segun las metricas del autor) a cambio de ejecucion local.
- **Investigacion sobre cuantizacion**: el repositorio publica los logs brutos de KL y top-1 por archivo, lo que lo convierte en un caso de estudio util para comparar esquemas de cuantizacion mixta (`AD-`) frente a cuantizaciones clasicas.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks academicos (MMLU, HumanEval, GSM8K y similares). Lo que si documenta son metricas de fidelidad de cuantizacion frente a los pesos originales y mediciones de velocidad.

Fidelidad de cuantizacion (frente a los pesos originales de Qwen3.8-27B, sobre texto reservado):

| Archivo | Tamano | KL divergence | Top-1 |
|---|---:|---:|---:|
| `Q8_0` | 28,9 GB | 0,00064 | 98,92% |
| `AD-Q6_K` | 25,0 GB | 0,00107 | 98,67% |
| `AD-Q6_K-Q5_K` | 23,1 GB | 0,00252 | 97,94% |
| `AD-Q5_K_M` | 20,2 GB | 0,00419 | 97,34% |
| `AD-Q5_K_M-Q4_K_M` | 18,6 GB | 0,00730 | 96,43% |
| `AD-Q4_K_M` | 17,1 GB | 0,01126 | 95,59% |
| `AD-IQ4_XS` | 16,5 GB | 0,01248 | 95,39% |
| `AD-IQ4_XS-IQ3_S` | 14,4 GB | 0,02660 | 93,15% |
| `AD-IQ3_S` | 13,8 GB | 0,03247 | 92,41% |
| `AD-IQ3_S-IQ3_XXS` | 13,0 GB | 0,04337 | 91,33% |
| `AD-IQ3_XXS` | 12,1 GB | 0,06972 | 89,13% |
| `AD-IQ2_S` | 11,1 GB | 0,09832 | 87,18% |
| `AD-IQ2_S-IQ2_XS` | 10,2 GB | 0,13807 | 84,77% |
| `AD-IQ2_XS` | 9,9 GB | 0,16170 | 83,48% |
| `AD-IQ2_XXS` | 9,0 GB | 0,25663 | 79,44% |
| `AD-IQ1_M` | 8,5 GB | 0,34212 | 76,34% |

Velocidad medida por el autor en 2x RTX 5090 con `AD-Q4_K_M` y descarga completa en GPU:

| Contexto | Prompt | Generacion |
|---|---:|---:|
| 8k | 363 t/s | 77 t/s |
| 32k | 5244 t/s | 72 t/s |

## Requisitos de hardware

- **Cache de atencion**: 256 KB por token, es decir, 2 GB a 8k de contexto y 8 GB a 32k; hay que sumarla al peso del archivo GGUF al planificar VRAM.
- **GPU de 12 GB**: `AD-IQ2_S` (11,1 GB) solo con contexto corto o descargando algunas capas a CPU.
- **GPU de 16 GB**: `AD-IQ3_S` (13,8 GB), con alrededor de 8k de contexto.
- **GPU de 24 GB**: `AD-Q5_K_M-Q4_K_M` (18,6 GB), con alrededor de 16k de contexto.
- **GPU de 32 GB**: `AD-Q6_K` (25,0 GB), con alrededor de 24k de contexto.
- **GPU de 48 GB o mas (A6000, A100 80 GB, H100)**: `Q8_0` (28,9 GB) con contexto completo.
- **Opciones de despliegue**: llama.cpp (`llama-server`, `llama-cli`, `llama-mtmd-cli`), Atomic Chat como front-end de escritorio, y soporte de endpoints compatibles con API. No se menciona soporte directo en vLLM, TGI u Ollama en la informacion disponible.
- **Throughput de referencia**: 72-77 tokens/s de generacion en 2x RTX 5090 con `AD-Q4_K_M` y `-ngl 99`; el prompt de 32k se procesa a 5244 t/s frente a 363 t/s en 8k segun las cifras del autor.

## Comparativa con modelos similares

No se han publicado en la informacion disponible datos comparativos frente a otros modelos de la misma categoria. Los unicos puntos de referencia que ofrece el autor son las cuantizaciones de terceros del mismo Qwen3.8-27B, citadas en la model card como "the best file available at each size from anyone but us" y representadas en un grafico sin datos numericos extraidos. No se dispone de alternativas como Mistral o Llama de tamano comparable en esta informacion.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| AtomicChat/Qwen3.8-27B-GGUF | 27,3B | no disponible (configs de 8k-32k) | no disponible | GGUF |
| Qwen/Qwen3.8-27B (base) | 27,3B | no disponible | no disponible | no disponible |
| Alternativas de terceros del mismo modelo | 27,3B | no disponible | no disponible | GGUF |

## Limitaciones y advertencias

- **Licencia no disponible**: ni la del repo de cuantizacion ni la del modelo base figuran en la informacion proporcionada; antes de usar en produccion comercial hay que verificar los terminos de Qwen/Qwen3.8-27B y de AtomicChat.
- **Deriva de cuantizacion**: los quants por debajo de 14 GB presentan KL divergence de 0,026 a 0,34 y top-1 entre 76% y 93%; el propio autor recomienda escoger el archivo mayor cuando se duda entre dos vecinos, especialmente por debajo de 14 GB.
- **Contexto real limitado por la cache**: aunque el modelo soporte ventanas superiores, la cache de atencion de 256 KB/token consume 8 GB a 32k, por lo que en GPUs de 24 GB el contexto practico ronda los 16k con quants Q5/K_M-Q4.
- **Idiomas no documentados**: no hay informacion sobre cobertura multilingue ni sobre calidad en castellano; el autor solo indica "conversational".
- **Vision dependiente de un archivo extra**: sin `mmproj-Qwen3.8-27B-F16.gguf` o `BF16` el modelo no procesa imagenes; hay que descargarlo aparte del quant.
- **Riesgo de alucinacion**: no se han publicado evaluaciones de veracidad en la informacion disponible.
- **Tool calling y agentes no documentados**: los tags no incluyen function calling ni soporte de agentes, asi que no debe asumirse sin validacion.
- **Formato de prompt especifico**: el modelo espera el formato de chat `<|im_start|>...<|im_end|>` con etiquetas think al inicio de la respuesta del asistente; usar otro formato degrada la calidad.
- **Metricas de velocidad en hardware de gama alta**: las cifras de 77 t/s corresponden a 2x RTX 5090 con descarga completa; en GPUs de 12-16 GB con descarga parcial a CPU el rendimiento sera muy inferior.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AtomicChat/Qwen3.8-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Corpus de calibracion: https://huggingface.co/datasets/AtomicChat/calib-corpora
- Metricas brutas de cuantizacion: https://huggingface.co/datasets/AtomicChat/Qwen3.8-27B-GGUF-metrics
- Guia de ejecucion local: https://atomic.chat/blog/guides/how-to-run-qwen-3-8-locally
- Aplicacion Atomic Chat: https://atomic.chat/
- Repositorio GitHub Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- Perfil en X: https://x.com/atomic_chat_hq
- API en AIMLAPI: https://aimlapi.com/models/qwen-3-8-27b
