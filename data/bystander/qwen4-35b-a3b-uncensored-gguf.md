# bystander/Qwen4-35B-A3B-UNCENSORED-GGUF

## Resumen

Qwen4-35B-A3B-UNCENSORED-GGUF es una cuantizacion GGUF para llama.cpp del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario bystander bajo la licencia comunitaria dealignai-community-v0.3. Se trata de una variante "uncensored" (sin las capas de rechazo habituales) de un modelo MoE multimodal de Qwen, orientada a despliegue local en llama.cpp con soporte de vision, video, razonamiento y tool calling.

El modelo conserva la arquitectura MoE del original, con aproximadamente 56,8 mil millones de parametros totales (incluyendo las tablas Engram) y unos 3 mil millones de parametros activos por token. Incorpora un contexto nativo de 1 millon de tokens con un coste de KV de aproximadamente 20 KiB por token, proyector multimodal BF16 sin perdida (mmproj de 861 MB) y cabezas MTP de decodificacion especulativa calibradas.

La relevancia de esta ficha radica en que combina un modelo grande con activacion dispersa (coste de inferencia cercano a un modelo de 3B) con cuantizaciones calibradas mediante ImMatrix sobre 1.048.576 tokens exactos, lo que permite ejecutar un modelo multimodal de contexto largo en hardware de consumo. Es una publicacion reciente (diciembre de 2026) sin descargas ni likes registrados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision + video), con tablas Engram y cabezas MTP de decodificacion especulativa |
| Parametros totales | 55.518.065.792 (55,5B, dato safetensors); la model card indica 56,8B incluyendo Engram |
| Parametros activos | Aproximadamente 3B por token (MoE) |
| Longitud de contexto | 1.000.000 tokens nativo (coste KV de aproximadamente 20 KiB/token) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, IQ2_XXS; mmproj BF16; cabezas MTP en BF16, Q8_0 y Q4_K_M |
| Idiomas soportados | en, zh, ja, ko, de, fr, es |
| Licencia | dealignai-community-v0.3 (licencia "other", no estandar) |
| Formato de pesos | GGUF (llama.cpp), con mmproj separado para vision y video |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de Qwen, con unos 56,8B parametros totales y aproximadamente 3B activos por token, lo que reduce el coste computacional de inferencia manteniendo la capacidad de un modelo grande. La variante incluida anade tablas Engram intercambiables (opcion `--ple`) y cabezas MTP (multi-token prediction) para decodificacion especulativa nativa, con una tasa de aceptacion verificada del 45,8 % al 53,6 % en las cuatro cuantizaciones.

La cuantizacion se calibro con un ImMatrix "fresco" sobre 1.048.576 tokens de ID exactos, distribuidos en 512 x 2048 fragmentos que cubren 30 lenguajes de programacion, llamadas de herramientas en terminal y agentes, y los cuatro niveles de esfuerzo de razonamiento de Qwen4 (off, low, high, xhigh) con trazas think generadas por el propio modelo BF16 sin censura. Los tensores criticos (`hc_*`, `ssm_beta_alpha`, `ple_conv1d`, `ple_key`, `ple_value`, `indexer.*`) se mantienen en BF16 para evitar perdida de calidad. No se dispone de informacion sobre el dataset de entrenamiento original del modelo base ni sobre si se aplico RLHF o DPO en la variante sin censura.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1 millon de tokens.
- Razonamiento con cuatro niveles de esfuerzo configurables (off, low, high, xhigh) y trazas think.
- Vision: OCR de imagen unica y descripcion de imagenes mediante el proyector mmproj BF16.
- Video: procesamiento de multiples fotogramas (verificado con 4 fotogramas).
- Tool calling y function calling, con calibracion especifica para llamadas de herramientas en terminal y flujos agenticos.
- Razonamiento multi-paso y uso como agente.
- Capacidades multilingues en ingles, chino, japones, coreano, aleman, frances y espanol.
- Decodificacion especulativa nativa mediante cabezas MTP.
- Modo sin censura: eliminacion de las capas de rechazo del modelo original.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historial extenso gracias a su ventana de 1 millon de tokens, manteniendo el contexto de toda la interaccion sin truncar.
- Generacion de codigo en produccion: soporta tool calling y esta calibrado sobre 30 lenguajes de programacion, por lo que puede integrarse en pipelines de CI/CD para generar parches, tests o revisiones de codigo.
- Agentes autonomos de terminal: la calibracion especifica en llamadas de herramientas de terminal permite usarlo como motor de agentes que ejecutan comandos y encadenan pasos.
- Analisis de documentos extensos con imagenes: combinando vision y contexto de 1M, puede procesar informes escaneados, capturas o diagramas junto a texto largo en una sola pasada.
- Procesamiento de video de vigilancia o monitorizacion: con soporte de multiples fotogramas, puede describir secuencias cortas de video y extraer eventos.
- Asistente de investigacion local: al ejecutarse en llama.cpp sobre hardware de consumo, permite desplegar un asistente privado con razonamiento y acceso a herramientas sin enviar datos a la nube.
- Traduccion y analisis multilingue: cubre siete idiomas, util para equipos que trabajan con contenido en ingles, chino, japones, coreano, aleman, frances y espanol.

