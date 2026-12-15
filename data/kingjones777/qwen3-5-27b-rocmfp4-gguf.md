# kingjones777/Qwen3.5-27B-ROCmFP4-GGUF

## Resumen

Qwen3.5-27B-ROCmFP4-GGUF es una cuantizacion en formato GGUF del modelo multimodal Qwen/Qwen3.5-27B, publicada por el usuario kingjones777 y orientada especificamente a GPUs AMD Strix Halo (arquitectura gfx1151, Ryzen AI Max+ 395 con 128 GB de memoria unificada). El modelo base es un transformer multimodal de 26.895.998.464 parametros (segun metadatos del Hub) con capacidad de procesar imagen y texto, y esta disponible bajo licencia Apache 2.0.

La relevancia de esta publicacion radica en que es la primera cuantizacion ROCmFP4/ROCmFPX de Qwen3.5-27B, un formato de 4 bits disenado para el ecosistema ROCm de AMD que permite ejecutar un modelo de 27B en hardware de consumo con memoria unificada. El repositorio incluye cuatro variantes cuantizadas (desde 4 bits hasta 8 bits) y un proyector multimodal `mmproj-BF16.gguf` necesario para la entrada de imagenes.

Es importante senalar que estas cuantizaciones requieren un build de llama.cpp compatible con ROCmFPX (fork de charlie12345) o el motor Super Roc; no cargan en llama.cpp estandar, Ollama ni LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia qwen35, segun la model card) |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (contexto cargado en las mediciones) |
| Tipos de cuantizacion | ROCmFP4 (ftype 102), ROCmFPX (ftypes 111, 114, 115); embeddings en Q6_K o Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (mas `mmproj-BF16.gguf` para vision) |

Variantes incluidas en el repositorio:

| Archivo | ftype | Tamano | `token_embd` | Decode |
|---|---|---|---|---|
| `Qwen3.5-27B-Q4_0_ROCMFP4_COHERENT.gguf` | 102 | 14,72 GiB | Q6_K | 12,08 t/s |
| `Qwen3.5-27B-Q6_0_ROCMFPX_AGENT.gguf` | 114 | 23,22 GiB | Q8_0 | 7,11 t/s |
| `Qwen3.5-27B-Q8_0_ROCMFPX.gguf` | 111 | 25,92 GiB | Q8_0 | 7,17 t/s |
| `Qwen3.5-27B-Q8_0_ROCMFPX_AGENT.gguf` | 115 | 26,28 GiB | Q8_0 | 7,22 t/s |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-27B pertenece a la familia qwen35 de Qwen y es de tipo multimodal image-text-to-text, con un proyector de vision separado (`mmproj-BF16.gguf`). Segun la model card, el modelo no comparte embeddings entre entrada y salida: dispone de un `output.weight` real, y tanto este como `token_embd` estan protegidos en las cuantizaciones (Q6_K en la variante de 4 bits, Q8_0 en el resto). El vocabulario es de 248.320 tokens, compartido con el resto de modelos Qwen3.5.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion se construyo a partir del GGUF BF16 del Hub sin reconversion, y cada variante fue verificada individualmente en hardware real. La model card indica que Qwen3.5-27B no incluye cabezal MTP/draft oficial, por lo que las cifras de decodificacion son sin decodificacion especulativa; se sugiere que la especulacion clasica con un drafter (por ejemplo Qwen3.5-0.8B) deberia funcionar al compartir vocabulario y arquitectura, aunque no se ha medido.

## Capacidades

- Generacion de texto conversacional (pipeline conversational).
- Procesamiento de imagen y texto (image-text-to-text) mediante `mmproj-BF16.gguf`.
- Modo thinking configurable por peticion mediante `chat_template_kwargs.enable_thinking` (etiquetas think).
- Tool calling / function calling: la model card reporta 7/8 en llamadas requeridas y 7/8 en automaticas.
- Generacion de codigo (medida a 13,6 tok/s en dos prompts de codigo).
- Contexto largo de hasta 131.072 tokens.
- Capacidades multilingues: no disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas explicitamente, aunque el soporte de tool calling y contexto largo lo habilitan.

## Casos de uso

