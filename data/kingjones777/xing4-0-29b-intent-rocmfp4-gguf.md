# kingjones777/Xing4.0-29B-Intent-ROCmFP4-GGUF

## Resumen

Xing4.0-29B-Intent-ROCmFP4-GGUF es una coleccion de cuantizaciones GGUF en formato ROCmFP4 del modelo XingChen-AGI/Xing4.0-29B-Intent, un finetune de Xing4.0-29B-A4B especializado en clasificacion de intenciones guiada por esquemas y extraccion estructurada de informacion. Lo publica el usuario kingjones777 en Hugging Face, con licencia Apache 2.0 y pesos en GGUF preparados especificamente para GPUs AMD (entorno ROCm sobre Ryzen AI Max+ 395, gfx1151).

El modelo base es un MoE de 29B parametros totales con unos 4B activos, atencion MLA (key width 192, value width 128), 64 expertos, hyper-connections con restricciones de variedad (manifold-constrained) y una capa MTP (multi-token prediction) para decodificacion especulativa. El repositorio ofrece tres variantes de cuantizacion de 4 bits (16,78 GB, 17,85 GB y 18,76 GB) con distintos compromisos entre calidad de perplexity y velocidad.

Su relevancia actual radica en que implementa un formato de cuantizacion de 4 bits nativo para AMD (ROCmFP4, con 4,25 o 4,5 bits por peso) y requiere un fork especifico de llama.cpp (ROCmFPX, rama xing4-port, commit cbc2cd5) porque el tipo de tensor ROCmFP4 supera el GGML_TYPE_COUNT del llama.cpp estandar y la arquitectura xing4 no existe en la rama principal. Es, por tanto, un artefacto muy nicho pero util para despliegues de extraccion estructurada en hardware Strix Halo con memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con atencion MLA (key width 192 / value width 128), 64 expertos, hyper-connections y capa MTP (arquitectura `xing4`) |
| Parametros totales | 31.215.031.088 (~31,2B segun metadatos del Hub; el autor denomina al modelo 29B) |
| Parametros activos | ~4B (según model card, variante A4B) |
| Longitud de contexto | No especificada de forma explicita; el autor documenta uso con `-c 16384` y estima 16K ≈ 13 GiB de KV, 32K ≈ 26 GiB |
| Tipos de cuantizacion | 4 bits ROCmFP4 (4,25–4,5 bits/peso) combinado con Q5_K, Q6_K y Q8_0 segun la variante; routers, norms y scales en FP32 |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tensores ROCmFP4 propietarios del fork); incluye archivo auxiliar `.imatrix` de 88 MB |

Variantes disponibles:

| Archivo | Bits por peso (media) | Tamano |
|---|---:|---:|
| `Xing4.0-29B-Intent-Q4_0-ROCmFP4-STRIX_LEAN-imatrix.gguf` | 4,30 | 16,78 GB |
| `Xing4.0-29B-Intent-Q4_0-ROCmFP4-COHERENT.gguf` | 4,57 | 17,85 GB |
| `Xing4.0-29B-Intent-Q4_0-ROCmFP4-COHERENT-PAS.gguf` | 4,81 | 18,76 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `xing4` de Xing4.0-29B-A4B: un transformer con mezcla de expertos de 64 expertos y aproximadamente 4B parametros activos, atencion MLA con dimensiones de clave 192 y valor 128, hyper-connections restringidas a una variedad (manifold-constrained) y una capa MTP integrada que actua como cabezal de borrador (draft head) para decodificacion especulativa. La cuantizacion ROCmFP4 almacena los expertos, la atencion, el cabezal de salida, los expertos compartidos y las capas feed-forward en 4 bits, mientras que routers, normalizaciones y escalas permanecen en FP32.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre el proceso de finetune en la model card del repositorio de cuantizacion. El finetune del modelo base esta orientado a clasificacion de intenciones guiada por esquemas, extraccion estructurada y tool calling en estilo OpenAI. La innovacion tecnica principal del repositorio es el empaquetado en ROCmFP4 para AMD (un scale por 32 pesos a 4,25 bits, dos scales por 32 pesos a 4,5 bits) y la adaptacion de la arquitectura al fork ROCmFPX de llama.cpp.

