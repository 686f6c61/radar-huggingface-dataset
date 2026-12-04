# ji-farthing/Qwen4-35B-A3B-ik-llama-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de arquitectura Mixture of Experts (MoE) desarrollado por el equipo Qwen (Alibaba). Con 56.376 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, esta disenado para ofrecer un equilibrio entre capacidad de razonamiento y eficiencia computacional en inferencia. El modelo es text-only y su licencia es Apache-2.0.

La ficha que nos ocupa no es el checkpoint original, sino una coleccion de cuantizaciones GGUF publicadas por el usuario ji-farthing bajo el identificador `ji-farthing/Qwen4-35B-A3B-ik-llama-GGUF`. Estas cuantizaciones estan optimizadas para el fork `ik_llama.cpp`, incluyen la matriz de importancia (imatrix) calibrada con contenido agentico y codigo, e incorporan el bloque MTP (multi-token prediction) para decodificacion especulativa. El objetivo es permitir el despliegue del modelo en hardware con VRAM limitada manteniendo una fidelidad alta respecto al checkpoint BF16.

El repositorio tiene un tamano de 43,1 GB y, en el momento de la consulta, no registra descargas ni likes, lo que indica que es una publicacion reciente y de nicho. Es relevante para desarrolladores que quieran ejecutar un MoE de 35B en GPUs de consumo o estaciones de trabajo con `ik_llama.cpp`, siempre que acepten usar una rama no fusionada del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer, text-only |
| Parametros totales | 56.376.690.560 (56,4 B) |
| Parametros activos | ~3 B por token (segun nomenclatura A3B) |
| Longitud de contexto | 65.536 tokens (valor de ejemplo en la receta de `llama-server`; no confirmado como maximo oficial) |
| Tipos de cuantizacion | IQ4_KS (unico archivo publicado en el momento de la consulta); recetas mencionan IQ2_KS, KT y NVFP4_KS |
| Idiomas soportados | no disponible (la imatrix incluye ingles, chino y codigo) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con `ik_llama.cpp`; no carga en `llama.cpp` estandar) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts con 56,4 B de parametros totales y aproximadamente 3 B activos por token, lo que reduce el coste computacional por inferencia frente a un modelo denso del mismo tamano. La model card del repositorio de cuantizacion no detalla la composicion del dataset de entrenamiento original, el numero de tokens ni si hubo fases de RLHF o DPO; esa informacion corresponderia al checkpoint base `Qwen/Qwen4-35B-A3B`, no incluida en la informacion proporcionada.

La innovacion destacable de esta publicacion es el proceso de cuantizacion. Se genero una imatrix a partir de 296 fragmentos de 512 tokens con una mezcla calibrada: 45 % ingles agentico y tecnico, 30 % codigo, 15 % prosa general en ingles y 10 % prosa en chino. El bloque MTP (`blk.40`) se cuantiza a Q8_0 porque la imatrix no contiene datos para el, y la tabla de embeddings por capa (PLE) tambien se almacena en Q8_0. La receta usa `llama-quantize` con `--cuda-quantize` y un mix por defecto de `ik_llama.cpp` para el resto de tensores. El archivo incluye el bloque MTP para decodificacion especulativa y la opcion `-dple` permite mantener la tabla PLE en disco en lugar de en memoria.

## Capacidades

- Generacion de texto conversacional y de proposito general, en modo text-only (la torre de vision no esta incluida en estos GGUF).
- Razonamiento multi-paso y agentico, reforzado por la calibracion de la imatrix orientada a tareas agenticas.
- Generacion de codigo, con un 30 % del calibrado dedicado a codigo.
- Soporte de decodificacion especulativa mediante el bloque MTP incluido en cada archivo.
- Compatibilidad con plantillas Jinja (`--jinja`) para formateo de chat y tool calling, segun la receta de `llama-server`.
- Capacidades multilingues parciales: el calibrado incluye chino e ingles, pero no se documenta la lista oficial de idiomas del modelo base.
- No se documentan capacidades de audio ni vision en esta publicacion.

## Casos de uso

- Despliegue local de un MoE de 35B en estaciones de trabajo: con el archivo IQ4_KS de 43 GB y la opcion `-ot exps=CPU`, los expertos enrutados pueden residir en RAM del sistema mientras las capas densas van a GPU, permitiendo ejecutar el modelo en equipos con VRAM moderada.
- Asistentes de codigo en local: el calibrado con 30 % de codigo y el soporte de plantillas Jinja permiten integrar el modelo en flujos de autocompletado y refactorizacion sin enviar codigo a servicios externos.
- Agentes autonomos con tool calling: la imatrix orientada a contenido agentico y el soporte de `--jinja` facilitan el uso en pipelines de agentes que requieren llamadas a funciones y razonamiento multi-paso.
- Procesamiento de documentos largos: con contexto configurable hasta 65.536 tokens en la receta de ejemplo, es adecuado para resumen y extraccion sobre contratos, informes o bases de codigo extensas.
- Evaluacion e investigacion de cuantizaciones: el repositorio publica metricas de KLD, same-top y PPL frente al BF16, lo que lo convierte en un banco de pruebas para estudiar el impacto de IQ4_KS en un MoE.
- Servicio de chat self-hosted: mediante `llama-server` con `-ngl 999 -fa on -dple` se puede levantar un endpoint compatible con la API de OpenAI para prototipos internos.
- Traduccion y redaccion bilingue ingles-chino: aunque no se documenta la lista oficial de idiomas, el calibrado incluye prosa en ambos idiomas, lo que sugiere un rendimiento razonable en esas lenguas.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son metricas de fidelidad de la cuantizacion frente al GGUF BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Se presentan a continuacion:

