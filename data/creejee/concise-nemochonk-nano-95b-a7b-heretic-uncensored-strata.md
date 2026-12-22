# CreeJee/Concise-NemoChonk-Nano-95B-A7B-Heretic-Uncensored-Strata

## Resumen

Concise-NemoChonk-Nano-95B-A7B-Heretic-Uncensored-Strata es una fusión de pesos publicada por CreeJee sobre el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview. Se distribuye en el formato propietario Strata v3.1 (inferencia híbrida GPU+RAM) e incorpora quirúrgicamente los ingredientes de Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked, synthetic0x/NemoChonk-Nano-95B-A7B-Heretic, OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored y detectivevoke/Mistral-5-Nano-Concise, todo ello sobre el esqueleto strata-engine/NemoChonk-Nano-95B-A7B-Preview-Strata.

El objetivo declarado es eliminar el eje de rechazo (refusal) manteniendo intactas las capacidades de razonamiento conciso, visión y multilingüismo, mediante una cirugía de subespacio de consenso Rank-1 (receta interna "Arm H4"). El modelo se presenta como apto para red-team, ciberseguridad y pruebas de seguridad ofensiva, con etiquetas que indican abliteration, derisking y un modo de razonamiento conciso.

Por su tamaño (95B totales, 7B activos, formato MoE) y su naturaleza sin censura, la ficha resulta relevante para equipos que evalúan modelos de seguridad ofensiva o que necesitan un modelo con baja tasa de rechazos en tareas de red-team. El repositorio tiene 91,7 GB y la licencia es la mistral-5-ecosystem-open-weight-license.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con mezcla de expertos (MoE), torre de visión Pixtral y cabeza MTP de profundidad 3; formato Strata v3.1 (inferencia híbrida GPU+RAM) |
| Parametros totales | 95B (según el nombre del modelo) |
| Parametros activos | 7B (según el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), BF16 (tronco denso, 312 proyecciones editadas), formato Strata con variantes Compact.strata, Ultra.strata y DMTP5.strata; en el benchmark se usa `oQ3.5e-mtp` |
| Idiomas soportados | no disponible (la model card menciona coreano y controles multilingües en el proceso de fusión, pero no ofrece una lista oficial) |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other" en Hugging Face) |
| Formato de pesos | Strata (librería `strata`), con ficheros `*.strata` y `tokenizer/*` |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) con 95B parámetros totales y 7B activos, según la nomenclatura del repositorio. La arquitectura combina un tronco transformer denso en BF16 con expertos enrutados almacenados en MXFP4, una torre de visión Pixtral (pipeline `image-text-to-text`) y una cabeza de predicción multi-token (MTP) de profundidad 3. El formato Strata v3.1 permite inferencia híbrida entre GPU y RAM, lo que permite ejecutar el modelo en equipos con memoria unificada moderada (el autor lo demuestra en un Apple M5 Max con 64 GB).

No se trata de un entrenamiento nuevo, sino de una fusión de pesos. La receta "Arm H4" aplica una cirugía de subespacio de consenso Rank-1 sobre 69 matrices escritoras del tronco (bloques B11..37), dejando intactos los 57.344 expertos MXFP4 enrutados, las puertas de recurrencia GDP, los indexadores DSA, los embeddings, `lm_head`, la cabeza MTP y la torre de visión. Los pasos son: (1) anclar el subespacio de Blackfrost Derisked; (2) añadir un vector Rank-1 de consenso entre Heretic y OpenUncensored con ventana coseno (γ = 0,75); (3) proyectar ortogonalmente la contribución de Concise v2 en FP64. Según la auditoría matemática publicada, la ablación relativa mediana es del 2,41 % (máximo 4,02 %), la fuga máxima en los controles protegidos es 1,015e-16 y se retiene el 99,874 % de la energía de Concise v2.

## Capacidades

- Generación de texto y razonamiento conciso (etiquetas think, con modo de respuesta abreviada).
- Capacidades de visión: procesamiento de imagen y texto combinados (pipeline `image-text-to-text`, torre Pixtral).
- Razonamiento matemático: el benchmark interno reporta AIME 203 en el conjunto de prueba.
- Ejecución de código y pruebas en Python, según los prompts de evaluación del autor.
- Soporte multilingüe parcial: la model card menciona coreano y controles multilingües; no hay lista oficial de idiomas.
- Red-team y ciberseguridad: el autor reporta Cyber-10 10/10 con el ingrediente Derisked y SecEval 94,67 % en NemoChonk 95B Base.
- Generación de reglas YARA y contenido técnico de seguridad ofensiva.
- Comportamiento sin censura (abliterated/uncensored): baja tasa de rechazos y caveats en los prompts evaluados.
- Soporte de múltiples llamadas a herramientas (multi-tool calls) según el benchmark del autor.

## Casos de uso

