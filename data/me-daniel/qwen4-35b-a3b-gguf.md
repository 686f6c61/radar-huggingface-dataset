# Me-Daniel/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Qwen (Alibaba), con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token. La ficha que nos ocupa, Me-Daniel/Qwen4-35B-A3B-GGUF, es una cuantizacion GGUF de ese modelo base publicada por el usuario Me-Daniel, orientada a ejecucion en equipos con GPU de consumo y Apple Silicon mediante llama.cpp.

La particularidad de esta cuantizacion es la mezcla propietaria DMix, que combina tensores ajustados por Unsloth con una redistribucion de bits hacia las capas donde el autor midio mayor impacto, y que separa la tabla n-gram de 20.000 millones de parametros (11,5 GB) en un fichero aparte leido desde SSD. Se ofrecen cuatro tamanos (9,7 GB, 12,9 GB, 15 GB y 20 GB) pensados para encajar en GPUs de 10, 16 y 24 GB y en Macs de 16, 24 y 32 GB.

Es relevante ahora porque demuestra que un MoE de 35B con 3B activos puede ejecutarse en hardware de consumo con contexto de 32K a 64K, y porque incluye la capa MTP actualizada de Qwen para decodificacion especulativa, con una mejora medida de aproximadamente un 20% en velocidad de generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atencion lineal y atencion dispersa alternadas (40 capas, cada cuarta con atencion dispersa) |
| Parametros totales | 56.376.690.560 segun metadatos del Hub (modelo base declarado como 35B; incluye tabla n-gram de 20B) |
| Parametros activos | Aproximadamente 3.000 millones (3B) |
| Longitud de contexto | 32K por defecto; hasta 64K documentado en configuraciones concretas |
| Tipos de cuantizacion | GGUF DMix: IQ1_S (9,7 GB), IQ2_XS (12,9 GB), IQ2_M (15 GB), IQ4_XS (20 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), dividido en dos ficheros por tamano: pesos GPU + tabla n-gram de 11,5 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas, de las cuales cada cuarta emplea atencion dispersa y las restantes atencion lineal. El modelo incorpora una tabla n-gram de 20.000 millones de parametros que en esta cuantizacion se almacena en un fichero GGUF independiente de 11,5 GB y se lee desde SSD en tiempo de ejecucion, de modo que no consume memoria de GPU. El embedding de tokens (0,5 GB) permanece en memoria de CPU.

La cuantizacion DMix parte de los tensores ajustados de Unsloth y redistribuye los bits segun mediciones del autor sobre texto reservado (held-out). Los cuatro tamanos se comparan en deriva frente a la cuantizacion equivalente de Unsloth: el fichero de 9,7 GB queda un 3,2% mas cerca del original que UD-IQ1_S, el de 12,9 GB un 3,2% frente a UD-IQ2_XS, el de 15 GB un 3,6% frente a UD-IQ2_M y el de 20 GB un 2,7% frente a UD-IQ4_XS. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

La cuantizacion incluye la capa MTP (multi-token prediction) actualizada de Qwen (version del 7 de diciembre), que llama.cpp puede usar como borrador para decodificacion especulativa con el flag `--spec-type draft-mtp`. En una prueba del autor sobre el fichero de 15 GB (8 prompts, decodificacion greedy, en un Mac en modo de bajo consumo), la tasa de aceptacion del borrador subio de 0,43 a 0,59 y la generacion resulto aproximadamente un 20% mas rapida; con la capa antigua no habia ganancia.

## Capacidades

