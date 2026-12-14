# flintglass/Gemma-4-26B-A4B-PrismDiff-GGUF

## Resumen

Gemma-4-26B-A4B-PrismDiff es un ajuste fino (fine-tuning) del modelo base google/gemma-4-26b-a4b-it, desarrollado por Flintglass Labs y especializado en la revision automatica de diffs de pull requests (PR) y en la deteccion de bugs. El autor publica en este repositorio las cuantizaciones GGUF del modelo ajustado, orientadas a su ejecucion local mediante llama.cpp, Ollama, LM Studio y Jan. El modelo hereda la arquitectura MoE del Gemma 4 base, con aproximadamente 25.230 millones de parametros totales y, segun la nomenclatura A4B, 4.000 millones de parametros activos por token.

El modelo resuelve un problema concreto: la revision de codigo asistida por IA en entornos de desarrollo local, con capacidad de clasificar si un diff introduce un bug, identificar la categoria del defecto y reducir falsos positivos sobre cambios benignos. El ajuste se ha realizado sobre el corpus propio PrismDiff-Hard-Corpus y se evalua con el benchmark PrismDiff-Hard, compuesto por 500 pares contrafactuales y 1.000 diffs de PR.

La relevancia actual radica en su licencia Apache-2.0, que permite uso comercial sin restricciones adicionales, y en la disponibilidad de cuantizaciones GGUF de 15,64 GB (Q4_K_M) y 17,82 GB (Q5_K_M), que lo hacen desplegable en hardware de consumo de gama alta. El modelo esta publicado unicamente en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), derivada de Gemma 4 (no se detalla la configuracion interna) |
| Parametros totales | 25.233.142.046 (~25,23 mil millones) |
| Parametros activos | ~4 mil millones (inferido de la nomenclatura A4B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (15,64 GB) y Q5_K_M (17,82 GB) en GGUF; el modelo base se distribuye en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en BF16/safetensors |
| Modelo base | google/gemma-4-26b-a4b-it (ajustado por Flintglass) |
| Dataset de ajuste | flintglass/PrismDiff-Hard-Corpus |
| Tamano del repositorio | 35,9 GB |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26b-a4b-it, un transformer con arquitectura de mezcla de expertos (MoE) de aproximadamente 25.230 millones de parametros totales y unos 4.000 millones activos por token, segun la convencion de nombres A4B. Flintglass ha aplicado un ajuste fino supervisado (el autor menciona "LoRA model" en la nota de evaluacion, lo que sugiere entrenamiento mediante LoRA y posterior fusion de pesos) sobre el corpus PrismDiff-Hard-Corpus, orientado especificamente a la revision de diffs de codigo y a la clasificacion de bugs en ocho categorias.

La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. El benchmark de evaluacion, PrismDiff-Hard, consta de 500 pares contrafactuales y 1.000 diffs de PR, evaluados en BF16 sobre el modelo fusionado. Las cuantizaciones GGUF se validaron unicamente con pruebas de humo (smoke tests) mediante llama-cli, no con la evaluacion completa.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Revision de diffs de codigo (git diff) y deteccion de bugs introducidos por un cambio.
- Clasificacion de defectos en ocho categorias (8-Class Cat Acc en el benchmark).
- Discriminacion entre cambios benignos y cambios con bug, con enfasis en la reduccion de falsos positivos (Hard-Benign FPR).
- Generacion de respuestas concisas: promedio de 58,6 tokens por evaluacion, un 43,8 % menos que el modelo base sin ajustar.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Revision automatica de pull requests en local: el modelo analiza el diff de un PR y determina si introduce un bug, integrándose en un hook de pre-commit o en un bot de CI que ejecuta llama.cpp sobre el diff antes de aprobar la fusion.
- Deteccion de regresiones en pipelines de CI/CD: con un F1 de bugs del 89,35 % en el benchmark, puede actuar como filtro previo a la revision humana, marcando los diffs de mayor riesgo para revision prioritaria.
- Clasificacion y triaje de incidencias: la capacidad de clasificacion en ocho categorias permite etiquetar automaticamente los defectos detectados y asignarlos al equipo o al tipo de fallo correspondiente.
- Reduccion de ruido en revisiones masivas: con un FPR del 0,80 % sobre cambios benignos, es adecuado para entornos con alto volumen de PRs donde los falsos positivos erosionan la confianza del equipo.
- Asistencia a desarrolladores en el IDE: integrado via Ollama o LM Studio, puede ofrecer una segunda opinion sobre un cambio antes de enviarlo, con respuestas cortas (media de 58,6 tokens) que encajan en interfaces de edicion.
- Auditoria de codigo en entornos con requisitos de privacidad: al ejecutarse en local con GGUF y licencia Apache-2.0, permite revisar codigo propietario sin enviar diffs a servicios externos.
- Formacion y revision de equipos junior: el modelo puede explicar por que un diff concreto es sospechoso, sirviendo como herramienta de aprendizaje en revisiones de codigo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el benchmark PrismDiff-Hard (n = 500 pares contrafactuales / 1.000 diffs de PR, evaluacion en BF16):

| Modelo | Pairwise Acc ↑ | Bug F1 ↑ | Hard-Benign FPR ↓ | Bug Recall ↑ | 8-Class Cat Acc ↑ | Avg Tokens |
|---|---:|---:|---:|---:|---:|---:|
| Gemma-4-26B-A4B-PrismDiff (BF16) | 80,80 % (+22,00 pts) | 89,35 % | 0,80 % | 81,40 % | 78,20 % | 58,6 (-43,8 %) |
| google/gemma-4-26b-a4b-it (base sin ajustar) | 58,80 % | 77,46 % | 19,60 % | 75,60 % | 61,60 % | 104,2 |

El ajuste mejora la precision por pares en 22 puntos, reduce el FPR sobre cambios benignos del 19,60 % al 0,80 % y disminuye la longitud media de respuesta un 43,8 %. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras corresponden al modelo fusionado en BF16; las cuantizaciones GGUF solo se validaron con pruebas de humo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GB para Q4_K_M y 18 GB para Q5_K_M, mas el overhead de contexto y de la cache KV.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para las cuantizaciones publicadas con margen de contexto.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y RTX 3090 (24 GB) con Q4_K_M o Q5_K_M; en GPUs de 16 GB el margen es muy ajustado y puede requerir offload parcial a CPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, LM Studio y Jan, segun la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismDiff (este) | ~25,23 mil M totales / ~4 mil M activos | no disponible | Revision de diffs y deteccion de bugs | Apache-2.0 | GGUF en HF; base en BF16 |
| google/gemma-4-26b-a4b-it | ~25,23 mil M totales / ~4 mil M activos | no disponible | Proposito general | Licencia Gemma (no confirmada) | HF |
| Alternativas especializadas en revision de codigo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos especializados en revision de diffs con los que comparar directamente. La comparacion mas solida es frente al modelo base sin ajustar, incluida en la tabla de benchmarks.

## Limitaciones y advertencias

- El modelo solo soporta ingles; no se ha validado su comportamiento en castellano ni en otros idiomas.
- La evaluacion se realizo en BF16 sobre el modelo fusionado; las cuantizaciones GGUF solo pasaron pruebas de humo, por lo que el rendimiento real en Q4_K_M y Q5_K_M puede diferir de las cifras publicadas.
- El benchmark PrismDiff-Hard es propio del autor y esta construido sobre su corpus; existe riesgo de sobreajuste al dominio y de que los resultados no generalicen a otros repositorios o lenguajes de programacion.
- Riesgo de alucinacion no cuantificado: la model card no reporta metricas de fidelidad de las explicaciones generadas, solo de clasificacion.
- Sesgos conocidos: no documentados en la informacion proporcionada; al derivar de un modelo base de proposito general, puede heredar sesgos de este.
- Limitaciones de contexto: la longitud de contexto no se especifica, lo que impide garantizar el analisis de diffs muy extensos o de PRs con multiples ficheros.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones de la licencia del modelo base Gemma 4 de Google, ya que el ajuste no las sustituye necesariamente.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- No hay informacion sobre soporte de tool calling ni de razonamiento multi-paso, lo que limita su uso en pipelines de agentes complejos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismDiff-GGUF
- Modelo base ajustado (BF16): https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismDiff
- Modelo original de Google: google/gemma-4-26b-a4b-it (referenciado en la model card, sin URL directa proporcionada)
- Dataset de ajuste: flintglass/PrismDiff-Hard-Corpus (referenciado en la model card, sin URL directa proporcionada)
- Papers, blogs, repos y demos adicionales: no disponible en la informacion proporcionada.