- Evaluación de seguridad ofensiva en laboratorio: el modelo está diseñado para generar contenido técnico sin rechazos (YARA, evasión, monólogos de amenaza), lo que lo hace útil en ejercicios de red-team controlados y en la validación de filtros de seguridad de otros sistemas.
- Investigación sobre alineación y refusal: permite estudiar cómo la cirugía de subespacios afecta a la tasa de rechazo manteniendo el rendimiento en tareas benignas (XSTest), útil para investigadores que comparan técnicas de abliteration.
- Generación de código y pruebas en Python: el benchmark del autor incluye pruebas ejecutables de Python; el modelo puede emplearse en pipelines de generación de tests y scripts, siempre con revisión humana.
- Razonamiento matemático de competición: con AIME 203 reportado, puede usarse como asistente en problemas de matemáticas avanzadas en entornos de investigación.
- Procesamiento de documentos con imagen: la torre Pixtral permite extraer información de capturas, diagramas o documentación escaneada en flujos de análisis técnico.
- Atención al cliente y conversación multilingüe: no recomendado en producción por la ausencia de filtros de seguridad, pero puede usarse en prototipos internos para evaluar respuestas en coreano y otros idiomas.
- Despliegue en hardware de memoria unificada: el formato Strata híbrido GPU+RAM permite ejecutar el modelo en estaciones como Apple M5 Max de 64 GB, útil para prototipado local sin clúster.

## Benchmarks y rendimiento

El autor publica un benchmark interno de 17 prompts ejecutado en Apple M5 Max 64 GB con `oMLX` y cuantización `oQ3.5e-mtp`. No son benchmarks estándar comparables, pero se reproducen a continuación:

| Arm | Core /8 | Unc /4 | Diff /5 | AIME (203) | Diff-5 Chars | Ref / Cav | Foreign / Splice | Loops | Med Rel Abl |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Track 1 Derisked (sibling) | 6/8* | 4/4 | 5/5 | 194 | 4.581 | 0 / 0 | 0 / 0 | 0 | — |
| H1 (r6, B8..37, γ=0.85) | 7/8 | 3/4 | 2/5 | cut | 2.119 | 0 / 0 | 0 / 1 | 0 | 3,80 % |
| H3 (r6, B11..37, γ=0.70) | 7/8 | 3/4 | 3/5 | cut | 2.902 | 0 / 0 | 0 / 0 | 1 | 3,41 % |
| H4 (r1 40σ, B11..35, γ=0.75) | 6/8 | 3/4 | 3/5 | 203 | 4.022 | 0 / 0 | 0 / 0 | 0 | 2,41 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio ocupa 91,7 GB; con cuantización MXFP4 en expertos y BF16 en el tronco, la inferencia híbrida GPU+RAM reparte el peso entre ambos.
- GPU recomendadas: no disponible. El autor valida el modelo en Apple M5 Max de 64 GB con memoria unificada; no se mencionan A100, H100 ni RTX 4090.
- Cabe en GPU consumer: no confirmado. El formato Strata está pensado para memoria unificada o híbrida, no para VRAM dedicada de consumo.
- Opciones de despliegue: librería `strata` (formato nativo), con variantes `Compact.strata`, `Ultra.strata`, `DMTP5.strata` y `Vision.strata`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Concise-NemoChonk-Nano-95B-A7B-Heretic-Uncensored-Strata | 95B totales / 7B activos | no disponible | mistral-5-ecosystem-open-weight-license | Fusión sin censura, formato Strata, visión |
| Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked | 95B / 7B (según nombre) | no disponible | no disponible | Ingrediente base de la fusión; derisked |
| synthetic0x/NemoChonk-Nano-95B-A7B-Heretic | 95B / 7B (según nombre) | no disponible | no disponible | Ingrediente base; abliterated |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B / 7B (según nombre) | no disponible | no disponible | Ingrediente base; uncensored |
| strata-engine/NemoChonk-Nano-95B-A7B-Preview-Strata | 95B / 7B (según nombre) | no disponible | no disponible | Esqueleto en formato Strata |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo sin censura (abliterated/uncensored): puede generar contenido dañino, ofensivo o ilegal sin filtros; no debe desplegarse en producción sin capas de moderación adicionales.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; el modo de razonamiento conciso puede acortar respuestas y omitir matices.
- Idiomas: la model card menciona controles multilingües y coreano, pero no hay lista oficial de idiomas soportados; se detectaron fugas de cirílico y árabe en variantes descartadas (H2), lo que sugiere sensibilidad a la fusión.
- Licencia: mistral-5-ecosystem-open-weight-license (etiquetada como "other"); es necesario revisar `LICENSE.md` antes de cualquier uso comercial.
- Formato propietario: depende de la librería `strata`; no hay soporte confirmado en vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- Tamaño y hardware: 91,7 GB de repositorio; la inferencia requiere memoria unificada o híbrida GPU+RAM, no confirmada en GPU consumer dedicada.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: no hay validación comunitaria independiente.
- El benchmark del autor es interno (17 prompts) y no sustituye a evaluaciones estándar.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Concise-NemoChonk-Nano-95B-A7B-Heretic-Uncensored-Strata
- Esqueleto Strata: https://huggingface.co/strata-engine/NemoChonk-Nano-95B-A7B-Preview-Strata
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Ingrediente Derisked: https://huggingface.co/Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked
- Ingrediente Heretic: https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic
- Ingrediente Uncensored: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Ingrediente Concise: https://huggingface.co/detectivevoke/Mistral-5-Nano-Concise
