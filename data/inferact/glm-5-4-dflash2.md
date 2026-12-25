# Inferact/GLM-5.4-DFlash2

## Resumen

GLM-5.4-DFlash2 es un modelo borrador (draft model) de 1.921.442.432 parámetros en BF16 desarrollado por Inferact para acelerar la inferencia de GLM-5.4 mediante decodificación especulativa. No es un modelo generativo independiente: su función es proponer bloques de tokens candidatos que el modelo verificador (GLM-5.4) valida en paralelo, reduciendo el número de pasos de decodificación necesarios.

El borrador se entrenó con la librería Speculators del proyecto vLLM y utiliza los estados ocultos de cinco capas del verificador (82, 88, 94, 100 y 106) para proponer siete tokens en paralelo por paso de verificación. La arquitectura combina cinco capas decodificadoras Qwen3 con convoluciones locales y una ventana de atención deslizante de 2.048 tokens, lo que mantiene el coste computacional del borrador muy por debajo del del modelo base.

Su relevancia práctica radica en que permite aumentar la longitud de aceptación (tokens generados por paso de verificación) de forma medible: entre 5,3 y 6,4 tokens en tareas de código y matemáticas, y en torno a 3,8 de media en el conjunto SPEED-Bench, con resultados medidos incluso con ventanas de contexto de hasta 1.048.033 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | 5 capas decodificadoras Qwen3 con convoluciones locales; atención con 96 cabezas de consulta, 12 cabezas KV, dimensión de cabeza 64 y ventana deslizante de 2.048 tokens |
| Parametros totales | 1.921.442.432 (BF16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de atención local de 2.048 tokens en el borrador; el verificador GLM-5.4 soporta hasta 1.048.576 tokens según las pruebas de MRCR |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; el ejemplo de vLLM usa `kv_cache_dtype: auto` en el borrador) |
| Idiomas soportados | No disponibles (el borrador opera sobre el vocabulario del verificador, 154.880 entradas) |
| Licencia | other |
| Formato de pesos | safetensors (librería `speculators`, con `custom_code`) |

Otros datos técnicos relevantes: tamaño de oculto 6.144, FFN de 12.288, vocabulario de 154.880 entradas con token de máscara ID 154856, selector de candidatos de rango 256 con top 16 candidatos, bloque de borrador de un ancla más siete predicciones (`sample_from_anchor=false`).

## Arquitectura y entrenamiento

El borrador es un transformer ligero de cinco capas Qwen3 con convoluciones locales, diseñado para consumir los estados ocultos intermedios del verificador GLM-5.4 en las capas 82, 88, 94, 100 y 106. A partir de esas representaciones propone un bloque de un token ancla y siete predicciones en paralelo, con un selector de candidatos que reduce el espacio de búsqueda a rango 256 y top 16 candidatos. La atención usa 96 cabezas de consulta y 12 cabezas KV con dimensión 64 y ventana deslizante de 2.048 tokens, lo que limita el coste por paso.

El entrenamiento se realizó con la librería Speculators del proyecto vLLM, orientada específicamente a producir modelos borradores para decodificación especulativa. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; esos datos figuran como no disponibles. La innovación principal es el esquema DFlash2: verificación en bloque con muestreo probabilístico del borrador (`draft_sample_method: probabilistic`) y rechazo por bloque (`rejection_sample_method: block`), con siete propuestas por paso y verificación adaptativa desactivada en las mediciones publicadas.

## Capacidades

- Decodificación especulativa para GLM-5.4: propone hasta siete tokens por paso de verificación, con longitudes de aceptación medidas entre 2,96 y 6,41 según la tarea.
- Aprovechamiento de estados ocultos de cinco capas del verificador como entrada, lo que alinea las propuestas con la distribución del modelo base.
- Integración nativa con vLLM mediante `speculative-config` con método `dflash`.
- Funcionamiento con contextos largos: se midió aceptación con prompts de hasta 1.048.033 tokens en el conjunto MRCR de ocho agujas.
- No es un modelo de propósito general: no genera texto de forma autónoma, no tiene capacidades de visión, audio ni tool calling propias, y no se le atribuyen habilidades multilingües independientes más allá de las del verificador sobre el que opera.
- El vocabulario de 154.880 entradas y el token de máscara 154856 están fijados por el verificador GLM-5.4.

## Casos de uso

