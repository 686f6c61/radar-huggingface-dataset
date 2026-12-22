# kingjones777/Qwen3.5-4B-3D-Coder-SuperRoc-GGUF

## Resumen

Qwen3.5-4B-3D-Coder-SuperRoc-GGUF es una cuantizacion GGUF en formato ROCm-FP4 del modelo ccore/Qwen3.5-4B-3D-Coder, publicada por kingjones777. El modelo base pertenece a la familia Qwen3.5 y esta orientado a generacion de codigo, con 4.205.751.296 parametros en total y una ventana de contexto que el autor declara operativa hasta 131.072 tokens en su motor de inferencia.

Lo relevante de esta publicacion no es el modelo en si, sino el formato de cuantizacion: un GGUF Q4_0 con pesos ROCm-FP4 (imatrix) optimizado para Strix Halo (Ryzen AI Max+ 395, gfx1151) y para Super Roc, un motor de inferencia local desarrollado por el mismo autor. El modelo card reporta una perplejidad de 10,80 sobre un documento tecnico en ingles de 11.000 tokens con contexto de 4096, practicamente identica a la de un Q4_K_M estandar del mismo modelo (10,78).

La ficha resulta util para quien quiera ejecutar un modelo de codigo de ~4B en hardware AMD integrado con memoria unificada, aprovechando el soporte ROCm-FP4 y las velocidades declaradas de 3311,6 tok/s en procesamiento de prompt y 67,22 tok/s en generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Qwen3.5; el model card no detalla la arquitectura) |
| Parametros totales | 4.205.751.296 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (cargados en la medicion del autor) |
| Tipos de cuantizacion | GGUF Q4_0 con pesos ROCm-FP4 (imatrix, variante FAST); un unico archivo publicado |
| Idiomas soportados | no disponibles (el model card no los enumera) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2,43 GB, SHA-256 26a89cb7fff8b3c78c86d74c9f2d74277e5b42b7c2f287fe866748aeb37e52c0) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base ccore/Qwen3.5-4B-3D-Coder: el model card de esta cuantizacion no describe si se trata de un transformer denso, MoE o hibrido, ni detalla el numero de capas, cabezas de atencion o dimensiones. Tampoco se indica el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Lo que si documenta el autor es el proceso de cuantizacion: un GGUF Q4_0 con pesos en formato ROCm-FP4 generado con imatrix (matriz de importancia) y etiquetado como FAST. El resultado se compara contra un Q4_K_M estandar del mismo modelo base mediante perplejidad sobre un documento tecnico en ingles de 11.000 tokens con contexto de 4096: 10,80 frente a 10,78, una diferencia de 0,02 puntos. El model card menciona que el modelo soporta modo thinking, activable por peticion mediante chat_template_kwargs.enable_thinking, y que la etiqueta think se desactiva con --think off en la linea de comandos de Super Roc.

## Capacidades

- Generacion de texto y codigo: el nombre del modelo base (3D-Coder) y las mediciones de generacion de codigo (68,2 tok/s de media en dos prompts de codigo) indican especializacion en tareas de programacion.
- Modo thinking: soportado y controlable por peticion con chat_template_kwargs.enable_thinking; desactivado por defecto en el comando de ejemplo.
- Tool calling / function calling: el model card reporta 7/8 en llamadas requeridas y 7/8 en llamadas automaticas, lo que indica soporte funcional aunque no perfecto.
- Conversaciones multi-turno: la etiqueta conversational del Hub y la medicion de cache de prompt (6962 de 6986 tokens cacheados en el segundo turno) confirman soporte de dialogo con reutilizacion de contexto.
- Contexto largo: hasta 131.072 tokens cargados en la medicion del autor.
- Capacidades multilingues: no disponibles; el model card no especifica idiomas y la unica evaluacion de perplejidad se hizo sobre un documento en ingles.
- Capacidades de vision o audio: no disponibles; no se mencionan en la informacion proporcionada.

## Casos de uso

- Autocompletado y generacion de codigo en local: el modelo puede integrarse en editores o IDE mediante un endpoint compatible con la API de OpenAI (la etiqueta endpoints_compatible del Hub lo indica), sirviendo sugerencias de codigo con 68,2 tok/s de generacion en Strix Halo, suficiente para autocompletado interactivo.
- Asistente de programacion conversacional: con 131.072 tokens de contexto y cache de prompt (6962 de 6986 tokens reutilizados en el segundo turno), puede mantener sesiones largas sobre un repositorio o un documento tecnico sin perder el hilo.
- Agentes con tool calling: los 7/8 en llamadas requeridas y automaticas lo hacen viable para flujos de agente que invocan funciones externas, aunque conviene validar el resultado porque no es perfecto.
- Procesamiento de documentacion tecnica extensa: la perplejidad de 10,80 sobre un documento de 11.000 tokens sugiere que mantiene calidad razonable al resumir o responder preguntas sobre manuales y especificaciones largas.
- Despliegue en hardware AMD integrado: al estar empaquetado en ROCm-FP4 y probado en Ryzen AI Max+ 395 con 128 GB de memoria unificada, permite ejecutar un modelo de 4B en un portatil o mini-PC sin GPU dedicada, con 3311,6 tok/s de procesamiento de prompt (p1k) y 3387,5 tok/s (p8k).
- Integracion en Lemonade: el model card documenta el flujo lemonade pull / lemonade chat con el binario ROCm de Super Roc, util para equipos que ya usan Lemonade como capa de gestion de modelos locales.
- Evaluacion de cuantizaciones ROCm-FP4: investigadores que comparen formatos de cuantizacion pueden usar este archivo como referencia, dado que el autor publica la perplejidad frente a un Q4_K_M estandar (10,80 frente a 10,78).

