# gr0010/Qwen4-35B-A3B-TableFree

## Resumen

Qwen4-35B-A3B-TableFree es un ajuste post-entrenamiento del modelo MoE multimodal Qwen/Qwen4-35B-A3B en el que se ha eliminado quirúrgicamente la tabla N-gram PLE de capa 2 (20.500 millones de parámetros, unos 41 GB en BF16) y se ha destilado su conocimiento en el backbone mediante un proceso de destilación quirúrgica en dos etapas. Lo publica gr0010 (WolleAI) bajo licencia Apache 2.0, con pesos en safetensors y pipeline image-text-to-text, manteniendo intactos el codificador visual (333 tensores ViT) y el módulo MTP.

El objetivo es reducir drásticamente el peso en disco y el consumo de RAM de CPU asociado a la tabla PLE: el checkpoint BF16 pasa de 112,81 GB a 71,81 GB y la RAM PLE de 39,1 GiB a 0,97 GiB, con una ganancia de velocidad del 47 % en decodificación MTP-2 sobre la misma GPU. El repositorio ocupa 72,7 GB y declara 36.321.774.192 parámetros totales en los metadatos del Hub. Es relevante porque permite ejecutar y ajustar un MoE multimodal de esta escala en una sola GPU sin el lastre de memoria de la tabla, a costa de perder precisión en trivia de nombres propios en modo closed-book.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con tabla PLE N-gram de capa 2 eliminada, vision encoder ViT y modulo MTP |
| Parametros totales | 36.321.774.192 (metadatos del Hub); ~20.5B correspondian a la tabla PLE eliminada |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las evaluaciones se realizaron con tope de 65.536 tokens) |
| Tipos de cuantizacion | BF16 en el repo principal; GGUF Q3_K_XL, Q4_K_XL y Q8_K_XL en el repo companion wolledotai/Qwen4-35B-A3B-TableFree-GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal); GGUF (repo companion) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) y capacidad multimodal (image-text-to-text), que en su version original incluye una tabla PLE (per-layer embedding) N-gram de capa 2 de 20.500 millones de parametros. Esa tabla, de unos 41 GB en BF16, se elimina configurando `text_config.ple_layer_ids = []`. La eliminacion directa sin ajuste colapsa el modelo (perplejidad de 4,6 a 30,8), por lo que el autor aplica una destilacion quirurgica en dos etapas que absorbe la informacion de la tabla en el backbone sin alterar el modulo de vision (333 tensores ViT) ni el modulo MTP de la version del 7 de diciembre, alcanzando una perplejidad de 4,76.

El resultado es 100 % compatible como reemplazo directo con vLLM, transformers y llama.cpp estandar. Las cuantizaciones GGUF del repo companion no son PTQ convencional: Q4_K_XL y Q3_K_XL se generan desde este checkpoint mediante QAD progresivo con profesor intacto y optimizacion quirurgica de tensores, sin tensores de 2 bits (perplejidad 4,82 en Q4 y 4,92 en Q3). El proyecto completo, incluidos cuantizaciones y benchmarks, se realizo con menos de 150 USD de computo en RunPod.

## Capacidades

- Generacion de texto y razonamiento en modo de esfuerzo alto (`--reasoning-effort high` en llama.cpp), con evaluaciones de referencia en AIME 2025 y GPQA-Diamond.
- Capacidad multimodal image-text-to-text: comprension de graficos y documentos visuales (ChartQA).
- Razonamiento matematico competitivo (AIME 2025) y resolucion de problemas de nivel posgrado (GPQA-Diamond).
- Codigo y trabajo agentico con herramientas (tool-grounded agentic work), segun la model card.
- Decodificacion especulativa mediante el modulo MTP (multi-token prediction) conservado del modelo base, con hasta 2 tokens especulativos (MTP-2).
- Compatibilidad directa con vLLM, transformers y llama.cpp sin cambios en el codigo de inferencia.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de graficos y documentos visuales: el modelo mantiene el 93,0 % en ChartQA (100 % de recuperacion respecto al stock), por lo que puede extraer datos de graficos de barras, lineas y tablas en pipelines de informes financieros o cientificos.
- Razonamiento matematico en produccion: con un 90,0 % en AIME 2025 en la cuantizacion Q3_K_XL, es adecuado para tutoria matematica o verificacion de soluciones en entornos con recursos limitados.
- Asistentes agenticos con herramientas: el modelo conserva el rendimiento en tareas agenticas con herramientas, lo que permite integrarlo en flujos multi-paso que consultan APIs o bases de datos para compensar la perdida de trivia closed-book.
- Fine-tuning y RL en una sola GPU: el BF16 TableFree es un base limpio de 71,81 GB con 0,97 GiB de RAM PLE, apto para ajuste fino o RL sobre una GPU unica de gran memoria (A100/H100 de 80 GB) sin el overhead de 39,1 GiB de RAM de CPU.
- Despliegue en GPU de 16 GB y Mac de 24 GB o mas: la cuantizacion Q3_K_XL ocupa 15,52 GB en un solo archivo (13,69 GiB de VRAM) y alcanza 232 tok/s de mediana y 274 tok/s de pico en una RTX 4090, lo que permite servir el modelo en estaciones de trabajo consumer.
- Evaluacion de QA sobre conocimiento general: en escenarios donde las respuestas se pueden fundamentar con recuperacion (RAG) en lugar de conocimiento cerrado, el modelo mantiene un rendimiento cercano al stock en razonamiento, matematicas, codigo y vision.
- Procesamiento de documentos con vision en servidores sin GPU de gran memoria: al reducir la RAM de CPU en un 97,5 % (o 99 % en Q3), se puede desplegar en nodos con memoria de sistema limitada donde el modelo stock no cabria.