- Servicio de inferencia de GLM-5.4 en producción con vLLM: configurando `speculative-config` con método `dflash` y `num_speculative_tokens: 7`, el borrador reduce el número de pasos de decodificación y aumenta el throughput del verificador, con especial beneficio en cargas de código y matemáticas donde la aceptación supera el 60 %.
- Generación de código asistida en IDE o pipelines de CI/CD: en HumanEval la longitud de aceptación es de 5,9775 y en MBPP de 5,2992, por lo que tareas de autocompletado y generación de parches se benefician de forma directa.
- Razonamiento matemático por lotes: en GSM8K se alcanza una longitud de aceptación de 6,4076 con un 77,25 % de aceptación de borrador, lo que hace rentable el procesamiento de grandes volúmenes de problemas aritméticos.
- Sistemas RAG con contexto extenso: en la categoría RAG de SPEED-Bench la aceptación es del 61,02 % y la longitud de 5,2712; además, las pruebas de MRCR confirman aceptación estable (53,8 %–65,14 %) con prompts de hasta 1.048.033 tokens, adecuado para resúmenes y QA sobre documentación larga.
- Resumen de documentos: la categoría Summarization de SPEED-Bench registra 5,2240 de longitud de aceptación y 60,34 % de aceptación, útil en pipelines de procesamiento documental.
- Despliegue multi-cliente con contextos largos: las mediciones de MRCR se hicieron con dos clientes concurrentes y ventanas de 1.048.576 tokens, lo que respalda escenarios de servicio con concurrencia moderada y prompts muy largos.
- Tareas multilingües sobre GLM-5.4: la categoría Multilingual de SPEED-Bench obtiene 4,9851 de longitud de aceptación y 56,93 % de aceptación, por lo que el borrador mantiene su eficiencia en cargas no inglesas del verificador.

## Benchmarks y rendimiento

Los datos publicados miden eficiencia de decodificación (longitud de aceptación y tasa de aceptación), no precisión de tarea. La longitud de aceptación es un token del verificador más los tokens de borrador aceptados por paso de verificación.

| Benchmark | Peticiones | Longitud de aceptación | Aceptación de borrador | Pos 1 | Pos 7 |
|---|---:|---:|---:|---:|---:|
| GSM8K | 1.319 | 6,4076 | 77,25 % | 94,04 % | 61,34 % |
| HumanEval | 164 | 5,9775 | 71,11 % | 91,97 % | 53,06 % |
| MATH-500 | 500 | 5,6638 | 66,63 % | 88,83 % | 48,73 % |
| MBPP | 500 | 5,2992 | 61,42 % | 88,58 % | 39,26 % |
| MT-Bench | 160 | 3,8672 | 40,96 % | 78,84 % | 17,19 % |

SPEED-Bench (split cualitativo, 880 conversaciones y 1.138 peticiones):

| Categoría | Peticiones | Longitud de aceptación | Aceptación de borrador |
|---|---:|---:|---:|
| Coding | 89 | 5,1012 | 58,59 % |
| Humanities | 88 | 3,4053 | 34,36 % |
| Math | 98 | 3,7576 | 39,39 % |
| Multilingual | 80 | 4,9851 | 56,93 % |
| QA | 80 | 3,8547 | 40,78 % |
| RAG | 105 | 5,2712 | 61,02 % |
| Reasoning | 190 | 4,2124 | 45,89 % |
| Roleplay | 158 | 2,9586 | 27,98 % |
| STEM | 86 | 3,6625 | 38,04 % |
| Summarization | 80 | 5,2240 | 60,34 % |
| Writing | 84 | 3,4445 | 34,92 % |
| Pooled | 1.138 | 3,8125 | 40,18 % |

MRCR de ocho agujas con contexto de 1.048.576 tokens y dos clientes concurrentes (prompt más largo: 1.048.033 tokens):

| Tokens de prompt | Peticiones completadas | Longitud de aceptación | Aceptación de borrador |
|---|---:|---:|---:|
| 0–8.192 | 107 | 5,5599 | 65,14 % |
| 8.193–16.384 | 95 | 4,8567 | 55,10 % |
| 16.385–32.768 | 98 | 4,8328 | 54,75 % |
| 32.769–65.536 | 99 | 4,7724 | 53,80 % |

Las 2.643 peticiones de las pruebas de aceptación por posición se completaron con éxito. Con ponderación equitativa por categoría en AIPerf, la longitud media de aceptación es de 4,17.

