# cmod/HiveOS

## Resumen

HiveOS es una colección de modelos GGUF publicada por el usuario cmod bajo el identificador `cmod/HiveOS`, concebida como el conjunto de "mentes" que ejecuta el proyecto HiveOS (repositorio `CharlesMod/hive`). No se trata de un modelo único, sino de un repositorio que agrupa varias variantes cuantizadas y modificadas de modelos de la familia Qwen (Qwen3.5, Qwen3.8 y Qwen4), con nombres de animales (bat-A3B, molerat-27B, zebrafish-9B, minnow-4B, honeybee-1B) que aluden al número de parámetros del modelo subyacente. El objetivo declarado es ofrecer pesos listos para ejecutar en llama.cpp con recetas de cuantización propias orientadas a encajar en GPUs de consumo.

La mayoría de las variantes han sido "decensored" (abliterated), es decir, se ha eliminado el comportamiento de rechazo de los modelos base, de modo que generan contenido adulto y violento si se les solicita. La excepción es `molerat-27B-research`, que se presenta como un recorte de investigación del modelo original sin decensurar. El repositorio está etiquetado como `not-for-all-audiences` y no es apto para menores.

El modelo de mayor tamaño del conjunto, `bat-A3B`, deriva de `nokeepai/Qwen4-35B-A3B-Unbound` (a su vez basado en `Qwen/Qwen4-35B-A3B`), un MoE de 35B parámetros con unos 3,8B activos y contexto de 1M tokens. El dato de parámetros totales en safetensors que acompaña a la ficha (26.090.566.656) no coincide con esa descripción y debe tratarse con cautela. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) en la variante principal `bat-A3B`; el resto de variantes son densas de la familia Qwen (no se detalla la arquitectura exacta de cada una) |
| Parametros totales | 26.090.566.656 (dato de safetensors del repo); la model card describe `bat-A3B` como un MoE de 35B parámetros |
| Parametros activos | ~3,8B en `bat-A3B` (MoE); no aplica al resto de variantes densas |
| Longitud de contexto | 1M tokens en `bat-A3B`; no disponible para el resto de variantes |
| Tipos de cuantizacion | HQ4_K_XL, HQ3_K_XL, HQ5_K_XL, Q8_0, Q5_1 (PLE), Q4_K_XL, Q3_K_XL, Q8_0; mezclas por tensor con importance matrix |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería `gguf`, compatible con llama.cpp); incluye proyectores de visión y drafters MTP |

## Arquitectura y entrenamiento

El conjunto HiveOS no entrena modelos desde cero: parte de pesos publicados por Alibaba Cloud (Qwen3.5, Qwen3.8, Qwen4) y de la variante ya modificada `nokeepai/Qwen4-35B-A3B-Unbound`, y aplica sobre ellos recetas de cuantización propias. La variante principal, `bat-A3B`, es un transformer con mezcla de expertos de 35B parámetros totales y ~3,8B activos, con contexto de 1M tokens, que se distribuye en tres recortes (HQ4_K_XL, HQ3_K_XL y HQ5_K_XL) descritos como "starvation-free MoE EFQ", acompañados de cuantizaciones Q8_0/Q5_1 para las capas PLE, proyector de visión y drafters MTP para decodificación especulativa.

