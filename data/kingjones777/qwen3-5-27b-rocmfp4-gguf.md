# kingjones777/Qwen3.5-27B-ROCmFP4-GGUF

## Resumen

Qwen3.5-27B-ROCmFP4-GGUF es una cuantizacion en formato GGUF del modelo multimodal Qwen/Qwen3.5-27B, publicada por el usuario kingjones777 (repositorio Super Roc). El modelo base, desarrollado por Qwen (Alibaba), es un transformer multimodal de 26.895.998.464 parametros (aproximadamente 27B) con capacidad image-text-to-text, es decir, acepta imagenes y texto como entrada y genera texto. La cuantizacion emplea formatos ROCmFP4 y ROCmFPX, disenados especificamente para GPUs AMD Strix Halo (gfx1151, Ryzen AI Max+ 395 con 128 GB de memoria unificada).

El modelo resuelve el problema de ejecutar un LLM multimodal de ~27B en hardware AMD de memoria unificada, donde los formatos de cuantizacion convencionales no aprovechan las capacidades FP4 de las GPUs ROCm. Se ofrecen cuatro variantes (ftypes 102, 111, 114 y 115) con tamanos que van de 14,72 GiB a 26,28 GiB, acompanadas de un proyector multimodal `mmproj-BF16.gguf` necesario para la entrada de imagenes. La relevancia actual radica en que es la primera cuantizacion ROCmFP4/ROCmFPX publicada para Qwen3.5-27B y en que incluye mediciones reales de rendimiento sobre hardware Strix Halo.

La licencia es Apache 2.0, lo que permite uso comercial, y el repositorio acumula 1.843 descargas. Es importante senalar que estas cuantizaciones requieren una build de llama.cpp compatible con ROCmFPX (Super Roc, fork de ROCmFPX) y no cargan en llama.cpp estandar, Ollama ni LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); arquitectura del modelo base identificada como `qwen35` |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (cargada y medida en la configuracion de referencia) |
| Tipos de cuantizacion | ROCmFP4 y ROCmFPX (ftypes 102, 111, 114, 115); embeddings en Q6_K o Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

Variantes publicadas:

| Fichero | ftype | Tamano | `token_embd` | Decode | Correctitud |
|---|---|---|---|---|---|
| `Qwen3.5-27B-Q4_0_ROCMFP4_COHERENT.gguf` | 102 | 14,72 GiB | Q6_K | 12,08 t/s | 3/3 |
| `Qwen3.5-27B-Q6_0_ROCMFPX_AGENT.gguf` | 114 | 23,22 GiB | Q8_0 | 7,11 t/s | 3/3 |
| `Qwen3.5-27B-Q8_0_ROCMFPX.gguf` | 111 | 25,92 GiB | Q8_0 | 7,17 t/s | 3/3 |
| `Qwen3.5-27B-Q8_0_ROCMFPX_AGENT.gguf` | 115 | 26,28 GiB | Q8_0 | 7,22 t/s | 3/3 |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-27B es un transformer multimodal de ~27B parametros con arquitectura identificada internamente como `qwen35`. La cuantizacion se construyo a partir del GGUF BF16 del Hub, sin reconversion, y cada variante fue verificada individualmente en hardware real. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO.

Detalles tecnicos destacables de la cuantizacion: el modelo no comparte embeddings (tie embeddings desactivado) y tiene un `output.weight` real; tanto `output.weight` como `token_embd` estan protegidos (Q6_K en la variante de 4 bits, Q8_0 en el resto). El vocabulario es de 248.320 tokens y es compartido por todos los modelos de la familia Qwen3.5, lo que abre la puerta a decodificacion especulativa con un modelo borrador de la misma familia (por ejemplo, Qwen3.5-0.8B). El autor advierte que Qwen no publica cabezal MTP/draft oficial para Qwen3.5-27B, por lo que las cifras de decodificacion son sin especulacion; la ruta de draft-model clasico esta documentada pero no medida. Existen cabezales de terceros (EAGLE3, Flow-Drafter) que no cargan en llama.cpp por ser especificos de SGLang o artefactos de investigacion.

