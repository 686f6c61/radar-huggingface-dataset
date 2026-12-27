# kingjones777/Qwen3.5-27B-ROCmFP4-GGUF

## Resumen

Qwen3.5-27B-ROCmFP4-GGUF es una recopilación de cuatro cuantizaciones GGUF del modelo multimodal Qwen/Qwen3.5-27B, publicada por el usuario kingjones777 y optimizada específicamente para GPUs AMD, con especial atención al SoC Strix Halo (gfx1151, Ryzen AI Max+ 395). El problema que resuelve es la falta de formatos de 4 y 8 bits eficientes para hardware AMD en llama.cpp: emplea los formatos ROCmFP4 (4,5 bits por peso con dos escalas cada 32 pesos) y ROCmFPX en lugar de las cuantizaciones estándar de ggml.

El modelo base tiene 26.895.998.464 parámetros (unos 26,9 mil millones) y capacidad image-text-to-text, es decir, acepta imagen y texto como entrada. El repositorio ocupa 97,7 GB porque incluye las cuatro variantes (desde 15,79 GB en 4 bits hasta 28,2 GB en 8 bits) más el proyector multimodal `mmproj-BF16.gguf` de 0,93 GB. La relevancia actual radica en que permite ejecutar un modelo de ~27B con contexto de 131.072 tokens en una única máquina AMD de memoria unificada, algo que hasta ahora dependía casi exclusivamente de CUDA.