- Asistente local multimodal en estacion de trabajo AMD Strix Halo: el modelo puede procesar imagenes y texto con hasta 131.072 tokens de contexto, adecuado para analisis de documentos con capturas o diagramas en un equipo con 128 GB de memoria unificada.
- Generacion de codigo asistida en local: con tool calling funcional (7/8) y 13,6 tok/s de generacion de codigo, es viable para autocompletado y refactorizacion en entornos sin conexion.
- Agentes con llamadas a herramientas: el soporte de function calling permite integrar el modelo en flujos de automatizacion que consultan APIs o ejecutan acciones, con la advertencia de que la tasa de exito en tool calls es del 87,5 %.
- Analisis de imagenes tecnicas: capturas de pantalla, diagramas o graficos pueden enviarse junto a preguntas gracias al proyector multimodal incluido.
- Procesamiento de documentos extensos: el contexto de 131.072 tokens permite resumir o consultar manuales y expedientes largos en una sola pasada, con cache de prompt (6962 de 6986 tokens reutilizados en el segundo turno segun la medicion).
- Desarrollo y validacion de cuantizaciones ROCmFP4/ROCmFPX: el repositorio sirve como referencia para probar el fork ROCmFPX de llama.cpp o el motor Super Roc en hardware gfx1151.
- Chat conversacional local con modo thinking opcional: activable por peticion para tareas de razonamiento sin penalizar el rendimiento por defecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye mediciones de rendimiento en hardware real:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 5 s |
| Prompt tok/s (p1k) | 361,2 |
| Prompt tok/s (p8k) | 363,8 |
| Generacion tok/s (p1k) | 13,51 |
| Generacion tok/s (p8k) | 12,93 |
| Generacion de codigo tok/s | 13,6 |
| Tool calls (requeridas / automaticas) | 7/8 / 7/8 |
| Cache de prompt turno 2 (cacheado / total) | 6962 / 6986 |
| Contexto cargado | 131.072 tokens |
| Vision | pass |
| Drafter | off |

Hardware de medicion: Ryzen AI Max+ 395 (Strix Halo, gfx1151), 128 GB unificados, Super Roc 0.20.0, una peticion a la vez, medido el 2026-11-23. Mediciones de decodificacion por variante (300 tokens, mediana de 3, `-ngl 999 -c 4096 -fa on -fit off`): ftype 102 = 12,08 t/s; ftype 114 = 7,11 t/s; ftype 111 = 7,17 t/s; ftype 115 = 7,22 t/s. Correctitud: 3/3 en las cuatro variantes.

## Requisitos de hardware

- VRAM/memoria unificada estimada: entre 14,72 GiB (variante 4 bits) y 26,28 GiB (variante 8 bits AGENT), mas el proyector `mmproj-BF16.gguf`.
- GPU recomendadas: AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GB de memoria unificada, unico hardware validado en la model card.
- No se indica compatibilidad con GPUs NVIDIA ni con GPUs AMD consumer distintas de gfx1151.
- Opciones de despliegue: Super Roc (`superroc serve`), llama.cpp con fork ROCmFPX, y Lemonade configurado con el binario de Super Roc. No carga en llama.cpp estandar, Ollama ni LM Studio.
- Latencia y throughput: prompt processing 361,2-363,8 tok/s; generacion 12,08 t/s (4 bits) a 7,22 t/s (8 bits AGENT); carga en 5 s.
- Requiere `-fa off` para entrada de imagen segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-27B-ROCmFP4-GGUF (este) | ~26,9B | 131.072 | 12,08 t/s decode (4 bits, Strix Halo) | Apache 2.0 | GGUF ROCmFP4/ROCmFPX |
| Qwen/Qwen3.5-27B (base) | ~26,9B | no disponible | no disponible | Apache 2.0 | BF16 en Hub |
| Qwen3.5-0.8B (drafter propuesto) | no disponible | no disponible | no disponible | no disponible | GGUF ROCmFP4 |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada; la comparativa se limita a parametros, contexto y disponibilidad.

## Limitaciones y advertencias

- Las cuantizaciones no cargan en llama.cpp estandar, Ollama ni LM Studio; requieren un build compatible con ROCmFPX o Super Roc.
- Solo se ha validado en AMD Strix Halo (gfx1151); no hay datos de funcionamiento en otras GPUs.
- La variante `Q6_0_ROCMFPX_AGENT` (ftype 114) es la opcion mas debil segun la propia model card: es mas grande que la de 4 bits y mas lenta que la de 8 bits, y la receta AGENT no aporta beneficio porque Qwen3.5-27B no incluye drafter.
- La decodificacion especulativa con drafter externo es una ruta plausible pero no medida; los cabezales de terceros existentes (EAGLE3, Flow-Drafter) no cargan en llama.cpp.
- La tasa de exito en tool calling es del 87,5 % (7/8), lo que implica fallos ocasionales en flujos automatizados.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni datos de entrenamiento del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero las dependencias del ecosistema (fork ROCmFPX, Super Roc) deben verificarse por separado.
- El repositorio ocupa 97,7 GB, lo que exige espacio de almacenamiento considerable aunque solo se descargue una variante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Qwen3.5-27B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- ROCmFPX (fork de llama.cpp): https://github.com/charlie12345/ROCmFPX
- Super Roc (motor de inferencia): https://github.com/kingjones30/superroc
- Documentacion de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Cabezal EAGLE3 de terceros: https://huggingface.co/VirVen/Qwen3.5-27B-EAGLE3-v2
- Flow-Drafter de terceros: https://huggingface.co/selimaktas/Flow-Drafter-Qwen3.5-27B
