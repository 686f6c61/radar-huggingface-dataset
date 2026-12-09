# Amida-AI/Shikigami-594B-A17B-GGUF

## Resumen
Shikigami-594B-A17B-GGUF es una distribucion no oficial de pesos cuantizados del modelo Inkling 2 Small de Thinking Machines, un transformer de tipo Mixture of Experts con 594.000 millones de parametros totales y 17.000 millones activos por token. La publica el usuario Amida-AI bajo licencia Apache-2.0 y utiliza un esquema de cuantizacion propietario denominado K-Trellis (HoloTrellis-TC / TQ_K), de tipo no equidistante, que no es compatible con las herramientas estandar de llama.cpp, Ollama o LM Studio.

El repositorio ofrece cuatro variantes: dos de clase 2 bits (TQ2_K y TQ2_K-Looped, en torno a 78,8 GB) y dos de clase 1 bit (TQ1_K y TQ1_K-Looped, en torno a 58 GB). Las variantes marcadas como Looped incorporan un adaptador BF16 que ejecuta dos pasadas sobre las 12 capas centrales, elevando el computo efectivo a 60 capas. Segun la model card, la variante TQ2_K-Looped conserva aproximadamente el 95% de la calidad del modelo BF16 original, medida como divergencia KL sobre un conjunto reservado.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 594B en hardware de una sola GPU de 48 GB o incluso 32 GB mediante colocacion jerarquica de pesos entre VRAM y RAM del sistema, algo impensable con los pesos BF16 originales. El precio a pagar es la dependencia de motores de inferencia propios del autor (Kagura, TensorFold, Strata y un fork de llama.cpp).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con 48 capas base; variantes Looped con 2 pasadas sobre capas [24, 36) |
| Parametros totales | 594.000 millones (segun model card); 58.734.746.238 en safetensors del repo |
| Parametros activos | 17.000 millones por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | K-Trellis no equidistante clase 2 bits (TQ2_K) y clase 1 bits (TQ1_K); variantes con loop; drafter DSpark en Q4_K_M |
| Idiomas soportados | no disponibles (la model card incluye evaluacion en japones, lo que sugiere soporte multilingue) |
| Licencia | Apache-2.0 (derivado no oficial); sujeto a la Acceptable Use Policy de Thinking Machines |
| Formato de pesos | GGUF (multiples shards), adaptador BF16 en safetensors, proyector de vision mmproj en GGUF |

## Arquitectura y entrenamiento
El modelo base Inkling 2 Small es un transformer de tipo Mixture of Experts con 594B parametros totales y 17B activos por token, organizado en 48 capas. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens procesados ni si se aplicaron fases de RLHF o DPO. Tampoco se especifica el mecanismo de enrutamiento de expertos ni el numero de expertos por capa.

La innovacion principal de esta distribucion no esta en el modelo base sino en la cuantizacion: un esquema K-Trellis no equidistante que agrupa pesos de forma acoplada entre expertos, con asignacion variable de bits segun la sensibilidad de cada tensor. Las variantes Looped anaden un adaptador BF16 de 108,9 MiB que recorre dos veces las capas centrales [24, 36), simulando una profundidad efectiva de 60 capas con un coste de memoria minimo. Se incluyen ademas drafteres DSpark de decodificacion especulativa (1,24 GB en GGUF o 3,42 GB en safetensors para TensorFold) y un proyector de vision mmproj-BF16 de 655 MB para entrada de imagenes.

## Capacidades
- Generacion de texto conversacional multi-turno, con soporte de rol de sistema y plantillas de chat.
- Razonamiento y resolucion de problemas de codigo y matematicas, con calidad medida por divergencia KL frente a BF16 (0,0497 en codigo y 0,0415 en matematicas para TQ2_K-Looped).
- Entrada de imagenes mediante el proyector mmproj-BF16, lo que habilita tareas de vision-lenguaje.
- Decodificacion especulativa mediante drafteres DSpark, con aceleracion de 1,1x a 3,5x segun motor y configuracion.
- Soporte multilingue, con evaluacion explicita en japones (KL de 0,1024 en TQ2_K-Looped).
- Compatibilidad con servidor compatible OpenAI en el motor Kagura, lo que facilita la integracion en aplicaciones existentes.
- Ejecucion en modo Beyond-VRAM con colocacion jerarquica de pesos entre VRAM y RAM del sistema.
- Soporte de cache de expertos dinamica en el motor Strata (ExpertCache).

