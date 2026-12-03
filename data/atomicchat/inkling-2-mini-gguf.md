# AtomicChat/Inkling-2-Mini-GGUF

## Resumen

Inkling-2-Mini es un modelo de lenguaje y vision de tipo mixtura de expertos (MoE) desarrollado por Thinking Machines, distribuido en formato GGUF por AtomicChat para su uso con llama.cpp y aplicaciones de escritorio. Con 26.070.385.152 parametros totales (26,4B) y 3,4B parametros activos, emplea 128 expertos con 8 activos por token y una arquitectura de nucleo en bucle: las 12 capas centrales de sus 24 capas totales se ejecutan tres veces. Acepta entrada de texto e imagen, lo que lo situa en la categoria image-text-to-text.

La relevancia de esta publicacion radica en la disponibilidad de pesos cuantizados de alta calidad con licencia Apache-2.0, lo que permite ejecucion local y offline en hardware de consumo. AtomicChat ha publicado multiples variantes de cuantizacion, incluyendo builds experimentales IQ2 de aproximadamente 10,2 GB con calibracion mediante importance matrix, orientadas a tareas de razonamiento. El repositorio acumula 269.312 descargas y 114 likes, lo que indica una adopcion significativa.

El modelo base es thinkingmachines/Inkling-2-Mini, y esta ficha describe la distribucion GGUF de AtomicChat, que replica la licencia Apache-2.0 del modelo original. La informacion disponible no detalla la longitud de contexto, los idiomas soportados ni los datos de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mixtura de expertos (MoE) con nucleo en bucle (12 de 24 capas ejecutadas 3 veces) |
| Parametros totales | 26.070.385.152 (26,4B) |
| Parametros activos | 3,4B (128 expertos, 8 activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, AD-Q6_K, Q6_K, Q5_K_M, AD-Q5_K, Q4_K_M, AD-Q4_K, AD-IQ2_XXS y variantes IQ2 experimentales (reasoning-core, reasoning-outer-rebalance, keep-down-tail, outer-rebalance) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); BF16 de referencia en 2 partes |
| Entrada multimodal | Texto e imagen (pipeline image-text-to-text) |
| Tamano del repo | 613,8 GB |
| Fecha de creacion | 2026-11-20 |
| Ultima actualizacion | 2026-12-01 |

## Arquitectura y entrenamiento

Inkling-2-Mini emplea una arquitectura de mixtura de expertos con 128 expertos y 8 activos por token, sobre un total de 26,4B parametros de los que 3,4B se activan en cada paso. La innovacion estructural mas destacable es el nucleo en bucle: de las 24 capas del modelo, las 12 centrales se ejecutan tres veces, lo que incrementa la profundidad efectiva de computo sin aumentar el numero de parametros. El modelo acepta entrada de texto e imagen, lo que requiere un codificador visual integrado, aunque la informacion disponible no detalla su arquitectura ni el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La distribucion de AtomicChat anade una capa de optimizacion sobre el modelo base. Los archivos AD (Atomic Dynamic) asignan un tipo de cuantizacion distinto a cada tensor: los expertos, que concentran el 94% de los pesos, absorben la mayor compresion, mientras que la atencion y los controladores del bucle se mantienen en Q8_0. La calibracion se realizo con una importance matrix recogida sobre el corpus completo a 4.096 tokens de contexto usando pesos BF16. Las variantes IQ2 experimentales de diciembre de 2026 se calibraron con un enfasis adicional en ejemplos de razonamiento en dos de los builds.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso, con variantes de cuantizacion optimizadas especificamente para tareas de razonamiento (reasoning-core).
- Razonamiento matematico y cientifico, validado en los conjuntos GPQA Diamond y AIME 2025.
- Procesamiento de entrada de imagen junto con texto (image-text-to-text), lo que habilita tareas de comprension visual.
- Ejecucion local y offline mediante llama.cpp, sin dependencia de servicios en la nube.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que facilita su integracion en servicios con API compatible con OpenAI.
- Modo conversacional (tag conversational) para dialogos multi-turno.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento cientifico asistido: el modelo responde preguntas de nivel posgrado en fisica, quimica y biologia (GPQA Diamond), por lo que resulta adecuado para herramientas de estudio y verificacion de hipotesis donde se requiere razonamiento encadenado con presupuesto de tokens controlado.
- Resolucion de problemas matematicos competitivos: con las variantes IQ2 calibradas para razonamiento, puede abordar problemas de AIME con generacion limitada a 6.144 tokens, util en entornos educativos o de evaluacion automatizada.
- Analisis de documentos con imagenes: al aceptar entrada image-text-to-text, permite extraer y razonar sobre contenido de capturas, diagramas o figuras en flujos de revision tecnica.
- Asistente conversacional local: su naturaleza offline y su licencia Apache-2.0 lo hacen apto para despliegues en escritorio mediante Atomic Chat o llama.cpp, sin enviar datos a terceros.
- Evaluacion comparativa de cuantizaciones: los builds AD con metricas de top-1 y KLD publicadas permiten a investigadores medir el impacto de la compresion en la calidad de la distribucion de siguiente token.
- Prototipado de pipelines multimodales: la compatibilidad con endpoints permite montar un servicio local con API compatible para pruebas de integracion antes de escalar a infraestructura mayor.
- Investigacion sobre arquitecturas en bucle: el diseno de capas repetidas tres veces lo convierte en un objeto de estudio para experimentos sobre profundidad efectiva frente a parametros totales.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden a la evaluacion interna de los builds IQ2 experimentales de AtomicChat sobre 64 preguntas seleccionadas de GPQA Diamond y los 30 problemas de AIME 2025, con temperatura 0, esfuerzo de razonamiento bajo y limites de generacion de 3.072 y 6.144 tokens respectivamente. La KLD media se midio sobre 32 fragmentos de corpus neutro frente a la referencia BF16.