| Metrica | IQ4_KS | Referencia BF16 | Notas |
|---|---|---|---|
| Tamano del archivo | 43,0 GB | no disponible | Repo total 43,1 GB |
| BPW | 6,101 | 16 (BF16) | Bits por peso |
| KLD (wiki) | 0,0561 | 0 (referencia) | 16 x 512 tokens de wikitext-2 |
| Same top token | 90,2 % | 100 % | Coincidencia con BF16 |
| PPL | 7,934 | 7,856 | wikitext-2 `wiki.test.raw` |
| Suelo Q8_0 (KLD) | 0,025 | — | Cota inferior de referencia del modelo |

Medido con `ik_llama.cpp` en el commit `83f3755` (rama `filament/qwen4-qsa-multiseq`) sobre una NVIDIA GB10. No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo IQ4_KS ocupa 43,0 GB; para cargarlo completo en GPU se necesitan al menos 44-48 GB de VRAM considerando overhead de contexto y cache KV.
- GPU recomendadas para carga completa: A100 80 GB, H100 80 GB, RTX 6000 Ada (48 GB) al limite, o GB10.
- GPUs de consumo: no cabe completo en RTX 4090 (24 GB) ni en RTX 3090 (24 GB). Es necesario usar `-ot exps=CPU` para mantener los expertos enrutados en RAM del sistema, lo que permite ejecutarlo con 24 GB de VRAM y suficiente RAM (idealmente 64 GB o mas).
- Despliegue: exclusivamente con `ik_llama.cpp` en la rama `filament/qwen4-port` (commit `c25830f`, PR #3083 en draft). No carga en `llama.cpp` estandar, por lo que Ollama, vLLM o TGI no son opciones directas sin conversion adicional.
- Comando de referencia: `llama-server -m Qwen4-35B-A3B-ik_llama-IQ4_KS.gguf -ngl 999 -fa on -dple -c 65536 --jinja`.
- Latencia y throughput: no disponibles en la informacion proporcionada. El uso de MTP para decodificacion especulativa deberia mejorar el throughput, pero no se publican cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tareas para comparar rendimiento. La comparativa se limita a caracteristicas estructurales:

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este GGUF) | 56,4 B | ~3 B | 65.536 (config. ejemplo) | Apache-2.0 | GGUF para `ik_llama.cpp` (rama no fusionada) |
| Qwen/Qwen4-35B-A3B (base) | 56,4 B | ~3 B | no disponible | Apache-2.0 | Safetensors / BF16 GGUF |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion proporcionada modelos comparables de la misma categoria con datos verificables.

## Limitaciones y advertencias

- El archivo no carga en `llama.cpp` estandar: requiere `ik_llama.cpp` con soporte Qwen4, disponible solo en una rama no fusionada (PR en draft). Esto implica riesgo de cambios incompatibles y falta de soporte de la comunidad.
- El widget de descarga de Hugging Face no reconoce los sufijos `_KS`, `_KT` y `NVFP4_KS`; los enlaces directos estan en la tabla de la model card.
- El modelo es text-only: la torre de vision del checkpoint original no esta incluida.
- Solo se ha publicado un archivo (IQ4_KS); el resto de cuantizaciones anunciadas no estaban disponibles en el momento de la consulta.
- La lista oficial de idiomas del modelo base no esta documentada en esta publicacion; el calibrado cubre ingles y chino, pero no garantiza cobertura de otros idiomas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de factualidad.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero la dependencia de una rama no fusionada de `ik_llama.cpp` puede afectar al soporte en produccion.
- El contexto de 65.536 tokens es el valor usado en la receta de ejemplo, no necesariamente el maximo oficial del modelo base.
- El repositorio tiene 0 descargas y 0 likes: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ji-farthing/Qwen4-35B-A3B-ik-llama-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision del base usada como referencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c06f0c19d9411aba77f8d5948f69ae825c7161cb
- Rama de soporte Qwen4 en ik_llama.cpp: https://github.com/joelfarthing/ik_llama.cpp/tree/filament/qwen4-port
- Pull request (draft): https://github.com/ikawrakow/ik_llama.cpp/pull/3083
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
