# kingjones777/Qwen3.5-27B-Post-Reasoning-SuperRoc-GGUF

## Resumen

Qwen3.5-27B-Post-Reasoning-SuperRoc-GGUF es una cuantización en formato GGUF del modelo Qwen3.5-27B-Post-Reasoning, publicada por el usuario kingjones777. Se trata de un build específico con cuantización ROCm-FP4 (Q4_0-ROCmFP4-LEAN-imatrix) orientado al motor de inferencia Super Roc, diseñado para hardware Strix Halo (Ryzen AI Max+ 395, gfx1151) con 128 GB de memoria unificada. El modelo base es richmondsin/Qwen3.5-27B-Post-Reasoning y la ficha declara el pipeline image-text-to-text, lo que indica capacidades multimodales de entrada de imagen y texto.

La relevancia de esta publicación radica en que ofrece una alternativa de despliegue local optimizada para GPUs integradas AMD de la familia Strix Halo, con métricas medidas de rendimiento en ese hardware concreto: 343,6 tok/s de prompt processing y 13,17 tok/s de generación a 1K de contexto, con una ventana de 131.072 tokens. El repo ocupa 16,7 GB e incluye el archivo de pesos cuantizado y un proyector multimodal (mmproj) en BF16.

La licencia es Apache 2.0 y el modelo está pensado para ejecución local mediante Super Roc o Lemonade, con soporte de tool calling y modo thinking opcional por petición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-27B; arquitectura no detallada en la informacion proporcionada) |
| Parametros totales | 27B (segun el nombre del modelo; no verificado en la ficha) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (contexto cargado en la medicion) |
| Tipos de cuantizacion | Q4_0-ROCmFP4-LEAN-imatrix (GGUF); proyector multimodal en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base ni su proceso de entrenamiento (numero de tokens, composicion del dataset, si hubo RLHF o DPO). El nombre indica que se trata de un modelo de 27.000 millones de parametros de la familia Qwen3.5, con una variante "Post-Reasoning" que sugiere un ajuste posterior orientado a razonamiento, pero no se aportan detalles tecnicos sobre ese ajuste.

La innovacion destacable de esta publicacion concreta es la cuantizacion ROCm-FP4: un formato de precision reducida desarrollado por el equipo ROCmFPX y adaptado por el autor para el motor Super Roc. Segun la model card, la perplejidad medida sobre un documento tecnico en ingles de 11.000 tokens (contexto 4096) es de 7,21, frente a 7,07 del Q4_K_M estandar del mismo modelo, lo que indica una degradacion muy pequena respecto a la cuantizacion de referencia. El repo incluye un proyector multimodal BF16 (mmproj) para entrada de imagen.

## Capacidades

- Generacion de texto y razonamiento, con modo thinking activable por peticion mediante `chat_template_kwargs.enable_thinking` (etiquetas think).
- Entrada multimodal imagen-texto: el pipeline declarado es image-text-to-text y la model card reporta "Vision: pass" en las pruebas realizadas.
- Tool calling / function calling: la model card reporta 7/8 en llamadas requeridas y 7/8 en modo automatico.
- Generacion de codigo: se midio a 13,1 tok/s de media en dos prompts de codigo.
- Soporte de agentes y razonamiento multi-paso: implicito en el soporte de tool calling y el modo thinking, aunque no se detallan capacidades agenticas especificas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Cache de prompt: la model card reporta 6.961 tokens cacheados de 6.986 en el segundo turno.

## Casos de uso

- Asistente local de codigo en estaciones de trabajo Strix Halo: el modelo puede ejecutarse en un Ryzen AI Max+ 395 con 128 GB de memoria unificada y generar codigo a 13,1 tok/s, suficiente para autocompletado y revision en entornos de desarrollo sin GPU dedicada.
- Analisis de documentos largos: con 131.072 tokens de contexto y una perplejidad de 7,21 en documentos tecnicos, es adecuado para resumir, extraer y responder preguntas sobre manuales, informes o bases de codigo extensas.
- Atencion al cliente multimodal: al soportar entrada de imagen y texto, puede gestionar conversaciones multi-turno donde el usuario adjunta capturas o fotos, con cache de prompt que acelera los turnos sucesivos.
- Automatizacion con tool calling: el modelo reporta 7/8 en llamadas a herramientas, por lo que puede integrarse en pipelines que consulten APIs, bases de datos o ejecuten acciones estructuradas.
- Razonamiento asistido por modo thinking: para tareas de matematicas, planificacion o depuracion compleja, el modo thinking activable por peticion permite obtener cadenas de razonamiento sin penalizar las respuestas simples.
- Prototipado de agentes locales en entornos con privacidad estricta: al ejecutarse completamente en local con Super Roc o Lemonade, es apto para escenarios donde los datos no pueden salir de la maquina.
- Evaluacion de cuantizaciones ROCm-FP4: el repo sirve como referencia para investigadores que quieran medir el impacto de la cuantizacion FP4 en calidad y velocidad frente a Q4_K_M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si incluye metricas de rendimiento de inferencia medidas en hardware concreto:

