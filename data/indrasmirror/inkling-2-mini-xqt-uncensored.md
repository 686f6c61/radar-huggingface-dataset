# IndrasMirror/Inkling-2-Mini-XQT-Uncensored

## Resumen

Inkling-2-Mini-XQT-Uncensored es una cuantizacion de precision mixta del modelo Thinking Machines Inkling-2-Mini, publicada por el usuario IndrasMirror bajo licencia Apache 2.0. Se trata de un modelo de arquitectura MoE con transformer en bucle (looped transformer), identificado internamente como `inkling2_loop`, que procesa entradas de imagen y texto y genera texto. El checkpoint original contiene 26.070.390.272 parametros en safetensors, y esta edicion los comprime hasta un fichero GGUF de 10,94 GB para que el modelo completo, junto con 32K de contexto, quepa en una tarjeta grafica de 12 GB de VRAM.

La particularidad tecnica de esta version, denominada XQT (Xolotl edition), es el uso de tipos de tensor con codificacion trellis (TQP5, TQP6 y TQP7, equivalentes a 2,6, 3,1 y 3,6 bits por peso) que empaquetan mas precision en pocos bits que los tipos GGUF convencionales. Esto implica que solo funciona en el motor Xolotl, no en llama.cpp, LM Studio, Ollama ni otros motores GGUF estandar. Ademas, incorpora la edicion de rechazo Unbound v3 de nokeepai, que elimina los mecanismos de negativa del modelo base, de ahi la etiqueta "uncensored".

El modelo es relevante ahora porque demuestra una via practica para ejecutar un MoE de 26.000 millones de parametros con vision y contexto largo en hardware de consumo: la model card reporta 48,3 tokens por segundo de decodificacion en una RTX 3060 de 12 GB y 132,2 tokens por segundo en una RTX 4090. Su publico objetivo son desarrolladores que quieren experimentar con modelos abliterated y despliegues locales en GPU de gama media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE en bucle (`inkling2_loop`) |
| Parametros totales | 26.070.390.272 (segun safetensors del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens en 12 GB de VRAM; hasta 524.288 tokens con `--kv-vram` en la RTX 3060; 262.144 tokens con toda la cache K/V en VRAM en la RTX 4090 |
| Tipos de cuantizacion | Expertos enrutados en precision mixta: NVFP4 oficial bit a bit, trellis TQP5/TQP6/TQP7 y tipos estandar de 2 bits; backbone denso en 8 bits (Q8_0) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (motor Xolotl exclusivamente) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE) que incorpora capas en bucle, segun la etiqueta `looped-transformer` y el identificador de arquitectura `inkling2_loop`. El checkpoint original se distribuye en safetensors con 26.070 millones de parametros; el modelo base es thinkingmachines/Inkling-2-Mini. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

La innovacion tecnica de esta publicacion no esta en el entrenamiento sino en la compresion. Los expertos enrutados se almacenan con una mezcla por capa y por experto: los pesos NVFP4 oficiales se conservan bit a bit donde mas importan, y el resto se reparte entre formatos trellis TQP5, TQP6 y TQP7 y tipos estandar de 2 bits. El backbone denso va en Q8_0 e incluye la atencion modificada de Unbound v3. Una pasada de reparacion posterior invirtio los ultimos 0,5 GB del presupuesto de 11 GB en las capas de expertos con mayor dano medido. Adicionalmente, el repositorio incluye un adaptador opcional de 37 KB (`think-less/wsp-inkling-loop.gguf`) con cuatro vectores de direccionamiento en `attn_output` de las capas de bucle 10 a 16, ajustados con la receta de weight-space-programming de Concept Country.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de plantilla de chat.
- Razonamiento con modo thinking activable y desactivable.
- Generacion de codigo: la model card reporta 21 de 21 problemas resueltos en la muestra de HumanEval.
- Razonamiento matematico: resultados de hasta el 91,7 por ciento en la muestra MATH-24.
- Entrada de imagen y texto (pipeline `image-text-to-text`), mediante un encoder de vision separado en F16 que ocupa aproximadamente 1 GB de VRAM.
- Tool calling y eleccion de herramienta: 10 de 10 en la prueba de seleccion de herramienta de la model card.
- Razonamiento agentico multi-paso: 3 de 3 en bucles de correccion de bugs y 2 de 6 tareas resueltas en Gauntlet v3-small con contexto de 128K.
- Contexto largo con atencion exacta y modo opcional de atencion dispersa (`--kv-sparse 2048`) para contextos muy extendidos.
- Edicion uncensored (Unbound v3) que elimina las negativas del modelo base.