## Benchmarks y rendimiento

El model card no incluye benchmarks academicos (MMLU, HumanEval, GSM8K). Los datos disponibles son mediciones de inferencia y perplejidad del autor:

| Metrica | Valor |
|---|---|
| Perplejidad (documento tecnico ingles de 11K tokens, contexto 4096) | 10,80 |
| Perplejidad de referencia (Q4_K_M estandar del mismo modelo) | 10,78 |
| Tiempo de carga | 4 s |
| Prompt tok/s (p1k) | 3311,6 |
| Prompt tok/s (p8k) | 3387,5 |
| Generacion tok/s (p1k) | 67,22 |
| Generacion tok/s (p8k) | 59,35 |
| Generacion de codigo tok/s (media de 2 prompts) | 68,2 |
| Tool calls (requeridas / automaticas) | 7/8 / 7/8 |
| Cache de prompt, turno 2 (cacheados / prompt tokens) | 6962 / 6986 |
| Contexto cargado | 131.072 tokens |
| Drafter | off |

Condiciones de medicion: Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.0 (release candidate), una peticion a la vez, medido el 2026-11-23. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el archivo GGUF ocupa 2,43 GB (repo de 2,4 GB). En Strix Halo se ejecuta con memoria unificada de 128 GB, pero el peso en si cabe en menos de 3 GB.
- GPU recomendadas: Ryzen AI Max+ 395 (gfx1151) es el objetivo principal y el unico con velocidades publicadas. Existe una preview para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas.
- Cabe en GPU consumer: si, por tamano (2,43 GB) cabe en cualquier GPU con 3-4 GB de VRAM libre, aunque el formato ROCm-FP4 esta pensado para GPUs AMD; no se documenta soporte en NVIDIA.
- Memoria insuficiente: el model card indica que una GPU con menos memoria que el modelo puede mantener algunas capas en memoria de sistema, a menor velocidad.
- Opciones de despliegue: Super Roc (motor principal, con superroc serve), Lemonade (via lemonade config set llamacpp.rocm_bin y lemonade pull), y la preview de AMD para otras GPUs. No se menciona vLLM, Ollama ni TGI.
- Latencia y throughput: 4 s de carga, 3311,6 tok/s de prompt a p1k y 3387,5 tok/s a p8k, 67,22 tok/s de generacion a p1k y 59,35 tok/s a p8k, 68,2 tok/s en generacion de codigo, en Ryzen AI Max+ 395 con Super Roc 0.20.0 y una peticion simultanea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-3D-Coder-SuperRoc-GGUF (este) | 4.205.751.296 | 131.072 tokens (cargados) | Perplejidad 10,80; 67,22 tok/s gen en Strix Halo | Apache 2.0 | GGUF en Hugging Face, 487 descargas |
| ccore/Qwen3.5-4B-3D-Coder (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Q4_K_M estandar del mismo modelo | no disponible | no disponible | Perplejidad 10,78 | no disponible | no disponible |

No se dispone de datos suficientes para comparar con otros modelos de la misma categoria (otros coders de ~4B como Qwen2.5-Coder-3B o similares), porque la informacion proporcionada no incluye sus especificaciones ni resultados. La unica comparacion documentada es la perplejidad frente al Q4_K_M del mismo modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el model card no documenta sesgos.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o alucinacion; la unica metrica de calidad es la perplejidad (10,80), que no mide alucinacion.
- Limitaciones de contexto o idioma: el model card no enumera idiomas soportados y la evaluacion de perplejidad se hizo solo en ingles. El contexto maximo medido es de 131.072 tokens, pero no se documenta el rendimiento en tareas de recuperacion dentro de ese contexto.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribucion y sin restricciones copyleft; el model card no anade clausulas adicionales.
- Tool calling imperfecto: 7/8 en llamadas requeridas y 7/8 en automaticas implica que aproximadamente una de cada ocho llamadas puede fallar; en produccion conviene validar y reintentar.
- Dependencia de hardware y motor: las velocidades publicadas solo aplican a Strix Halo con Super Roc 0.20.0; en otras GPUs AMD solo hay una preview sin mediciones, y no se documenta soporte en NVIDIA.
- Formato de cuantizacion especifico: ROCm-FP4 requiere soporte del motor de inferencia; no es un GGUF estandar que vaya a funcionar en cualquier runtime.
- Estado de la release: las mediciones se hicieron sobre un release candidate de Super Roc 0.20.0, no sobre la version final.
- Modelo base sin documentar: al no haber informacion sobre arquitectura, datos de entrenamiento ni idiomas del modelo base, no se puede evaluar su robustez fuera de los casos medidos.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Qwen3.5-4B-3D-Coder-SuperRoc-GGUF
- Modelo base: https://huggingface.co/ccore/Qwen3.5-4B-3D-Coder
- Repositorio Super Roc: https://github.com/kingjones30/superroc
- Release AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes en otras GPUs: https://github.com/kingjones30/superroc/issues/4
- Documentacion de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
