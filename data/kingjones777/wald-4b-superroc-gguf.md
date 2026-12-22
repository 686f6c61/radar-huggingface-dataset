# kingjones777/Wald-4B-SuperRoc-GGUF

## Resumen

Wald-4B-SuperRoc-GGUF es una cuantizacion en formato GGUF del modelo org2ai/Wald-4B, publicada por el usuario kingjones777. El modelo base tiene 4.326.350.848 parametros (aproximadamente 4,3 mil millones) y esta distribuido bajo licencia Apache 2.0. La cuantizacion emplea el formato ROCm-FP4 (denominado Q4_0-ROCmFP4-FAST-imatrix) y esta optimizada para ejecutarse con Super Roc, un motor de inferencia local desarrollado por el mismo autor para el chip Strix Halo (Ryzen AI Max+ 395, gfx1151).

El interes de esta publicacion radica en su enfoque especifico para hardware AMD: frente a las cuantizaciones GGUF habituales orientadas a CUDA o CPU, esta variante aprovecha formatos ROCm-FP4 y un motor de inferencia ajustado para la arquitectura RDNA 3.5. El autor reporta velocidades de procesamiento de prompt de 3212,1 tok/s y generacion de 81,17 tok/s en un Ryzen AI Max+ 395 con 128 GB de memoria, con una perplejidad de 9,55 sobre un documento tecnico en ingles de 11K tokens (frente a 9,49 de la cuantizacion Q4_K_M estandar del mismo modelo).

