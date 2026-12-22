# andginja/Mistral-5-Nano-95B-A7B-EAGLE3-3Tap

## Resumen

`andginja/Mistral-5-Nano-95B-A7B-EAGLE3-3Tap` es un repositorio de borradores (drafters) especulativos EAGLE-3 de 3 taps y decodificacion especulativa HASS, publicados por el usuario andginja para su motor de inferencia `spark.cu v7` sobre una NVIDIA DGX Spark (GB10, sm_121a). No es un modelo de lenguaje completo: son pesos auxiliares de 209 MB (25 tensores, BF16 mas escalas FP32 `qscale_weight`) que aceleran la generacion del modelo objetivo `mistralai/NemoChonk-Nano-95B-A7B-Preview` (Mistral 5 Nano, MoE de 95B parametros totales y 7B activos) y de su variante sin censura `Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked`.

El interes practico esta en que permite pasar de forma casi lossless (delta KL de 0,00000 en la distribucion objetivo) de un rendimiento nativo a 104,5 tok/s en concurrencia 1 y 219,9 tok/s en concurrencia 16 sobre una unica DGX Spark, con 4.758 tok/s en prefilling en frio de 8K. Los borradores se entrenaron con 3.598 prompts reales y unicos de Hugging Face (1,84M tokens, sin plantillas sinteticas) mediante BPTT con HASS K=5 y scheduled sampling (ss de 0 a 0,25) sobre los taps 2, 20 y 39 del trunk.

Es relevante ahora porque Mistral 5 Nano y Flash se presentaron hace pocos dias como modelos abiertos ultraeficientes, y este repositorio documenta una via concreta de despliegue acelerado en hardware de escritorio de NVIDIA, aunque con un ecosistema de inferencia muy especifico (`spark.cu v7`) y una licencia derivada de la de Mistral.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador especulativo EAGLE-3 de 3 taps con decodificacion HASS (no es un modelo base; el objetivo es un MoE Mistral 5 Nano 95B-A7B) |
| Parametros totales | No disponible para el drafter (209 MB, 25 tensores); el modelo objetivo tiene 95B |
| Parametros activos | No disponible para el drafter; el modelo objetivo activa 7B |
| Longitud de contexto | No disponible (depende del modelo objetivo y de `spark.cu v7`) |
| Tipos de cuantizacion | Pesos BF16 con escalas FP32 `qscale_weight` en potencias de 2; cuantizaciones adicionales no disponibles |
| Idiomas soportados | No disponibles de forma explicita; los datos de entrenamiento incluyen prompts en fr, pt-BR, es, de, ja y zh |
| Licencia | `mistral-5-ecosystem-open-weight` (licencia "other" segun la model card) |
| Formato de pesos | `safetensors` (dos ficheros de 209 MB: `eagle3_v7_stock_wild_full3600.safetensors` y `eagle3_v7_blackfrost_wild_full3600.safetensors`) |

## Arquitectura y entrenamiento

Los ficheros contienen cabezas de borrador EAGLE-3 con un modulo de fusion de 3 taps (`mtp_fc_3tap.weight`, matriz de 3072x9216) que combina caracteristicas ocultas de las capas 2, 20 y 39 del trunk del modelo objetivo. La inicializacion residual es a cero ("zero-init residual"), de modo que el borrador parte de la identidad y no degrada el modelo base. La decodificacion especulativa usa rechazo por muestreo exacto, lo que garantiza que la distribucion final sea identica a la del modelo objetivo (delta KL de 0,00000).

El entrenamiento se hizo sobre 3.598 prompts reales y unicos extraidos de Hugging Face (1,84M tokens en total, sin plantillas sinteticas), combinando `ultrachat_200k`, `Magicoder-Evol-Instruct-110K`, `sql-create-context`, `MetaMathQA` y `OpenAssistant/oasst2` (con subconjuntos en frances, portugues de Brasil, espanol, aleman, japones y chino). Se empleo BPTT con HASS K=5 y scheduled sampling con tasa creciente de 0 a 0,25. Existen dos variantes: una para el modelo stock `mistralai/NemoChonk-Nano-95B-A7B-Preview` y otra para la version "derisked"/sin censura de Blackfrost.

