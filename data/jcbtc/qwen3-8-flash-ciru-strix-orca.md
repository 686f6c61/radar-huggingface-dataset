# jcbtc/Qwen3.8-Flash-CIRU-STRIX-Orca

## Resumen

Qwen3.8-Flash-CIRU-STRIX-Orca es una conversión del checkpoint de investigación Qwen3.8-Flash-Next (publicado originalmente por Qwen) a un formato de expertos compacto, empaquetado en GGUF y optimizado para el runtime propietario CIRU v5 sobre hardware AMD Strix Halo (arquitectura RDNA 3.5, `gfx1151`). El autor de la conversión es `jcbtc`, y el modelo se distribuye con la licencia `qwen-community-1.0`. Se trata de un modelo de mezcla de expertos (MoE) con aproximadamente 125.900 millones de parámetros totales, capacidades de visión (pipeline `image-text-to-text`), contexto largo y decodificación especulativa mediante multi-token prediction (MTP).

La relevancia de esta ficha no reside en un nuevo modelo fundacional, sino en un artefacto de despliegue muy especializado: demuestra cómo llevar un MoE de gran tamaño a un APU de consumo (AMD Radeon 8060S con 128 GB de memoria unificada) manteniendo velocidades de prefill cercanas a los 2.000 tok/s y decodificación especulativa funcional. El repositorio ocupa 262,3 GB e incluye pesos GGUF, un borrador MTP Q8, ficheros de token-embedding paginados (`ple/`) y un proyector de visión.