## Capacidades

- Generacion de texto conversacional en espanol e ingles (idiomas soportados no detallados en la model card).
- Entrada multimodal image-text-to-text: procesa imagenes junto con texto mediante el proyector `mmproj-BF16.gguf` (requiere `-fa off`).
- Razonamiento con modo thinking: se activa por peticion mediante `chat_template_kwargs.enable_thinking`; en el comando de ejemplo se desactiva con `--think off`.
- Tool calling / function calling: medido en 7/8 en modo required y 7/8 en modo auto.
- Razonamiento multi-paso y uso como agente conversacional.
- Generacion de codigo: medido a 13,6 tok/s (media de 2 prompts de codigo).
- Prompt caching: 6.962 de 6.986 tokens en cache en el segundo turno.
- Contexto largo de hasta 131.072 tokens cargados.
- Vision: prueba superada (pass) en la medicion del autor.

## Casos de uso

- Asistente local multimodal sobre Strix Halo: el modelo puede procesar imagenes y texto en una maquina con Ryzen AI Max+ 395 y 128 GB de memoria unificada, sin GPU dedicada, gracias a las cuantizaciones ROCmFP4 de 14,72 GiB.
- Atencion al cliente automatizada: la ventana de contexto de 131.072 tokens permite conversaciones multi-turno con historial extenso; el prompt caching (6.962 de 6.986 tokens reutilizados en el turno 2) reduce el coste de turnos sucesivos.
- Generacion de codigo en local: soporta tool calling y genera codigo a 13,6 tok/s en la variante de 4 bits, adecuado para asistentes de programacion en entornos sin conexion.
- Agentes con function calling: el modelo obtiene 7/8 en tool calls en modo required y auto, lo que permite integrarlo en pipelines de automatizacion que invocan APIs o herramientas externas.
- Analisis de imagenes y documentos: al ser image-text-to-text con proyector BF16 incluido, sirve para extraer informacion de capturas, diagramas o documentos escaneados en flujos locales.
- Razonamiento con modo thinking: activable por peticion para tareas que requieren cadenas de razonamiento largas (matematicas, planificacion), desactivable para respuestas rapidas.
- Despliegue en Lemonade: integracion documentada (`lemonade pull Qwen3.5-27B-ROCmFP4`) para chats locales en escritorio.
- Evaluacion de cuantizaciones en investigacion: las cuatro variantes con mediciones reales de decode (12,08 / 7,11 / 7,17 / 7,22 t/s) permiten estudiar el compromiso entre tamano y velocidad en formatos FP4/FPX sobre ROCm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica mediciones de rendimiento en hardware real:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 5 s |
| Prompt tok/s (p1k) | 361,2 |
| Prompt tok/s (p8k) | 363,8 |
| Generacion tok/s (p1k) | 13,51 |
| Generacion tok/s (p8k) | 12,93 |
| Generacion de codigo tok/s | 13,6 (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Prompt cache turno 2 (cache / prompt) | 6.962 / 6.986 tokens |
| Contexto cargado | 131.072 tokens |
| Vision | pass |
| Drafter | off |

Hardware de medicion: Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.0, una peticion a la vez, medido el 2026-11-23. Mediciones de decode por variante (`-ngl 999 -c 4096 -fa on -fit off`, 300 tokens, warm-up descartado, mediana de 3): ftype 102 -> 12,08 t/s (spread 1,004); ftype 114 -> 7,11 t/s (1,007); ftype 111 -> 7,17 t/s (1,008); ftype 115 -> 7,22 t/s (1,015).

## Requisitos de hardware

- VRAM/memoria unificada estimada: 14,72 GiB para la variante de 4 bits (ftype 102), 23,22 GiB para Q6_0 AGENT, 25,92 GiB para Q8_0 y 26,28 GiB para Q8_0 AGENT, mas el proyector `mmproj-BF16.gguf`.
- GPU objetivo: AMD Strix Halo (gfx1151, Ryzen AI Max+ 395, 128 GB unificada). El autor indica que una GPU con menos memoria que el modelo puede mantener algunas capas en memoria del sistema, a menor velocidad.
- Preview para otras AMD: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) mediante la build AMD Preview 1, sin velocidades publicadas.
- GPU NVIDIA (A100, H100, RTX 4090): no disponible; estas cuantizaciones ROCmFP4/ROCmFPX estan orientadas a ROCm y no cargan en llama.cpp estandar.
- Opciones de despliegue: Super Roc (motor de inferencia para Strix Halo), fork ROCmFPX de llama.cpp, Lemonade. No compatible con llama.cpp estandar, Ollama ni LM Studio.
- Latencia y throughput: 361,2 tok/s de prompt processing (p1k) y 13,51 tok/s de generacion (p1k) en la variante de 4 bits sobre Ryzen AI Max+ 395; 12,08 t/s de decode en la medicion de 300 tokens.
- Recomendacion del autor: elegir la variante de 4 bits (ftype 102) por ser la mas rapida y pequena, con las mismas respuestas que las de 8 bits. La variante Q6_0_ROCMFPX_AGENT (114) es la opcion mas debil: mas grande que la de 4 bits y mas lenta que la de 8 bits, porque la receta AGENT mejora la aceptacion de draft especulativo y Qwen3.5-27B no incluye drafter.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-27B-ROCmFP4-GGUF (esta ficha) | ~27B | 131.072 | GGUF ROCmFP4/ROCmFPX (14,72-26,28 GiB) | Apache 2.0 | Hugging Face, requiere Super Roc/ROCmFPX |
| Qwen/Qwen3.5-27B (base) | ~27B | No disponible | BF16 (referencia) | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B (drafter propuesto) | ~0,8B | No disponible | GGUF ROCmFP4 | No disponible | Hugging Face (variante del mismo autor) |
| Cabezales EAGLE3 / Flow-Drafter para Qwen3.5-27B | No disponible | No disponible | Especificos de SGLang / investigacion | No disponible | Hugging Face (no cargan en llama.cpp) |