## Casos de uso

- Asistente de codigo en local: con 21 de 21 en la muestra de HumanEval y soporte de tool calling, el modelo puede integrarse en un IDE o en un pipeline de CI/CD que ejecute correccion y generacion de tests sobre una unica GPU de 12 GB.
- Agente autonomo de correccion de bugs: los bucles de agente con seleccion de herramienta y contexto de 128K permiten mantener el estado de un repositorio y encadenar lecturas, parches y verificaciones sin salir de la tarjeta.
- Analisis de documentos largos: con 32K de contexto en 12 GB y hasta 524K mediante `--kv-vram`, se puede resumir o extraer informacion de contratos, informes o transcripciones extensas en una RTX 3060.
- Procesamiento de capturas y diagramas: el encoder de vision permite describir interfaces, extraer texto de imagenes o responder preguntas sobre diagramas tecnicos, cargando el mmproj solo cuando se necesita.
- Experimentacion en investigacion de seguridad y alineacion: al ser una variante abliterated, sirve para estudiar el comportamiento de modelos sin capas de rechazo y comparar con el modelo base original.
- Prototipado de asistentes conversacionales multirronda: el rendimiento de 48 tokens por segundo en una RTX 3060 permite conversaciones fluidas con historial largo sin coste de API.
- Despliegue en estaciones de trabajo con GPU de gama media: el tamano de 10,94 GB encaja en RTX 3060 12 GB, RTX 4070 y RTX 5070, lo que facilita entornos de desarrollo sin acceso a clústeres.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre Xolotl, RTX 4090, el 28 de noviembre de 2026, comparando con el fichero XQT anterior (13,9 GB, Unbound v2) en la misma configuracion:

| Prueba | XQT anterior (13,9 GB) | Este fichero (10,9 GB) |
|---|---|---|
| MMLU, muestra de 100 preguntas (greedy, thinking off) | 78 % | 77 % |
| HumanEval, cada 8.o problema (21) | 20/21 | 21/21 |
| Eleccion de herramienta (10) / bucles de correccion de bugs (3) | 10/10, 3/3 | 10/10, 3/3 |
| MATH-24, muestreado (temp 1, thinking on), 3 semillas | 83,3 / 87,5 / 83,3 % | 91,7 / 91,7 / 83,3 % |
| Gauntlet v3-small, 6 tareas agenticas (greedy, 128K) | no ejecutado | 2 de 6 resueltas, puntuacion media 0,72 |

Fidelidad respecto al modelo original, medida sobre 18.710 posiciones de siguiente token generadas por el modelo en precision completa:

| Version | Tamano | Flips en las 1.338 posiciones sensibles |
|---|---|---|
| Original Unbound v3 (expertos NVFP4) | 22,9 GB | 0 |
| XQ estandar | 13,9 GB | 222 |
| Este fichero | 10,9 GB | 303 |
| Build plano de 10,4 GB de la misma receta, antes de la reparacion | 10,4 GB | 327 |

Rendimiento medido en RTX 3060 12 GB con el modelo completo en VRAM, `--kv-type k8v4`, prompt de 8K y 512 tokens generados:

| Contexto | VRAM usada | Prefill | Decodificacion |
|---|---:|---:|---:|
| 32K | 10,9 GB | 765 tok/s | 48,3 tok/s |
| 64K | 11,3 GB | 516 tok/s | 48,4 tok/s |

Rendimiento en RTX 4090 24 GB con todo el modelo y la cache K/V en VRAM (`--context 262144 --kv-type k8v4`, 16,3 GB usados), 256 tokens generados:

| Prompt | Prefill | Decodificacion |
|---|---:|---:|
| 8K | 2.361 tok/s | 132,2 tok/s |
| 32K | 2.937 tok/s | 124,6 tok/s |

## Requisitos de hardware