## Benchmarks y rendimiento

| Metrica | Stock Qwen4 BF16 (+41 GB PLE) | TableFree BF16 | TableFree Q3_K_XL |
|---|---:|---:|---:|
| Disco total | 112,81 GB | 71,81 GB (-41 GB) | 15,52 GB (7,3x menor) |
| RAM PLE en CPU | 39,1 GiB | 0,97 GiB (-97,5 %) | 0,40 GiB (-99,0 %) |
| Velocidad MTP-2 misma GPU | 110,1 tok/s (1,00x) | 161,7 tok/s (+47 %) | 201,1 tok/s (1,83x) |
| ChartQA Vision (100) | 93,0 % (93/100) | 93,0 % (100 % rec.) | 94,0 % (101 % rec.) |
| AIME 2025 (30, high, 64K) | 93,3 % (28/30) | 76,7 % a 32K | 90,0 % (27/30) |
| GPQA-Diamond | 86,9 % (oficial) | 74,0 % a 32K | 86,4 % (159/184) |
| TriviaQA | 80,2 % | 57,3 % | no disponible |

Las evaluaciones comparativas se midieron con llama.cpp stock (commit 9aeaa88), `--reasoning-effort high`, tope de 65.536 tokens y seed=101. En la evaluacion BF16 emparejada de 488 items a 32K con vLLM, TableFree BF16 retuvo un 81,8 % frente al 86,8 % del stock en 296 items no triviales, con un 4,9 % menos de tokens. En la cuantizacion Q3_K_XL se reporta un 98,75 % de recuperacion emparejada.

## Requisitos de hardware

- VRAM estimada: BF16 requiere aproximadamente 72,7 GB de pesos; Q3_K_XL requiere 13,69 GiB de VRAM (archivo de 15,52 GB); Q4_K_XL y Q8_K_XL no tienen cifra de VRAM publicada.
- GPU recomendadas: BF16 en A100 u H100 de 80 GB para una sola GPU; Q3_K_XL en RTX 4090 (24 GB) con 232 tok/s de mediana y 274 tok/s de pico.
- Cabe en GPU consumer: si, la cuantizacion Q3_K_XL cabe en GPUs de 16 GB y en Macs de 24 GB o mas.
- Opciones de despliegue: vLLM, transformers y llama.cpp (compatibilidad 100 % con los tres); el repo companion incluye `mmproj-BF16` para el codificador visual en llama.cpp.
- Latencia y throughput: 161,7 tok/s en BF16 TableFree frente a 110,1 tok/s del stock con MTP-2 en la misma GPU; 201,1 tok/s en Q3_K_XL con llama.cpp (1,83x respecto al stock).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (stock) | ~36B en pesos mas tabla PLE de 20,5B | no disponible | AIME 2025 93,3 %, GPQA-D 86,9 %, ChartQA 93,0 %, TriviaQA 80,2 % | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-TableFree (BF16) | 36.321.774.192 | no disponible | ChartQA 93,0 %, AIME 2025 76,7 % a 32K, GPQA-D 74,0 % a 32K | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-TableFree Q3_K_XL | no disponible (cuantizado de 35B-A3B) | no disponible | AIME 2025 90,0 %, GPQA-D 86,4 %, ChartQA 94,0 % | Apache 2.0 | Hugging Face (wolledotai) |
| Unsloth UD-Q3_K_XL (stock Qwen4) | no disponible | no disponible | referencia de tamano: TableFree Q3 es 2,0x menor | no disponible | Hugging Face |

## Limitaciones y advertencias

- La eliminacion de la tabla PLE degrada el conocimiento cerrado de nombres propios: TriviaQA cae de 80,2 % a 57,3 % en BF16, por lo que no es adecuado para tareas de trivia o QA factual sin recuperacion externa.
- En evaluaciones BF16 a 32K, AIME 2025 baja a 76,7 % y GPQA-D a 74,0 %, frente al 93,3 % y 86,9 % del stock; las cifras altas de AIME (90,0 %) y GPQA-D (86,4 %) corresponden a la cuantizacion Q3_K_XL con tope de 64K.
- La perplejidad aumenta ligeramente respecto al stock (4,76 frente a 4,6 en BF16; 4,82 y 4,92 en Q4 y Q3), lo que indica una pequena perdida de modelado de lenguaje.
- Las cuantizaciones Q3_K_XL y Q4_K_XL son QAD personalizado, no PTQ estandar; conviene validar el comportamiento en el dominio concreto antes de produccion.
- No se dispone de informacion sobre idiomas soportados ni sobre sesgos conocidos del modelo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen/Qwen4-35B-A3B y conviene revisar las condiciones del modelo base.
- El repositorio tiene 133 descargas y 10 likes en el momento de la consulta; es un ajuste comunitario con validacion limitada fuera de los benchmarks publicados por el autor.
- Riesgo de alucinacion: no se han publicado tasas especificas de alucinacion en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gr0010/Qwen4-35B-A3B-TableFree
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF companion (15,5 GB): https://huggingface.co/wolledotai/Qwen4-35B-A3B-TableFree-GGUF
- WolleAI: https://wolle.ai
- Hilo en X: https://x.com/grdotbio/status/2131421996013490547
- gr.bio: https://gr.bio
- Equipo Qwen en Hugging Face: https://huggingface.co/Qwen
