# AtomicChat/Lumine2-GGUF

## Resumen

Lumine2-GGUF es la distribucion cuantizada del modelo multimodal Lumine2, desarrollado por LumineResearch y empaquetado en formato GGUF por AtomicChat para su ejecucion local con llama.cpp. Se trata de un modelo de 9.197 millones de parametros con pipeline image-text-to-text, es decir, acepta imagenes y texto como entrada y genera texto. El repositorio incluye pesos en varias cuantizaciones (Q4_K_M, Q5_K_M, Q6_K, Q8_0 y variantes AD) junto con un proyector multimodal separado (mmproj) que se comparte entre todas las versiones de texto.

La relevancia de esta ficha radica en que permite desplegar un modelo de vision-lenguaje de ~9B en hardware de consumo, con tamanos que van desde 5,83 GB en Q4_K_M hasta 9,79 GB en Q8_0, mas 0,92 GB del proyector. La licencia Apache 2.0 facilita el uso comercial sin restricciones adicionales, y la integracion con llama.cpp abre la puerta a despliegues en CPU, GPU y entornos embebidos mediante llama-server, llama-cli o interfaces compatibles con la API de endpoints.

El modelo base es LumineResearch/Lumine2, y esta version cuantizada mantiene la fidelidad respecto al original con metricas de divergencia KL publicadas por el autor de la cuantizacion, lo que permite elegir el equilibrio entre tamano y calidad de forma informada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 9.197.093.888 (~9,2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (las mediciones se hicieron con contexto de 4096 tokens) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0, AD-Q4_K_M, AD-Q5_K_M, AD-Q6_K |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Proyector multimodal | mmproj-Lumine2.gguf (0,92 GB, precision original) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Lumine2 en la documentacion proporcionada. Por el pipeline declarado (image-text-to-text) y la presencia de un proyector multimodal separado, se trata de un modelo de vision-lenguaje que combina un codificador de imagenes con un decodificador de lenguaje, siguiendo el patron habitual de esta familia de modelos. El numero de parametros (9,2B) corresponde a los pesos de texto; el codificador visual y el proyector se distribuyen aparte en el archivo mmproj.

La model card de esta version cuantizada no detalla el dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO. Tampoco se especifican innovaciones tecnicas como decodificacion especulativa o atencion lineal. Lo que si se documenta es el proceso de cuantizacion: AtomicChat genero los archivos con llama.cpp (commit 76500211950d) y publico metricas de fidelidad frente a una referencia BF16 sobre un corpus neutral reservado, con contexto de 4096 tokens, medidas en una NVIDIA A100-PCIE-40GB. Las cuantizaciones AD (adaptativas) ofrecen un mejor compromiso entre tamano y calidad que las estandar para el mismo nivel de bits por peso.

## Capacidades

- Generacion de texto conversacional: el modelo esta etiquetado como conversational y esta pensado para dialogos multi-turno.
- Comprension de imagenes: pipeline image-text-to-text, con soporte de entrada visual a traves del proyector mmproj.
- Razonamiento y respuesta a preguntas sobre contenido visual (descripcion de imagenes, VQA) segun el pipeline declarado.
- Integracion con llama.cpp: compatible con llama-cli, llama-server y cualquier cliente que consuma la API compatible con endpoints.
- Ejecucion local y offline: disenado para correr en hardware propio sin dependencia de servicios en la nube.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada (el campo de idiomas no esta relleno).
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente visual local en escritorio: integrar el modelo en una aplicacion de escritorio (por ejemplo, Atomic Chat) para que el usuario pueda arrastrar una imagen y hacer preguntas sobre ella sin enviar datos a la nube. El proyector mmproj de 0,92 GB y los pesos Q4_K_M de 5,83 GB caben en GPUs de consumo.
- Descripcion automatica de imagenes en lotes: procesar catalogos de productos o archivos fotograficos generando descripciones textuales, usando llama-server con el modelo Q5_K_M para equilibrar calidad y velocidad en una GPU de 12-16 GB.
- Moderacion de contenido visual: clasificar y describir imagenes enviadas por usuarios en una plataforma, ejecutando el modelo en local para cumplir requisitos de privacidad y residencia de datos.
- Accesibilidad: generar descripciones alternativas de imagenes para lectores de pantalla en tiempo real, con latencia baja gracias a la cuantizacion Q4_K_M y a la ejecucion en GPU.
- Prototipado de aplicaciones de vision-lenguaje: usar el modelo como banco de pruebas para pipelines RAG multimodales o agentes que combinen OCR y comprension visual, aprovechando la licencia Apache 2.0 para iterar sin restricciones.
- Despliegue en entornos con hardware limitado: ejecutar la variante Q4_K_M en CPU o en GPUs integradas mediante llama.cpp cuando no hay GPU dedicada, aceptando mayor latencia a cambio de portabilidad.
- Investigacion en cuantizacion: comparar las variantes estandar y AD usando las metricas KLD y Top-1 publicadas para estudiar el impacto de la cuantizacion en modelos multimodales de ~9B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente incluye metricas de fidelidad de la cuantizacion frente a la referencia BF16:

| Archivo | GB en disco | bpw | Mean KLD | p99 KLD | Top-1 (%) |
|---|---:|---:|---:|---:|---:|
| Q4_K_M | 5,83 | 5,06 | 0,118128 | 1,087037 | 86,041 |
| Q5_K_M | 6,67 | 5,79 | 0,032911 | 0,304727 | 92,470 |
| Q6_K | 7,56 | 6,57 | 0,012832 | 0,118439 | 95,247 |
| Q8_0 | 9,79 | 8,5028 | 0,003181 | 0,029499 | 97,614 |
| AD-Q4_K_M | 6,50 | 5,6443 | 0,052950 | 0,486112 | 90,513 |
| AD-Q5_K_M | 7,24 | 6,2917 | 0,017022 | 0,159579 | 94,541 |
| AD-Q6_K | 8,04 | 6,9797 | 0,008820 | 0,082859 | 96,088 |

Mediciones realizadas sobre corpus neutral reservado, contexto de 4096 tokens, referencia BF16, en NVIDIA A100-PCIE-40GB (compute capability 8.0, driver 570.195.03). Top-1 es la coincidencia de siguiente token con la referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: ~6 GB para Q4_K_M, ~7 GB para Q5_K_M, ~8 GB para Q6_K, ~10 GB para Q8_0, mas ~1 GB adicional para el proyector mmproj y el espacio de contexto.
- GPU recomendadas: NVIDIA A100 o H100 para despliegues de produccion con alto throughput; RTX 4090 (24 GB) para desarrollo y servicio de una sola instancia con contexto amplio; RTX 4080/4070 Ti (12-16 GB) para Q5_K_M o Q6_K con margen.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB o superiores con Q4_K_M o Q5_K_M; en GPUs de 8 GB solo con cuantizaciones mas agresivas no listadas o con offload parcial a CPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (importando el GGUF), y cualquier frontend compatible con la API de endpoints. La model card proporciona el comando `llama-cli -hf AtomicChat/Lumine2-GGUF --hf-file Lumine2-AD-Q4_K_M.gguf` y recomienda pasar `--mmproj mmproj-Lumine2.gguf` a llama-server para habilitar vision.
- Latencia y throughput estimados: no disponibles. Las mediciones publicadas se centran en fidelidad, no en velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Lumine2-GGUF (AtomicChat) | ~9,2B | no disponible | Apache 2.0 | GGUF | Multimodal, cuantizaciones AD disponibles |
| Modelos de vision-lenguaje de ~7-9B con soporte GGUF (p. ej. familia Qwen2-VL / LLaVA) | ~7-9B | variable segun modelo | variable | GGUF | Ecosistema llama.cpp maduro; comparacion directa no disponible |
| Modelos de texto de ~8-9B en GGUF | ~8-9B | variable | variable | GGUF | Solo texto; no compiten en tareas visuales |

No se dispone de datos de rendimiento del modelo base Lumine2 que permitan una comparacion cuantitativa con alternativas concretas. La comparativa anterior es orientativa por categoria y tamano; se recomienda consultar la model card del modelo base para obtener referencias adicionales.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos del modelo base; se desconoce su comportamiento en dominios sensibles.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en descripcion de imagenes con detalles finos o texto pequeno.
- Idiomas soportados no documentados: no se puede garantizar calidad fuera del idioma o idiomas de entrenamiento del modelo base.
- Longitud de contexto no especificada; las mediciones de cuantizacion usaron 4096 tokens, pero no se confirma que ese sea el limite real.
- La cuantizacion introduce degradacion: Q4_K_M tiene un Top-1 del 86 % frente a BF16, por lo que tareas que requieran alta fidelidad deberian usar Q6_K, Q8_0 o las variantes AD.
- El proyector mmproj debe descargarse aparte y pasarse explicitamente a llama-server; sin el, el modelo funciona solo con texto.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base LumineResearch/Lumine2 por si anade condiciones adicionales.
- No hay informacion sobre tool calling, agentes ni modo thinking; no asumir estas capacidades en produccion sin validacion previa.
- El repositorio ocupa 52,5 GB en total; descargar solo el archivo de cuantizacion necesario para ahorrar ancho de banda y disco.

## Enlaces

- Repositorio GGUF: https://huggingface.co/AtomicChat/Lumine2-GGUF
- Modelo base: https://huggingface.co/LumineResearch/Lumine2
- Commit del modelo base referenciado: https://huggingface.co/LumineResearch/Lumine2/tree/64536d015fde3c5b519b05b314ada4c64beb646f
- Metricas de cuantizacion: https://huggingface.co/datasets/AtomicChat/Lumine2-GGUF-metrics
- Commit de llama.cpp usado: https://github.com/ggml-org/llama.cpp/commit/76500211950d5337bc5750df4dd98e8584ed1384
- Aplicacion Atomic Chat: https://atomic.chat/
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