- Generacion de texto conversacional y modo thinking activado por defecto (etiquetas think), con muestreo recomendado por Qwen: temperatura 1,0, top-p 0,95 y top-k 20.
- Razonamiento de varios pasos y tareas de codigo: en LiveCodeBench (problemas de dificultad media) el fichero de 15 GB resuelve el 67% frente al 64% del modelo original, y el de 9,7 GB el 51%.
- Ejecucion local en llama.cpp con soporte de plantillas Jinja (`--jinja`), lo que habilita el formato de chat del modelo.
- Decodificacion especulativa mediante la capa MTP incluida en los ficheros.
- Compatibilidad con endpoints (tag `endpoints_compatible` del Hub).
- Uso en Apple Silicon (Metal) y en GPUs NVIDIA (CUDA), con posibilidad de descargar capas de expertos concretas a CPU mediante `-ot`.
- Capacidades de tool calling, agentes o vision: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en estacion de trabajo local: con el fichero de 15 GB en una GPU de 16 GB sin pantalla o en un Mac de 24 GB, el modelo resuelve problemas de programacion de dificultad media con un 67% en LiveCodeBench, muy cerca del 64% del original, lo que permite integrarlo en editores o terminales sin depender de la nube.
- Chat conversacional de contexto largo en portatil Apple Silicon: el fichero de 12,9 GB cabe en un Mac de 24 GB con contexto largo (unos 12,4 de 16 GiB), y el de 15 GB en un Mac de 24 GB a 32K (14,4 de 16 GiB), adecuado para resumir documentos extensos o mantener conversaciones multi-turno.
- Servidor local con llama-server: los comandos documentados levantan un endpoint HTTP con `--jinja` y contexto de 32K, util para prototipar aplicaciones internas con API compatible con OpenAI sin coste por token.
- Despliegue en GPU de 10 GB con descarga parcial a CPU: el fichero de 9,7 GB con las cuatro ultimas capas de expertos en CPU (`-ot "blk\.(36|37|38|39)\.ffn_(gate|up|down)_exps\.=CPU"`) ahorra 0,8 GiB y permite 16K de contexto en una RTX 3080, aunque con penalizacion de velocidad no medida.
- Aceleracion de inferencia con MTP: añadir `--spec-type draft-mtp` a cualquier comando aporta aproximadamente un 20% mas de velocidad de generacion en el fichero de 15 GB, util en aplicaciones interactivas donde la latencia percibida importa.
- Evaluacion comparativa de cuantizaciones: los cuatro tamanos con deriva medida frente a Unsloth permiten a un equipo elegir el punto de la curva memoria-calidad para su hardware concreto (por ejemplo, 9,7 GB para 16 GB Mac, 20 GB para 24 GB GPU).

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son de LiveCodeBench (problemas de dificultad media) y de deriva frente al original:

| Metrica | DMix 9,7 GB (IQ1_S) | DMix 12,9 GB (IQ2_XS) | DMix 15 GB (IQ2_M) | DMix 20 GB (IQ4_XS) | Modelo original |
|---|---|---|---|---|---|
| LiveCodeBench (media) | 51% | no disponible | 67% | no disponible | 64% |
| Deriva frente al original (vs. Unsloth equivalente) | 3,2% mejor que UD-IQ1_S | 3,2% mejor que UD-IQ2_XS | 3,6% mejor que UD-IQ2_M | 2,7% mejor que UD-IQ4_XS | referencia |
| Distancia relativa al original | ~2,6x la del fichero de 15 GB | no disponible | referencia interna | no disponible | 0 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (pesos + KV cache + buffers, medido con llama.cpp en CUDA y Mac, a 32K de contexto salvo indicacion):
  - 9,7 GB (IQ1_S): 9,9 GiB en GPU de 10 GB (ajustado con pantalla); unos 9,4 de 10,7 GiB en Mac de 16 GB.
  - 12,9 GB (IQ2_XS): 13,1 de 16 GiB en GPU de 16 GB; 13,9 GiB a 64K; unos 12,4 de 16 GiB en Mac de 24 GB con contexto largo.
  - 15 GB (IQ2_M): 15,1 de 16 GiB en GPU de 16 GB sin pantalla; 14,4 de 16 GiB en Mac de 24 GB.
  - 20 GB (IQ4_XS): 20,0 de 24 GiB en GPU de 24 GB; unos 19,3 de 21,3 GiB en Mac de 32 GB.
