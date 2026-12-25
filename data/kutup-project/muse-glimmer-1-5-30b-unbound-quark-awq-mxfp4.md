# kutup-project/Muse-Glimmer-1.5-30B-Unbound-Quark-AWQ-MXFP4

## Resumen

Muse-Glimmer-1.5-30B-Unbound-Quark-AWQ-MXFP4 es una cuantizacion de 8 bits del modelo multimodal Muse-Glimmer-1.5-30B-Unbound de nokeep, derivado a su vez de meta-models/Muse-Glimmer-1.5-30B (Meta Platforms). La cuantizacion la publica kutup-project mediante AMD Quark 0.13, combinando escalado por canal AWQ con el formato OCP MXFP4 (pesos y activaciones `e2m1` con escalas `e8m0` en bloques de 32) y preservando en BF16 la cabeza de salida, los embeddings, las normas y todo el modulo de vision.

El modelo resuelve el problema de servir un modelo de lenguaje y vision de gran tamano (17.194.763.264 parametros segun los metadatos del Hub) en hardware AMD RDNA 4, reduciendo el checkpoint de unos 59,6 GiB en BF16 a unos 21,7 GiB. Es relevante porque el ecosistema de cuantizaciones para ROCm y RDNA 4 es mucho mas limitado que el de CUDA, y este repositorio ofrece una ruta verificada con vLLM sobre imagenes `vllm-openai-rocm` y con el servidor kutup-inference, incluyendo decodificacion especulativa compatible con un drafter MXFP4 especifico.