## Requisitos de hardware

- VRAM del borrador en BF16: aproximadamente 3,8 GB de pesos (el repositorio ocupa 3,8 GB), más las cachés KV del borrador y los estados ocultos de cinco capas del verificador que deben retenerse.
- El borrador en sí cabe en cualquier GPU de consumo con 8 GB o más (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090), aunque el requisito dominante es la memoria del verificador GLM-5.4.
- El ejemplo oficial de vLLM usa `--tensor-parallel-size 8` con `--max-model-len 32768` y `--max-num-seqs 128`, lo que implica un despliegue multi-GPU de gama alta (A100, H100 u equivalentes) para el conjunto verificador más borrador.
- Backends de atención indicados en la configuración: `FLASHINFER_MLA_SPARSE` para el verificador y `FLASH_ATTN` para el borrador; `kv_cache_dtype: nvfp4_ds_mla` en el verificador y `auto` en el borrador.
- Opciones de despliegue: vLLM con soporte de Speculators y `speculative-config` con método `dflash`. No se documentan integraciones con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras absolutas de tokens por segundo ni de latencia; la mejora se expresa en longitud de aceptación (hasta 6,4076 tokens por paso de verificación en GSM8K, frente a 1 sin decodificación especulativa).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inferact/GLM-5.4-DFlash2 | 1.921.442.432 (BF16) | Ventana local de 2.048 tokens en el borrador; verificador hasta 1.048.576 | Borrador de decodificación especulativa (DFlash2, 7 tokens por paso) | other | Hugging Face, 238 descargas, 4 likes |
| zai-org/GLM-5.4 | No disponible en la información | Hasta 1.048.576 tokens (según pruebas MRCR) | Modelo verificador de propósito general | No disponible | Hugging Face |
| Otros borradores del ecosistema Speculators | No disponible | No disponible | Borradores de decodificación especulativa | No disponible | No disponible |

No se dispone de datos de otros borradores comparables en la información proporcionada, por lo que la comparación cuantitativa con alternativas de la misma categoría figura como no disponible.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el verificador GLM-5.4 y el soporte de Speculators en vLLM no puede generar texto; no debe desplegarse como modelo de chat.
- Los benchmarks publicados miden aceptación de borrador y longitud de aceptación, no precisión de tarea; la model card indica explícitamente que la precisión no se puntuó.
- Dependencia de capas concretas del verificador (82, 88, 94, 100 y 106): cualquier cambio de versión o de checkpoint de GLM-5.4 puede invalidar las entradas esperadas.
- La aceptación cae de forma marcada en tareas creativas y de rol: Roleplay registra 27,98 % de aceptación y 2,9586 de longitud, y Writing 34,92 % y 3,4445, por lo que el beneficio es limitado en esos casos.
- En MT-Bench la aceptación es del 40,96 % con longitud 3,8672, inferior a las tareas de código y matemáticas.
- Licencia `other`: no se detallan en la información disponible los términos de uso comercial, por lo que deben revisarse antes de un despliegue en producción.
- Idiomas soportados no disponibles; el comportamiento multilingüe depende del verificador.
- La ventana de atención del borrador es de 2.048 tokens; el rendimiento en contextos muy largos depende de los estados ocultos que proporcione el verificador y de la configuración de vLLM.
- El repositorio usa `custom_code`, lo que exige confiar en el código remoto al cargar el modelo.
- El despliegue de referencia requiere 8 GPUs en paralelo tensorial, lo que excluye entornos de una sola GPU de gama alta para el conjunto completo.
- No se publican cifras de latencia ni de throughput absolutas, solo métricas relativas de aceptación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Inferact/GLM-5.4-DFlash2
- Modelo base GLM-5.4: https://huggingface.co/zai-org/GLM-5.4/tree/e123c583d8cea643b7fec941d9b4b925a4ca4c2b
- Librería Speculators (vLLM): https://github.com/vllm-project/speculators
- Dataset MRCR (OpenAI): https://huggingface.co/datasets/openai/mrcr/tree/f4c69fae7cf81f7ca26b9fee34b392a50f6b8a1d/8needle
- Resultados por categoría y posición (SPEED-Bench): eval/speed_bench_qualitative.csv en el repositorio del modelo
- Medias por categoría de AIPerf: eval/acceptance_length_by_category.csv y eval/acceptance_rate_by_category.csv en el repositorio del modelo
