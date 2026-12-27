# kingjones777/Qwen-AgentWorld-35B-A3B-SuperRoc-GGUF

## Resumen

Qwen-AgentWorld-35B-A3B-SuperRoc-GGUF es una cuantizacion GGUF en formato ROCm-FP4 del modelo Qwen-AgentWorld-35B-A3B, publicada por el usuario kingjones777 con el objetivo de maximizar el rendimiento en APUs AMD Strix Halo (Ryzen AI Max+ 395, gfx1151) mediante el motor de inferencia Super Roc. El repositorio, de 18,8 GB, contiene un unico fichero GGUF de 4 bits generado con imatrix que ocupa 18.797.590.976 bytes y promedia 4,34 bits por peso.

El modelo base es un MoE de aproximadamente 34,7 mil millones de parametros totales con unos 3 mil millones activos por token, orientado a agentes, generacion de codigo y llamadas a herramientas. Esta cuantizacion elimina la multimodalidad: la model card indica que el checkpoint original no incluye pesos de vision, por lo que el build es solo texto. Su relevancia actual radica en que demuestra un pipeline de cuantizacion especifico para GPU AMD RDNA 3.5 capaz de cargar 131.072 tokens de contexto en 20 segundos y sostener 71,83 tokens/s de generacion en un chip de memoria unificada y consumo modesto.

La licencia Apache 2.0 del modelo base se mantiene en esta redistribucion, lo que facilita su uso comercial y su evaluacion en produccion local sin necesidad de GPU dedicada de gran VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), con capas recurrentes segun la model card; el detalle completo del modelo base no esta disponible en la informacion proporcionada |
| Parametros totales | 34.660.610.688 (~34,7 B) |
| Parametros activos | ~3 B segun el sufijo A3B del nombre (no confirmado en la model card) |
| Longitud de contexto | 131.072 tokens cargados en la medicion publicada |
| Tipos de cuantizacion | ROCmFP4 (4,25 bits/peso) en expertos, atencion, capas recurrentes y expertos compartidos; Q6_K (6,56 bits/peso) en output head e input embedding; FP32 en routers y capas recurrentes; Q8_0 (8,5 bits/peso) en capas recurrentes. Media: 4,34 bits por peso |
| Idiomas soportados | No disponible (no se declaran en la ficha de Hugging Face) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero unico: Qwen-AgentWorld-35B-A3B-Q4_0-ROCmFP4-FAST-imatrix.gguf) |

## Arquitectura y entrenamiento

La informacion disponible corresponde a una cuantizacion del checkpoint Qwen/Qwen-AgentWorld-35B-A3B, no al modelo original. La model card de la cuantizacion detalla la distribucion de precision resultante: los expertos, las capas de atencion, las capas recurrentes y los expertos compartidos se almacenan en ROCmFP4 con 4,25 bits por peso y una escala cada 32 pesos (17,86 GB); el output head y el input embedding en Q6_K (0,83 GB); los routers en FP32 (89 MB) y las capas recurrentes en Q8_0 (4 MB). El reparto asimetrico preserva en mayor precision los componentes sensibles al ruteo de expertos, lo cual es coherente con un modelo MoE.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO del modelo base. La cuantizacion emplea una matriz de importancia (imatrix) para el fichero Q4_0-ROCmFP4-FAST. La model card menciona soporte de modo thinking, desactivado por defecto en el comando de ejemplo y activable por peticion mediante chat_template_kwargs.enable_thinking; no se publican detalles internos sobre su implementacion. Tampoco se describe decodificacion especulativa: el campo Drafter aparece como off en las mediciones.

## Capacidades

- Generacion de texto conversacional en formato chat (pipeline text-generation, tag conversational).
- Razonamiento con modo thinking opcional, activable por peticion.
- Generacion de codigo: la model card reporta 71,8 tokens/s en prompts de codigo.
- Llamadas a herramientas (tool calling): 7 de 8 acercamientos en modo required y 7 de 8 en modo auto.
- Gestion de contexto largo: 131.072 tokens cargados, con prompt cache (6.961 de 6.986 tokens recuperados de cache en el segundo turno).
- Uso como backend de agentes multi-paso, dado su nombre AgentWorld y el soporte de function calling.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: no soportada; el checkpoint original no incluye pesos de vision y el build es solo texto.
- Compatibilidad con endpoints tipo OpenAI mediante el servidor de Super Roc, y con Lemonade.

## Casos de uso

