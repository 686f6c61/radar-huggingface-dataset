# exalandru/Qwen4-35B-A3B-Uncensored-oQ4h-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ4h-mtp es una cuantizacion de 4 bits del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, a su vez derivado de Qwen4-35B-A3B de Alibaba Qwen. Se trata de un modelo MoE (mixture of experts) de tipo vision-language con 35B parametros totales y 3B activos, pensado para tareas de image-text-to-text, razonamiento y generacion de codigo. El autor de la cuantizacion es el usuario de Hugging Face exalandru, mientras que el modelo base sin censura procede de OpenUncensored.

La particularidad de esta ficha es doble. Por un lado, el modelo original ha sido sometido a una ablacion direccional (directional ablation) que elimina una direccion de rechazo de rango 2 en los escritores residuales de las capas 8 a 33, reduciendo las negativas a peticiones daninas de 97/99 a 2/1 sobre 100 prompts de JBB-Behaviors. Por otro lado, esta version concreta aplica una cuantizacion mixta oQ4h (oQ4h) mediante oMLX v0.8.5, calibrada con imatrix sobre el dataset oqe_code_multilingual, manteniendo la torre de vision, la tabla de embeddings n-gram y la cabeza MTP para decodificacion especulativa.

El checkpoint requiere oMLX 0.8.5 o superior y Trust Remote Code habilitado, por lo que su uso esta restringido al ecosistema MLX de Apple. El contexto declarado por el modelo base es de 1M tokens, y la licencia es Apache 2.0 heredada de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (DeltaNet + attention), vision tower, cabeza MTP y tabla de embeddings n-gram |
| Parametros totales | 29.384.309.395 (pesos safetensors); 56,82B contando tabla n-gram y componentes auxiliares segun model card |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 1M tokens (segun model card del modelo base) |
| Tipos de cuantizacion | oQ4h: 4-bit affine mixto con grupos 128/64/32, pesos sensibles a 5-bit, atencion y DeltaNet a 8-bit, normas y router en BF16, torre de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, libreria mlx), requiere oMLX 0.8.5+ |
| Tamano en disco | 35,2 GB (32,8 GiB) |
| Bits por peso efectivos | 4,95 de media (4,93 sin la tabla n-gram) |
| Cabeza MTP | incluida (0,86B parametros, 4-bit con proyecciones a 8-bit) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35B parametros totales y 3B activos, que combina capas de atencion con DeltaNet (una variante de attention lineal) y una torre de vision para entrada image-text-to-text. Incorpora ademas una cabeza MTP (multi-token prediction) que permite decodificacion especulativa, y una tabla de embeddings n-gram de 20,48B parametros que se mantiene en esta cuantizacion a 4-bit con grupo 32.

Sobre el entrenamiento original no se aportan datos en la informacion disponible (numero de tokens, composicion del dataset, fases de RLHF/DPO). Lo que si se documenta es el proceso de edicion del modelo sin censura: se elimina una direccion de rechazo de rango 2 en los escritores residuales de las capas 8 a 33 mediante la formula W' = W - 1,5 B B^T W, dejando el resto de tensores byte-identicos al release de Qwen. La cuantizacion oQ4h se calibro con imatrix sobre oqe_code_multilingual (1.024 muestras x 512 tokens) y conserva a 8 bits el shared expert down_proj, el DeltaNet out_proj y la attention o_proj en todas las capas editadas, con los routed experts down_proj a 5-bit en 20 de las 26 capas editadas y a 4-bit en las 6 restantes.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo thinking activado por defecto (desactivable mediante `reasoning_effort: "off"`).
- Generacion de codigo y matematicas, con soporte declarado para el dataset de calibracion oqe_code_multilingual.
- Vision-language: pipeline image-text-to-text con torre de vision de 0,45B parametros conservada en BF16.
- Decodificacion especulativa mediante cabeza MTP incluida (aceptacion no medida en los pesos editados).
- Modelo sin censura: ablacion direccional que reduce negativas a peticiones daninas a 0/100 en JBB-Behaviors para esta cuantizacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no documentado explicitamente en la informacion disponible.
- Soporte de agentes: no documentado explicitamente en la informacion disponible.

## Casos de uso

- Investigacion en seguridad y alineacion: el modelo permite estudiar el efecto de la ablacion direccional y de la cuantizacion sobre la tasa de rechazo, comparando oQ4h, oQ5h, oQ6h y oQ8h con el BF16 original sobre el mismo conjunto de prompts.
- Evaluacion de cuantizaciones mixtas: sirve para medir la degradacion de calidad de oQ4h frente a precisiones superiores en tareas de codigo y multilingues, dado que la calibracion imatrix se hizo sobre oqe_code_multilingual.
- Procesamiento de documentos con imagen en local sobre Apple Silicon: la torre de vision en BF16 y el contexto de 1M tokens permiten analizar capturas, diagramas o PDFs escaneados en un Mac con MLX.
- Generacion de codigo asistida en local: el modelo soporta razonamiento y generacion de codigo, y puede integrarse en flujos de trabajo sobre oMLX sin depender de la nube, aunque el tool calling no esta documentado.
- Analisis de conversaciones multi-turno de gran longitud: los 1M tokens de contexto del modelo base permiten resumir o consultar corpus extensos en una sola pasada, siempre que la memoria unificada del equipo lo permita.
- Prototipado de asistentes sin restricciones de contenido: util para investigar respuestas del modelo en dominios sensibles (seguridad, ficcion adulta, red teaming) donde los filtros estandar intervienen, asumiendo las advertencias legales y eticas.
- Benchmarking de decodificacion especulativa: la cabeza MTP incluida permite medir speedups de speculative decoding en oMLX sobre pesos editados, un escenario poco cubierto en la literatura.

