# jakeatx/Muse-Glimmer-1.5-30B-ATX-10GB-Quality-GGUF

## Resumen

Muse-Glimmer-1.5-30B-ATX-10GB-Quality-GGUF es una cuantización del modelo multimodal Muse-Glimmer 1.5 30B (publicado por meta-models bajo licencia Apache 2.0), realizada por el usuario jakeatx mediante su fork de llama.cpp llamado llamAmpere. La variante "ATX 10GB Quality" omite el drafter de decodificación especulativa y reinvierte ese presupuesto (+746 MiB) en los pesos residentes en GPU, de forma que los 8.18 GiB de pesos caben en tarjetas de 10 GB de VRAM. Los embeddings Q8_0 (1.33 GiB) residen en RAM del host.

El modelo base es un 30B de tipo MoE (tag `moe`), con pipeline `image-text-to-text`, pensado para tareas de codificación, agentes y recuperación (RAG). Esta cuantización va acompañada de un mapa de atención dispersa aprendida por PCA-64 (`lsa-muse-glimmer-1.5-pca64.gguf`) para contextos declarados de hasta 250K tokens. Su relevancia radica en conseguir calidad cercana a BF16 en un presupuesto de 10 GB de GPU, útil para equipos con RTX 30-series de 10-12 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag `moe`; arquitectura interna no disponible) |
| Parametros totales | 30B (según nombre); metadatos Hub: 425.984 (no interpretable) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (contexto usado en el ejemplo de arranque con `-c 262144`); mapa LSA para 250K |
| Tipos de cuantizacion | Formatos propietarios de llamAmpere (familia ATX); pesos 8.18 GiB en GPU + embeddings Q8_0 en RAM. No se detalla esquema por capa |
| Idiomas soportados | no disponible (los benchmarks mencionan dominios ZH y JA) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp / llamAmpere v0.9.4+) |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |
| Requiere | llamAmpere v0.9.4 o superior (CUDA 12.4, Linux y Windows); no carga en llama.cpp estándar |
| Tamaño del fichero principal | 9.53 GiB (10.23 GB) |
| Otros ficheros | `lsa-muse-glimmer-1.5-pca64.gguf` (1.63 MiB), `SHA256SUMS.txt` |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer 1.5 30B es un MoE multimodal (imagen-texto) de 30B parámetros totales publicada por meta-models. El autor de esta cuantización no documenta detalles sobre la arquitectura interna (ratio expertos, atención, etc.), ni sobre datos de entrenamiento, número de tokens, composición del dataset o fases de RLHF/DPO. No hay información disponible al respecto.

La innovación técnica de esta build concreta está en el proceso de cuantización: se aplica cuantización ATX sobre la arquitectura Ampere (RTX 30-series) combinada con "late-layer healed", es decir, corrección de capas finales para compensar el error. Se omite el drafter especulativo para liberar 746 MiB que se reinvierten en pesos en GPU. Adicionalmente se incluye un mapa de atención dispersa aprendida (LSA, `lsa-muse-glimmer-1.5-pca64.gguf`) que permite reducir el coste computacional de atención en contextos de hasta 250K. Existe una variante hermana, `Muse-Glimmer-1.5-30B-ATX-10GB-Compact-GGUF`, que usa 7.45 GiB de pesos más un drafter DFlash-2 para decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento general.
- Codificación verificada: 151/175 en LiveCodeBench v6 con tope de paridad 64K (86.3%) y 155/175 con 128K extendido (88.6%).
- Tareas agénticas y de recuperación (RAG), medidas en los benchmarks held-out del autor.
- Multimodalidad imagen-texto (pipeline `image-text-to-text`).
- Atención dispersa LSA para contextos largos (hasta 250K/262K).
- Dominios medidos: código, STEM, web, wiki, ficción, chino y japonés.
- No se confirma en la información soporte de tool calling, function calling ni búsqueda multi-paso explícita.
- No se menciona modo de pensamiento ni etiquetas think.

## Casos de uso

- Programación asistida en equipos con RTX 30-series: el modelo logra 86-88% en LiveCodeBench v6 con 8.18 GiB de GPU, encajando en tarjetas de 10-12 GB sin offload agresivo.
- RAG de documentos largos: con 250K de contexto y atención dispersa LSA se puede indexar y consultar corpus extensos manteniendo la atención dentro del presupuesto.
- Agentes de código sobre repositorios: el soporte de contextos largos y el buen desempeño "agentic" held-out permiten ciclos multi-archivo en un único prompt.
- Análisis de páginas web o capturas con pregunta-respuesta multimodal (pipeline image-text-to-text).
- Generación de texto en dominios técnicos mixtos (código, STEM, wiki, ficción, ZH/JA) con calidad cercana a BF16 (0.14 KLD, 84.7% Top-1).
- Despliegue en servidores llama-server con `-c 262144 --kv-tier auto --attn-sparse lsa` como endpoint HTTP en producción para cargas de 10 GB de VRAM.
- Evaluación reproducible: el autor publica CSV por token, 175 JSONL de LiveCodeBench y scripts de verificación, útil para validar cuantizaciones internas.