Es importante subrayar que el modelo **no funciona con llama.cpp estándar ni con inferencia alojada en Hugging Face**: requiere el runtime CIRU v5 (versión recomendada v7.0.3) y almacenamiento local rápido para los ficheros `ple/`. Está orientado a un perfil muy concreto de desarrollador con hardware Strix Halo y disposición a compilar y mantener un runtime no estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer con capas GDN (recurrentes) y atención; decodificación especulativa MTP; visión multimodal |
| Parámetros totales | 125.875.774.336 (~125,9 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | hasta 384K en servicio concurrente (C4 384K, 4 slots); KV F16 a 256K en pruebas de decodificación especulativa |
| Tipos de cuantización | GGUF (Q5_K, Q5_1 en capas densas; formato de expertos compacto propio); borrador MTP en Q8; proyector de visión incluido |
| Idiomas soportados | no disponible |
| Licencia | `qwen-community-1.0` (etiquetada como `other` en el repo) |
| Formato de pesos | GGUF (compatible con llama.cpp solo a través del runtime CIRU v5) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-Flash-Next, un transformer de mezcla de expertos con 125,9 B de parámetros totales. La conversión de `jcbtc` reorganiza los expertos en un "formato compacto" propietario que solo el runtime CIRU v5 sabe interpretar, e incorpora componentes adicionales: un borrador MTP Q8 para decodificación especulativa multi-token, ficheros de token-embedding paginados (`ple/`) que se consultan desde disco durante el prefill, y un proyector de visión específico para el pipeline `image-text-to-text`. La arquitectura interna incluye 36 capas GDN (recurrentes, con convolución fusionada en prefill) y 47 matmuls de router MoE, según los detalles de optimización del runtime.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF/DPO en la información proporcionada. La model card se centra exclusivamente en el runtime y las optimizaciones de rendimiento, no en el proceso de entrenamiento. Las innovaciones técnicas destacables documentadas son de inferencia, no de entrenamiento: decodificación especulativa combinada `ngram-simple,draft-mtp` (PLD_SIZE_M=7), prefill denso INT8 WMMA por canal (`W8A8`, `CIRU_W8A8_PC=5`), router F16 WMMA de doble buffer, paginador `io_uring` de doble anillo para los ficheros PLE, y microbatching de 4K (`UBATCH_SIZE=4096`) para solapar la carga PLE de forma asíncrona.

## Capacidades

- Generación de texto conversacional multi-turno con contexto muy largo (hasta 384K en servicio concurrente de 4 slots).
- Razonamiento con modo "thinking" (thinking-on), validado en tareas de código, matemáticas y tool calling.
- Generación de código: la model card reporta 10/12 en pruebas de código con el runtime v7.0.3.
- Matemáticas: 10/10 en las pruebas internas del autor con v7.0.3.
- Tool calling / function calling: 8/8 en las pruebas internas del autor.
- Capacidades de visión: pipeline `image-text-to-text`, con prueba de visión de 6.383 tokens superada (PASS).
- Decodificación especulativa MTP con borrador Q8 emparejado.
- Soporte de agentes y razonamiento multi-paso (implícito en el tool calling validado).
- Capacidades multilingües: no disponible (no se documentan idiomas).

## Casos de uso

- **Asistente de código en local sobre Strix Halo**: el modelo mantiene thinking-on con 10/12 en pruebas de código y decodificación especulativa de ~52 tok/s en prompts cortos, lo que permite usarlo como copiloto interactivo sin depender de la nube, siempre que se compile el runtime CIRU v7.0.3.
- **Servicio concurrente de contexto largo**: con C4 384K y 4 slots concurrentes (IU4 a 24,7 tok/s agregados, Orca a 20,1 tok/s agregados), es adecuado para atender varias sesiones de análisis de documentos extensos simultáneamente en un solo APU de 128 GB.
- **Procesamiento de documentos con imagen y texto**: el pipeline `image-text-to-text` con proyector de visión permite extraer y razonar sobre capturas, diagramas o páginas escaneadas junto con texto, útil para auditoría documental interna.
- **Automatización de tool calling en pipelines internos**: dado el 8/8 en pruebas de tool calling, se puede integrar como planificador que invoca APIs internas en flujos de agentes, con la ventaja de que los datos no salen del equipo.
- **Análisis de código en CI/CD**: con prefill de ~2.000 tok/s y contexto largo, puede revisar diffs grandes o repositorios completos en pipelines de integración, generando resúmenes o detectando regresiones.
- **Investigación en decodificación especulativa**: el artefacto incluye borrador MTP, PLD y métricas detalladas de prefill/decode, lo que lo convierte en una plataforma de experimentación para estudiar técnicas de aceleración en GPUs integradas AMD.
- **Despliegue air-gapped**: al ejecutarse íntegramente en local con pesos GGUF y runtime propio, encaja en entornos sin conectividad donde no se permite enviar datos a APIs externas.

## Benchmarks y rendimiento

Los datos disponibles son mediciones del autor sobre AMD Radeon 8060S (`gfx1151`, 128 GB UMA, ROCm/TheRock 10.2.0 + CIRU PM4 HIP). No son comparables directamente con benchmarks académicos estándar.

| Benchmark | v7.0.1 | v7.0.2 | v7.0.3 |
|---|---:|---:|---:|
| Perplejidad (`2x4096`, `-fa on`) | — | 1,3312 ± 0,02514 | — |
| `pp4096` (tok/s) | 1.573,99 | 1.985,00 ± 9,83 (+26,1%) | — |
| `pp8192` (tok/s) | 1.597,46 | 1.902,86 ± 10,60 (+19,1%) | — |
| `tg128` (tok/s) | 34,01 ± 0,26 | 33,73 ± 0,18 (-0,8%) | — |
| `pp5` / `pp8` (tok/s) | 94,26 / 114,40 | 91,66 / 112,47 | — |
| Calidad thinking-on (código/mate/tool) | — | 17/30 (1/12 código) | 28/30 (10/12 código, 10/10 mate, 8/8 tool) |
| Visión | — | PASS (6.383 tok) | — |
| Servicio C4 384K (IU4 / Orca) | — | 24,7 / 20,1 tok/s agg | — |

Decodificación especulativa servida en v7.0.2 (256K KV F16, C1, MTP_DEPTH=4, PLD4 cd=8): 52,42 tok/s en prompt de código Python corto (46 tokens). El prefill servido en vivo con MTP se sitúa en 1.573–1.645 tok/s.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **Memoria**: el repositorio ocupa 262,3 GB; el modelo en sí requiere un APU con memoria unificada grande. Las mediciones se hicieron con 128 GB UMA en un AMD Radeon 8060S (Strix Halo).
- **GPU compatibles**: exclusivamente AMD `gfx1151` (RDNA 3.5, Strix Halo) según la documentación. No se documenta soporte para NVIDIA (A100, H100, RTX 4090) ni para otras GPU AMD.
- **Consumer GPU**: sí, en el sentido de que Strix Halo es un APU de consumo, pero no cabe en GPUs discretas de consumo convencionales (RTX 4090 con 24 GB) por el tamaño del modelo.
- **Almacenamiento**: se requiere NVMe rápido para los ficheros `ple/`; el paginador `io_uring` alcanza ~1,18 M IOPS y reduce el gather en frío de 329 ms a ~62 ms.
- **Software**: runtime CIRU v5, versión recomendada v7.0.3 (corrige un bug de rollback de estado recurrente `n_rs_seq`). ROCm/TheRock 10.2.0. **No funciona con llama.cpp estándar ni con inferencia alojada en Hugging Face.**
- **Rendimiento**: prefill ~1.985 tok/s (`pp4096`), decode ~33,7 tok/s (`tg128`), decode especulativo servido ~52 tok/s en prompts cortos, agregado concurrente 20–25 tok/s en C4 384K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---:|---|---|---|
| Qwen3.8-Flash-CIRU-STRIX-Orca | ~125,9 B (MoE) | hasta 384K | `qwen-community-1.0` | GGUF + runtime CIRU v5 | Optimizado para Strix Halo; visión; MTP |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | `qwen-community-1.0` | no disponible | Modelo base original |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | no disponible | no disponible | no disponible | no disponible | Base sin censura usada en la conversión |

No se dispone de datos de benchmarks comparables con alternativas de la misma categoría en la información proporcionada, por lo que no se puede establecer una comparación de rendimiento fiable.

## Limitaciones y advertencias

- **Dependencia de runtime propietario**: no carga en llama.cpp estándar ni en inferencia alojada en Hugging Face; requiere CIRU v5 y compilación manual. La versión v7.0.1–v7.0.2 tiene un bug conocido de rollback de estado recurrente que degrada la calidad de código (17/30 frente a 28/30); es obligatorio usar v7.0.3.
- **Hardware muy restringido**: solo validado en AMD Strix Halo (`gfx1151`); no hay soporte documentado para NVIDIA u otras GPU.
- **Licencia**: `qwen-community-1.0` con etiqueta `other`; es necesario revisar el fichero LICENSE antes de uso comercial, ya que las condiciones no están resumidas en la información disponible.
- **Idiomas**: no se documentan idiomas soportados; no se puede asumir calidad multilingüe.
- **Riesgo de alucinación**: no cuantificado en la información disponible; como modelo conversacional de gran tamaño, es esperable, pero no hay datos.
- **Procedencia del modelo base**: deriva de un checkpoint "uncensored" de terceros (`orcarouter/...`), lo que puede afectar a la alineación y a las salvaguardas respecto al modelo original de Qwen.
- **Complejidad operativa**: requiere mantener sincronizados pesos GGUF, borrador MTP, ficheros `ple/` y proyector de visión; cualquier desajuste de versión puede romper la inferencia.
- **Benchmarks no estándar**: las cifras de calidad (28/30) son pruebas internas del autor, no benchmarks académicos, y no son directamente comparables con MMLU o HumanEval.

## Enlaces

- Hugging Face: https://huggingface.co/jcbtc/Qwen3.8-Flash-CIRU-STRIX-Orca
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Modelo base sin censura: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- Licencia: fichero `LICENSE` en el repositorio de Hugging Face