Las variantes densas (`molerat-27B`, `baby-molerat-27B`, `zebrafish-9B`, `minnow-4B`) emplean mezclas por tensor e importance matrix, con crédito explícito a Unsloth en el caso de las dos primeras. La modificación "decensored" consiste en eliminar el comportamiento de rechazo de los modelos base; no se documentan en la información disponible detalles sobre el método exacto (abliteración, fine-tuning, etc.) ni sobre datasets de entrenamiento, número de tokens o fases de RLHF/DPO.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de imagen y texto (`image-text-to-text`) mediante proyector de visión incluido en varias variantes.
- Razonamiento y generación de código heredados de los modelos Qwen base.
- Decodificación especulativa mediante drafters MTP en `bat-A3B`.
- Generación de contenido sin restricciones de rechazo (adulto y violento) en todas las variantes salvo `molerat-27B-research`.
- Ejecución autónoma en cualquier programa basado en llama.cpp.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente local en GPU de consumo: `bat-A3B` en HQ4_K_XL está pensado para caber en una tarjeta de 24 GB, lo que permite desplegar un MoE de 35B con visión en un equipo de escritorio.
- Contexto largo en una sola GPU: la variante HQ3_K_XL de `bat-A3B` permite alcanzar 1M de tokens de contexto en 24 GB, útil para analizar repositorios o documentos extensos.
- Investigación sobre alineación y rechazo: `molerat-27B-research` ofrece un recorte del modelo original sin decensurar, adecuado para comparar comportamientos frente a las variantes modificadas.
- Procesamiento de documentos con imagen: el proyector de visión de `molerat-27B` y `zebrafish-9B` permite tareas de OCR y comprensión de capturas o páginas escaneadas.
- Despliegue en portátiles: `zebrafish-9B` en Q4_K_XL y `minnow-4B` en Q8_0 están dimensionados para MacBook Air M4 y GPUs de 8 GB, lo que facilita prototipado sin infraestructura dedicada.
- Generación creativa sin filtros: las variantes decensuradas permiten escribir ficción adulta o violenta que los modelos base rechazarían, con las advertencias legales correspondientes.
- Integración en pipelines llama.cpp: al ser GGUFs estándar, pueden incorporarse a servidores locales compatibles con la API de llama.cpp para automatización de tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- `bat-A3B` HQ4_K_XL: una tarjeta de 24 GB.
- `bat-A3B` HQ3_K_XL: una tarjeta de 16 GB, o 1M de contexto en 24 GB.
- `bat-A3B` HQ5_K_XL: 32 GB o más, o Mac con 64 GB o más.
- `molerat-27B` Q4_K_XL: una tarjeta de 24 GB; Q3_K_XL: una tarjeta de 16 GB (ajuste no medido).
- `molerat-27B-research`: recorte de 13.404 MiB para una tarjeta de 16 GB (ajuste no medido).
- `baby-molerat-27B`: una tarjeta de 16 GB (RTX 5080), contexto no medido.
- `zebrafish-9B`: portátil de 16 GB (MacBook Air M4) o tarjeta de 8 GB.
- `minnow-4B`: portátiles de 8 a 16 GB (MacBook Air M4).
- Despliegue: cualquier programa basado en llama.cpp (llama.cpp, Ollama y derivados); no se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| HiveOS `bat-A3B` | 35B MoE (~3,8B activos) | 1M | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B MoE (~3,8B activos) | 1M | Apache 2.0 | Pesos originales de Alibaba Cloud |
| nokeepai/Qwen4-35B-A3B-Unbound | 35B MoE (~3,8B activos) | 1M | Apache 2.0 | GGUF decensurado de origen |
| HiveOS `molerat-27B` | 27B denso | no disponible | Apache 2.0 | GGUF en Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Contenido no apto para menores: todas las variantes salvo `molerat-27B-research` han sido decensuradas y generan contenido adulto y violento.
- Riesgo de alucinación inherente a los modelos base; no se documentan evaluaciones de fiabilidad.
- Idiomas soportados no especificados; el rendimiento fuera de los idiomas del modelo base es incierto.
- Varias variantes (`molerat-27B`, `baby-molerat-27B`) se marcan como "first cut, checks pending", con ajuste y contexto aún no medidos.
- El dato de parámetros totales en safetensors (26.090.566.656) no concuerda con la descripción de 35B de la model card; conviene verificar el archivo concreto antes de desplegar.
- El repositorio ocupa 257,5 GB, lo que exige espacio de almacenamiento considerable si se descarga completo.
- Licencia Apache 2.0 permite uso comercial, pero la atribución a Alibaba Cloud y nokeep debe conservarse según la sección 4(d); los autores originales no respaldan estas variantes.
- El uso de contenido decensurado puede conllevar obligaciones legales según la jurisdicción y la plataforma de despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cmod/HiveOS
- Proyecto HiveOS: https://github.com/CharlesMod/hive
- Modelo base nokeep: https://nokeep.ai/labs/models/qwen4-unbound/
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
