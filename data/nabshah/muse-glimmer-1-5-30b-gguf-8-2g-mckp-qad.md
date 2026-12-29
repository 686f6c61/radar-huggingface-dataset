# nabshah/Muse-Glimmer-1.5-30B-GGUF-8.2G-MCKP-QAD

## Resumen
Muse-Glimmer-1.5-30B-GGUF-8.2G-MCKP-QAD es una cuantización GGUF ultradensa de tipo IQ2 creada por nabshah sobre el modelo base meta-models/Muse-Glimmer-1.5-30B (27.854.794.240 parámetros en el backbone de texto). Con 8.154 GiB (8.755 GB) y una media de 2,5108 bits por peso, está diseñada para ejecutarse íntegramente en Mac de Apple Silicon con 16 GB de RAM unificada y en GPUs consumer de 12 a 16 GB con margen de 3,5 a 4 GiB para caché KV.

El problema que resuelve es empaquetar un modelo de 27,9B de parámetros con capacidades de razonamiento, código y uso de herramientas en un archivo menor de 9 GB. Para ello combina asignación de bits mediante problema de mochila de opción múltiple (MCKP) guiada por KLD por tensor, calibración imatrix intercalada en cuatro dominios y destilación de escalas (Scale-QAD) contra un profesor BF16 con los códigos de libro IQ2/IQ3 congelados.

Es relevante para desarrolladores con hardware limitado que quieran probar un modelo de razonamiento de 27,9B en local: el autor declara 27/30 (90,00%) en AIME 2026 con contexto de 131K y un KLD medio de 0,13348 y una coincidencia Top-1 del 88,49% frente al profesor BF16. El repo tiene 0 descargas y 0 me gusta, por lo que la validación externa es inexistente.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la model card (preserva la arquitectura nativa `muse_glimmer` del modelo base) |
| Parametros totales | 27.854.794.240 (backbone de texto, según metadatos del Hub); el autor indica 27,7B |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible como valor nominal; en pruebas se usa contexto de 131K y la configuración de ejemplo abre 32.768 tokens |
| Tipos de cuantizacion | GGUF mixto a 2,51 bpw: `q8_0` en las 104 proyecciones K/V, `iq3_s`/`iq3_xxs` en capas críticas de atención y salida, `iq2_s`/`iq2_xs`/`iq2_xxs` en el grueso, `iq4_xs` en `lm_head`, `iq3_xxs` en `token_embd` |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`llama.cpp`); compatible con el archivo `mmproj` de visión y con el archivo de decodificación especulativa DFlash-2 |

## Arquitectura y entrenamiento
La ficha del modelo no describe la arquitectura del modelo base más allá de indicar que el GGUF preserva la nativa `muse_glimmer` y que el backbone de texto tiene 27,7B de parámetros. La cuantización se realizó en tres pasos: primero, una asignación MCKP de bits basada en la sensibilidad KLD de extremo a extremo medida en los 416 pesos lineales sobre prosa, matemáticas, código y JSON de uso de herramientas bajo un presupuesto de 8,18 GiB; segundo, un `llama-imatrix` intercalado de cuatro dominios calculado sobre 64 fragmentos intercalados de WikiText-2, GSM8K y MBPP (1.574 documentos); tercero, una destilación de escalas FP16 por superbloque (parámetros `d` y `dmin`) contra el profesor BF16 sobre 768 secuencias, manteniendo congeladas las asignaciones discretas de código, lo que según el autor reduce el KLD de WikiText-2 en un 15,7% (de 0,26914 a 0,22701). No hay información sobre datos de entrenamiento del modelo original, número de tokens ni si se aplicó RLHF o DPO.

## Capacidades
- Generación de texto conversacional según el pipeline declarado (`text-generation`).
- Razonamiento matemático de cadena larga: los benchmarks declarados corresponden a AIME 2026 con contexto de 131K y `reasoning_effort=xhigh`.
- Generación de código, evaluada en el protocolo de cuantización con MBPP.
- Uso de herramientas y salida JSON, validado en el cuarto dominio de la evaluación de fidelidad.
- Clasificación del modelo como apto para *tool-use* y "reasoning" en las etiquetas del repo.
- Compatibilidad con visión y vídeo mediante el archivo `mmproj` opcional de 1,66 GB, y con decodificación especulativa DFlash-2 mediante un archivo de 1,88 GB; ambos se distribuyen en el repositorio de Meta, no en este.
- Capacidades multilingües: no disponible.

