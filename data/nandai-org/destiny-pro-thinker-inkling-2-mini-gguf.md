# nandai-org/Destiny-Pro-Thinker-Inkling-2-Mini-GGUF

## Resumen

Destiny Pro Thinker — Inkling-2-Mini (GGUF) es una distribucion cuantizada en formato GGUF del modelo base `thinkingmachines/Inkling-2-Mini`, desarrollado por Thinking Machines Lab, Inc. y curada por Nandai Jewels (Victoria, Columbia Britanica, Canada) para su aplicacion de escritorio Destiny, orientada a Macs con Apple Silicon. El modelo emplea una arquitectura de mezcla de expertos (MoE) dispersa y "looped" (con paso recurrente), con 26.070.390.272 parametros totales (26,4B segun la model card), de los cuales aproximadamente 3,4B estan activos en una sola pasada y 5,4B son activos efectivos por token. Soporta ventanas de contexto de hasta 1.048.576 (1M) tokens.

El proposito declarado del empaquetado es llevar razonamiento deliberativo de largo horizonte, sintesis multi-documento y ejecucion estructurada de herramientas directamente a hardware local Apple Silicon con 24 GB o mas de memoria unificada, evitando costes por token de API en la nube. La distribucion se centra en texto, codigo, razonamiento y tool calling estructurado; aunque el modelo upstream incluye preentrenamiento multimodal, esta version GGUF esta configurada y verificada especificamente para flujos de texto.

La relevancia actual del artefacto radica en su combinacion de contexto de 1M tokens con un regimen de parametros activos reducido (3,4B por pasada), lo que permite ejecutar un modelo de 26B totales en un Mac de gama alta mediante cuantizacion Q4_K_M de 15,47 GiB. La licencia es Apache 2.0, con la salvedad de que el autor upstream anade una politica de uso aceptable adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) dispersa y "looped" (paso recurrente) |
| Parametros totales | 26.070.390.272 (26,4B) |
| Parametros activos | 3,4B en una sola pasada; 5,4B activos efectivos por token |
| Longitud de contexto | Hasta 1.048.576 (1M) tokens |
| Tipos de cuantizacion | UD-Q4_K_M (15,47 GiB), UD-Q8_K_XL (21,30 GiB), Q6_K (disponible, sin tamano detallado en la informacion) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 + Thinking Machines Model Acceptable Use Policy (Model AUP) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de mezcla de expertos dispersa con un esquema "looped" (reutilizacion de capas o pasos recurrentes), lo que explica la diferencia entre los 26,4B parametros totales y los 3,4B activos por pasada, con un total de 5,4B activos efectivos por token. Esta configuracion busca mantener la capacidad de un modelo grande mientras reduce el coste computacional por token, algo especialmente relevante para inferencia local en memoria unificada. La ventana de contexto alcanza 1M tokens, lo que situa al modelo en la categoria de contexto largo.

La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona que el modelo upstream incluye preentrenamiento multimodal, aunque esta distribucion GGUF se limita a texto, codigo, razonamiento y tool calling. Tampoco se especifican innovaciones adicionales como decodificacion especulativa o atencion lineal mas alla de la propia arquitectura MoE looped.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Razonamiento deliberativo de largo horizonte y sintesis multi-documento (codebases, corpus de investigacion, transcripciones, especificaciones tecnicas).
- Generacion de codigo y trabajo sobre repositorios extensos.
- Ejecucion estructurada de herramientas (tool calling) en flujos multi-paso.
- Razonamiento multi-paso orientado a agentes.
- Capacidades multilingues limitadas al ingles (unico idioma declarado).
- Capacidad multimodal solo en el modelo upstream; esta distribucion GGUF esta verificada para texto, codigo, razonamiento y tool calling. El OCR de imagenes y documentos en la app Destiny usa frameworks nativos de vision de macOS.
- Integracion con flujos de trabajo especializados de la aplicacion Destiny: auditorias SEO/AEO, generacion de JSON-LD Schema.org, verificacion de citas en arXiv/Crossref/OpenAlex y analisis de documentos financieros.

## Casos de uso