La licencia es Apache 2.0, lo que facilita el uso comercial, aunque el requisito de un fork específico de llama.cpp (ROCmFPX o Super Roc) introduce una dependencia técnica importante que conviene evaluar antes de adoptarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con capas recurrentes; arquitectura interna detallada no disponible en la informacion proporcionada |
| Parametros totales | 26.895.998.464 (~26,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (configurada y verificada en las pruebas del autor) |
| Tipos de cuantizacion | 4 bits ROCmFP4 (4,7 bits/peso promedio) con cabecera y embeddings en Q6_K; mixta 6-8 bits ROCmFPX (7,41 bits/peso); 8 bits ROCmFPX (8,28 y 8,39 bits/peso) con Q8_0 en cabecera y embeddings; proyector multimodal en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (formato de libreria gguf); tensor types propietarios ROCmFP4/ROCmFPX no reconocidos por el Hub |

## Arquitectura y entrenamiento

El modelo base, Qwen/Qwen3.5-27B, procede de la familia Qwen3.5 y se presenta como modelo multimodal de entrada imagen-texto. Los archivos de cuantizacion revelan la presencia de "capas recurrentes" junto a capas de atencion y feed-forward, lo que apunta a una arquitectura hibrida con componentes recurrentes, aunque la model card no detalla la proporcion ni el tipo concreto de bloque. La cuantizacion conserva normas y escalas en FP32 y aplica Q6_K o Q8_0 a la cabecera de salida y a los embeddings de entrada para preservar la calidad en la capa de proyeccion final.

No se dispone de informacion sobre el entrenamiento: numero de tokens, composicion del dataset, uso de RLHF o DPO ni innovaciones tecnicas de entrenamiento. Tampoco se documenta si el modelo incorpora decodificacion especulativa; de hecho, la model card indica explicitamente que Qwen3.5-27B no incluye drafter, motivo por el que las variantes `AGENT` (diseñadas para mejorar la aceptacion de borradores especulativos) no ofrecen ventaja en este modelo. La innovacion relevante de esta publicacion es la capa de cuantizacion: ROCmFP4 logra 4,5 bits por peso con dos escalas por cada 32 pesos, una granularidad mas fina que las cuantizaciones tipicas de 4 bits de ggml.

## Capacidades

- Generacion de texto conversacional multilingue (idiomas concretos no documentados).
- Capacidad multimodal de entrada: procesamiento de imagen junto a texto mediante el proyector `mmproj-BF16.gguf`, con resultado "pass" en la prueba de vision del autor.
- Modo de razonamiento ("thinking") activable por peticion con `chat_template_kwargs.enable_thinking`, y desactivado por defecto en el comando de ejemplo.
- Soporte de tool calling y function calling: en las pruebas del autor se registran 7/8 llamadas correctas tanto en modo required como en modo auto.
- Cache de prompt: en el segundo turno se reutilizan 6962 de 6986 tokens del prompt, lo que reduce el coste de conversaciones multi-turno con contexto largo.
- Uso conversacional con plantilla de chat compatible con endpoints.
- Contexto de hasta 131.072 tokens cargado y verificado.

## Casos de uso

- Asistente conversacional autoalojado en estacion de trabajo AMD: con 131.072 tokens de contexto y cache de prompt reutilizando mas del 99 % de los tokens en turnos sucesivos (6962/6986 medidos), resulta adecuado para sesiones largas con documentos extensos sin salir del equipo.
- Analisis de imagenes con preguntas en lenguaje natural: el pipeline image-text-to-text y el proyector BF16 permiten describir capturas, extraer texto de imagenes o responder preguntas sobre diagramas tecnicos en local.
- Automatizacion de agentes con tool calling: el modelo ejecuta llamadas a funciones (7/8 en las pruebas del autor) y puede orquestar flujos de varios pasos contra APIs internas, con el limite de una peticion simultanea en las mediciones disponibles.
- Generacion de codigo asistida: el autor mide 13,6 tok/s en prompts de codigo con la variante de 4 bits, rendimiento suficiente para completado interactivo y revision de fragmentos en un entorno de desarrollo local.
- Procesamiento de documentos largos en un solo paso: el contexto de 131.072 tokens permite resumir o consultar informes, contratos o codigo de repositorio sin troceado previo.
- Despliegue de bajo consumo en memoria unificada: la variante de 4 bits ocupa 15,79 GB y cabe en equipos con 64 GB de memoria unificada, lo que habilita inferencia privada en portatiles o mini-PC con Ryzen AI Max+ 395 sin GPU discreta NVIDIA.
- Servidor local compatible con OpenAI: el tag `endpoints_compatible` y la integracion con Lemonade permiten exponer el modelo en `127.0.0.1:8080` para aplicaciones existentes que hablen con la API de chat completions.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos cuantitativos son mediciones de inferencia del autor sobre Ryzen AI Max+ 395 (gfx1151) con 128 GB de memoria unificada, Super Roc 0.20.0, una peticion a la vez, medidos el 2026-11-23:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 5 s |
| Prompt processing (p1k) | 361,2 tok/s |
| Prompt processing (p8k) | 363,8 tok/s |
| Generacion (p1k) | 13,51 tok/s |
| Generacion (p8k) | 12,93 tok/s |
| Generacion de codigo | 13,6 tok/s (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Cache de prompt, turno 2 (cacheado / total) | 6962 / 6986 tokens |
| Contexto cargado | 131.072 tokens |
| Vision | pass |
| Drafter | off |

Rendimiento por variante (300 tokens, warm-up descartado, mediana de 3 ejecuciones, `-ngl 999 -c 4096 -fa on -fit off`):

| Fichero | ftype | Tamano | token_embd | Decode (t/s) | Correctitud |
|---|---|---|---|---|---|
| Qwen3.5-27B-Q4_0_ROCMFP4_COHERENT.gguf | 102 | 14,72 GiB | Q6_K | 12,08 | 3/3 |
| Qwen3.5-27B-Q6_0_ROCMFPX_AGENT.gguf | 114 | 23,22 GiB | Q8_0 | 7,11 | 3/3 |
| Qwen3.5-27B-Q8_0_ROCMFPX.gguf | 111 | 25,92 GiB | Q8_0 | 7,17 | 3/3 |
| Qwen3.5-27B-Q8_0_ROCMFPX_AGENT.gguf | 115 | 26,28 GiB | Q8_0 | 7,22 | 3/3 |

## Requisitos de hardware

- Memoria necesaria para los pesos: 15,79 GB (4 bits), 24,93 GB (6/8 bits), 27,82 GB y 28,2 GB (8 bits), mas 0,93 GB del proyector multimodal. Con contexto de 131.072 tokens hay que añadir la cache KV, cuyo tamano no se detalla en la documentacion.
- Hardware de referencia validado: Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GB de memoria unificada.
- Otras GPU AMD en modo preview: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) mediante la compilacion AMD Preview 1. Si la GPU tiene menos memoria que el modelo, se pueden mantener capas en memoria del sistema a costa de velocidad.
- GPU NVIDIA (A100, H100, RTX 4090): no disponible; el autor no documenta compatibilidad con CUDA.
- Compatibilidad con GPU de consumo: la variante de 4 bits (15,79 GB) encaja en equipos AMD de memoria unificada de 32 GB o superior; no se documentan pruebas en tarjetas graficas de consumo NVIDIA.
- Software de despliegue: requiere una compilacion de llama.cpp con soporte ROCmFPX, en concreto Super Roc (motor de inferencia del autor) o el fork ROCmFPX. No carga en llama.cpp estandar, Ollama ni LM Studio. Se documenta integracion con Lemonade (`lemonade config set llamacpp.rocm_bin=/opt/superroc/lemonade`).
- Flags recomendados: `-fa off` cuando se usa el proyector multimodal, `-t 0`, `--presence-penalty 0`, contexto 131072 y `--think off`.
- Rendimiento: 12,08 tok/s de decodificacion con la variante de 4 bits y 7,11-7,22 tok/s con las variantes de 6 y 8 bits en Strix Halo; prompt processing superior a 360 tok/s. No hay datos publicados para otras GPU AMD.

## Comparativa con modelos similares

No se dispone de datos verificados de otros modelos comparables en la informacion proporcionada. La siguiente tabla compara unicamente las variantes publicadas en este mismo repositorio:

| Modelo | Parametros | Contexto | Cuantizacion | Velocidad decode (Strix Halo) | Licencia |
|---|---|---|---|---|---|
| Qwen3.5-27B-Q4_0_ROCMFP4_COHERENT | ~26,9 B | 131.072 | ROCmFP4, 4,7 bits/peso | 12,08 tok/s | apache-2.0 |
| Qwen3.5-27B-Q6_0_ROCMFPX_AGENT | ~26,9 B | 131.072 | Mixta 7,41 bits/peso | 7,11 tok/s | apache-2.0 |
| Qwen3.5-27B-Q8_0_ROCMFPX | ~26,9 B | 131.072 | ROCmFPX, 8,28 bits/peso | 7,17 tok/s | apache-2.0 |
| Qwen3.5-27B-Q8_0_ROCMFPX_AGENT | ~26,9 B | 131.072 | ROCmFPX, 8,39 bits/peso | 7,22 tok/s | apache-2.0 |

## Limitaciones y advertencias

- Requisito de software propietario: los ficheros no cargan en llama.cpp estandar, Ollama ni LM Studio; dependen de Super Roc o del fork ROCmFPX de llama.cpp.
- Los tensor types ROCmFP4 y ROCmFPX no son reconocidos por el Hub de Hugging Face, por lo que las etiquetas automaticas de precision del repositorio pueden mostrar cifras incorrectas.
- Las variantes `AGENT` (ftype 114 y 115) no aportan ventaja en este modelo porque Qwen3.5-27B no incluye drafter especulativo; la 114, ademas, es mas grande y mas lenta que la 8 bits estandar.
- Los datos de rendimiento proceden de un unico equipo (Ryzen AI Max+ 395, 128 GB) con una peticion simultanea y no se han validado en otras GPU AMD; las cifras para RDNA 3, RDNA 3.5 y RDNA 4 no estan publicadas.
- Al no haber benchmarks de calidad publicados, no hay evidencia independiente de lo que se pierde en precision con ROCmFP4 mas alla de la comprobacion 3/3 del autor y de la afirmacion de que produce "las mismas respuestas" que las versiones de 8 bits.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible; debe asumirse el comportamiento habitual de un modelo de 27B sin datos de evaluacion publicados.
- Idiomas soportados no especificados: no se puede garantizar la calidad en castellano u otras lenguas distintas del ingles y el chino sin evaluacion propia.
- Pendiente obligatorio de `mmproj-BF16.gguf` para la entrada de imagen y de `-fa off` al usar vision.
- El consumo de memoria con 131.072 tokens de contexto excede el de los pesos solos porque incluye la cache KV, cuyo tamano no se cuantifica; en equipos con menos de 128 GB puede requerir descargar capas a memoria del sistema con la consiguiente caida de velocidad.
- El contexto maximo cargado se ha medido, pero no se documenta la degradacion de calidad en los extremos de esa ventana.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Qwen3.5-27B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Motor Super Roc: https://github.com/kingjones30/superroc
- Fork ROCmFPX de llama.cpp: https://github.com/charlie12345/ROCmFPX
- Documentacion de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Compilacion AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes para otras GPU AMD: https://github.com/kingjones30/superroc/issues/4