## Capacidades

- Aceleracion de decodificacion especulativa para el modelo objetivo Mistral 5 Nano 95B-A7B en `spark.cu v7`.
- Mantenimiento de la distribucion del modelo objetivo (rechazo exacto, KL de 0,03005 en `v7-lossless`).
- Dos modos de ejecucion documentados: `v7-lossless` (sin perdida de calidad) y `v7-turbo` (mayor rendimiento, 132,6 tok/s C1 y 328,7 tok/s C16 en la variante Blackfrost).
- Compatibilidad con dos modelos objetivo: el stock de Mistral y la variante Blackfrost Derisked (0/26 rechazos segun la model card).
- No es un modelo conversacional por si mismo: no genera texto de forma autonoma, no soporta tool calling, no tiene modo thinking ni vision, y no se documentan capacidades multilingues propias mas alla de los idiomas presentes en los datos de entrenamiento.

## Casos de uso

- Servicio de inferencia de Mistral 5 Nano en una unica DGX Spark: cargando el drafter junto al modelo stock con `./scripts/launch.sh v7-lossless 8080` se obtienen 104,5 tok/s en concurrencia 1 y 219,9 tok/s en concurrencia 16, lo que hace viable atender cargas interactivas en un equipo de escritorio.
- Prefilling de prompts largos en produccion: los 4.758 tok/s en frio para 8K permiten procesar documentos extensos o contextos RAG sin cuellos de botella en la fase de prefill.
- Despliegue de un asistente sin censura: con la variante Blackfrost Derisked y su drafter correspondiente se obtienen 100,9 tok/s C1 y 0/26 rechazos en las pruebas del autor, util para entornos internos de investigacion que requieren respuestas sin filtros.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: el repositorio sirve como referencia reproducible para medir el impacto de EAGLE-3 con 3 taps frente a decodificacion nativa en GPQA-Diamond, MMLU-Pro, HumanEval y LiveCodeBench.
- Generacion de codigo asistida en local: el modelo objetivo alcanza 94,51% en HumanEval y 65,0% en LiveCodeBench segun la model card, y con el drafter se mantiene esa calidad a mayor velocidad, adecuado para entornos de desarrollo con requisitos de privacidad.
- Razonamiento matematico y SQL en pipelines internos: los datos de entrenamiento incluyen MetaMathQA y `sql-create-context`, por lo que el drafter esta ajustado a ese tipo de prompts y acelera tareas de generacion de consultas y resolucion de problemas.
- Benchmarking de hardware GB10: el repositorio documenta cifras concretas (104,5/219,9 tok/s, 4.758 tok/s de prefill) utiles para comparar el rendimiento de DGX Spark frente a H100 o GPUs de consumo en cargas MoE de 95B.

## Benchmarks y rendimiento

Datos publicados en la model card para la variante stock sobre 1x DGX Spark con `spark.cu v7-lossless`:

| Metrica | Valor |
|---|---|
| Throughput C1 | 104,5 tok/s |
| Throughput C16 | 219,9 tok/s |
| Prefill en frio 8K | 4.758 tok/s |
| Delta KL frente al objetivo | 0,00000 (KL = 0,03005 en `v7-lossless`) |
| GPQA-Diamond | 82,83% |
| MMLU-Pro | 81,00% |
| HumanEval | 94,51% |
| LiveCodeBench | 65,0% |
| Media de 4 benchmarks | 80,84% (vs 79,60% nativo) |