## Casos de uso
- Ejecución local de un modelo de 27,9B en un Mac con 16 GB de RAM unificada: el autor reporta 12,32 s de carga, 23,04 tok/s de prefill y 6,57 tok/s de decodificación en un M1 Pro con `-ngl 99`, por lo que sirve para asistentes de escritorio con privacidad total.
- Razonamiento matemático de larga cadena en local: el modelo mantiene cadenas de razonamiento extendidas con 90% de acierto declarado en AIME 2026, útil para prototipar solucionadores de problemas competicionales sin GPU de datacenter.
- Asistente de código en un portátil con GPU de 12 a 16 GB: el archivo deja margen de caché KV para 32K de contexto y se usa con `llama-server` como endpoint compatible con OpenAI.
- Generación estructurada y llamadas a herramientas: el KLD de 0,09503 y la coincidencia Top-1 de 90,68% en el dominio JSON indican que la cuantización admite salidas estrictas con probabilidad distribuible nativamente, y el servidor soporta plantillas Jinja.
- Servidores privados con presupuesto de memoria constante: empaquetado a 2,51 bpw permite servir el modelo junto a un `mmproj` de 1,66 GB en una única máquina de 16 GB.
- Análisis de documentos largos o vídeo: con el archivo `mmproj` y hasta 131K de contexto se pueden procesar transcripciones extensas y vídeo en paralelo a la generación de texto, siempre que la máquina tenga memoria para el `mmproj` y la caché KV.
- Investigación sobre cuantización extrema: el repo incluye el JSON de AIME 2026 y las métricas de fidelidad para reproducir comparativas de KLD, útil para evaluar técnicas IQ2/MCKP.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados).

| Benchmark | Metrica | Resultado |
|---|---|---|
| AIME 2026 (`MathArena/aime_2026`, 131K ctx, `xhigh`) | accuracy Pass@1 | 90,00% (27/30, `trunc=1`) |
| Fidelidad de cuantización, media 4 dominios (512 ctx, vocabulario completo) | KLD media | 0,13348 |
| Fidelidad de cuantización, media 4 dominios | Top-1 agreement | 88,49% |
| Math CoT | KLD / Top-1 | 0,06964 / 91,81% |
| Código (MBPP) | KLD / Top-1 | 0,13026 / 90,14% |
| Tool / JSON | KLD / Top-1 | 0,09503 / 90,68% |
| Prosa (WikiText-2) | KLD / Top-1 | 0,23901 / 81,34% |

Comparativa tal como la publica el autor (los conjuntos de evaluación de KLD difieren ligeramente entre repositorios):

| Modelo / cuantización | Formato | Tamano (GB / GiB) | KLD multi-dominio | Top-1 | Código KLD / Top-1 | AIME 2026 |
|---|---|---|---|---|---|---|
| AtomicChat GSQ-RCO IQ2_XXS_S | GGUF | 7,95 / 7,40 | 0,313 (texto) | 81,5% | 0,319 / 82,3% | — |
| AtomicChat RCO IQ2_XXS_RM | GGUF | 8,70 / 8,10 | 0,194 (texto) | 85,0% | 0,210 / 85,6% | — |
| magnitudedev IQ2_XXS (QAD) | GGUF | 8,63 / 8,03 | 0,1381 (6 dominios) | 88,45% | — | — |
| **Este repo: 8.2G-MCKP-ScaleQAD** | GGUF (2,51 bpw) | 8,76 / 8,15 | 0,1335 (4 dominios) | 88,49% | 0,1303 / 90,14% | 90,0% (pass@1) |
| oracomputing Ora-2.5bpw (v2) | GGUF (2,55 bpw) | 8,88 / 8,27 | — (PPL WT2 9,41) | — | — | 95,4% (avg@8) |
| unsloth UD-IQ2_XXS | GGUF | 10,74 / 10,00 | 0,067 | — | — | 97,1% (avg@8) |
| ISTA-DASLab GSQ-RCO-IQ2_XS | GGUF | 10,99 / 10,23 | — | — | — | 94,2% (avg@8) |