- GPU recomendadas: RTX 3080 (10 GB) con el fichero de 9,7 GB y descarga de expertos a CPU; GPUs de 16 GB con 12,9 o 15 GB; GPUs de 24 GB con 20 GB. En Apple Silicon: Mac de 16, 24 y 32 GB segun el fichero.
- Ahorro adicional: mover los expertos de las cuatro ultimas capas a CPU con `-ot` ahorra 0,8 GiB (fichero de 9,7 GB) y 1,2 GiB (fichero de 15 GB); bajar de 32K a 16K ahorra 0,4 GiB; KV cache en q8_0 (`-fa on -ctk q8_0 -ctv q8_0`) ahorra unos 340 MiB a 32K sin deriva medible en el fichero de 15 GB.
- Opciones de despliegue: llama.cpp (b12973 o posterior para soporte de Qwen4), en concreto `llama-server` con `--jinja`; los ficheros son GGUF y compatibles con el ecosistema llama.cpp. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: unico dato publicado, la decodificacion especulativa con MTP da aproximadamente un 20% mas de velocidad en el fichero de 15 GB (prueba en Mac en modo de bajo consumo, valores solo relativos). No hay tokens por segundo absolutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible (32K-64K en las cuantizaciones) | Apache 2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) | Referencia de calidad; LiveCodeBench medio 64% |
| Me-Daniel/Qwen4-35B-A3B-GGUF (esta ficha) | 35B / 3B activos + tabla n-gram 20B | 32K, hasta 64K | Apache 2.0 | Hugging Face, 144,6 GB de repo, 4 tamanos | DMix, 2,7-3,6% mas cerca del original que Unsloth a igual memoria |
| unsloth/Qwen4-35B-A3B-GGUF | 35B / 3B activos | no disponible | Apache 2.0 | Hugging Face | Cuantizaciones UD-IQ1_S, UD-IQ2_XS, UD-IQ2_M, UD-IQ4_XS; base de tensores para DMix |
| Me-Daniel/MiniCPM5-15B-A2.5B-8GB-GGUF | 15B totales / 2,5B activos | no disponible | no disponible | Hugging Face | 8,1 GB, unos 8,6 GiB de buffers a 32K; alternativa sugerida para GPU de 10 GB |
| Me-Daniel/Inkling-2-Mini-Metal-GGUF | no disponible | no disponible | no disponible | Hugging Face | 8,9 GB; alternativa sugerida para Mac de 16 GB |

## Limitaciones y advertencias

- El fichero de 9,7 GB tiene la mayoria de pesos de expertos a 1-2 bits: se aleja unas 2,6 veces mas del original que el de 15 GB y baja a 51% en LiveCodeBench medio (frente a 64% del original y 67% del de 15 GB).
- Los datos de deriva y de LiveCodeBench son mediciones del autor de la cuantizacion; no hay evaluacion independiente ni resultados de benchmarks generales (MMLU, GSM8K, HumanEval).
- El modelo base declara 35B parametros pero los metadatos del Hub registran 56.376.690.560 parametros de pesos completos, presumiblemente por la tabla n-gram de 20B; conviene tenerlo en cuenta al planificar memoria y descarga.
- La tabla n-gram de 11,5 GB se lee desde SSD: el rendimiento dependera de la velocidad del almacenamiento y del uso de disco.
- El flag `-ot` que descarga expertos a CPU ralentiza el modelo en una cuantia no medida por el autor.
- El fichero de 9,7 GB en GPU de 10 GB queda muy ajustado con pantalla activa (9,9 GiB); en Mac, el sistema asigna por defecto solo parte de la memoria a la GPU.
- El modelo tiene el modo thinking activado por defecto y requiere el muestreo recomendado (temp 1,0, top-p 0,95, top-k 20); usar otros valores puede degradar la calidad.
- Se necesita llama.cpp b12973 o posterior para soporte de Qwen4; versiones anteriores no cargaran el modelo correctamente.
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos; al ser una cuantizacion agresiva de un MoE, cabe esperar mayor deriva en tareas de razonamiento y codigo con los ficheros pequenos.
- Licencia Apache 2.0 en la cuantizacion, heredada del modelo base; no se indican restricciones adicionales de uso comercial.
- El autor sugiere modelos alternativos mas pequenos para GPU de 10 GB y Mac de 16 GB, pero advierte que no los ha probado en las mismas tareas que Qwen4.

## Enlaces

- Ficha de la cuantizacion: https://huggingface.co/Me-Daniel/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones de Unsloth (referencia): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Alternativa para GPU de 10 GB: https://huggingface.co/Me-Daniel/MiniCPM5-15B-A2.5B-8GB-GGUF
- Alternativa para Mac de 16 GB: https://huggingface.co/Me-Daniel/Inkling-2-Mini-Metal-GGUF