La model card documenta mediciones reales sobre 2x Radeon AI PRO R9700 de 32 GB: 221,2 tok/s en decodificacion de un solo flujo de codigo, 930,2 tok/s agregados con 8 flujos concurrentes y 51,6%-77,1% de aceptacion media del drafter Especulativo DFlash-2. La licencia es Apache-2.0 y se conservan los ficheros NOTICE y LICENSE de los modelos upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (nombre de arquitectura en config: `muse_glimmer`); 52 capas densas segun la model card; incluye torre de vision, adaptador y proyeccion de vision |
| Parametros totales | 17.194.763.264 (metadatos del Hub; el nombre comercial del repo indica 30B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible como valor oficial; la model card reporta cache KV FP8 con capacidad para 2.653.671 tokens en TP=2 y una prueba NIAH a ~6K con contexto de 1M, lo que sugiere soporte de contexto muy largo |
| Tipos de cuantizacion | MXFP4 (OCP, `e2m1` + escalas `e8m0`, grupo 32) con escalado por canal AWQ; pesos y activaciones en MXFP4; `lm_head`, `embed_tokens`, normas y modulo de vision en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.safetensors` (~21,7 GiB), libreria `transformers`; compatible con vLLM ROCm via kutup-inference |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 52 capas con un modulo de vision acoplado (torre de vision, adaptador y proyeccion), lo que habilita el pipeline `image-text-to-text`. La variante Unbound procede de un proceso de "uncensoring" sobre meta-models/Muse-Glimmer-1.5-30B que elimina o relaja los mecanismos de rechazo del modelo original; la model card no detalla el metodo ni los datos empleados en ese proceso.

La cuantizacion se realizo con AMD Quark 0.13: busqueda de escalas AWQ capa por capa sobre las 52 capas densas, con calibracion de 128 muestras de `pileval`, y conversion a MXFP4 con pesos y activaciones dinamicas `e2m1` y escalas `e8m0` por bloque de 32. Los componentes sensibles a precision (cabeza de salida, embeddings, normas y todo el bloque de vision) se mantienen en BF16. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en modo multi-turno con historial de conversacion.
- Comprension de imagenes junto con texto (pipeline `image-text-to-text`): el modulo de vision se conserva en BF16, por lo que las capacidades visuales del modelo base se mantienen tras la cuantizacion.
- Generacion de codigo: la model card reporta un benchmark propio de decodificacion de codigo (221,2 tok/s) que implica uso de generacion de codigo como carga de trabajo principal.
- Razonamiento extendido en contextos muy largos: la model card documenta una prueba de aguja en un pajar (NIAH) a ~6K con ventana de 1M tokens y una cache KV FP8 con capacidad para 2,65 millones de tokens en TP=2.
- Servicio concurrente: soporta 8 flujos simultaneos con 930,2 tok/s agregados en la configuracion medida.
- Decodificacion especulativa: compatible con el drafter `kutup-project/Muse-Glimmer-1.5-30B-assistant-MXFP4` (DFlash-2) con K=7, lo que acelera la generacion.
- Modo "sin censura" (Unbound): el ajuste upstream reduce los rechazos del modelo base; no hay documentacion tecnica detallada del alcance.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas explicitamente en la informacion proporcionada.
- Idiomas: no disponible.

## Casos de uso

- Atencion al cliente automatizada con contexto muy largo: el modelo puede mantener conversaciones multi-turno con historiales extensos gracias a una cache KV que, en la configuracion medida (FP8, TP=2), aloja 2,65 millones de tokens; esto permite incluir manuales o historial de tickets completos sin truncar.
- Generacion de codigo en produccion: la carga medida en la model card es generacion de codigo (221,2 tok/s en un flujo, 116,3 tok/s por flujo con 8 concurrentes), lo que lo hace adecuado para asistentes de codigo self-hosted en GPUs Radeon profesionales.
- Analisis de documentos con imagenes: el modulo de vision en BF16 permite extraer informacion de capturas, diagramas o formularios junto con texto, en aplicaciones de digitalizacion documental.
- Servicio de inferencia para equipos con hardware AMD: es una de las pocas cuantizaciones verificadas para RDNA 4 (`gfx1201`) con ROCm y vLLM, por lo que es util para despliegues que no quieren depender de CUDA.
- Procesado por lotes de alto rendimiento: con 930,2 tok/s agregados en 8 flujos concurrentes, es adecuado para tareas de resumen, clasificacion o generacion masiva en servidor.
- Recuperacion aumentada (RAG) sobre corpus extensos: la ventana de contexto de hasta 1M tokens reportada permite insertar grandes bloques de documentos recuperados sin estrategias agresivas de chunking.
- Investigacion sobre decodificacion especulativa: al ser compatible con DFlash-2 MXFP4 (aceptacion media de 4,61-6,40 tokens), sirve como banco de pruebas para estudiar accelerateion especulativa en ROCm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas de rendimiento de servidor medidas en 2x Radeon AI PRO R9700 32 GB (`gfx1201`) con `vllm/vllm-openai-rocm:v0.35.0`, `RADIANCE_SANDWICH_QUANT=1`, `RADIANCE_SILU_MUL_QUANT=1`, cache KV FP8 y decodificacion especulativa DFlash-2 MXFP4 con K=7:

| Metrica | Resultado medido |
|---|---|
| Decodificacion de codigo, 1 flujo | 221,2 tok/s |
| Agregado con 8 flujos concurrentes | 930,2 tok/s (116,3 tok/s por flujo) |
| Aceptacion DFlash-2 MXFP4 | 4,61-6,40 tokens aceptados de media (51,6%-77,1% de aceptacion) |
| Capacidad de cache KV FP8 (TP=2) | 2.653.671 tokens (2,53x a 1M de contexto) |
| Prefill + NIAH a ~6K (M >= 513) | PASS (1,22 s extremo a extremo) |
| Tamano del checkpoint | ~21,7 GiB frente a ~59,6 GiB en BF16 |

## Requisitos de hardware

- VRAM aproximada para inferencia: el checkpoint pesa ~21,7 GiB, por lo que hacen falta al menos ~24-26 GiB de VRAM para pesos mas overhead de activaciones y cache KV en BF16; con cache KV FP8 el margen mejora.
- GPU recomendadas: el autor lo verifica en 2x AMD Radeon AI PRO R9700 de 32 GB (`gfx1201`, RDNA 4) con TP=2.
- Consumo en GPU de consumo: no disponible; la cuantizacion MXFP4 con escalas E8M0 y el soporte de vLLM ROCm estan orientados a RDNA 4, no se documenta funcionamiento en GPUs domesticas (p. ej. RX 9000 o RTX consumer).
- Opciones de despliegue: vLLM sobre imagen ROCm via `kutup-inference` (script `muse-glimmer/serve.sh`); no se documenta soporte de llama.cpp, Ollama ni TGI.
- Modelo drafter opcional: `kutup-project/Muse-Glimmer-1.5-30B-assistant-MXFP4` (DFlash-2) para decodificacion especulativa.
- Latencia y throughput: 221,2 tok/s en un flujo, 930,2 tok/s agregados con 8 flujos, prefill de ~6K tokens en 1,22 s extremo a extremo en la configuracion citada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Unbound-Quark-AWQ-MXFP4 (este) | 17.194.763.264 (metadatos) | Hasta 1M tokens segun pruebas del autor | 221,2 tok/s (1 flujo), 930,2 tok/s (8 flujos) en 2x R9700 | Apache-2.0 | Hugging Face, vLLM ROCm |
| Muse-Glimmer-1.5-30B-Unbound (upstream BF16) | No disponible | No disponible | No disponible | Apache-2.0 | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B (base) | No disponible | No disponible | No disponible | Apache-2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-assistant-MXFP4 (drafter) | No disponible | No disponible | Drafter DFlash-2 | No disponible | Hugging Face |

No se dispone de comparativas frente a modelos de otros proveedores (Llama, Qwen, Mistral, etc.) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion MXFP4 de 8 bits con activaciones tambien cuantizadas introduce perdida de precision frente al BF16 original; no se publican evaluaciones de calidad (perplexidad, benchmarks) que cuantifiquen esa degradacion.
- El modelo base es una variante "Unbound" sin censura, lo que implica mayor probabilidad de generar contenido sensible, ofensivo o inapropiado; es responsabilidad del desplegador aplicar filtros propios antes de exponerlo a usuarios finales.
- Alucinacion: como cualquier modelo de lenguaje, puede inventar hechos, citas o codigo; no hay datos de evaluacion de factualidad.
- Idiomas soportados: no disponibles; no se puede asumir cobertura multilingue.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la conservacion de los ficheros NOTICE y LICENSE de los modelos upstream (nokeep y Meta Platforms) es obligatoria segun la seccion 4(d) de la licencia.
- Compatibilidad verificada solo en AMD RDNA 4 (`gfx1201`) con ROCm y kutup-inference; el formato MXFP4 con escalas `e8m0` no es universal y puede no funcionar en GPUs sin soporte nativo.
- El contexto de 1M tokens aparece en las pruebas del autor pero no se documenta como limite oficial de la ventana de contexto; conviene validar el comportamiento real con el uso previsto.
- La model card no documenta el proceso de entrenamiento, los idiomas, ni evaluaciones estandar, por lo que no se puede verificar el rendimiento academico del modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kutup-project/Muse-Glimmer-1.5-30B-Unbound-Quark-AWQ-MXFP4
- Modelo upstream Unbound (nokeep): https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Modelo base (Meta Platforms): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter especulativo DFlash-2 MXFP4: https://huggingface.co/kutup-project/Muse-Glimmer-1.5-30B-assistant-MXFP4
- Repositorio de inferencia kutup-inference: https://github.com/kutup-project/kutup-inference
- Guia de despliegue y benchmarks RDNA 4: https://inference.kutup.dev
- Sitio del upstream: https://nokeep.ai
