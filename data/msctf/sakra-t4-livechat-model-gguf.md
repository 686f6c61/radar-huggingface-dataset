# msctf/sakra-t4-livechat-model-GGUF

## Resumen

`sakra-t4-livechat-model-GGUF` es el paquete de cuantizaciones GGUF publicadas por Sakra Silicon (bajo el identificador de Hub `msctf`) del modelo `sakrasilicon/sakra-t4-livechat-model`, un modelo de 4.022 millones de parámetros derivado de `Qwen/Qwen3-4B-Instruct-2507`. Está especializado en atención al cliente en vivo (live chat) para mercados de Indonesia e inglés, con énfasis en generación de JSON estructurado para function calling nativo de Qwen3 y en respuestas ancladas al contexto (RAG) sin deriva respecto a los procedimientos internos.

El repositorio no contiene pesos en precisión completa: ofrece cuatro variantes GGUF calibradas con `imatrix` (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con `llama.cpp b13304` y pensadas para inferencia en CPU. La calibración se realizó sobre 12.288 tokens estratificados por dominio (soporte en indonesio, grounding de SOP, 78 esquemas JSON de function calling e identidad de marca), y las variantes por debajo de 4 bits se excluyeron deliberadamente para preservar la validez sintáctica de las llamadas a herramientas.

Su relevancia práctica es acotada pero clara: es una alternativa de despliegue ligero (2,50-4,28 GB en disco, 3-4,9 GB de RAM estimada) para pipelines de chat con tool calling en entornos sin GPU, con licencia Apache 2.0 y plantilla de chat embebida en cada binario `.gguf`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B-Instruct-2507); detalles internos no disponibles |
| Parametros totales | 4.022.468.096 (4,02 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF con calibracion `imatrix`: Q8_0, Q6_K, Q5_K_M, Q4_K_M (Q2_K y Q3_K_* excluidas por el autor) |
| Idiomas soportados | Indonesio (id) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp b13304); plantilla de chat embebida en el binario |

## Arquitectura y entrenamiento

El modelo es una adaptacion de `Qwen/Qwen3-4B-Instruct-2507` (4,02 B parametros) afinada por Sakra Silicon para atencion al cliente en vivo, RAG estricto anclado al contexto y function calling dinamico con JSON nativo de Qwen3 (etiquetas `tools`, `tool_call` y `tool_response`). La model card del repositorio GGUF no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO; esa informacion corresponderia al modelo base `sakrasilicon/sakra-t4-livechat-model`, no disponible aqui.

La innovacion tecnica relevante de este repositorio es el proceso de cuantizacion: calibracion `imatrix` con 12.288 tokens distribuidos en 24 fragmentos de 512 tokens, estratificados por dominio (soporte en indonesio, grounding de SOP, 78 esquemas JSON de function calling, identidad de Sakra Silicon y razonamiento estructurado). El autor excluye explicitamente las cuantizaciones por debajo de 4 bits para garantizar JSON valido en las llamadas a herramientas y evitar deriva de SOP a escala de 4 B. Cada `.gguf` incluye la cabecera `tokenizer.chat_template`, lo que habilita el parseo de `tools=[...]` al estilo OpenAI en `llama-server --jinja`, Ollama y LM Studio.

## Capacidades

- Generacion de texto conversacional multi-turno orientada a chat de atencion al cliente.
- Function calling y tool calling nativo con JSON dinamico (78 esquemas evaluados en la calibracion).
- RAG estricto anclado al contexto, con el objetivo declarado de evitar deriva respecto a los SOP.
- Razonamiento estructurado y modo de razonamiento heredado de Qwen3 (etiquetas think).
- Multilinguee en indonesio e ingles.
- Integracion directa con `llama.cpp`, `llama-server --jinja`, Ollama y LM Studio.
- No se documentan capacidades de vision, audio ni agentes multi-paso autonomos.

## Casos de uso

- Atencion al cliente en vivo en indonesio e ingles: el modelo gestiona conversaciones multi-turno con identidad de marca preconfigurada en la plantilla de chat embebida, sin necesidad de system prompt adicional.
- Automatizacion de soporte con consulta a base de conocimiento (RAG): el ajuste sobre grounding de SOP permite insertar fragmentos de procedimientos en el contexto y obtener respuestas que no se desvian del procedimiento documentado.
- Orquestacion de herramientas en backoffice: los 78 esquemas JSON calibrados cubren consultas de pedidos, estado de tickets y similares, con salida JSON valida para parseo directo en el backend.
- Despliegue en VPS o contenedores sin GPU: con Q4_K_M (2,50 GB en disco, ~3,0 GB de RAM) se obtienen 14 tok/s de generacion en CPU x86_64 AVX2 con 8 hilos, suficiente para volumenes moderados de chat.
- Chat en dispositivos edge o portatiles: Q4_K_M cabe en equipos de 4-8 GB de RAM, lo que permite prototipado local y demos sin infraestructura cloud.
- Servidores de produccion en CPU con requisitos de fidelidad: Q5_K_M (2,89 GB, +0,15 % de perplejidad frente a BF16) es la variante recomendada por el autor para pipelines RAG y tool calling multi-esquema.
- Evaluacion comparativa de cuantizaciones: el repositorio publica perplejidad en held-out y throughput de CPU por variante, util como referencia para decidir el compromiso tamano/calidad en otros modelos de 4 B.