## Capacidades

- Clasificacion de intenciones guiada por esquemas (intent recognition) en formato de prompt especifico del SDK del proveedor.
- Extraccion estructurada de informacion (information extraction) con respuestas JSON cortas.
- Tool calling estilo OpenAI, con `tool_choice` en modo `required` y `auto`.
- Generacion de texto conversacional multilingue limitada a chino (zh) e ingles (en).
- Soporte de agentes y razonamiento multi-paso mediante la capa MTP para decodificacion especulativa.
- Compatibilidad con endpoints estandar de la libreria `gguf` (`endpoints_compatible`).
- No dispone de capacidades de vision, audio ni modo "thinking" documentadas.

## Casos de uso

- Clasificacion de intenciones en asistentes de voz o chatbots: el modelo puede recepcionar cada turno con un esquema de categorias y devolver la intencion y sus argumentos, aprovechando la ventana de 16K tokens para incluir esquemas extensos.
- Extraccion estructurada de entidades en documentos cortos: por su entrenamiento en information extraction, permite convertir texto no estructurado en JSON validado contra un esquema.
- Enrutamiento de peticiones en pipelines de agentes: el modelo decide que tool invocar y con que argumentos antes de delegar en herramientas externas.
- Automatizacion de tareas de hogar o sistema (alarmas, reproduccion de musica): el ejemplo de la model card ("Set an alarm for 6am and play some jazz") ilustra su uso en comandos compuestos con dos tools.
- Despliegue en hardware AMD Strix Halo: pensado para ejecutarse en un Ryzen AI Max+ 395 con 128 GiB de memoria unificada, apto para equipos de sobremesa o portátiles de desarrollo.
- Prototipado local de pipelines de extraccion en entornos sin GPU NVIDIA: la cuantizacion ROCmFP4 de 16–19 GB cabe en la memoria unificada del equipo, permitiendo iterar sobre esquemas sin coste de nube.
- Evaluacion comparativa de cuantizaciones: los tres ficheros ofrecen distintos compromisos entre PPL, velocidad y llamadas a tools, utiles para estudiar el impacto de la cuantizacion en un hardware concreto.

## Benchmarks y rendimiento

Resultados medidos por el autor en Ryzen AI Max+ 395 (gfx1151, ROCm 7.2.4, 128 GiB memoria unificada), `llama-bench -fa 0`, 3 repeticiones, desviacion < 0,2 %:

| Archivo | PPL long-context (↓) | PPL wikitext-2 (↓) | pp512 (tok/s) | tg128 (tok/s) | pp512 @ 4K | tg128 @ 4K | Intent | Tool calls |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| COHERENT-PAS | 7,5294 ± 0,266 | 9,5500 ± 0,143 | 889,3 | 30,17 | 455,4 | 7,71 | 10/10 | 6/8 |
| COHERENT | 7,7713 ± 0,275 | 9,9729 ± 0,150 | 871,4 | 35,33 | 448,4 | 8,00 | 10/10 | 6/8 |
| STRIX_LEAN-imatrix | 8,0411 ± 0,290 | 9,9830 ± 0,149 | 879,2 | 35,91 | 450,7 | 8,02 | 9/10 | 5/8 |

