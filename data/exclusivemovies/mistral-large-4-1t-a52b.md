# ExclusiveMovies/Mistral-Large-4-1T-A52B

## Resumen

Mistral Large 4 (apodado "Le Chonk") es un modelo multimodal nativo de tipo Mixture-of-Experts con aproximadamente 1 billon de parametros totales y 52.000 millones activos por token, desarrollado por Mistral AI y entrenado desde cero en 3.800 GPU NVIDIA Grace Blackwell en centros de datos propios en Europa. Unifica en un unico conjunto de pesos el seguimiento de instrucciones, el razonamiento, la generacion de codigo y los flujos agente, con una ventana de contexto de 1 millon de tokens.

El modelo acepta entrada de texto e imagen y produce texto, mediante un codificador visual de estilo Pixtral que maneja tamanos y relaciones de aspecto variables. Destaca por su rendimiento declarado en ciberseguridad, finanzas y derecho, y por un dominio de 160 o mas idiomas, incluidos todos los oficiales de la Union Europea. Su relevancia actual radica en ser la apuesta europea de mayor escala en pesos abiertos con contexto de 1M, modo de razonamiento configurable por peticion y decodificacion especulativa integrada.

La ficha corresponde al repositorio `ExclusiveMovies/Mistral-Large-4-1T-A52B`, una publicacion de 1060,6 GB con licencia propia (`proprietary-exclusive-movies-ltd`) que reempaqueta el modelo de Mistral. La model card original describe la licencia Mistral Ecosystem Open-Weight License, por lo que existe una discrepancia relevante entre la licencia declarada en el repositorio y la del autor original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts multimodal (texto e imagen), estilo transformer con codificador visual tipo Pixtral |
| Parametros totales | ~1 billon |
| Parametros activos | ~49.000 millones (52.000 millones incluyendo embeddings y capas de salida) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | FP8 (tag del repositorio); checkpoint NVFP4 publicado por Mistral AI |
| Idiomas soportados | 160+ idiomas; la card declara fluidez nativa, con 38 idiomas listados en el repositorio (en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl) |
| Licencia | Repositorio: `proprietary-exclusive-movies-ltd`. Card original: Mistral Ecosystem Open-Weight License (MIT modificada) |
| Formato de pesos | Safetensors (libreria transformers); compatible con vLLM, SGLang y llama.cpp |

## Arquitectura y entrenamiento

Mixture-of-Experts granular con 128 expertos enrutados, 4 activos por token y 1 experto compartido, sobre un total de ~1 billon de parametros y ~52.000 millones activos (incluyendo embeddings y capa de salida). El codificador visual es de estilo Pixtral y esta entrenado para entradas de imagen de tamano y relacion de aspecto variables. El checkpoint incluye una cabeza de borrador (draft head) integrada para decodificacion especulativa DSpark.

El entrenamiento se realizo desde cero en 3.800 GPU NVIDIA Grace Blackwell en centros de datos de Mistral AI en Europa. La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset, ni si se aplicaron etapas de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada. El modelo se distribuye con tres niveles de esfuerzo de razonamiento (`low`, `medium`, `high`, por defecto `high`) configurables por peticion y con adherencia reforzada a system prompts.

## Capacidades

- Generacion de texto, razonamiento y modo de pensamiento con esfuerzo configurable (`low`, `medium`, `high`).
- Codigo y flujos de programacion agente, con un coste declarado de tokens por tarea un 47 % inferior al del modelo lider en el indice de agentes de codigo de Artificial Analysis.
- Vision: analisis de imagenes, graficos, planos tecnicos y documentos, con grounding visual declarado como estado del arte entre pesos abiertos.
- Function calling nativo, salida JSON y aplicacion estricta de esquemas JSON.
- Flujos agente y razonamiento multi-paso.
- Multilingue: 160+ idiomas de forma nativa, incluidos todos los oficiales de la UE.
- Ciberseguridad: rendimiento declarado como estado del arte entre pesos abiertos, con rechazo de peticiones maliciosas.
- Ventana de contexto de 1 millon de tokens para cargas de trabajo de contexto largo.
- Decodificacion especulativa DSpark mediante cabeza de borrador integrada.
- Soporte de decodificacion con vLLM, SGLang, transformers y llama.cpp.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con historial extenso gracias a la ventana de 1M tokens, con esfuerzo de razonamiento `low` para respuestas rapidas y `medium` o `high` para casos complejos.
- Agentes de programacion en produccion: integracion en pipelines de CI/CD mediante function calling nativo y salida JSON estricta; el menor consumo de tokens por tarea reduce el coste por ejecucion en agentes de codigo.
- Analisis documental multimodal: ingestion de PDF escaneados, graficos y planos tecnicos con el codificador Pixtral para extraer datos estructurados en JSON validado por esquema.
- Revision de contratos y documentacion legal: el modelo declara rendimiento especialmente alto en tarea juridica, adecuado para extraccion de clausulas y deteccion de riesgos con contexto largo de expedientes completos.
- Analisis de riesgo financiero: procesamiento de informes, estados contables y series de graficos con salida estructurada para alimentar sistemas de scoring.
- Triaje de seguridad y asistencia a analistas SOC: clasificacion de alertas, resumen de incidentes y generacion de consultas, con rechazo de peticiones maliciosas y buen rendimiento declarado en ciberseguridad.
- Asistentes multilingues en la UE: atencion en cualquiera de los 24 idiomas oficiales sin modelos separados por idioma, relevante para administraciones publicas y soporte paneuropeo.
- Extraccion de informacion sobre documentos historicos o legales de gran extension: combinacion de 1M de contexto con grounding visual para localizar y citar fragmentos concretos de imagenes y textos.