No se dispone de datos de comparativas de rendimiento frente a otras cuantizaciones del mismo modelo base (por ejemplo, GGUF Q4_K_M estandar) en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere una build de llama.cpp compatible con ROCmFPX (Super Roc o fork ROCmFPX); no carga en llama.cpp estandar, Ollama ni LM Studio.
- La entrada de imagenes exige el fichero `mmproj-BF16.gguf` y `-fa off`.
- No hay drafter MTP/EAGLE oficial para Qwen3.5-27B; las cifras de decodificacion son sin especulacion. La ruta de draft-model con Qwen3.5-0.8B esta documentada pero no medida.
- La variante Q6_0_ROCMFPX_AGENT (114) es mas grande y mas lenta que la de 4 bits y que la de 8 bits, sin beneficio aplicable al no existir drafter.
- Las velocidades publicadas corresponden exclusivamente a Ryzen AI Max+ 395 (gfx1151); para otras GPUs AMD no hay mediciones.
- Idiomas soportados no detallados en la model card; no se puede confirmar cobertura multilingue especifica.
- No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K), por lo que no hay evaluacion de calidad comparable con otros modelos.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; aplican los del modelo base Qwen3.5-27B.
- La licencia Apache 2.0 permite uso comercial, pero la cuantizacion depende de componentes de terceros (ROCmFPX, llama.cpp/ggml MIT) cuyas condiciones deben verificarse por separado.
- El repositorio tiene 0 likes y 1.843 descargas; es una publicacion de un autor individual, no oficial de Qwen.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Qwen3.5-27B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- ROCmFPX (fork de llama.cpp): https://github.com/charlie12345/ROCmFPX
- Super Roc (motor de inferencia): https://github.com/kingjones30/superroc
- Build AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes para otras GPUs AMD: https://github.com/kingjones30/superroc/issues/4
- Documentacion de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Cabezal EAGLE3 de terceros: https://huggingface.co/VirVen/Qwen3.5-27B-EAGLE3-v2
- Flow-Drafter de terceros: https://huggingface.co/selimaktas/Flow-Drafter-Qwen3.5-27B