| Build | Tamano | GPQA Diamond | AIME 2025 | Total | KLD media |
|---|---:|---:|---:|---:|---:|
| AD-IQ2_XXS anterior | 10,425 GB | 43/64 | 21/30 | 64/94 | 0,08144 |
| reasoning-core | 10,180 GB | 47/64 | 19/30 | 66/94 | 0,09070 |
| reasoning-outer-rebalance | 10,197 GB | 47/64 | 18/30 | 65/94 | 0,07715 |
| keep-down-tail | 10,180 GB | 43/64 | 21/30 | 64/94 | 0,07786 |
| outer-rebalance | 10,197 GB | 38/64 | 16/30 | 54/94 | 0,07691 |

Calidad de las cuantizaciones frente a BF16 (top-1 y KLD media):

| Archivo | GB en disco | top-1 | KLD media |
|---|---:|---:|---:|
| BF16 (2 partes) | 52,2 | referencia | referencia |
| Q8_0 | 27,74 | 97,7% | 0,0033 |
| AD-Q6_K | 23,79 | 97,6% | 0,0037 |
| Q6_K | 23,40 | 97,3% | 0,0047 |
| Q5_K_M | 19,81 | 96,3% | 0,0079 |
| AD-Q5_K | 19,07 | 97,1% | 0,0052 |
| Q4_K_M | 17,38 | 94,7% | 0,0165 |
| AD-Q4_K | 16,53 | 96,3% | 0,0080 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: aproximadamente 10,2 GB para los builds IQ2, 16,5 GB para AD-Q4_K, 19,1 GB para AD-Q5_K, 23,8 GB para AD-Q6_K y 27,7 GB para Q8_0. La referencia BF16 ocupa 52,2 GB.
- GPU recomendadas: las cuantizaciones Q4 e IQ2 caben en GPUs de consumo con 16-24 GB de VRAM (por ejemplo, RTX 4080, RTX 4090); Q6_K y Q8_0 requieren 24 GB o mas; BF16 requiere GPUs de datacenter como A100 80 GB o H100.
- Cabe en GPU de consumo: si, en las cuantizaciones Q4_K, AD-Q4_K, AD-Q5_K y los builds IQ2. Las variantes Q6_K y Q8_0 son viables en tarjetas de 24 GB.
- Opciones de despliegue: llama.cpp (formato nativo), aplicacion Atomic Chat, y servicios compatibles con endpoints. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Nota de compatibilidad: los archivos Q5_K_M y Q4_K_M preset siguen en el layout del PR #32695 y no cargan en la build b12600 de llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria en la informacion proporcionada. A continuacion se comparan unicamente las caracteristicas estructurales conocidas frente a alternativas genericas de tamano y arquitectura similares; los valores de rendimiento de los competidores no estan disponibles.

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Inkling-2-Mini (GGUF AtomicChat) | 26,4B | 3,4B | no disponible | Apache-2.0 | GGUF, BF16 |
| Alternativa MoE de ~25-30B | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativa densa de ~7-8B | no disponible | no disponible | no disponible | no disponible | no disponible |

La ventaja estructural de Inkling-2-Mini frente a modelos densos de parametros activos comparables es la relacion entre capacidad total (26,4B) y coste de inferencia (3,4B activos), ademas de su entrada multimodal. No se dispone de datos para cuantificar la diferencia de rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo entrenado sobre corpus web, es probable que herede sesgos de esos datos, pero no hay evidencia publicada en la model card.
- Riesgo de alucinacion: no cuantificado en la informacion disponible. Los benchmarks publicados se limitan a razonamiento cientifico y matematico con verificacion objetiva.
- Limitaciones de contexto: la longitud de contexto no esta documentada; la calibracion de la importance matrix se realizo a 4.096 tokens, lo que sugiere que ese valor es relevante para el rendimiento de las cuantizaciones, pero no confirma la ventana maxima del modelo.
- Idiomas: no se especifican los idiomas soportados, por lo que no puede garantizarse un rendimiento adecuado en castellano sin evaluacion previa.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificacion con atribucion; no obstante, debe conservarse el aviso de licencia y verificar la licencia del modelo base thinkingmachines/Inkling-2-Mini.
- Caveat de produccion: los archivos Q5_K_M y Q4_K_M preset no cargan en llama.cpp b12600 por el layout del PR #32695; deben usarse las variantes AD o builds compatibles.
- Los builds IQ2 son experimentales y su evaluacion se realizo con una sola ejecucion por build sobre un subconjunto de 64 preguntas de GPQA, lo que limita la significancia estadistica de las diferencias observadas.
- La variante outer-rebalance muestra un KLD bajo pero un rendimiento notablemente inferior en razonamiento (54/94), lo que ilustra que una menor divergencia de distribucion no garantiza mejor calidad en tareas de razonamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/Inkling-2-Mini-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Guia de ejecucion local: https://atomic.chat/blog/guides/how-to-run-inkling-2-mini-locally
- Atomic Chat: https://atomic.chat/
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
- Ejemplo de ejecucion IQ2: https://huggingface.co/AtomicChat/Inkling-2-Mini-GGUF/blob/main/iq2-20261201/examples.md
- Datos de evaluacion IQ2: https://huggingface.co/AtomicChat/Inkling-2-Mini-GGUF/blob/main/iq2-20261201/metrics.json
- Manifiesto SHA-256: https://huggingface.co/AtomicChat/Inkling-2-Mini-GGUF/blob/main/iq2-20261201/manifest.json