## Benchmarks y rendimiento

Metricas medidas por el autor sobre los binarios `.gguf`: perplejidad en 10 x 512 tokens no vistos (referencia BF16 sin perdida: 4,9893 ± 0,2562) y throughput en CPU x86_64 AVX2 con 8 hilos (`pp128` procesado de prompt, `tg64` generacion, sin GPU).

| Cuantizacion | Tamano | BPW | Perplejidad held-out (delta vs BF16) | CPU tg64 / pp128 | RAM estimada | Verificacion funcional |
|---|---|---|---|---|---|---|
| Q8_0 | 4,28 GB | 8,51 | 4,9861 (-0,06 %) | 6,75 / 31,9 tok/s | ~4,9 GB | 4/4 PASS |
| Q6_K | 3,31 GB | 6,58 | 4,9667 (-0,45 %) | 9,20 / 39,3 tok/s | ~3,9 GB | 4/4 PASS |
| Q5_K_M | 2,89 GB | 5,75 | 4,9967 (+0,15 %) | 10,53 / 41,9 tok/s | ~3,4 GB | 4/4 PASS |
| Q4_K_M | 2,50 GB | 4,97 | 5,0762 (+1,74 %) | 14,00 / 39,6 tok/s | ~3,0 GB | 4/4 PASS |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La verificacion funcional "4/4 PASS" corresponde a comprobaciones live del autor con `llama-server --jinja`; el detalle de esas comprobaciones no esta disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~3,0 GB (Q4_K_M), ~3,4 GB (Q5_K_M), ~3,9 GB (Q6_K) y ~4,9 GB (Q8_0), segun las estimaciones del autor.
- GPU recomendadas: no se especifican; el repositorio esta optimizado para CPU y las metricas publicadas son exclusivamente de CPU (x86_64 AVX2, 8 hilos).
- Cabe en GPU de consumo: si, por tamano (2,50-4,28 GB de pesos) cabria en GPUs con 6-8 GB de VRAM o mas, aunque no hay datos de rendimiento en GPU publicados.
- Opciones de despliegue: `llama.cpp` (b13304 o superior), `llama-server --jinja` para tool calling nativo, Ollama y LM Studio.
- Latencia y throughput: en CPU x86_64 AVX2 con 8 hilos, de 6,75 a 14,00 tok/s en generacion y de 31,9 a 41,9 tok/s en procesado de prompt, segun la cuantizacion. No hay datos de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sakra-t4-livechat-model-GGUF | 4,02 B | No disponible | Chat de soporte id/en, tool calling JSON, RAG | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4,02 B | No disponible | Uso general, multilinguee | Apache 2.0 | Pesos completos y GGUF de terceros |
| sakrasilicon/sakra-t4-livechat-model | 4,02 B | No disponible | Version sin cuantizar del mismo ajuste | Apache 2.0 | Hugging Face |

La comparativa se limita al linaje directo del modelo, ya que la informacion proporcionada no incluye datos de rendimiento de alternativas de la misma categoria. No disponible para el resto de comparaciones.

## Limitaciones y advertencias

- Cobertura idiomatica restringida a indonesio e ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Especializacion estrecha: el ajuste esta orientado a soporte en vivo y RAG de SOP, por lo que puede degradar en tareas generales frente al Qwen3-4B base.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de fidelidad factual ni de tasas de alucinacion publicados.
- Las cuantizaciones por debajo de 4 bits no existen en el repositorio; el autor las excluyo por riesgo de JSON invalido y deriva de SOP.
- La verificacion funcional "4/4 PASS" es del autor y se basa en un conjunto reducido de comprobaciones; no sustituye una evaluacion propia en produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales documentadas; conviene revisar las condiciones del modelo base Qwen3-4B-Instruct-2507 por si hubiera terminos adicionales.
- La longitud de contexto no esta documentada en el repositorio; debe verificarse en la configuracion del modelo base antes de disenar pipelines RAG con ventanas largas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/msctf/sakra-t4-livechat-model-GGUF
- Modelo base ajustado: https://huggingface.co/sakrasilicon/sakra-t4-livechat-model
- Modelo base original: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
