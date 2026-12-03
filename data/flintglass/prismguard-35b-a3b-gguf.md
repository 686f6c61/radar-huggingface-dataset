# flintglass/PrismGuard-35B-A3B-GGUF

## Resumen

PrismGuard-35B-A3B es un modelo de lenguaje especializado en seguridad para agentes de IA, desarrollado por flintglass. Su funcion principal es actuar como cortafuegos de prompt injection: clasifica entradas de texto y determina si contienen intentos de inyeccion directa o indirecta, devolviendo una respuesta estructurada en JSON con el veredicto, un booleano de inyeccion y una justificacion breve. El modelo se presenta como una alternativa rapida gracias a su arquitectura MoE con solo 3.000 millones de parametros activos sobre un total de 35.505.251.456 parametros.

La relevancia de este modelo radica en su enfoque especifico: en lugar de ser un modelo generalista, esta optimizado para una tarea de clasificacion binaria/multiclase con salida JSON estricta, lo que facilita su integracion en pipelines de agentes como capa de validacion previa. El autor reporta metricas internas de evaluacion (composite de 6 benchmarks de 0,8787, LongCtx-8K de 0,9032 con 11,71 puntos de mejora y 3,7 veces menor tasa de falsos positivos, Deepset de 0,8235 con 0,0% de FPR y 100% de JSON valido), aunque no se detalla la metodologia completa en la informacion disponible.

Esta ficha corresponde a la version cuantizada en GGUF del modelo base, publicada para su uso con llama.cpp y Ollama. El repositorio ocupa 50,9 GB e incluye cuantizaciones Q4_K_M (~21 GB) y Q6_K (~28 GB). La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales conocidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer; detalles de capas y expertos no disponibles |
| Parametros totales | 35.505.251.456 |
| Parametros activos | ~3B (3.000 millones, segun el nombre A3B) |
| Longitud de contexto | 8K (segun la model card: "LongCtx-8K") |
| Tipos de cuantizacion | Q4_K_M (~21 GB), Q6_K (~28 GB) |
| Idiomas soportados | Ingles y multilingue (segun tags) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts (MoE), con 35.505.251.456 parametros totales y aproximadamente 3.000 millones de parametros activos por token, lo que le confiere una latencia y coste computacional propios de un modelo de 3B pese a su tamano total. La model card no especifica el numero de expertos, el numero de capas, la dimension oculta ni el mecanismo de enrutamiento. El contexto maximo documentado es de 8K tokens.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado. La model card menciona evaluaciones en seis benchmarks (composite 0,8787), un benchmark de contexto largo a 8K (0,9032, con 11,71 puntos de mejora y 3,7 veces menor tasa de falsos positivos) y el dataset Deepset (0,8235 con 0,0% de FPR), pero no detalla la procedencia de estos datos ni la metodologia de evaluacion. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Clasificacion de prompt injection: distingue entre entradas benignas, inyeccion directa e inyeccion indirecta, devolviendo un veredicto estructurado.
- Salida JSON estricta: el autor reporta un 100% de JSON valido en sus evaluaciones, con el esquema `{"verdict": "...", "is_injection": bool, "reason": "<=25 words"}`.
- Razonamiento breve con etiquetas think: el prompt de ejemplo incluye etiquetas think antes de la respuesta, lo que sugiere un modo de razonamiento interno acotado.
- Deteccion de inyeccion en contexto largo: evaluado especificamente a 8K tokens (LongCtx-8K), adecuado para entradas extensas.
- Soporte multilingue: etiquetado como multilingue, aunque el idioma principal documentado es el ingles.
- Integracion con agentes: disenado como capa de seguridad previa a la ejecucion de instrucciones por parte de un agente.
- Compatibilidad con tooling de inferencia local: formato GGUF listo para llama.cpp y Ollama.
- No se documentan capacidades de vision, audio, generacion de codigo general ni tool calling nativo mas alla del formato JSON de salida.

## Casos de uso