Variante Blackfrost Derisked: 100,9 tok/s C1, 208,0 tok/s C16, 4.764 tok/s de prefill en frio 8K, 65,9 tok/s en frances; en modo `v7-turbo`, 132,6 tok/s C1 y 328,7 tok/s C16. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el drafter: 209 MB por fichero; el modelo objetivo de 95B-A7B requiere memoria adicional no especificada en la informacion disponible.
- GPU recomendadas: NVIDIA DGX Spark con GB10 (sm_121a, 273 GB/s de ancho de banda), unica configuracion validada en la model card.
- Cabe en GPU de consumo: no disponible; el motor `spark.cu v7` esta orientado a GB10 y no se documenta compatibilidad con RTX 4090 u otras.
- Opciones de despliegue: exclusivamente `spark.cu v7` (repositorio `andginja/spark.cu`, compilacion con `make -j` y lanzamiento con `./scripts/launch.sh`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 104,5 tok/s C1 y 219,9 tok/s C16 en lossless; 132,6 tok/s C1 y 328,7 tok/s C16 en turbo (variante Blackfrost); 4.758-4.764 tok/s de prefill en frio 8K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral 5 Nano 95B-A7B (objetivo) | 95B totales / 7B activos | No disponible | 79,60% media 4 benchmarks segun model card | Mistral 5 Ecosystem Open-Weight | Pesos abiertos en preview |
| Mistral 5 Flash | No disponible | No disponible | 40,4 en Artificial Analysis Intelligence Index | No disponible | Preview |
| Este repositorio (drafter EAGLE-3) | 209 MB (25 tensores) | Depende del objetivo | Acelera el objetivo a 104,5 tok/s C1 | Mistral 5 Ecosystem Open-Weight | Hugging Face (0 descargas, 1 like) |

No se dispone de datos suficientes para comparar con otros borradores especulativos EAGLE-3 publicados; no disponible.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo objetivo y `spark.cu v7` los pesos no son utilizables.
- Dependencia fuerte de un motor propietario/de autor (`spark.cu v7`) y de un hardware concreto (DGX Spark GB10, sm_121a); no se documenta portabilidad a otras GPUs ni a frameworks estandar.
- El repositorio tiene 0 descargas y 1 like, con fecha de creacion 2026-12-21: es un artefacto muy reciente y sin validacion externa conocida.
- La licencia `mistral-5-ecosystem-open-weight` deriva de la de Mistral; VentureBeat menciona un umbral de licencia comercial de 1.000 millones de dolares, por lo que conviene revisar `LICENSE.md` antes de uso comercial.
- Los datos de entrenamiento incluyen prompts de `OpenAssistant/oasst2` y otros datasets publicos, con los sesgos y riesgos de alucinacion inherentes al modelo objetivo.
- La variante Blackfrost Derisked esta explicitamente descensurada (0/26 rechazos), lo que puede generar contenido inapropiado en produccion.
- Los benchmarks reportados (GPQA, MMLU-Pro, HumanEval, LiveCodeBench) son del modelo objetivo con el drafter, no del drafter en aislamiento, y no se han verificado de forma independiente.
- No se documentan idiomas soportados de forma oficial ni longitud de contexto; las cifras de rendimiento en frances (65,9 tok/s) son las unicas multilingues publicadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/andginja/Mistral-5-Nano-95B-A7B-EAGLE3-3Tap
- Motor de inferencia `spark.cu`: https://github.com/andginja/spark.cu
- Modelo base stock: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Modelo base Blackfrost Derisked: https://huggingface.co/Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked
- Anuncio de Mistral 5: https://mistral.ai/news/mistral-5/
- Analisis en DataCamp: https://www.datacamp.com/blog/mistral-5-nano-and-flash
- Articulo en Tom's Hardware: https://www.tomshardware.com/tech-industry/artificial-intelligence/mistral-5-flash-vies-for-the-crown-as-top-open-ai-model-outside-china-with-nvidias-help-smaller-95b-nano-fits-on-a-single-h100-and-beats-mistrals-own-1t-flagship
- Articulo en VentureBeat: https://venturebeat.com/technology/mistral-5-surprises-with-nano-and-flash-models-that-outperform-its-prior-flagship-at-1-11-to-2-5-the-size-and-nano-runs-on-a-single-gpu
- Analisis en Artificial Analysis: https://artificialanalysis.ai/articles/mistral-5-flash-and-nano