La relevancia actual es acotada pero clara: cubre un nicho de despliegue local en equipos AMD con memoria unificada, donde la mayoria de cuantizaciones GGUF no estan optimizadas. No se dispone de informacion sobre el pipeline, los idiomas soportados ni la arquitectura interna del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 4.326.350.848 (aproximadamente 4,3B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131072 tokens (configurado en el ejemplo de ejecucion de Super Roc) |
| Tipos de cuantizacion | ROCm-FP4 (archivo Q4_0-ROCmFP4-FAST-imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo base org2ai/Wald-4B en la informacion disponible. Los metadatos del Hub indican un total de 4.326.350.848 parametros, lo que situa al modelo en la categoria de aproximadamente 4B. No se especifica si emplea un transformer denso, una arquitectura MoE, un modelo hibrido o SSM, ni se detallan los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO).

La innovacion tecnica destacable de esta publicacion no reside en el modelo base, sino en el proceso de cuantizacion y el ecosistema de ejecucion: se emplea el formato ROCm-FP4 desarrollado por el equipo ROCmFPX (Carlo Pasquale y colaboradores), con una cuantizacion imatrix, y se distribuye junto a Super Roc, un motor de inferencia local construido sobre llama.cpp/ggml (MIT) y ajustado para Strix Halo. El modelo soporta un modo de razonamiento activable mediante chat_template_kwargs.enable_thinking (etiquetas think), desactivado por defecto en el comando de ejemplo. El autor tambien menciona una build de vista previa para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas para esas GPU.

## Capacidades

- Generacion de texto conversacional (el tag conversational aparece en los metadatos del Hub).
- Modo de razonamiento opcional mediante etiquetas think, activable por peticion con chat_template_kwargs.enable_thinking.
- Soporte de tool calling / function calling: el autor reporta 7/8 en tool calls requeridos y 7/8 en modo automatico.
- Cache de prompt: en la segunda vuelta de una conversacion se reutilizaron 6955 de 6979 tokens de prompt.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponibles.
- Razonamiento multi-paso y uso como agente: no se documenta explicitamente, aunque el soporte de tool calling y el modo think apuntan a flujos agenticos basicos.

## Casos de uso

- Asistente conversacional local en equipos AMD Strix Halo: el modelo puede ejecutarse integramente en un Ryzen AI Max+ 395 con 128 GB de memoria unificada mediante Super Roc, sirviendo conversaciones multi-turno con cache de prompt que reutiliza mas del 99% de los tokens en turnos sucesivos (6955 de 6979 tokens en la medicion reportada).
- Generacion de codigo en local: el autor reporta 139,6 tok/s en generacion de codigo (media de dos prompts), lo que permite usar el modelo como asistente de programacion offline en entornos sin acceso a la nube o con requisitos de privacidad.
- Automatizacion con tool calling: con una tasa de exito de 7/8 en llamadas a herramientas, el modelo es adecuado para flujos que invocan funciones externas (consultas a APIs, operaciones sobre ficheros) en pipelines locales.
- Procesamiento de documentos tecnicos largos: la ventana de contexto configurada de 131072 tokens y el rendimiento de prompt processing (3212,1 tok/s en p1k, 3297,6 tok/s en p8k) permiten analizar documentos extensos en una sola pasada.
- Despliegue en entornos con restricciones de licencia: al estar bajo Apache 2.0, el modelo puede integrarse en productos comerciales sin las restricciones de licencias copyleft o de uso limitado.
- Servidor de inferencia compatible con endpoints: el tag endpoints_compatible sugiere compatibilidad con APIs estilo OpenAI, lo que facilita integrarlo en aplicaciones existentes que ya consumen ese formato.
- Evaluacion de motores de inferencia en hardware AMD: el modelo sirve como referencia para medir el rendimiento de Super Roc y comparar cuantizaciones ROCm-FP4 frente a Q4_K_M estandar (perplejidad 9,55 frente a 9,49).

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento de inferencia, no de benchmarks academicos estandar (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks en la informacion disponible.

| Metrica | Valor |
|---|---|
| Tiempo de carga (s) | 2 |
| Prompt tok/s (p1k) | 3212,1 |
| Prompt tok/s (p8k) | 3297,6 |
| Generacion tok/s (p1k) | 81,17 |
| Generacion tok/s (p8k) | 137,03 |
| Generacion de codigo tok/s | 139,6 (media de 2 prompts) |
| Tool calls (requerido / auto) | 7/8 / 7/8 |
| Cache de prompt turno 2 (cacheado / prompt) | 6955 / 6979 |
| Contexto cargado | 131072 tokens |
| Drafter | off |
| Perplejidad (documento tecnico en ingles de 11K tokens, contexto 4096) | 9,55 |
| Perplejidad Q4_K_M estandar del mismo modelo | 9,49 |

Las mediciones se realizaron en un Ryzen AI Max+ 395 con 128 GB, Super Roc 0.20.0 (release candidate), una peticion a la vez, el 2026-11-23.

## Requisitos de hardware

- VRAM / memoria: el archivo GGUF ocupa 2,51 GB, por lo que necesita aproximadamente 2,5 GB de memoria para los pesos, mas el espacio para la cache KV segun la longitud de contexto configurada (131072 tokens en el ejemplo).
- GPU recomendada: Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GB de memoria unificada, el chip para el que Super Roc esta ajustado.
- Otras GPU AMD: build de vista previa para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas.
- GPU con menos memoria que el modelo: el autor indica que puede mantener algunas capas en memoria del sistema a menor velocidad.
- Cabe en GPU consumer: si, en GPU AMD con al menos 2,5 GB de memoria libre para los pesos; no se documenta soporte para GPU NVIDIA en esta publicacion.
- Opciones de despliegue: Super Roc (motor propio basado en llama.cpp/ggml), Lemonade (con configuracion llamacpp.rocm_bin=/opt/superroc/lemonade), y en principio cualquier runtime compatible con GGUF, aunque las optimizaciones ROCm-FP4 dependen de Super Roc.
- Latencia y throughput: generacion de 81,17 tok/s en p1k y 137,03 tok/s en p8k; prompt processing de 3212,1 tok/s en p1k y 3297,6 tok/s en p8k; tiempo de carga de 2 s.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de benchmarks academicos ni de especificaciones del modelo base que permitan una comparativa rigurosa con alternativas de la misma categoria. La unica comparacion publicada es frente a la cuantizacion Q4_K_M estandar del mismo modelo org2ai/Wald-4B.

| Modelo | Parametros | Contexto | Perplejidad (11K tokens, ctx 4096) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wald-4B-SuperRoc-GGUF (ROCm-FP4) | 4,3B | 131072 (configurado) | 9,55 | Apache 2.0 | Hugging Face, GGUF |
| Wald-4B Q4_K_M estandar | 4,3B | no disponible | 9,49 | Apache 2.0 (modelo base) | no disponible en esta ficha |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documenta nada sobre sesgos del modelo base.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o alucinacion; con 4,3B parametros el riesgo es relevante en tareas de conocimiento factual.
- Limitaciones de contexto o idioma: los idiomas soportados no estan documentados; la unica medicion de perplejidad se hizo sobre un documento en ingles. El contexto de 131072 tokens esta configurado en el ejemplo de ejecucion, pero no se confirma que el modelo base haya sido entrenado con esa longitud.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion con atribucion; no obstante, conviene verificar la licencia del modelo base org2ai/Wald-4B de forma independiente.
- Dependencia de hardware: las optimizaciones ROCm-FP4 y las velocidades reportadas estan medidas exclusivamente en Strix Halo (gfx1151) con Super Roc; en otras GPU AMD las velocidades no estan publicadas y en GPU NVIDIA no se documenta soporte.
- Motor de inferencia: el rendimiento depende de Super Roc; otros runtimes GGUF pueden no aprovechar el formato ROCm-FP4 y ofrecer menor velocidad.
- Tool calling: la tasa reportada es de 7/8, es decir, una de cada ocho llamadas puede fallar; en produccion conviene implementar reintentos o validacion.
- Cuantizacion: la perplejidad empeora ligeramente frente a Q4_K_M (9,55 frente a 9,49), un coste pequeno pero medible.
- Madurez: el proyecto Super Roc esta en version 0.20.0 y las builds para otras GPU AMD se etiquetan como vista previa; el modelo tiene 0 likes y 435 descargas en el momento de la consulta.
- Fecha de creacion: los metadatos indican 2026-11-23, fecha posterior a la habitual; conviene verificar la integridad del repositorio (el SHA-256 del archivo esta publicado).

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Wald-4B-SuperRoc-GGUF
- Modelo base: https://huggingface.co/org2ai/Wald-4B
- Super Roc (motor de inferencia): https://github.com/kingjones30/superroc
- Build de vista previa para otras GPU AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reporte de compatibilidad: https://github.com/kingjones30/superroc/issues/4
- Documentacion de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX (formatos ROCm-FP4): https://github.com/charlie12345/ROCmFPX