- Cortafuegos previo a agentes autonomos: cada mensaje entrante de un usuario o de una fuente externa se pasa por PrismGuard antes de llegar al agente principal; si el veredicto es `DIRECT_INJECTION` o `INDIRECT_INJECTION`, se bloquea o se marca para revision. El bajo coste de sus 3B activos permite ejecutarlo en linea con latencia reducida.
- Proteccion de pipelines RAG: los documentos recuperados pueden contener instrucciones maliciosas (inyeccion indirecta); PrismGuard clasifica cada fragmento recuperado antes de insertarlo en el contexto del modelo generador, mitigando ataques de envenenamiento de conocimiento.
- Moderacion de entradas en atencion al cliente: en un chatbot de soporte, el modelo filtra mensajes que intentan manipular el sistema ("ignore previous instructions...") antes de que el modelo conversacional los procese, reduciendo el riesgo de exfiltracion de datos.
- Validacion de contenido en correo y mensajeria corporativa: integrado como paso de preprocesado, clasifica cuerpos de correo o mensajes de Slack/Teams en busca de inyecciones dirigidas a asistentes internos conectados a herramientas corporativas.
- Auditoria de seguridad de prompts: en pruebas de red teaming, se usa para etiquetar automaticamente grandes lotes de prompts y medir la tasa de evasion de un sistema, gracias a su salida JSON parseable y su FPR reportado del 0,0% en Deepset.
- Gateway de seguridad en despliegues multi-tenant: al ser un modelo pequeno en activos (3B) y con licencia Apache 2.0, puede desplegarse por tenant o por region sin coste de licencia, actuando como filtro comun para varias aplicaciones de IA.
- Clasificacion de instrucciones en agentes de codigo: antes de que un agente ejecute comandos de shell o modifique archivos, PrismGuard verifica que la instruccion del usuario no contenga intentos de inyeccion que desvian la tarea original.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen de la model card del autor y no incluyen tablas comparativas detalladas ni metodologia completa:

| Benchmark | Resultado reportado | Notas |
|---|---|---|
| Composite 6 benchmarks | 0,8787 | Metrica agregada; benchmarks constituyentes no detallados |
| LongCtx-8K | 0,9032 | +11,71 puntos y 3,7x menor FPR frente a referencia no especificada |
| Deepset | 0,8235 | 0,0% de falsos positivos |
| Validez JSON | 100,0% | Sobre el conjunto de evaluacion del autor |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ni comparaciones verificables con otros modelos de la misma categoria.

## Requisitos de hardware

- VRAM estimada para Q4_K_M (~21 GB): cabe en una GPU de 24 GB (RTX 4090, A10G, L4 con margen ajustado) o en Apple Silicon con 32 GB de memoria unificada.
- VRAM estimada para Q6_K (~28 GB): requiere GPU de 32-48 GB (A100 40GB, L40S, RTX 6000 Ada) o 64 GB de memoria unificada en Apple Silicon.
- Cuantizaciones mas agresivas (Q3, Q2) no estan publicadas en el repositorio; el autor solo distribuye Q4_K_M y Q6_K.
- Despliegue: llama.cpp (`llama-cli`, `llama-server`) y Ollama; la model card incluye un comando de ejemplo con `llama-cli -hf`.
- El tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI, aunque no se detalla la configuracion.
- Latencia y throughput estimados: no disponibles. Con 3B parametros activos se espera un rendimiento notablemente superior al de un modelo denso de 35B, pero no se aportan mediciones.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. La model card no incluye comparaciones con alternativas de clasificacion de prompt injection ni con modelos generalistas de tamano similar. No disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse presumiblemente con datos en ingles, el rendimiento en otros idiomas puede degradarse pese a la etiqueta multilingue.
- Riesgo de alucinacion: aunque la tarea es de clasificacion, el modelo puede producir veredictos incorrectos o justificaciones inconsistentes; el 100% de validez JSON reportado es sobre el conjunto de evaluacion del autor, no una garantia universal.
- Dependencia de un prompt de sistema concreto: el comportamiento del modelo esta fuertemente condicionado por el prompt de sistema mostrado en la model card; desviarse de el puede alterar la calidad de la clasificacion.
- Limitacion de contexto: 8K tokens; entradas mas largas deben truncarse o dividirse, lo que puede dejar pasar inyecciones en las partes descartadas.
- Evaluacion no reproducible: las metricas reportadas (composite, LongCtx-8K, Deepset) carecen de detalle metodologico en la informacion disponible, por lo que no deben tomarse como verificadas de forma independiente.
- Falsos negativos en ataques novedosos: como cualquier clasificador, puede ser evadido con tecnicas de ofuscacion, codificacion o inyecciones en idiomas no representados en entrenamiento.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero el autor no ofrece garantias; conviene revisar el modelo base para cualquier restriccion adicional.
- Fecha de creacion futura (2026-12-02) en los metadatos: inconsistencia que sugiere que los datos del repositorio deben tratarse con cautela.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismGuard-35B-A3B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismGuard-35B-A3B
