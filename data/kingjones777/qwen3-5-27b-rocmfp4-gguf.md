# kingjones777/Qwen3.5-27B-ROCmFP4-GGUF

## Resumen

Qwen3.5-27B-ROCmFP4-GGUF es una cuantizacion comunitaria del modelo multimodal Qwen/Qwen3.5-27B, publicada por el usuario kingjones777. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un transformer multimodal de 26.896 millones de parametros (aproximadamente 27B) que acepta entrada de imagen y texto y genera texto. Esta version concreta no es un modelo nuevo, sino un conjunto de cuatro ficheros GGUF cuantizados con los formatos propietarios ROCmFP4 y ROCmFPX, derivados del fork de llama.cpp del proyecto ROCmFPX.

La relevancia de esta publicacion es muy especifica: esta optimizada para AMD Strix Halo (gfx1151), es decir, el SoC Ryzen AI MAX+ 395 con 128 GB de memoria unificada. Frente a las cuantizaciones GGUF convencionales, emplea formatos de 4 y 8 bits adaptados al hardware ROCm de AMD, e incluye el proyector multimodal `mmproj-BF16.gguf` necesario para la entrada de imagenes. El autor aporta mediciones reales de velocidad de decodificacion en ese hardware concreto, algo poco habitual en cuantizaciones comunitarias.