| Metrica | Valor |
|---|---|
| Perplejidad (doc. 11K tokens, ctx 4096) | 7,21 (Q4_K_M de referencia: 7,07) |
| Prompt tok/s (p1k) | 343,6 |
| Prompt tok/s (p8k) | 358,3 |
| Generacion tok/s (p1k) | 13,17 |
| Generacion tok/s (p8k) | 27,21 |
| Generacion de codigo tok/s | 13,1 (media de 2 prompts) |
| Tool calls (requeridas / auto) | 7/8 / 7/8 |
| Cache de prompt turno 2 | 6.961 / 6.986 tokens |
| Contexto cargado | 131.072 tokens |
| Vision | pass |
| Tiempo de carga | 19 s |

Medido en Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.1, una peticion a la vez, el 2026-11-23.

## Requisitos de hardware

- VRAM/memoria estimada: el archivo de pesos ocupa 15,8 GB y el proyector multimodal 0,93 GB; el repo completo son 16,7 GB. En Strix Halo se usa memoria unificada, por lo que se necesita un equipo con al menos ~20-24 GB disponibles para pesos y contexto.
- GPU recomendadas: Ryzen AI Max+ 395 (Strix Halo, gfx1151) es el hardware objetivo declarado. No se proporcionan datos para A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en equipos con 24 GB o mas de VRAM/memoria unificada, aunque el formato ROCm-FP4 esta optimizado para Strix Halo.
- Opciones de despliegue: Super Roc (motor propio del autor), Lemonade (via configuracion de binario ROCm), y llama.cpp/ggml como base tecnica.
- Latencia y throughput: 343,6 tok/s de prompt y 13,17 tok/s de generacion a 1K; 358,3 y 27,21 tok/s a 8K; carga en 19 s. Un request a la vez.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-27B-Post-Reasoning-SuperRoc-GGUF | 27B (segun nombre) | 131.072 | Perplejidad 7,21; 13,17 tok/s gen. en Strix Halo | Apache 2.0 | GGUF en HF |
| richmondsin/Qwen3.5-27B-Post-Reasoning | 27B (segun nombre) | no disponible | no disponible | no disponible | Modelo base en HF |
| Q4_K_M estandar del mismo modelo | 27B (segun nombre) | no disponible | Perplejidad 7,07 | Apache 2.0 (heredada) | GGUF |

No se dispone de datos de otros modelos comparables de 27B con cuantizacion ROCm-FP4 en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion ROCm-FP4 esta optimizada para Strix Halo (gfx1151) y el motor Super Roc; en otras GPUs o backends el rendimiento puede degradarse o no ser compatible.
- La perplejidad es ligeramente superior a la del Q4_K_M estandar (7,21 frente a 7,07), lo que implica una pequena perdida de calidad.
- No se detallan sesgos conocidos, composicion del dataset ni idiomas soportados; el modelo base no incluye esa informacion en la ficha.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- El conteo de parametros (27B) proviene del nombre del modelo y no esta verificado en la ficha.
- Las metricas de tool calling (7/8) indican que el modelo no es perfecto en invocacion de herramientas; conviene validar en produccion.
- El modelo se midio con una sola peticion a la vez; el rendimiento bajo concurrencia no esta documentado.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base richmondsin/Qwen3.5-27B-Post-Reasoning, no disponible en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Qwen3.5-27B-Post-Reasoning-SuperRoc-GGUF
- Modelo base: https://huggingface.co/richmondsin/Qwen3.5-27B-Post-Reasoning
- Super Roc (repositorio): https://github.com/kingjones30/superroc
- Documentacion de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