## Requisitos de hardware
- El archivo pesa 8,154 GiB (8,755 GB) y el repositorio completo 8,8 GB; el autor indica que cabe holgadamente en Mac de Apple Silicon con 16 GB de RAM unificada y en GPU de 12 a 16 GB.
- En un M1 Pro de 16 GB con Metal y `-ngl 99`: 12,32 s de carga, 23,04 tok/s de prefill y 6,57 tok/s de decodificación, con 0 reasignaciones de grafo.
- Se menciona `16gb-ram` y `apple-silicon`/`metal` en las etiquetas; no se recomienda ninguna GPU concreta de NVIDIA.
- Para contexto de 32K se necesita memoria adicional para la caché KV: el autor declara 3,5 a 4 GiB de margen en máquinas de 16 GB.
- Archivos opcionales que suman consumo: `mmproj-Muse-Glimmer-1.5-30B-INT4.gguf` (1,66 GB) para visión/vídeo y `dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf` (1,88 GB) para decodificación especulativa DFlash-2.
- Despliegue con `llama.cpp`: se da ejemplo de `llama-server -m ... --jinja -ngl 99 -fa on -c 32768 --temp 1.0 --top-p 0.95 --top-k 64` y de `llama-completion` con `-ngl 99 -no-cnv -c 4096`.
- No hay datos de despliegue con vLLM, TGI u Ollama ni de throughput en GPU.

## Comparativa con modelos similares

| Aspecto | Este repo | oracomputing Ora-2.5bpw (v2) | unsloth UD-IQ2_XXS | ISTA-DASLab GSQ-RCO-IQ2_XS |
|---|---|---|---|---|
| Tamano | 8,76 GB / 8,15 GiB | 8,88 GB / 8,27 GiB | 10,74 GB / 10,00 GiB | 10,99 GB / 10,23 GiB |
| Bitrate | 2,51 bpw | 2,55 bpw | No disponible | No disponible |
| KLD | 0,1335 (4 dominios) | No disponible (PPL WT2 9,41) | 0,067 | No disponible |
| AIME 2026 | 90,0% pass@1 | 95,4% avg@8 | 97,1% avg@8 | 94,2% avg@8 |
| Licencia | Apache-2.0 | No disponible | No disponible | No disponible |

Nota: el autor advierte de que los conjuntos de KLD y las métricas de AIME no son directamente comparables (pass@1 frente a avg@8).

## Limitaciones y advertencias
- Cuantización a 2,51 bpw: el propio autor reporta Top-1 de 81,34% y KLD de 0,23901 en prosa (WikiText-2), el dominio con más degradación; el rendimiento en texto generalista es inferior al de cuantizaciones de 3 o 4 bits.
- Todos los benchmarks son autodeclarados y no verificados; el repo tiene 0 descargas y 0 me gusta, sin validación independiente.
- La comparativa con otras cuantizaciones usa métricas heterogéneas (4 dominios frente a 6 dominios, pass@1 frente a avg@8) y no permite concluir superioridad.
- La licencia Apache-2.0 del repo de cuantización no informa por sí sola de las condiciones del modelo base; conviene revisar la ficha de `meta-models/Muse-Glimmer-1.5-30B` antes de uso comercial.
- No se documentan idiomas soportados, sesgos, ni riesgos de alucinación.
- El uso de visión y decodificación especulativa depende de archivos externos del repositorio de Meta; hay que descargarlos y verificar compatibilidad con la versión de `llama.cpp`.
- No hay resultados de benchmarks de la cuantización en HumanEval, GSM8K, MMLU ni en conjuntos multilingües.
- El contexto nominal no está documentado; el límite práctico depende de la memoria disponible para la caché KV.

## Enlaces
- Hugging Face: https://huggingface.co/nabshah/Muse-Glimmer-1.5-30B-GGUF-8.2G-MCKP-QAD
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF y archivos complementarios (visión y decodificación especulativa): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Dataset de evaluación citado: MathArena/aime_2026 (no se proporciona URL directa en la información disponible)
- Repositorio de `llama.cpp`: no se proporciona URL en la información disponible
