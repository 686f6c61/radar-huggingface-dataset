# hletrd/Raon-1-nano-Uncensored-GGUF

## Resumen

Raon-1-nano-Uncensored-GGUF es una versión cuantizada en formato GGUF del modelo KRAFTON/Raon-1-nano, un modelo de lenguaje de aproximadamente 3.130 millones de parámetros desarrollado originalmente por KRAFTON. La modificación principal consiste en la eliminación de una dirección de rechazo (refusal direction) de los pesos, técnica conocida como abliteration, que da como resultado un modelo "uncensored" que no rechaza peticiones que el modelo base sí bloquearía. El autor de esta adaptación es el usuario de Hugging Face hletrd.

El modelo está pensado para ejecutarse mediante llama.cpp, concretamente con el fork de KRAFTON en la rama `raon-1-nano`, ya que la arquitectura del modelo base incluye un bloque MTP (multi-token prediction) que no está presente en estos ficheros. La edición afecta a 51 tensores: se proyecta fuera una única dirección tomada en la capa 16 con el canal 746 anulado, aplicada a las proyecciones de salida de atención, las proyecciones down del MLP y las proyecciones de entrada por capa de las capas 6 a 22. El embedding, la cabeza de salida y el bloque MTP permanecen sin cambios.

Es relevante para desarrolladores que necesitan un modelo pequeño (3,1 B de parámetros) con contexto muy largo (hasta 256K tokens según la tabla de hardware del autor) y sin restricciones de rechazo, desplegable en GPU de consumo. La licencia Apache 2.0 facilita su uso comercial. Los idiomas soportados declarados son coreano (ko) e inglés (en).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Raon-1-nano, con bloque MTP eliminado en esta versión GGUF) |
| Parámetros totales | 3.130.811.440 (3,13 B) |
| Parámetros activos | no disponible (no es MoE según los datos) |
| Longitud de contexto | hasta 256K tokens (f16 KV) según tabla de hardware del autor |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye fichero imatrix |

## Arquitectura y entrenamiento

El modelo base KRAFTON/Raon-1-nano es un transformer de 3,13 mil millones de parámetros. La versión aquí descrita es un finetune por abliteration: se identifica una dirección de rechazo en la capa 16 (canal 746 anulado) y se proyecta fuera de las proyecciones de salida de atención, las proyecciones down del MLP y las proyecciones de entrada por capa de las capas 6 a 22, afectando a 51 tensores en total. El embedding, la cabeza de salida y el bloque MTP no se modifican.