- VRAM estimada: 10,9 GB con contexto de 32K y 11,3 GB con 64K en la RTX 3060; 16,3 GB en la RTX 4090 con 262K de contexto y toda la cache K/V en VRAM. El encoder de vision anade aproximadamente 1 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 5070 para el modelo completo; RTX 4090 o A100/H100 para contexto muy largo con toda la cache en VRAM.
- Cabe en GPU de consumo: si, en cualquier tarjeta con al menos 12 GB de VRAM para el modelo completo y 32K de contexto. El fichero XQ estandar de 13,9 GB requiere 16 GB o mas.
- Opciones de despliegue: exclusivamente Xolotl (compilacion `xolotl-inkling` desde 28 de noviembre de 2026 o posterior). No funciona en llama.cpp, LM Studio, Ollama, vLLM ni TGI. Para esos motores existe la edicion estandar XQ.
- Contexto largo en 12 GB: el flag `--kv-vram 32768` mantiene 32K de cache K/V en la tarjeta y el resto en RAM del sistema, permitiendo `--context 524288` con 10,9-11,6 GB de VRAM. El flag opcional `--kv-sparse 2048` acelera la decodificacion en contextos largos leyendo solo las paginas K/V mas relevantes.
- Latencia y throughput: 48,3 tok/s de decodificacion en RTX 3060 12 GB y 124,6-132,2 tok/s en RTX 4090, segun las tablas de la model card. En la RTX 3060 conviene activar `XOLOTL_TQP_MMQ=1` (el wrapper `xol-inkling-3060` lo hace automaticamente) para mejorar el prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Motor |
|---|---|---|---|---|---|
| Inkling-2-Mini-XQT-Uncensored (este) | 26,07 B (MoE) | 32K en 12 GB, hasta 524K con `--kv-vram` | 10,94 GB | Apache 2.0 | Xolotl |
| Inkling-2-Mini-XQ-Uncensored (mismo autor) | 26,07 B (MoE) | 32K en 16 GB | 13,93 GB | Apache 2.0 | Xolotl y motores GGUF estandar |
| Inkling-2-Mini-Unbound (nokeepai) | 26,07 B (MoE) | no disponible | 22,9 GB (NVFP4) | Apache 2.0 | no disponible |
| Thinking Machines Inkling-2-Mini (original) | 26,07 B (MoE) | no disponible | no disponible | Apache 2.0 | no disponible |

La comparativa se limita a las variantes del mismo modelo base, ya que la informacion proporcionada no incluye datos de modelos de otros desarrolladores con los que contrastar parametros, contexto y rendimiento.

## Limitaciones y advertencias

- Solo funciona en Xolotl. llama.cpp, LM Studio, Ollama y otros motores GGUF rechazan cargar los tipos trellis TQP5/TQP6/TQP7; requiere Xolotl de 28 de noviembre de 2026 o posterior y recompilar con `tools/xolotl/fetch-llama.sh`.
- Solo soporta ingles. La model card declara unicamente `en` como idioma; el rendimiento en castellano no esta documentado.
- Es una edicion uncensored (Unbound v3) que elimina las negativas del modelo base. No es adecuada para aplicaciones orientadas al publico sin filtros adicionales, y su uso en produccion exige moderacion externa.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la cuantizacion agresiva de los expertos anade 303 flips sobre las 1.338 posiciones sensibles respecto al modelo original, lo que puede traducirse en errores adicionales en tareas de alta precision.
- La perdida de fidelidad es mayor que en la edicion XQ estandar (303 flips frente a 222) y que en el modelo original (0 flips); para aplicaciones sensibles conviene usar el fichero de 13,9 GB o el checkpoint completo.
- La decodificacion mas alla de 32K con atencion exacta esta limitada por el ancho de banda de la RAM del sistema; el modo `--kv-sparse 2048` es una opcion experimental que puede degradar la precision en contextos largos.
- Los benchmarks publicados usan muestras pequenas (100 preguntas de MMLU, 21 problemas de HumanEval, 24 de MATH), por lo que la varianza es alta y los resultados deben tomarse como orientativos.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo ni sobre el cumplimiento normativo derivado de su naturaleza uncensored.
- El repositorio tiene 910 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IndrasMirror/Inkling-2-Mini-XQT-Uncensored
- Edicion estandar XQ: https://huggingface.co/IndrasMirror/Inkling-2-Mini-XQ-Uncensored
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Edicion Unbound de nokeepai: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Repositorio del motor Xolotl: https://github.com/Indras-Mirror/Xolotl
- Documentacion de Inkling en Xolotl: https://github.com/Indras-Mirror/Xolotl/blob/main/docs/INKLING.md
- Receta de weight-space-programming de Concept Country: https://concept.country/research/weight-space-programming
- Paper referenciado en las etiquetas (arXiv 2406.11235): https://arxiv.org/abs/2406.11235