El contexto maximo cargado que documenta el autor es de 131.072 tokens mediante su motor Super Roc, aunque las pruebas de rendimiento se hicieron con ventana de 4096. La licencia del modelo base es Apache 2.0. La principal advertencia es que estos ficheros no cargan en llama.cpp estandar, Ollama ni LM Studio: requieren una build de llama.cpp con soporte ROCmFPX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia `qwen35`; detalles internos de capas y atencion no disponibles |
| Parametros totales | 26.895.998.464 (aproximadamente 27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens cargados en la prueba del autor; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Q4_0 con formato ROCmFP4 (ftype 102); Q6_0 y Q8_0 con formato ROCmFPX (ftypes 114, 111 y 115) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (mas `mmproj-BF16.gguf` para vision) |

Variantes publicadas:

| Fichero | Ftype | Tamano | `token_embd` | Decodificacion medida |
|---|---|---|---|---|
| `Qwen3.5-27B-Q4_0_ROCMFP4_COHERENT.gguf` | 102 | 14,72 GiB | Q6_K | 12,08 t/s |
| `Qwen3.5-27B-Q6_0_ROCMFPX_AGENT.gguf` | 114 | 23,22 GiB | Q8_0 | 7,11 t/s |
| `Qwen3.5-27B-Q8_0_ROCMFPX.gguf` | 111 | 25,92 GiB | Q8_0 | 7,17 t/s |
| `Qwen3.5-27B-Q8_0_ROCMFPX_AGENT.gguf` | 115 | 26,28 GiB | Q8_0 | 7,22 t/s |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de la familia Qwen3.5, con arquitectura identificada como `qwen35` y un vocabulario de 248.320 tokens compartido por toda la familia. Procesa imagen y texto como entrada y produce texto, mediante un proyector multimodal separado que en esta publicacion se distribuye como `mmproj-BF16.gguf`. Un detalle tecnico relevante que documenta el autor es que el modelo no ata los embeddings: dispone de una matriz `output.weight` real e independiente de `token_embd`, a diferencia de los modelos mas pequenos de la misma familia, que si las atan.

Sobre el entrenamiento del modelo base no se aporta informacion en la documentacion disponible: no hay datos sobre numero de tokens, composicion del corpus, ni si hubo RLHF, DPO u otras fases de alineamiento. Tampoco se documenta ninguna innovacion de decodificacion propia del modelo. Si se confirma que Qwen no publica cabezas MTP ni draft head para Qwen3.5-27B, segun la verificacion del autor contra el listado de ficheros y el `config.json` del repositorio base, por lo que las cifras de decodificacion son sin especulacion. La cuantizacion se construyo a partir del GGUF BF16 del Hub, sin reconversion, y protege tanto `token_embd` como `output.weight` (Q6_K en la variante de 4 bits, Q8_0 en el resto), auditado por nombre exacto de tensor.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat y modo de razonamiento activable por peticion mediante `chat_template_kwargs.enable_thinking` (etiquetas think).
- Entrada de imagen: pipeline image-text-to-text, con proyector `mmproj-BF16.gguf`; requiere `-fa off` para la entrada de imagen segun el autor.
- Soporte de tool calling / function calling: el autor reporta 7 de 8 en llamadas requeridas y 7 de 8 en automaticas.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Generacion de codigo: medida a 13,6 tok/s de media en dos prompts de codigo.
- Contexto largo: carga verificada de 131.072 tokens, con cache de prompt funcional (6.962 de 6.986 tokens en cache en el segundo turno).
- Compatibilidad con endpoints: etiqueta `endpoints_compatible` en el repositorio.

## Casos de uso

- Asistente local multimodal en estacion de trabajo AMD Strix Halo: el modelo permite consultas sobre imagenes y texto sin salir del equipo, aprovechando los 128 GB de memoria unificada del Ryzen AI MAX+ 395 para cargar la variante de 8 bits con contexto largo.
- Analisis de documentos con capturas y tablas: la combinacion de vision y 131.072 tokens de contexto permite procesar informes con figuras intercaladas y mantener el hilo de una conversacion larga sobre ellos.
- Agente con tool calling en local: los resultados de 7/8 en llamadas requeridas y automaticas lo hacen util para flujos de automatizacion que invocan APIs o scripts, siempre que se acepte la latencia de decodificacion de 7 a 13 tok/s.
- Generacion de codigo asistida en un entorno sin GPU dedicada: con 13,6 tok/s en prompts de codigo, es viable para autocompletado interactivo y revision de parches, no para generacion masiva.
- Prototipado de pipelines RAG con cache de prompt: la cache de prompt medida (6.962 tokens reutilizados de 6.986) reduce el coste de repetir contexto fijo en consultas sucesivas sobre la misma base documental.
- Despliegue con Lemonade o Super Roc: el autor documenta comandos concretos para servir el modelo con `superroc serve` y para integrarlo en Lemonade, lo que facilita montar un endpoint compatible con OpenAI en una maquina local.
- Evaluacion comparativa de cuantizaciones: las cuatro variantes con mediciones de velocidad y verificacion de correccion (3/3 en todas) permiten estudiar el compromiso entre tamano, calidad y throughput en hardware ROCm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las unicas metricas publicadas son de velocidad y correccion de las cuantizaciones, medidas en Ryzen AI MAX+ 395 (gfx1151), 128 GB unificados, con `-ngl 999 -c 4096 -fa on -fit off`, 300 tokens, calentamiento descartado y mediana de 3 ejecuciones.

| Metrica | Valor medido |
|---|---|
| Decodificacion, ftype 102 (Q4_0 ROCmFP4) | 12,08 tok/s (mediana; ejecuciones 12,09 / 12,04 / 12,08) |
| Decodificacion, ftype 114 (Q6_0 ROCmFPX AGENT) | 7,11 tok/s (7,06 / 7,11 / 7,11) |
| Decodificacion, ftype 111 (Q8_0 ROCmFPX) | 7,17 tok/s (7,11 / 7,17 / 7,17) |
| Decodificacion, ftype 115 (Q8_0 ROCmFPX AGENT) | 7,22 tok/s (7,13 / 7,22 / 7,24) |
| Correccion de las cuatro variantes | 3/3 |
| Carga del modelo (Super Roc) | 5 s |
| Prompt tok/s, p1k | 361,2 |
| Prompt tok/s, p8k | 363,8 |
| Generacion tok/s, p1k | 13,51 |
| Generacion tok/s, p8k | 12,93 |
| Generacion de codigo | 13,6 tok/s |
| Tool calls requeridas / automaticas | 7/8 / 7/8 |
| Vision | superada |
| Drafter | desactivado |

## Requisitos de hardware

- VRAM o memoria unificada: entre 14,72 GiB (variante de 4 bits) y 26,28 GiB (Q8_0 AGENT), mas el proyector `mmproj-BF16.gguf`. Con 131.072 tokens de contexto hay que anadir la cache KV correspondiente, no cuantificada en las cifras publicadas.
- GPU objetivo: AMD Strix Halo, gfx1151, Ryzen AI MAX+ 395 con 128 GB de memoria unificada. Es el unico hardware en el que el autor ha verificado el funcionamiento.
- GPU NVIDIA: no disponible; no se documenta compatibilidad con A100, H100 ni RTX 4090.
- GPU de consumo: las variantes de 15 a 26 GiB caben en tarjetas con 24 GB o mas de VRAM en teoria por tamano, pero los formatos ROCmFP4 y ROCmFPX estan pensados para ROCm en gfx1151 y el autor advierte que no cargan en llama.cpp estandar.
- Software de despliegue: obligatorio una build de llama.cpp con soporte ROCmFPX, o el motor Super Roc del mismo autor. Tambien se documenta integracion con Lemonade configurando `llamacpp.rocm_bin`. No funciona en Ollama ni LM Studio.
- Rendimiento: 12,08 tok/s de decodificacion con la variante de 4 bits y 7,11 a 7,22 tok/s con las de 6 y 8 bits; prompt a 361 tok/s en p1k y 364 tok/s en p8k. Carga en 5 s con Super Roc. Medido con una sola peticion simultanea.
- Decodificacion especulativa: el autor propone usar un drafter clasico (por ejemplo Qwen3.5-0.8B en el mismo formato) con `--spec-type draft-simple` y `--spec-draft-n-max` entre 2 y 5, pero no llego a medirlo, por lo que no hay cifras de mejora.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-27B-ROCmFP4-GGUF (esta ficha) | 26,9B | 131.072 cargados en prueba | GGUF ROCmFP4/ROCmFPX, solo gfx1151 con build ROCmFPX | Apache 2.0 | Hugging Face, 196 descargas |
| Qwen/Qwen3.5-27B (base) | 26,9B | no disponible | Pesos originales del modelo base | Apache 2.0 | Hugging Face, repositorio oficial |
| GGUF BF16 de Qwen3.5-27B en el Hub | 26,9B | no disponible | GGUF estandar, llama.cpp generico | Apache 2.0 | Hugging Face, usado como origen de la cuantizacion |
| Otras cuantizaciones GGUF de la misma familia (Q4_K_M, Q8_0 convencionales) | 26,9B | no disponible | GGUF estandar, amplia compatibilidad de hardware | Apache 2.0 | no disponible en la informacion proporcionada |

No se dispone de datos de benchmarks de calidad que permitan comparar el rendimiento del modelo frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Compatibilidad muy restringida: los ficheros no cargan en llama.cpp estandar, Ollama ni LM Studio. Requieren una build con soporte ROCmFPX y estan verificados unicamente en AMD Strix Halo (gfx1151).
- La variante `Q6_0_ROCMFPX_AGENT` (ftype 114) es la opcion menos recomendable segun el propio autor: ocupa mas que la de 4 bits y es mas lenta que la de 8 bits, y la mejora de receta AGENT no aplica porque Qwen3.5-27B no incluye drafter.
- Sin cabeza MTP ni draft head oficial: las cifras de decodificacion son sin especulacion. La ruta de drafter clasico propuesta no fue medida y no debe tratarse como rendimiento garantizado.
- Cabezas de terceros como `VirVen/Qwen3.5-27B-EAGLE3-v2` o `selimaktas/Flow-Drafter-Qwen3.5-27B` son especificas de SGLang o artefactos de investigacion y no cargan en llama.cpp.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el autor solo verifica correccion 3/3 en pruebas internas, sin detallar el metodo.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; no se puede confirmar el comportamiento en castellano.
- La entrada de imagen requiere `-fa off`, lo que condiciona el rendimiento con vision.
- Las mediciones se hicieron con una sola peticion simultanea y contexto de 4096 para velocidad; el throughput con concurrencia y contexto largo no esta documentado.
- Uso comercial: la licencia Apache 2.0 del modelo base lo permite, pero conviene verificar las condiciones de la build ROCmFPX de llama.cpp utilizada, ya que es un fork de terceros.
- El repositorio tiene 196 descargas y 0 likes, y procede de un autor individual: el soporte y la trazabilidad son limitados frente a una publicacion oficial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Qwen3.5-27B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Fork de cuantizacion ROCmFPX: https://github.com/charlie12345/ROCmFPX
- Motor de inferencia Super Roc: https://github.com/kingjones30/superroc
- Documentacion de integracion con Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Cabeza EAGLE3 de terceros: https://huggingface.co/VirVen/Qwen3.5-27B-EAGLE3-v2
- Drafter alternativo de terceros: https://huggingface.co/selimaktas/Flow-Drafter-Qwen3.5-27B