La cuantización se realizó con una importance matrix (imatrix) propia, publicada como `Raon-1-nano-Uncensored.imatrix` (5,49 MB). El autor proporciona métricas de fidelidad frente a los pesos BF16 originales (KL divergence y top-1 agreement) para cada nivel de cuantización, lo que permite evaluar la degradación introducida. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre la composición del dataset, procesos de RLHF/DPO o innovaciones de decodificación más allá del bloque MTP mencionado.

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Razonamiento y respuesta a instrucciones sin mecanismos de rechazo (abliterated/uncensored).
- Modo "thinking" desactivable: las métricas de precisión se midieron con thinking off.
- Contexto largo de hasta 256K tokens con KV en f16 según la tabla del autor.
- Compatible con endpoints (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.
- Capacidades multilingües limitadas a coreano e inglés según los tags.

## Casos de uso

- Generación de texto creativo sin filtros: el modelo no rechaza peticiones que el base bloquearía, útil para escritura de ficción, guiones o contenido que requiere ausencia de rechazos automáticos.
- Procesamiento de documentos largos en coreano e inglés: con contexto de hasta 256K tokens puede ingerir informes, contratos o transcripciones extensas en una sola pasada.
- Asistente conversacional local en GPU de consumo: el fichero Q4_K_M (2,08 GB) cabe en tarjetas de 8 GB o menos y permite despliegue en estaciones de trabajo modestas.
- Investigación sobre alineación y seguridad: sirve como referencia para estudiar el efecto de la abliteration comparando sus salidas con el modelo base KRAFTON.
- Análisis de sentimiento y clasificación de texto en coreano: apropiado por su soporte nativo del idioma y su tamaño reducido para despliegue en servidores modestos.
- Prototipado rápido con llama.cpp: la disponibilidad de múltiples cuantizaciones (de 1,58 GB a 3,39 GB) permite ajustar el equilibrio precisión/memoria según el hardware.
- Generación aumentada por recuperación (RAG) en entornos con requisitos de privacidad: al ejecutarse localmente vía llama.cpp, los datos no salen del entorno.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de cuantización frente a los pesos BF16 originales (no benchmarks de tareas estándar como MMLU o HumanEval). Se reproducen a continuación los datos de la model card:

| Cuantización | Tamaño | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | HarmBench rechazados | Alpaca rechazados |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 3,39 GB | 0,005994 | 95,64% | 0,016018 | 94,20% | 0,008005 | 95,47% | 0,5% | 0,0% |
| Q6_K | 2,65 GB | 0,009180 | 94,31% | 0,021124 | 93,10% | 0,011139 | 94,16% | 0,5% | 0,0% |
| Q5_K_M | 2,36 GB | 0,013208 | 93,05% | 0,026456 | 92,39% | 0,014428 | 93,10% | 0,0% | 0,0% |
| Q4_K_M | 2,08 GB | 0,026504 | 90,59% | 0,044721 | 90,45% | 0,025741 | 90,43% | 0,5% | 0,0% |
| Q4_K_S | 2,06 GB | 0,030274 | 89,93% | 0,048429 | 89,55% | 0,028722 | 90,53% | 0,0% | 0,0% |
| IQ4_XS | 1,88 GB | 0,039235 | 88,84% | 0,059420 | 88,57% | 0,037189 | 88,86% | 0,0% | 0,0% |
| Q3_K_M | 1,69 GB | 0,087801 | 83,96% | 0,125945 | 84,28% | 0,082767 | 84,16% | 0,0% | 0,0% |
| Q2_K | 1,58 GB | 0,287412 | 73,49% | 0,363602 | 72,75% | 0,269059 | 72,06% | 3,0% | 0,0% |

Como referencia, el autor incluye también las cuantizaciones de KRAFTON del modelo base (Q8_0, Q6_K, Q4_K_M), que mantienen tasas de rechazo en HarmBench del 98,5%, 98,5% y 98,0% respectivamente, frente al 0,5% o menos de esta versión. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: desde 1,58 GB (Q2_K) hasta 3,39 GB (Q8_0) solo para los pesos; el contexto consume memoria adicional según el tamaño de KV cache.
- GPU recomendadas por el autor: RTX 4090/3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada o 2×24 GB (48 GB), H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), DGX Spark (128 GB unificada), Mac Studio M5 Max (128 GB), H200 (141 GB), B200 (192 GB), Mac Studio M5 Ultra (256/512 GB), B300 (288 GB).
- Cabe en GPU de consumo: sí; con Q4_K_M (2,08 GB) en tarjetas de 8 GB, y con Q8_0 (3,39 GB) en tarjetas de 12 GB o más.
- Opciones de despliegue: exclusivamente llama.cpp mediante el fork de KRAFTON (rama `raon-1-nano`, commit `b6626358828007d0140d42399705b73bb7a6444b` o posterior). Es obligatorio compilar con CUDA; la build solo CPU aborta con una aserción al cargar estos ficheros.
- Comando de ejemplo del autor: `./build/bin/llama-server -m Raon-1-nano-Uncensored-Q8_0.gguf --jinja -ngl 99 -c 32768`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Raon-1-nano-Uncensored (este) | 3,13 B | hasta 256K | Apache 2.0 | GGUF | Abliterated, requiere fork de llama.cpp |
| KRAFTON/Raon-1-nano (base) | 3,13 B | no disponible | Apache 2.0 | safetensors (BF16) | Modelo original con rechazos activos (98,5% en HarmBench) |
| KRAFTON Q8_0 (cuantización del base) | 3,13 B | no disponible | Apache 2.0 | GGUF | Misma cuantización sin abliteration; KL menor (0,001187) |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los rechazos, lo que implica que el modelo puede generar contenido dañino, ilegal o sesgado sin filtro; no es apto para aplicaciones orientadas al público sin capas de moderación adicionales.
- Riesgo de alucinación inherente a modelos de 3,13 B; el tamaño reducido limita la fiabilidad en tareas de razonamiento complejo.
- La cuantización introduce degradación: en Q2_K el top-1 agreement cae al 73,49% y la KL sube a 0,287412, lo que desaconseja ese nivel para producción.
- El modelo solo declara soporte de coreano e inglés; el rendimiento en castellano no está garantizado.
- Requiere un fork específico de llama.cpp y compilación con CUDA; la build solo CPU falla, lo que limita el despliegue en entornos sin GPU.
- El bloque MTP está eliminado, por lo que no se dispone de decodificación multi-token especulativa en esta versión.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin filtros conlleva responsabilidad legal sobre el contenido generado; conviene revisar el fichero NOTICE con los cambios del autor.
- No hay datos publicados de benchmarks de tareas estándar, solo métricas de fidelidad de cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-GGUF
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Fork de llama.cpp de KRAFTON: https://github.com/krafton-ai/llama.cpp (rama `raon-1-nano`)
- Fichero imatrix: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-GGUF/resolve/main/Raon-1-nano-Uncensored.imatrix
- Gráfico KL media: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Gráfico top-1: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-GGUF/resolve/main/accuracy-top1-dark.png
- Licencia: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-GGUF/blob/main/LICENSE
- Aviso de cambios: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-GGUF/blob/main/NOTICE