- Sintesis multi-documento en local: el modelo puede procesar corpus de investigacion, transcripciones y especificaciones tecnicas de hasta 1M tokens en un Mac con 24 GB o mas de memoria unificada, permitiendo resumenes y comparaciones cruzadas sin enviar datos a la nube.
- Asistencia sobre codebases extensos: con contexto de 1M tokens y soporte de tool calling, puede analizar repositorios completos, localizar dependencias y proponer refactorizaciones dentro de un flujo de desarrollo local.
- Auditoria SEO y AEO: genera y valida Schema.org JSON-LD, modela grafos de entidades y verifica citas contra arXiv, Crossref y OpenAlex, un flujo integrado en la app Destiny.
- Escritura tecnica y academica: estructuracion de articulos largos, generacion de minisites interactivas y verificacion de originalidad, aprovechando el contexto largo para mantener coherencia entre secciones.
- Investigacion financiera analitica: formulacion de hipotesis estructuradas, comparacion de eventos historicos y analisis de documentos regulatorios (SEC EDGAR, CFTC, EIA) junto con datos de mercado; el autor advierte que es solo para uso informativo y analitico.
- Asistente de razonamiento y agentes locales: ejecucion de cadenas multi-paso con llamadas a herramientas en un escritorio macOS, sin coste por token de API, adecuado para tareas de automatizacion personal o prototipado de agentes.
- Despliegue en entornos con requisitos de soberania de datos: al ejecutarse completamente en local con pesos verificados por SHA-256, encaja en escenarios donde la informacion no puede salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye graficos de throughput de decodificacion en Apple M4 Pro con 24 GB de memoria unificada y referencias a DOIs de Zenodo en CERN, pero no se proporcionan cifras numericas de MMLU, HumanEval, GSM8K ni de otras evaluaciones estandar en el texto disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 24 GB o mas para la cuantizacion UD-Q4_K_M (15,47 GiB); 32 GB o 36 GB o mas para UD-Q8_K_XL (21,30 GiB).
- Hardware objetivo: Macs con Apple Silicon (M1, M2, M3, M4) con memoria unificada. La aplicacion Destiny requiere 24 GB o mas.
- Cabe en GPU de consumo: la distribucion esta pensada para memoria unificada de Apple Silicon; no se documentan requisitos para GPU discretas NVIDIA o AMD en la informacion disponible.
- Opciones de despliegue: la via principal es la app Destiny (DMG notarizado de 288,17 MB); al ser formato GGUF, es compatible con runners GGUF estandar, aunque la model card no detalla compatibilidad explicita con llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: la model card incluye un grafico de throughput de decodificacion en M4 Pro 24 GB, pero no se ofrecen cifras concretas en el texto. La huella de la GUI se declara en 399-421 MB con pesos GGUF mapeados en memoria (MAP_SHARED, 0 B dirty).

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos de la misma categoria que permitan una comparacion rigurosa. Como referencia estructural, el propio modelo base `thinkingmachines/Inkling-2-Mini` seria el punto de comparacion natural frente a esta cuantizacion GGUF, pero no se dispone de sus metricas en el material consultado.

## Limitaciones y advertencias

- Idioma: solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- Modalidad: aunque el modelo upstream tiene preentrenamiento multimodal, esta distribucion GGUF esta limitada a texto, codigo, razonamiento y tool calling.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad ni tasas de alucinacion; en tareas de sintesis multi-documento y verificacion de citas conviene validar las salidas.
- Sesgos: no se proporciona informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento.
- Licencia: Apache 2.0 permite uso comercial, pero el autor upstream anade la Thinking Machines Model Acceptable Use Policy, que puede imponer restricciones adicionales de uso; conviene revisarla antes de desplegar en produccion.
- Dependencia de plataforma: el flujo verificado esta orientado a la app Destiny en macOS con Apple Silicon; el soporte en otras plataformas o runners no esta documentado en la informacion disponible.
- Verificacion de integridad: la model card proporciona digests SHA-256 por artefacto; se recomienda comprobarlos antes de ejecutar los pesos.
- Contexto de 1M tokens: no se detalla como se comporta el rendimiento ni la calidad de atencion en el extremo superior de la ventana; el coste de memoria del KV cache a 1M tokens puede ser prohibitivo en configuraciones de 24 GB.

## Enlaces

- Hugging Face: https://huggingface.co/nandai-org/Destiny-Pro-Thinker-Inkling-2-Mini-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Sitio del curador: https://nandai.org
- Descarga de la app Destiny para Mac: https://nandai.org/download
- Calculadora de memoria unificada para GGUF en Apple Silicon: https://nandai.org/tools/gguf-vram-calculator
- Politica de uso aceptable del modelo upstream: https://thinkingmachines.ai/model-acceptable-use-policy/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- DOI Zenodo 1: https://doi.org/10.5281/zenodo.24711716
- DOI Zenodo 2: https://doi.org/10.5281/zenodo.24711718
- DOI Zenodo 3: https://doi.org/10.5281/zenodo.24712377
- DOI Zenodo 4: https://doi.org/10.5281/zenodo.24712381
- X oficial del curador: https://x.com/nandaiorg