## Casos de uso
- Despliegue de un modelo de 594B en una workstation con una sola GPU de 48 GB: con Kagura en modo de 42 GiB de presupuesto de VRAM se mantiene el 93,3% de la velocidad de decodificacion frente a Full-VRAM, lo que permite servir el modelo en hardware de gama profesional sin clúster.
- Inferencia en GPUs de consumo de 32 GB o 24 GB: el modo de 28 GiB conserva el 87,5% de la velocidad y el modo de 20 GiB con cache KV en FP8 esta pensado para tarjetas de 24 GB, habilitando pruebas locales de un modelo de escala frontera.
- Generacion de codigo asistida: la variante TQ2_K-Looped presenta la menor divergencia KL en el dominio de codigo (0,0497), por lo que es la opcion recomendada para autocompletado, refactorizacion y generacion de tests en pipelines de CI/CD.
- Atencion al cliente multilingue: el modelo mantiene calidad en japones e ingles, y el servidor compatible OpenAI de Kagura permite integrarlo en plataformas de chat existentes sin adaptadores adicionales.
- Procesamiento de documentos con imagenes: gracias al proyector mmproj-BF16, se pueden enviar capturas, diagramas o formularios escaneados junto con texto para extraccion de informacion estructurada.
- Investigacion sobre cuantizacion extrema: el repositorio publica curvas de divergencia KL por dominio (codigo, matematicas, japones) y por variante, lo que lo convierte en un banco de pruebas util para estudiar el impacto de esquemas de 1 y 2 bits en modelos MoE de gran escala.
- Despliegue en Intel Arc: el motor Strata incluye una rama SYCL (`b70-local`) que permite ejecutar el modelo en GPUs Intel Arc B70, ampliando las opciones de hardware mas alla de CUDA.

## Benchmarks y rendimiento

Calidad (divergencia KL sobre conjunto reservado, menor es mejor; BF16 como referencia):

| Modelo | Tamano | KL medio (105k tok) | KL subset (29.5k tok) | Codigo | Matematicas | Japones |
|---|---:|---:|---:|---:|---:|---:|
| TQ2_K-Looped | 78,88 GB | 0,1415 | 0,1081 | 0,0497 | 0,0415 | 0,1024 |
| TQ2_K | 78,77 GB | 0,1576 | 0,1223 | 0,0563 | 0,0435 | 0,1057 |
| TQ1_K-Looped | 58,13 GB | 0,1961 | 0,1351 | 0,0630 | 0,0598 | 0,1370 |
| TQ1_K | 58,01 GB | 0,2228 | 0,1542 | 0,0723 | 0,0637 | 0,1421 |

Velocidad de inferencia (NVIDIA GB10, cache KV en FP8):