- Infraestructura de agentes locales en APU: el modelo puede orquestar tool calling con 7/8 llamadas correctas en las pruebas publicadas y 131.072 tokens de contexto, lo que permite mantener historicos largos de sesiones agente en un equipo Strix Halo sin GPU dedicada.
- Asistente de codigo en estaciones de trabajo AMD: con 71,8 tokens/s en generacion de codigo, es viable como autocompletado conversacional y revision de parches en local, con privacidad total de los repositorios.
- Analisis de documentos tecnicos extensos: la cuantizacion ha sido evaluada sobre un documento tecnico en ingles de unos 11.000 tokens con perplejidad 7,51 a contexto 4096; es adecuada para resumir manuales, RFC o informes largos en una sola ventana.
- Routing de peticiones con function calling en servicio propio: el servidor de Super Roc expone una API compatible con el estandar de endpoints, por lo que puede sustituir a un modelo remoto en pipelines que ya usan ese formato, incluido Lemonade.
- Chat multi-turno con cache de prompt: la recuperacion de 6.961 tokens de 6.986 en el segundo turno reduce drasticamente el coste de prefijo en conversaciones con system prompt extenso.
- Evaluacion de cuantizaciones para desarrolladores de motores: al incluir tabla de precision, hashes SHA256 y metricas de rendimiento medibles, sirve como referencia reproducible para comparar ROCmFP4 frente a otros esquemas de 4 bits en RDNA 3.5.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos el 2026-11-23 en Ryzen AI Max+ 395 con 128 GB de memoria y Super Roc 0.20.0, a una peticion simultanea:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 20 s |
| Prompt tok/s (p1k) | 1799,9 |
| Prompt tok/s (p8k) | 1894,2 |
| Generacion tok/s (p1k) | 71,83 |
| Generacion tok/s (p8k) | 169,03 |
| Generacion de codigo | 71,8 tok/s (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Prompt cache turno 2 | 6961 / 6986 tokens |
| Contexto cargado | 131.072 tokens |
| Perplejidad (documento tecnico en ingles de 11K tokens, contexto 4096) | 7,51 |
| Drafter (decodificacion especulativa) | off |

No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Memoria: el fichero GGUF ocupa 18,79 GB; la carga completa con contexto de 131.072 tokens requiere aproximadamente 24 GB o mas de memoria disponible. La medicion se realizo en un Ryzen AI Max+ 395 con 128 GB de memoria unificada.
- GPU objetivo: AMD Strix Halo (gfx1151), unica arquitectura con velocidades publicadas.
- GPUs AMD adicionales en vista previa: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) mediante el release AMD Preview 1 de Super Roc; no hay velocidades publicadas para estas tarjetas.
- Si el modelo no cabe en la memoria de la GPU, Super Roc permite mantener capas en memoria del sistema a menor velocidad.
- No hay soporte ni datos de funcionamiento en GPUs NVIDIA en la informacion proporcionada; ROCmFP4 es un formato orientado a AMD y Hugging Face aun no reconoce estos tipos de tensor.
- Motores de despliegue documentados: Super Roc (servidor compatible con endpoints), Lemonade y, como base tecnica, llama.cpp/ggml. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 1799,9 tok/s de prompt a p1k, 1894,2 tok/s a p8k, 71,83 tok/s de generacion a p1k y 169,03 tok/s a p8k; tiempo de carga de 20 s.

## Comparativa con modelos similares

No se han publicado comparativas frente a otras cuantizaciones ni frente a modelos de la misma categoria en la informacion disponible. Las unicas referencias identificadas son el modelo base cuantizado (Qwen/Qwen-AgentWorld-35B-A3B) y los formatos ROCmFPX del equipo de Charlie Pasant (ahora Carlo Pasquale), sobre los que no se incluyen metricas comparativas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este build (ROCmFP4 GGUF) | 34,7 B (~3 B activos segun nombre) | 131.072 | Apache 2.0 | Hugging Face, 18,8 GB |
| Qwen/Qwen-AgentWorld-35B-A3B (base) | 34,7 B | No disponible | Apache 2.0 | Hugging Face, pesos completos |
| Otros builds ROCmFPX | No disponible | No disponible | No disponible | GitHub del proyecto ROCmFPX |

## Limitaciones y advertencias

- Solo texto: el checkpoint original no incluye pesos de vision, por lo que no hay capacidades multimodales.
- Requiere motor especifico: el formato ROCmFP4 no es reconocido por Hugging Face ni por la mayoria de motores GGUF; la ejecucion documentada es con Super Roc o Lemonade configurado con el binario de Super Roc. En llama.cpp generico el resultado puede variar o no funcionar.
- Las velocidades publicadas corresponden exclusivamente a un Ryzen AI Max+ 395 con 128 GB; para el resto de GPU AMD listadas no hay mediciones y se pide a los usuarios reportar resultados en el issue 4 del repositorio.
- Al ser una cuantizacion de 4,34 bits por peso con perplejidad 7,51 en un caso concreto, la degradacion frente al modelo original no esta cuantificada con benchmarks estandar.
- Riesgo de alucinacion inherente a un modelo de lenguaje de este tamano; no hay informacion sobre tasas de error en tareas factuales.
- No se declaran los idiomas soportados ni sesgos conocidos; la evaluacion de calidad multilingue queda pendiente.
- El modo thinking esta desactivado por defecto en el comando de ejemplo; los resultados de tool calling y rendimiento se midieron con thinking off.
- El repositorio tiene 472 descargas y 0 likes, y el emisor es un usuario individual; conviene auditar el SHA256 del fichero (8c98f0a24bb2c887ed9d987ac86853f893840e6795c498115fa0549cea0b6ba2) antes de desplegarlo en produccion.
- La licencia Apache 2.0 permite uso comercial siempre que se cumplan sus condiciones de aviso y atribucion a los autores originales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Qwen-AgentWorld-35B-A3B-SuperRoc-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen-AgentWorld-35B-A3B
- Motor de inferencia Super Roc: https://github.com/kingjones30/superroc
- Build de vista previa para otras GPU AMD (AMD Preview 1): https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes de rendimiento: https://github.com/kingjones30/superroc/issues/4
- Guia de configuracion de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Proyecto ROCmFPX (formatos ROCm-FP4): https://github.com/charlie12345/ROCmFPX
