# Blaze-Workshop/DeepSeek-V4.1-Flash-1214-Coder-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Coder-GGUF es una cuantizacion GGUF experimental publicada por Blaze-Workshop sobre el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, un modelo de tipo Mixture of Experts (MoE) de 763B parametros y 40 capas orientado a generacion de codigo. El paquete reduce el modelo a un conjunto de 6 shards GGUF que suman 214,9 GB, mediante poda de expertos enrutados (de 384 a 256 por capa) y cuantizacion mixta IQ2_XXS/IQ2_XS con proyecciones densas en Q8_0, embeddings en Q6_K y un shard Engram en IQ4_NL de 103 GiB.

La relevancia de esta ficha radica en que se trata de una release Tier 3 Beta: el autor documenta explicitamente que la recuperacion objetivo del 97% respecto al modelo FP8 original no se alcanzo (perplexity en WikiText-2 sube de 2,980 a 4,8797, un +63,7%) y que las suites de evaluacion de codigo (LiveCodeBench, SWE-bench, AIME) no se han medido. Aun asi, pasa la auditoria estructural completa (1.043/1.043 tensores) y supera pruebas de humo de generacion de codigo, depuracion y tool calling con etiquetas DSML.

El modelo incorpora arquitectura MoE con mecanismo Engram (embeddings por capa), soporte multimodal via proyector de vision separado y modelos draft DSpark para decodificacion especulativa. Su licencia es "other" (no estandar), lo que exige revision legal antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con mecanismo Engram (40 capas) |
| Parametros totales | 567.274.486.384 (~567B en pesos GGUF); modelo base reportado como 763B |
| Parametros activos | No disponible (poda de 384 a 256 expertos enrutados por capa) |
| Longitud de contexto | No disponible en la model card (ejemplo de uso con `-c 4096`) |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, IQ4_NL, Q6_K, Q8_0, BF16, F32 (mixta por tipo de tensor) |
| Idiomas soportados | No disponibles |
| Licencia | other |
| Formato de pesos | GGUF (6 shards, 214,9 GB totales) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 40 capas con 384 expertos enrutados por capa en su version original; esta release poda a 256 expertos mediante CRV-REAP ponderado por frecuencia y mHC. La cuantizacion, denominada `IQ2_XXS-Surgical-E256`, aplica IQ2_XS en 20 capas down y IQ2_XXS en 20 capas down mas 40 capas gate/up, con proyecciones densas y cabezal de salida en Q8_0, embeddings de token en Q6_K, normas/router/attention sinks en F32 e indexer y compresor KV de capa 20 en BF16. El shard Engram 6 (`per_layer_token_embd.weight`) se cuantiza en IQ4_NL con 103,00 GiB.

No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni si el modelo base empleo RLHF o DPO. El autor documenta el proceso de cuantizacion (v1 a v4): las versiones v1 y v2 exploraron poda temprana y prototipos Babai; v3 es la release publicada; v4 se aborto en la puerta Stage 0 porque Babai/GPTAQ no supero a `llama.cpp imatrix` (MSE no visto 0,058274 frente a 0,057635) y la compensacion BF16 de 2 capas solo recupero +7,52% y +3,44%, por debajo del umbral del 25%. Se incluyen modelos draft DSpark (MXFP4-Q8_0 de 7,91 GB y BF16 de 8,51 GB) para decodificacion especulativa y un proyector de vision BF16 de 0,97 GB.

## Capacidades

- Generacion de codigo en Python (prueba de humo con quicksort y asserts unitarios).
- Depuracion de codigo: analisis de 4 bugs en una cache LRU documentado en la model card.
- Tool calling / function calling mediante etiquetas DSML (`<｜DSML｜ calls>`), verificado en pruebas de humo.
- Razonamiento con modo thinking (el autor advierte de que `--temp 0.0` puede causar repeticion de etiquetas think; recomienda `--temp 0.6 --top-p 0.95`).
- Capacidades multimodales a traves del proyector de vision `mmproj-DeepSeek-V4.1-Flash-1214-BF16.gguf` (0,97 GB).
- Decodificacion especulativa con modelos draft DSpark opcionales.
- Generacion de texto general coherente, aunque degradada respecto al profesor FP8.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de programacion local en una sola GPU: el modelo cabe en configuraciones de GPU unica de gama alta (214,9 GB totales, con opcion de streaming externo del shard Engram mediante `--ple` y `--lazy-mode on`), lo que permite generar y revisar codigo sin depender de APIs externas.
- Depuracion asistida en entornos con requisitos de privacidad: la prueba de humo documentada (diagnostico de 4 bugs en una cache LRU) demuestra utilidad para analisis de codigo donde no se pueden enviar fuentes a servicios en la nube.
- Integracion en pipelines de agentes con tool calling: el soporte verificado de llamadas DSML permite conectar el modelo a herramientas externas (ejecutores, buscadores, APIs) en flujos multi-paso.
- Generacion de codigo en CI/CD: el modelo puede invocarse via `llama-cli` con parametros recomendados (`--temp 0.6 --top-p 0.95`, `-fa on`) para tareas de generacion de tests o parches, siempre que se acepte la degradacion de perplexity documentada.
- Prototipado de asistentes multimodales: combinado con el proyector de vision BF16, permite experimentar con entrada de imagenes y texto en un unico stack GGUF.
- Investigacion sobre cuantizacion extrema de MoE: el repositorio documenta metricas de KLD (Top-1 85,9%, Top-5 98,6%, KLD medio 0,2343) utiles como referencia para estudiar el impacto de IQ2_XXS en modelos de 567B+.
- Evaluacion de decodificacion especulativa: los drafts DSpark incluidos permiten medir ganancias de throughput en inferencia local con llama.cpp.