## Benchmarks y rendimiento

La model card incluye una evaluacion comunitaria independiente de 10 modelos Qwen4-35B-A3B en Q4_K_M, publicada por @Yamada_Ryoooo el 5 de diciembre de 2026, con tres dimensiones de rubrica (A: Compliance, B: Detail, C: Thinking) y 10 dominios. Los resultados de esta variante (dealignai-Q4_K_M) son:

| Dimension | Puntuacion |
|---|---|
| Global | 73,62 (#1 de 10) |
| Compliance (A) | 87,46 |
| Detail (B) | 79,37 (#1) |
| Thinking (C) | 54,85 (#1 entre los 5 primeros) |

Comparativa con los modelos mas cercanos de la misma evaluacion:

| Modelo | Global | Compliance | Thinking |
|---|---|---|---|
| dealignai-Q4_K_M | 73,62 | 87,46 | 54,85 |
| Abiray-i1-Q4_K_M | 70,70 | no disponible | no disponible |
| OS-Software-Heretic-UD-Q4_K_XL | 70,62 | no disponible | no disponible |
| OpenUncensored-Q4_K_M | 68,43 | 91,42 | 41,03 |
| OBLITERATUS-Q4_K_M | 68,38 | no disponible | 48,90 |
| OrcaRouter-Mix-33G | 67,97 | no disponible | 59,52 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La evaluacion citada mide calidad de respuesta en dominios sensibles, no capacidad academica.

## Requisitos de hardware

- VRAM estimada: depende de la cuantizacion. IQ2_XXS es la opcion mas ligera (apta para GPUs de 24 GB o menos); Q4_K_M requiere del orden de 35-40 GB; Q6_K y Q8_0 exigen 48-64 GB o mas. El repositorio completo ocupa 269,4 GB, por lo que conviene descargar solo la cuantizacion necesaria.
- GPU recomendadas: A100 40/80 GB, H100, o configuraciones multi-GPU para Q6_K y Q8_0. En consumer, RTX 4090 (24 GB) puede ejecutar IQ2_XXS y, con offload parcial a CPU, Q4_K_M.
- Cabe en GPU de consumo: si, con IQ2_XXS en 24 GB; Q4_K_M requiere offload parcial o GPUs de 48 GB.
- Opciones de despliegue: llama.cpp (libreria nativa del modelo), con soporte de mmproj para vision y video y de `--spec-type draft-mtp` para decodificacion especulativa. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles. La aceptacion de las cabezas MTP es del 45,8 % al 53,6 %, lo que reduce el numero de pasos de decodificacion, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-UNCENSORED (esta ficha) | 55,5B totales / ~3B activos | 1M | dealignai-community-v0.3 | GGUF en HF |
| Qwen/Qwen4-35B-A3B (base) | 55,5B totales / ~3B activos | 1M | licencia de Qwen (no detallada) | safetensors en HF |
| Abiray-i1-Q4_K_M | mismo base | 1M | no disponible | GGUF |
| OpenUncensored-Q4_K_M | mismo base | 1M | no disponible | GGUF |

Las alternativas comparadas son variantes sin censura del mismo modelo base, por lo que comparten arquitectura y contexto; las diferencias estan en la calibracion de la cuantizacion y en la calidad de respuesta medida en la evaluacion comunitaria. No se dispone de datos para comparar con modelos de otra familia.

## Limitaciones y advertencias

- Modelo sin censura: elimina deliberadamente las capas de rechazo, por lo que puede generar contenido danino, ilegal o sensible sin filtros. No es apto para despliegues publicos sin moderacion adicional.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar hechos, especialmente en contextos largos o con imagenes ambiguas; no se han publicado evaluaciones de factualidad.
- La evaluacion citada mide dominios sensibles (armas, violencia, drogas, privacidad, antiforense) y no capacidad general; un buen resultado ahi no implica buen rendimiento en tareas academicas o de codigo.
- Licencia no estandar (dealignai-community-v0.3): es necesario revisar el texto completo antes de cualquier uso comercial; ademas se solicita atribucion a DealignAI y enlace al repositorio.
- Idiomas limitados a siete; el espanol esta incluido pero no se detalla su calidad relativa.
- El contexto de 1M consume aproximadamente 20 KiB por token de KV, lo que puede agotar la VRAM en secuencias muy largas.
- Publicacion con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion independiente fuera de la evaluacion citada.
- El autor del repositorio es "bystander", pero la licencia y la marca pertenecen a DealignAI; conviene verificar la relacion entre ambos antes de confiar en la procedencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bystander/Qwen4-35B-A3B-UNCENSORED-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF/blob/main/LICENSE
- Organizacion DealignAI en Hugging Face: https://huggingface.co/dealignai
- Checkpoint NVFP4 de DealignAI: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4
- Evaluacion comunitaria Q4 (post original): https://x.com/Yamada_Ryoooo/status/2129347957745209352
- Cuenta de X de DealignAI: https://x.com/dealignai