Notas: PPL "long-context" = 3 ventanas de 4096 tokens sobre corpus mixto; wikitext-2 = `wiki.test.raw`, 128 chunks a `-c 512`. Intent = 10 casos en el formato del SDK del proveedor, evaluados automaticamente sobre categoria y argumentos; los fallos para tool calls son respuestas en texto en lugar de llamada a herramienta. En STRIX_LEAN se observa una perdida adicional de calidad (8,2080/10,0947 en construccion simple sin imatrix, de modo que el imatrix recupera ~40 % de la brecha de long-context). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 16,78–18,76 GB para los pesos; el KV cache es de 0,80 MiB por token (K/V descomprimidos), es decir ~13 GiB para 16K y ~26 GiB para 32K.
- GPU recomendadas: AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GiB de memoria unificada, hardware para el que fueron construidas y medidas estas cuantizaciones.
- GPU consumer: no cabe en GPUs consumer con 16–24 GB de VRAM salvo en contextos muy cortos (16K ya exige ~30 GB en total). En consumer NVIDIA no es ejecutable porque las cuantizaciones ROCmFP4 requieren el fork ROCmFPX con hip.
- Opciones de despliegue: unicamente `llama-server`, `llama-bench` y `llama-perplexity` compilados desde el fork ROCmFPX (rama `xing4-port`, commit `cbc2cd5`) con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151`. El llama.cpp principal no puede cargar estos ficheros.
- Argumentos recomendados: `-ngl 999 -fa off -fit off --jinja -c 16384 --parallel 1`.
- Latencia y throughput: prefill 871–889 tokens/s a 512 y 448–455 tokens/s a 4K; decode 30,17–35,91 tokens/s a 128 y 7,71–8,02 tokens/s a 4K.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | PPL wikitext-2 | Licencia | Notas |
|---|---|---|---|---|---|
| Xing4.0-29B-Intent-ROCmFP4 (COHERENT-PAS) | 31,2B / ~4B | no especificado (uso a 16K/32K) | 9,55 | Apache 2.0 | Requiere fork ROCmFPX; solo AMD |
| Xing4.0-29B-Intent-ROCmFP4 (COHERENT) | 31,2B / ~4B | idem | 9,97 | Apache 2.0 | Mas rapido en decode, algo menos de calidad |
| Xing4.0-29B-Intent (base, HF) | 31,2B / ~4B | no disponible | no disponible | Apache 2.0 | Punto de partida sin cuantizar; pesos originales |
| Alternativas GGUF 4-bit de modelos MoE ~30B | no disponible | no disponible | no disponible | no disponible | No comparables directamente: no existe otro fork con arquitectura `xing4` ni cuantizacion ROCmFP4 documentada en la informacion disponible |

No hay en la informacion disponible resultados de modelos comparables en la misma categoria y con benchmark estandarizado; la comparativa entre las tres variantes arriba muestra que la ganancia de calidad de COHERENT-PAS frente a COHERENT es del 4,2 % en wikitext-2 (tres veces la barra de error) a costa de ~15 % de velocidad de decodificacion.

## Limitaciones y advertencias

- Requiere obligatoriamente el fork ROCmFPX (rama `xing4-port`, commit `cbc2cd5`); llama.cpp estandar rechaza estos ficheros porque los tipos de tensor ROCmFP4 superan el `GGML_TYPE_COUNT` existente.
- Solo funciona en GPUs AMD con ROCm y la arquitectura `xing4` integrada en el fork; no hay soporte documentado para NVIDIA, Metal, CPU ni Ollama.
- La cuantizacion ROCmFP4 es propietaria del fork; Hugging Face no reconoce los tipos de tensor y puede mostrar etiquetas de precision incorrectas.
- Riesgo de alucinacion y de respuestas en texto en lugar de llamada a herramienta: en STRIX_LEAN se incumple `tool_choice` en 3 de 8 casos (incluida una peticion de dos tools) y se falla 1 de 10 intent cases (no emite la mitad `play_music`).
- Idiomas limitados a zh y en; el castellano no figura en la lista oficial de idiomas soportados.
- El KV cache esta descomprimido (0,80 MiB/token), lo que penaliza contextos largos en memoria.
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- El repositorio pesa 53,5 GB en total pese a que cada fichero individual esta entre 16,78 y 18,76 GB; conviene seleccionar el fichero deseado en lugar de clonar el repo completo.
- Politicamente, la licencia Apache 2.0 permite uso comercial, pero la dependencia del fork ROCmFPX y de insumos de un tercero conviene revisarla antes de llevarlo a produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Xing4.0-29B-Intent-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/XingChen-AGI/Xing4.0-29B-Intent
- Fork ROCXFP (rama xing4-port): https://github.com/kingjones30/ROCmFPX.git (commit `cbc2cd5`)
- Documentacion del SDK del proveedor: no disponible
- Paper tecnico: no disponible
- Demo: no disponible