## Benchmarks y rendimiento

Datos publicados en la model card (comparacion con modelos recientes de pesos abiertos):

| Benchmark | Resultado de Mistral Large 4 | Referencia comparativa |
|---|---|---|
| Artificial Analysis Coding Agent Index | 48 % | Practicamente empatado con GLM-5.3, usando un 47 % menos de tokens por tarea |
| Artificial Analysis Intelligence Index v5 | 26 | Mayor puntuacion entre modelos de pesos abiertos occidentales; los modelos lideres chinos obtienen puntuaciones superiores en este indice agregado |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks clasicos en la informacion disponible. La model card remite al blog y al informe tecnico para benchmarks adicionales de ciberseguridad, finanzas y derecho.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la informacion proporcionada. El repositorio ocupa 1060,6 GB, lo que da una referencia del orden de magnitud en pesos sin cuantizar; un checkpoint NVFP4 reduce la huella de memoria.
- GPU recomendadas: el entrenamiento se realizo en NVIDIA Grace Blackwell; el checkpoint NVFP4 esta orientado a GPU Blackwell y soporta vLLM y SGLang. Para el resto de configuraciones, no se especifican GPU concretas en la informacion disponible.
- GPU de consumo: no disponible. Con ~1 billon de parametros totales y ~52.000 millones activos, la viabilidad en GPU de consumo (RTX 4090, etc.) depende por completo de la cuantizacion y del offload, sin datos publicados al respecto.
- Opciones de despliegue: vLLM, SGLang, llama.cpp, transformers y el servidor de inferencia de Mistral API. El modelo figura como `endpoints_compatible`.
- Latencia y throughput: no disponible. La decodificacion especulativa DSpark integrada esta pensada para reducir latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral Large 4 | ~1T totales, ~52B activos (MoE) | 1M tokens | Coding Agent Index 48 %; Intelligence Index v5 26 | Mistral Ecosystem Open-Weight License (MIT modificada); repositorio con licencia `proprietary-exclusive-movies-ltd` | Hugging Face, API de Mistral, checkpoint NVFP4 |
| GLM-5.3 | No disponible | No disponible | Coding Agent Index practicamente empatado con Mistral Large 4 pero con mas tokens por tarea | No disponible | No disponible |
| Modelos chinos lideres en el Intelligence Index v5 | No disponible | No disponible | Puntuacion agregada superior a 26 | No disponible | No disponible |

Los modelos chinos de pesos abiertos citados en la card lideran el indice agregado, mientras que Mistral Large 4 destaca en codigo y ciberseguridad. No hay datos en la informacion proporcionada para una comparativa mas detallada de parametros, contexto y licencia de esos modelos.

## Limitaciones y advertencias

- Riesgo de alucinacion no cuantificado en la informacion proporcionada; como en cualquier modelo generativo, debe validarse la salida en dominios regulados (legal, financiero, sanitario).
- Sesgos conocidos: no disponibles en la documentacion proporcionada; el entrenamiento multilingue en 160+ idiomas no garantiza calidad uniforme entre ellos.
- Aunque declara 160+ idiomas, la card no publica evaluaciones por idioma; los resultados multilingues pueden variar fuera de los idiomas oficiales de la UE.
- Restriccion de licencia: la licencia de la card original permite uso comercial y no comercial, pero operar un negocio de Model-as-a-Service exige una licencia comercial separada con Mistral AI.
- Discrepancia de licencia en el repositorio: el campo de licencia indica `proprietary-exclusive-movies-ltd` frente a la Mistral Ecosystem Open-Weight License del autor original; conviene aclarar los terminos antes de cualquier uso en produccion.
- Repositorio de terceros: la publicacion proviene de `ExclusiveMovies` y no de `mistralai`; la cadena de custodia de los pesos debe verificarse. La actualizacion del repositorio se produce el 2026-12-25 y no se documentan cambios respecto al original.
- El checkpoint NVFP4 esta orientado a GPU Blackwell; en hardware anterior la cuantizacion disponible o el rendimiento pueden diferir.
- Los demos oficiales comparten un presupuesto gratuito limitado por visitante, no apto para cargas de evaluacion intensivas.
- Los resultados de benchmarks proceden del propio fabricante y no se han reproducido de forma independiente en la informacion disponible.

## Enlaces

- Repositorio evaluado: https://huggingface.co/ExclusiveMovies/Mistral-Large-4-1T-A52B
- Repositorio original de Mistral AI: https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B
- Checkpoint NVFP4: https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B-NVFP4
- Informe tecnico: https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B/blob/main/assets/technical_report.pdf
- Licencia original: https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B/blob/main/LICENSE
- Blog de Mistral AI: https://mistral.ai/news/mistral-large-4-oss/
- Documentacion de la API: https://docs.mistral.ai/models/mistral-large-4-0
- Galeria de demos: https://mistralai-ml4-le-chonk-gallery.hf.space/
- Agente de codigo Mistral Vibe: https://github.com/mistralai/mistral-vibe