## Benchmarks y rendimiento

| Metrica | Resultado | Notas |
|---|---|---|
| Teacher baseline (WT-2 PPL) | 2,980 | Modelo FP8 sin podar |
| Code Top-1 (Teacher) | 0,963 | Sanity check por capas |
| Auditoria estructural GGUF | PASS (1.043/1.043 tensores) | Verificada en los 6 shards, E=256 |
| KL held-out 5 pilares (5.120 tokens) | Top-1 85,9%; Top-5 98,6% | KLD medio 0,2343; peor dominio 0,5012 |
| `llama-perplexity` WT-2 (3 chunks, c=512) | PPL 4,8797 +/- 0,47687 | +63,7% frente al Teacher |
| `llama-cli` smoke test | PASS | quicksort + asserts, LRU 4 bugs, tool call DSML |
| LiveCodeBench / SWE-bench / AIME | No evaluados | Explicitamente pendientes segun el autor |

## Requisitos de hardware

- VRAM estimada: 214,9 GB para los 6 shards completos en el formato publicado; el backbone (shards 1-5) ocupa 104,3 GB y el shard Engram 6 ocupa 110,60 GB y puede transmitirse externamente con `--ple` y `--lazy-mode on` para sistemas con menos RAM.
- GPU recomendadas: configuraciones de GPU unica de gama alta con 200+ GB de memoria (el autor la describe como release "Single-GPU PTQ"); no se especifican modelos concretos como A100, H100 o RTX 4090 en la informacion disponible.
- Cabe en consumer GPU: no con los 6 shards completos; el streaming externo del Engram reduce el requisito pero no se documenta el minimo exacto.
- Opciones de despliegue: `llama.cpp >= b12233` / `KineT-rex` (comando de ejemplo con `-ngl 20 --fit on -fa on --jinja --temp 0.6 --top-p 0.95`); no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles; los drafts DSpark (7,91 GB MXFP4-Q8_0 y 8,51 GB BF16) estan orientados a decodificacion especulativa pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Coder-GGUF (esta release) | ~567B en GGUF (base 763B) | No disponible | WT-2 PPL 4,8797; KL Top-1 85,9% | other | Hugging Face (2.679 descargas, 4 likes) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base FP8) | 763B | No disponible | WT-2 PPL 2,980; Code Top-1 0,963 | No disponible | Hugging Face (referenciado como base_model) |
| DeepSeek-V4.1-Flash-1214-DSpark (draft) | No disponible | No disponible | No disponible | other | Incluido en el mismo repo (7,91 GB / 8,51 GB) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Release experimental Tier 3 Beta: el autor declara explicitamente que no se alcanzo el objetivo de recuperacion del 97% frente al modelo FP8.
- Degradacion medible de perplexity: +63,7% en WikiText-2 (4,8797 frente a 2,980); la prosa general esta degradada respecto al Teacher.
- Benchmarks de codigo sin evaluar: LiveCodeBench, SWE-bench y AIME no se han medido; no hay evidencia cuantitativa de rendimiento en tareas reales de programacion.
- Riesgo de repeticion en modo greedy: `--temp 0.0` puede provocar frases repetitivas con etiquetas think; se recomienda `--temp 0.6 --top-p 0.95`.
- Licencia "other": no es una licencia estandar; es necesario revisar los terminos del modelo base antes de cualquier uso comercial.
- Idiomas soportados no documentados: no hay garantia de cobertura multilingue.
- Longitud de contexto no documentada: el ejemplo de uso emplea `-c 4096`, pero no se confirma el maximo real tras la cuantizacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; la degradacion de perplexity sugiere mayor probabilidad de incoherencias que en el modelo base.
- El repositorio ocupa 433,2 GB, muy por encima de los 214,9 GB del modelo, debido a los drafts y el proyector de vision adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/Blaze-Workshop/DeepSeek-V4.1-Flash-1214-Coder-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio llama.cpp (referenciado en la model card): no disponible como URL en la informacion proporcionada
- Papers, blogs, demos: no disponibles en la informacion proporcionada
