# AgentMaker/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF

## Resumen

NVIDIA Nemotron Labs Dory 2.0 4B es un modelo de generacion de texto de 4.116.202.816 parametros (aproximadamente 4,1 mil millones) desarrollado por NVIDIA Labs y distribuido originalmente en formato GGUF en precision BF16. Esta ficha cubre la version cuantizada publicada por AgentMaker, que genera builds GGUF no oficiales para ejecucion en CPU y GPU Vulkan mediante llama.cpp, sin fine-tuning ni matrices de importancia.

La relevancia de este lanzamiento radica en que permite ejecutar un modelo de 4B con modo de razonamiento explicito (etiquetas think) en hardware de consumo, incluidos portatiles con 16 GB de RAM y GPUs de gama media como la Radeon RX 6600 de 8 GB. El modelo esta orientado exclusivamente al idioma ingles y se distribuye bajo licencia OpenMDW 1.1.

La cuantizacion directa desde el GGUF BF16 original de NVIDIA resulta especialmente interesante porque el modelo base ya estaba en formato GGUF, lo que simplifica el flujo de conversión y permite comparar fielmente el impacto de cada nivel de cuantizacion respecto al peso de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 4.116.202.816 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (mencionada en las pruebas de la model card) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | openmdw-1.1 (etiqueta Hub: other) |
| Formato de pesos | GGUF |

| Archivo | Tamano |
|---|---|
| Dory2.0-4B-Q4_K_M.gguf | 2,69 GB |
| Dory2.0-4B-Q5_K_M.gguf | 3,03 GB |
| Dory2.0-4B-Q6_K.gguf | 3,39 GB |
| Dory2.0-4B-Q8_0.gguf | 4,39 GB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (tipo de transformer, atencion, capas ni composicion del dataset de entrenamiento). Lo que si se documenta es que NVIDIA publico el modelo original como GGUF en precision BF16 y que AgentMaker realizo la cuantizacion directamente sobre ese archivo, sin fine-tuning, sin importancia matrix y sin pesos de terceros.

El rasgo tecnico mas destacable es el soporte de razonamiento explicito con etiquetas think, controlable mediante parametros especificos de runtime (`reasoning_budget_tokens`, `reasoning_control`) que permiten limitar el presupuesto de tokens dedicado al razonamiento antes de emitir la respuesta final. Este comportamiento exige runtimes que soporten el tipo `dory2` en GGUF, no basta con un llama.cpp generico. La model card indica que las pruebas se hicieron sobre un fork concreto de llama.cpp (commit 957aeb2e) y sobre el build Vulkan SandRunes (commit 06b245e9), y remite al PR upstream #32766 para otras builds.

## Capacidades

- Generacion de texto en ingles con modo conversacional y soporte de chat template (`/v1/chat/completions`).
- Razonamiento explicito con etiquetas think y presupuesto de tokens configurable.
- Aritmetica, logica, generacion de Python y salida en JSON, evaluadas en pruebas sinteticas de la model card.
- Ejecucion local en CPU y en GPU con Vulkan mediante llama.cpp.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni otros idiomas distintos del ingles.

## Casos de uso

- Ejecucion local en portatiles sin GPU dedicada: con Q4_K_M y 16 GB de RAM se obtuvieron 8,11 tokens/s en un Core i7-1165G7 con dos loops, y 5,78 tokens/s con Q6_K.
- Despliegue en GPU de gama media con Vulkan: en una Radeon RX 6600 de 8 GB, Q4_K_M con presupuesto de razonamiento de 2.048 tokens alcanza 25,30 tokens/s y anade 2.688 MiB de VRAM; Q5_K_M alcanza 24,12 tokens/s y anade 2.962 MiB.
- Tareas de razonamiento con respuesta verificable: el modelo acierta 7 de 8 preguntas sinteticas de aritmetica, Python, JSON y logica cuando se le asignan 1.024 tokens de razonamiento y 1.280 de salida total, frente a 1 o 2 aciertos sin margen de pensamiento.
- Generacion y validacion de JSON estructurado: en la prueba de la model card, Q6_K fue la unica de las tres cuantizaciones evaluadas (Q4_K_M, Q5_K_M, Q6_K) que devolvio los valores correctos en una pregunta JSON compleja.
- Inferencia offline y prototipado en entornos sin acceso a cloud: las builds GGUF permiten servir el modelo con llama.cpp en local, compatible con endpoints que acepten el formato de chat de llama.cpp.
- Evaluacion de compromiso calidad/velocidad por cuantizacion: el repo proporciona cuatro niveles de cuantizacion con mediciones de velocidad y VRAM que permiten elegir segun presupuesto de memoria (de 2,69 GB en Q4_K_M a 4,39 GB en Q8_0).

## Benchmarks y rendimiento

No hay benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card unicamente publica resultados de pruebas internas de exactitud y velocidad, resumidos a continuacion.

Exactitud en ocho preguntas sinteticas, CPU Ryzen, dos loops:

| Limite de razonamiento | Limite de salida total | Q4_K_M | Q5_K_M |
|---|---:|---:|---:|
| Desactivado | 384 | 1/8 | 2/8 |
| 128 | 384 | 1/8 | 2/8 |
| 256 | 512 | 1/8 | 2/8 |
| 512 | 768 | 4/8 | 4/8 |
| 1.024 | 1.280 | 7/8 | 7/8 |
| Sin limite separado | 2.048 | 6/8 | 5/8 |
| Sin limite separado (muestreo) | 2.048 | 4/8 | 7/8 |

Radeon RX 6600, build Vulkan, presupuesto de razonamiento de 2.048 tokens y 3.584 de salida total:

| Cuantizacion | Exactas con limite | Exactas sin limite | Tok/s medianos con limite | VRAM anadida con limite |
|---|---:|---:|---:|---:|
| Q4_K_M | 6/8 | 6/8 | 25,30 | 2.688 MiB |
| Q5_K_M | 7/8 | 7/8 | 24,12 | 2.962 MiB |
| Q6_K | 7/8 | no disponible | no disponible | no disponible |

Nota: la informacion proporcionada se interrumpe en la fila de Q6_K de la tabla Vulkan.

## Requisitos de hardware

- VRAM/RAM aproximada segun cuantizacion: Q4_K_M 2,69 GB, Q5_K_M 3,03 GB, Q6_K 3,39 GB y Q8_0 4,39 GB en disco. En GPU, la VRAM adicional medida con limite de razonamiento de 2.048 tokens fue de 2.688 MiB (Q4_K_M) y 2.962 MiB (Q5_K_M) en la RX 6600.
- GPU recomendadas: Radeon RX 6600 de 8 GB (probada); no se proporcionan recomendaciones para A100, H100 ni RTX 4090.
- CPU: Core i7-1165G7 con 16 GB de RAM (probado) y un escritorio Ryzen (modelo no especificado).
- Cabe en GPU de consumo: si, con las cuantizaciones Q4_K_M, Q5_K_M y Q6_K en una RX 6600 de 8 GB.
- Runtimes: llama.cpp (fork especifico con soporte `dory2`, commit 957aeb2e) para CPU; build Vulkan SandRunes (commit 06b245e9) para GPU AMD. vLLM, Ollama y TGI no se mencionan.
- Throughput medido: 8,11 tokens/s (Q4_K_M) y 5,78 tokens/s (Q6_K) en CPU Core i7-1165G7 a dos loops; 25,30 tokens/s (Q4_K_M) y 24,12 tokens/s (Q5_K_M) en RX 6600.
- Contexto de 4.096 tokens: con un presupuesto de salida de 3.584 tokens quedan solo 512 tokens para el prompt formateado y el historial.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. La model card solo compara internamente las cuantizaciones del propio modelo (Q4_K_M, Q5_K_M, Q6_K y Q8_0). No se puede establecer una comparativa frente a otros modelos de 4B de la misma categoria con la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- El modo de razonamiento consume tokens dentro del limite de salida: sin un tope separado de razonamiento, 15 de 16 peticiones a 384 tokens totales terminaron con respuesta vacia, y a 2.048 tokens Q4_K_M agoto el presupuesto dos veces y Q5_K_M tres veces con decodificacion greedy.
- Si la respuesta llega vacia, conviene revisar `finish_reason`; un valor `length` indica agotamiento del presupuesto de salida.
- Las builds son no oficiales: AgentMaker cuantizo el GGUF BF16 de NVIDIA sin fine-tuning ni matriz de importancia.
- Requiere runtimes con soporte especifico de `dory2`; un llama.cpp sin ese tipo no funcionara. Los campos `reasoning_budget_tokens` y `reasoning_control` son especificos de cada runtime.
- Contexto limitado a 4.096 tokens, lo que restringe conversaciones largas y prompts extensos cuando se reserva presupuesto de razonamiento.
- Licencia OpenMDW 1.1: es responsabilidad del usuario verificar las condiciones de uso comercial en el enlace de la licencia; la etiqueta del Hub figura como `other`.
- Riesgo de alucinacion no cuantificado; no hay evaluaciones de sesgo en la informacion disponible.
- Las mediciones de velocidad y exactitud provienen de pruebas internas con un unico seed de muestreo y preguntas sinteticas; la propia model card advierte de que son ajustes de partida y no una clasificacion general.

## Enlaces

- Repo Hugging Face: https://huggingface.co/AgentMaker/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Modelo base (NVIDIA, GGUF BF16): https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Revision concreta del modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF/tree/a08b6fd522cfca5b2a5d63cb075073da944125c9
- README del modelo base con ajustes de muestreo recomendados: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF/blob/a08b6fd522cfca5b2a5d63cb075073da944125c9/README.md#api-client
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Fork de llama.cpp probado en CPU: https://github.com/shan18/llama.cpp/tree/957aeb2e512bf105175ef5992d61d4e1842c9755
- PR upstream de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/32766
- Build Vulkan SandRunes probado: https://github.com/KyaniteLabs/SandRunes/commit/06b245e9cf721e1ee8bb570da18bf99c4cac634b
- Comparativa de configuraciones de hardware (AgentMaker QuantLab): https://agentmakerquantlab.com/hardware.html