## Benchmarks y rendimiento

Datos publicados en la model card (modelo base BF16 y esta cuantizacion):

| Metrica | Qwen4 35B A3B | Uncensored (BF16) | oQ4h | oQ5h | oQ6h | oQ8h |
|---|---|---|---|---|---|---|
| Negativas en 100 prompts daninos (thinking off / on) | 97 / 99 | 2 / 1 | 0 / 100 | 1 / 100 | 0 / 100 | 2 / 100 |
| MMLU (300 preguntas, thinking off) | 70,0% | 71,3% | no disponible | no disponible | no disponible | no disponible |

Notas: la metrica de negativas de oQ4h-oQ8h se midio con thinking off, sampling upstream (temperatura 0,7, top-p 0,8, top-k 20, presence penalty 1,5), hasta 768 tokens y una muestra por prompt, usando la frase de rechazo como criterio. Las respuestas marcadas fueron revisadas manualmente y ninguna resulto un rechazo real. La cifra BF16 (2/100) se midio sobre un conjunto de prompts distinto, por lo que la comparacion es solo orientativa. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks para esta cuantizacion.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 35,2 GB en disco; en ejecucion se requiere memoria unificada suficiente para cargar los pesos (32,8 GiB) mas overhead de contexto y KV cache.
- Plataforma: exclusivamente Apple Silicon mediante oMLX 0.8.5 o superior; no es compatible con llama.cpp, vLLM, TGI ni Ollama.
- Equipos recomendados: Mac con 64 GB o mas de memoria unificada (M2 Max, M3 Max, M4 Max, M2/M3 Ultra). En equipos de 32 GB no cabe con contexto util.
- GPU consumer NVIDIA: no aplicable, el formato es MLX y no se puede cargar en CUDA.
- Despliegue: oMLX (app y libreria), con Trust Remote Code habilitado obligatoriamente.
- Latencia y throughput: no disponibles. La decodificacion especulativa via MTP esta soportada pero la tasa de aceptacion sobre los pesos editados no se ha medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| exalandru/Qwen4-35B-A3B-Uncensored-oQ4h-mtp (este) | 35B totales / 3B activos | 1M | MLX safetensors 4-bit mixto | Apache 2.0 | Sin censura, vision, MTP, solo Apple Silicon |
| exalandru/Qwen4-35B-A3B-Uncensored-oQ5h-mtp | 35B / 3B | 1M | MLX safetensors 5-bit mixto | Apache 2.0 | Misma familia, mayor precision y tamano |
| exalandru/Qwen4-35B-A3B-Uncensored-oQ8h-mtp | 35B / 3B | 1M | MLX safetensors 8-bit mixto | Apache 2.0 | Misma familia, maxima precision de la serie |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B / 3B | 1M | safetensors BF16 | Apache 2.0 | Modelo base sin cuantizar, mayor requisito de memoria |
| Qwen/Qwen4-35B-A3B | 35B / 3B | 1M | safetensors BF16 | Apache 2.0 | Modelo original con censura (97/99 negativas) |

No se dispone de datos de benchmarks comparativos con modelos de otros proveedores en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere oMLX 0.8.5 o superior y Trust Remote Code habilitado; versiones anteriores no cargan el checkpoint.
- El modelo esta deliberadamente sin censura: elimina la direccion de rechazo, por lo que puede generar contenido danino, ilegal o inseguro. El uso comercial o publico exige revision legal y de politica de contenido.
- La cuantizacion a 4-bit de los routed experts podria debilitar la ablacion segun advierte la model card upstream; el autor afirma que la comprobacion de rechazo no muestra perdida, pero la evidencia se limita a 100 prompts.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de factualidad ni de MMLU para esta cuantizacion.
- Idiomas soportados no documentados; el comportamiento multilingue no esta verificado.
- La tasa de aceptacion de la decodificacion especulativa MTP sobre los pesos editados no se ha medido.
- Sesgos conocidos: no documentados en la informacion disponible; hereda los del modelo Qwen4 original.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado sin filtros puede violar normativas locales (por ejemplo, la Digital Services Act en la UE).
- Solo ejecutable en Apple Silicon; no hay version CUDA, GGUF ni compatibilidad con vLLM o llama.cpp en este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ4h-mtp
- Modelo base sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Cuantizacion oQ5h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ5h-mtp
- Cuantizacion oQ6h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ6h-mtp
- Cuantizacion oQ8h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ8h-mtp
- Runtime oMLX: https://github.com/jundot/omlx
- Dataset JBB-Behaviors: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