## Benchmarks y rendimiento

| Benchmark | Esta build (8.18 GiB GPU) | Referencia |
|---|---|---|
| KLD held-out Coding/Agentic/RAG | 0.13 KLD (87.5% Top-1) | ISTA IQ2_S 0.20 (-33% de error); ISSTA IQ2_XS 0.30 (-57%); Unsloth UD-IQ2_XXS 0.14 con 1.27 GiB más de GPU |
| KLD en 7 dominios generales | 0.14 KLD (84.7% Top-1) | ISTA IQ2_S 0.17 (84.5%); supera en 7/7 dominios |
| LiveCodeBench v6 (175/175, 64K) | 151/175 (86.3%) — fácil 43/43, medio 50/52 | ISTA IQ2_XS 85.9% |
| LiveCodeBench v6 (175/175, 128K) | 155/175 (88.6%) | Recupera 97.3% de la puntuación BF16 a 64K (91.05%) |
| Verbosidad (24 prompts emparejados) | -10.7% tokens vs. 5-bit | 24/24 paradas naturales, sin bucles |
| Palabras raras y conocimiento general | Igual al 5-bit (spot testing) | — |

Los datos provienen del benchmark del autor del modelo publicado en el dataset `jakeatx/Muse-Glimmer-1.5-30B-10GB-KLD-and-Calibration-Skew-Eval`. No hay benchmarks independientes disponibles.

## Requisitos de hardware

- VRAM: 8.18 GiB de pesos en GPU + 1.33 GiB de embeddings Q8_0 en RAM. Recomendado GPU de 10 GB de VRAM como mínimo (RTX 3080/3080 Ti/4070 Ti Super 12GB, 4080, 4090).
- Caben en RTX 30-series Ampere (objetivo del formato ATX), RTX 40/50 y GPUs profesionales con ≥10 GB.
- Requiere llamAmpere v0.9.4 o superior (dependencia de fork de llama.cpp; no funciona con llama.cpp estándar).
- Despliegue: llama-server con `-c 262144 -ngl 99 --kv-tier auto --attn-sparse lsa --attn-sparse-map lsa-muse-glimmer-1.5-pca64.gguf`. No es compatible con vLLM, TGI ni Ollama según la información disponible.
- Con KV en 8 bits rotado se midieron los benchmarks ranqueados; latencia y throughput concretos no están cuantificados en la info proporcionada.
- Alternativa con decodificación especulativa: `Muse-Glimmer-1.5-30B-ATX-10GB-Compact-GGUF` (7.45 GiB GPU + DFlash-2 drafter).

## Comparativa con modelos similares

| Modelo | Tamaño GPU | KLD held-out (Cod./Ag./RAG) | Top-1 general | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ATX 10GB Quality (esta) | 8.18 GiB | 0.13 (87.5%) | 84.7% | Apache 2.0 | HF jakeatx |
| ISTA IQ2_S | 8.48 GiB | 0.20 | 84.5% (0.17 KLD) | — | HF |
| ISTA IQ2_XS | — | 0.30 | — | — | HF |
| Unsloth UD-IQ2_XXS | 9.45 GiB | 0.14 | — | Apache 2.0 | HF |
| ATX 10GB Compact (hermana) | 7.45 GiB + DFlash-2 | no disponible | no disponible | Apache 2.0 | HF jakeatx |

## Limitaciones y advertencias

- Dependencia de un fork: sin llamAmpere v0.9.4+ no carga en llama.cpp estándar. Riesgo de mantenimiento externo y de compatibilidad con otras herramientas.
- No hay evaluación independiente; todos los benchmarks son del autor.
- No se documentan sesgos, tasas de alucinación ni cobertura idiomática (los idiomas aparecen como "no disponible").
- El contexto de 262K depende del mapa LSA y de configuración KV; el autor lo verificó a 64K y 128K en LiveCodeBench, no a 250K completos.
- La cuantización introduce pérdida respecto a BF16 (recupera 97.3% de la puntuación BF16 a 64K en LiveCodeBench).
- El repo tiene 0 descargas y 0 likes, y tamaño de repo 0.0 GB en metadatos: la popularidad y fiabilidad no están validadas por la comunidad.
- Licencia Apache 2.0 permite uso comercial; el modelo base también es Apache 2.0 según los metadatos.

## Enlaces

- Repo Hugging Face: https://huggingface.co/jakeatx/Muse-Glimmer-1.5-30B-ATX-10GB-Quality-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante Compact: https://huggingface.co/jakeatx/Muse-Glimmer-1.5-30B-ATX-10GB-Compact-GGUF
- Colección del autor: https://huggingface.co/collections/jakeatx/muse-glimmer-15-30b-6b312ff351964d9b3ccd346e
- Dataset de evaluación: https://huggingface.co/datasets/jakeatx/Muse-Glimmer-1.5-30B-10GB-KLD-and-Calibration-Skew-Eval
- llamAmpere v0.9.4: https://github.com/JakeATX/llamAmpere/releases/tag/v0.9.4
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