| Modelo | Motor / modo | Decode solo | Con DSpark | Prefill (512 tok) |
|---|---|---:|---:|---:|
| TQ1_K-Looped | TensorFold (Full-VRAM) | 18,5 tok/s | 20,3-38,3 tok/s | no disponible |
| TQ1_K-Looped | Kagura (Full-VRAM) | 12,9 tok/s | 27-45 tok/s | 234,6 tok/s |
| TQ1_K-Looped | Kagura (42 GiB) | 12,1 tok/s | 24-40 tok/s | 221,8 tok/s |
| TQ1_K-Looped | Kagura (28 GiB) | 11,3 tok/s | 21-35 tok/s | 214,1 tok/s |
| TQ1_K | TensorFold (Full-VRAM) | 23,0 tok/s | 21,3-37,8 tok/s | no disponible |
| TQ1_K | Kagura (Full-VRAM) | 16,3 tok/s | 35-55 tok/s | 306,7 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM para TQ2_K y TQ2_K-Looped: aproximadamente 79 GB de pesos; requiere Full-VRAM en GPU de 80 GB o ejecucion jerarquica con al menos 64 GB de RAM del sistema.
- VRAM para TQ1_K y TQ1_K-Looped: aproximadamente 58 GB de pesos; Full-VRAM en GPU de 64-80 GB, o modo jerarquico en 48 GB (93,3% de velocidad), 32 GB (87,5%) y 24 GB (con `--vram-budget-gib 20 --kv-cache fp8`).
- GPU recomendadas: NVIDIA GB10 (usada en los benchmarks), RTX PRO 5000 de 48 GB, A100 de 80 GB, H100 de 80 GB. En consumer, RTX 4090 de 24 GB solo en modo Beyond-VRAM con RAM del sistema abundante.
- RAM del sistema: se recomienda 64 GB o mas para los modos jerarquicos.
- Opciones de despliegue: Kagura (CUDA, servidor OpenAI y Web UI), TensorFold (rama `holotrellis-tq`, con soporte de imagenes y DSpark de 60 visitas), Strata (CUDA en `main`, SYCL en `b70-local` para Intel Arc), y fork Amida-AI/llama.cpp (ramas `holotrellis-tq` / `ink2v`). Los llama.cpp, Ollama y LM Studio oficiales no son compatibles.
- Throughput medido: hasta 306,7 tok/s de prefill y 55 tok/s de decodificacion con DSpark en TQ1_K sobre Kagura Full-VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Shikigami-594B-A17B (TQ2_K-Looped) | 594B | 17B | no disponible | Apache-2.0 (derivado) | GGUF, motores propios |
| Inkling 2 Small (BF16 original) | 594B | 17B | no disponible | Apache-2.0 + AUP | safetensors, ecosistema estandar |
| Shikigami-594B-A17B (TQ1_K) | 594B | 17B | no disponible | Apache-2.0 (derivado) | GGUF, motores propios |

La comparativa con modelos de otros autores no esta disponible en la informacion proporcionada. Frente al Inkling 2 Small en BF16, esta distribucion reduce el peso de aproximadamente 1,2 TB a 58-79 GB a cambio de una perdida de calidad del 5-10% y de la dependencia de motores no estandar.

## Limitaciones y advertencias
- La cuantizacion introduce degradacion medible: TQ1_K pierde en torno al 10% de calidad frente a BF16 y TQ2_K-Looped en torno al 5%, con mayor impacto en japones que en codigo o matematicas.
- No funciona con llama.cpp, Ollama ni LM Studio oficiales; requiere los motores de Amida-AI, lo que limita portabilidad y soporte a largo plazo.
- Es una distribucion no oficial (derivado) del modelo base; el uso esta sujeto a la Acceptable Use Policy de Thinking Machines ademas de la licencia Apache-2.0.
- La longitud de contexto no se especifica en la model card; no se puede garantizar el comportamiento en ventanas largas sin validacion propia.
- Los benchmarks de calidad son divergencias KL, no metricas de tarea estandar (MMLU, HumanEval, GSM8K), por lo que no permiten comparacion directa con otros modelos.
- Riesgo de alucinacion inherente a modelos de lenguaje de gran escala; no se documentan evaluaciones de factualidad ni de sesgos.
- El repo ocupa 602,7 GB por la multiplicidad de variantes y shards; el almacenamiento y la verificacion SHA256 requieren planificacion.
- Los datos de velocidad proceden de un unico hardware (NVIDIA GB10) y no son extrapolables directamente a otras GPUs.
- La fecha de creacion del repositorio (diciembre de 2026) y el reducido numero de likes (1) frente a 34.355 descargas sugieren un ecosistema aun poco validado por la comunidad.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Amida-AI/Shikigami-594B-A17B-GGUF
- Modelo base Inkling 2 Small: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Acceptable Use Policy de Thinking Machines: https://thinkingmachines.ai/model-acceptable-use-policy
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Motor Kagura: https://github.com/Amida-AI/kagura
- Motor TensorFold (rama holotrellis-tq): https://github.com/Amida-AI/TensorFold/tree/holotrellis-tq
- Motor Strata: https://github.com/Amida-AI/Strata
- Fork llama.cpp (ramas holotrellis-tq / ink2v): https://github.com/Amida-AI/llama.cpp/tree/holotrellis-tq
