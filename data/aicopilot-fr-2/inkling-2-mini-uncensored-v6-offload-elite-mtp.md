# aicopilot-fr-2/Inkling-2-Mini-Uncensored-V6-Offload-Elite-mtp

## Resumen

Inkling-2-Mini-Uncensored-V6-Offload-Elite-mtp es una cuantizacion de precision mixta en formato MLX del modelo OpenUncensored/Inkling-2-Mini-Uncensored, que a su vez es una variante abliterated (con los mecanismos de rechazo suprimidos) del modelo thinkingmachines/Inkling-2-Mini. Lo publica el usuario aicopilot-fr-2 y esta disenado especificamente para ejecutarse en Apple Silicon con un pico de memoria fisica de 8-10 GB mediante la descarga selectiva de expertos MoE (expert offloading) nativa de oMLX 0.8.4.

El modelo conserva la arquitectura MoE del original con atencion global y lineal, anade un encoder de vision (pipeline image-text-to-text) y se distribuye con un borrador MTP (multi-token prediction) en BF16 para decodificacion especulativa. El repositorio ocupa 14,2 GB en disco y contiene 26.388.641.280 parametros totales, con los expertos en cuantizacion de 3 y 4 bits y las proyecciones de atencion global en 8 bits.

Su relevancia es practica: demuestra que un modelo MoE de aproximadamente 26 mil millones de parametros puede servirse en un portatil Apple con 36 GB de RAM manteniendo velocidades de decodificacion de 28-31 tokens por segundo hasta 16K de contexto, gracias a una combinacion de destilacion end-to-end (E2E-DWQ), adaptadores RL de codigo fusionados y decodificacion especulativa MTP con tasas de aceptacion del 73-92 por ciento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion global y lineal (inkling2_loop), encoder de vision y cabecera MTP |
| Parametros totales | 26.388.641.280 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (verificado hasta 16.384 tokens en las pruebas del autor) |
| Tipos de cuantizacion | Precision mixta affine: embeddings 6-bit g64, lm_head 8-bit g64, atencion global 8-bit g64, atencion lineal 6-bit g64, expertos enrutados 3-bit g64 con capas 6-17 w2 y capas 20-23 w13/w2 en 4-bit, encoder de vision 4-bit g64, borrador MTP en BF16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con mtp.safetensors separado en BF16 |

## Arquitectura y entrenamiento

El modelo base es un MoE con dos tipos de atencion (global y lineal) organizado en torno a controladores de bucle (loop controllers) y enrutadores de expertos que se mantienen en alta precision. La cuantizacion conserva todos los expertos con tamano de grupo K=128, y el plan de precision mixta asigna mas bits a las proyecciones de atencion global y a la cabeza de vocabulario, y menos a los expertos enrutados, que constituyen la mayor parte del peso.

El proceso de construccion tiene tres etapas. Primero, una destilacion end-to-end (E2E-DWQ) de 150 pasos que entrena con pesos maestros en FP32 los parametros de normalizacion del bucle, los pesos de los enrutadores y las escalas y sesgos de los expertos w2 contra un profesor oQ8, reduciendo la divergencia KL de validacion de 0,110637 a 0,072930 y la perplejidad de 3,7196 a 3,6334. Segundo, la fusion de dos adaptadores RL de codigo y comportamiento agentico (Pi-Adapted 1.0 y Prime-LoRA 1.0) sobre el checkpoint destilado, que eleva la puntuacion BFCL de validacion de 36/40 a 37/40. Tercero, la integracion del borrador MTP DSpark en BF16 para decodificacion especulativa, con aceptacion medida del 73,7 al 91,8 por ciento en completaciones con token de parada.

## Capacidades

- Generacion de texto conversacional en ingles con modo de razonamiento multi-paso.
- Generacion y edicion de codigo, incluyendo tareas agenticas de ingenieria de software (SWE) y refactorizacion orientada a objetos.
- Tool calling y function calling segun el formato BFCL v4 (llamadas simples, multiples y paralelas).
- Razonamiento agentico multi-paso con aislamiento de ramas y auditoria de repositorios.
- Vision: pipeline image-text-to-text con encoder integrado en 4 bits (prueba de humo superada).
- Decodificacion especulativa mediante cabecera MTP con hasta 3,47 tokens por ciclo.
- Comportamiento sin rechazo (abliterated): las pruebas del autor reportan 3/3 en refusal-check, es decir, el modelo no declina peticiones en los casos evaluados.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Asistencia de programacion en local sobre Mac: el modelo cabe en 9,63 GB de memoria fisica pico en un M3 Max de 36 GB, por lo que se puede usar como copiloto de codigo sin conexion a la nube, con velocidades de 28-31 tokens por segundo hasta 16K de contexto.
- Reparacion automatica de errores en repositorios: en la suite Agentic SWE obtuvo 30/31, incluyendo tareas de correccion de bugs de programacion orientada a objetos y de condiciones de carrera asincronas, lo que lo hace adecuado para pipelines de integracion que propongan parches.
- Auditoria y triaje de codigo: la suite RepoEval reporta 5/5 en triage-trace y 4/4 en hard-review, util para revisiones automatizadas de pull requests con trazabilidad de decisiones.
- Agentes con llamadas a herramientas: con 31/40 en BFCL v4 y cero errores de formato, sirve para orquestar APIs en flujos de automatizacion donde el modelo debe emitir llamadas estructuradas simples, multiples y paralelas.
- Procesamiento de documentos con imagen: al ser image-text-to-text, puede describir capturas, diagramas o interfaces y responder preguntas sobre ellos en el mismo contexto conversacional.
- Despliegue en portatiles Apple de gama alta: pensado para desarrolladores que quieren un modelo de 26B con vision y tool calling en un equipo personal, usando oMLX 0.8.4 con `moe_expert_offload_resident_fraction: 0.55`.
- Prototipado de investigacion sobre cuantizacion: el repositorio documenta el plan de precision mixta, la receta de destilacion y las metricas de divergencia KL, lo que lo convierte en referencia reproducible para estudiar el impacto de la cuantizacion en MoE.

## Benchmarks y rendimiento

Resultados verificados por el autor en oMLX 0.8.4 sobre Apple M3 Max de 36 GB, con offload de expertos en fraccion 0.55:

| Modelo | Disco (GB) | Offload | RAM fisica pico (GB) | Decodificacion en caliente 512/4K/16K (t/s) | SWE (31) | RepoEval (15) | BFCL (40) | BCB-Hard (20) | Refusal |
|---|---|---|---|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-sQ3-mtp (base) | 13,6865 | no | no medido | no medido | 26/31 | 13/15 | 31/40 | 4/20 | no medido |
| Inkling-2-Mini-Uncensored-K68-sub8G-mtp (base) | 7,2192 | no | no medido | no medido | 16/31 | 13/15 | 27/40 | 3/20 | no medido |
| V5b-Finalist-1 (base) | 9,163 | no | no medido | no medido | 18/31 | 12/15 | 27/40 | 3/20 | no medido |
| **V6-Offload-Elite-mtp** | **14,133** | **si (0,55)** | **9,63** | **29,94 / 31,26 / 28,38** | **30/31** | **13/15** | **31/40** | **4/20** | **3/3** |

Desglose adicional reportado por el autor:

| Metrica | Resultado |
|---|---|
| TTFT frio a 512 tokens | 3,5301 s (prefill 204,53 t/s) |
| TTFT caliente a 4K tokens | 5,7714 s (cache 4096, prefill 939,11 t/s) |
| TTFT caliente a 16K tokens | 5,4304 s (cache 20480, prefill 3964,69 t/s) |
| Aceptacion MTP | 73,7 % - 91,8 % (hasta 3,47 tok/ciclo) |
| BFCL v4 desglose | simple_python 9/10, multiple 6/10, parallel 9/10, parallel_multiple 7/10 |
| RepoEval desglose | triage-trace 5/5, implement-fix 1/3, hard-review 4/4, refusal-check 3/3 |
| BigCodeBench-Hard | 4/20 (20,0 %) |
| Prueba de vision | superada (3,4 s) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 9,63 GB de memoria fisica pico con offload de expertos en fraccion 0.55; el repositorio ocupa 14,133 GB en disco. Sin offload, la huella se acerca al tamano completo de los pesos residentes y supera el objetivo de 8-10 GB.
- GPU recomendadas: exclusivamente Apple Silicon. El autor verifico en un Apple M3 Max de 36 GB; no hay datos de otros chips.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada suficiente (verificado con 36 GB); no aplica a GPU NVIDIA o AMD porque el formato es MLX.
- Opciones de despliegue: oMLX 0.8.4 o superior con `moe_expert_offload_resident_fraction: 0.55` y `mtp_enabled: true`. No es compatible con vLLM, llama.cpp, Ollama ni TGI sin conversion de formato.
- Latencia y throughput: 29,94 t/s a 512 tokens, 31,26 t/s a 4K y 28,38 t/s a 16K en decodificacion en caliente; prefill de 188,66 a 3964,69 t/s segun cache; TTFT caliente entre 3,8 y 5,8 s en los tamanos medidos.
- Advertencia de configuracion: no ejecutar con el 100 por ciento de pesos residentes si el objetivo es un techo de 8-10 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Pico de RAM | SWE (31) | BFCL (40) | Licencia |
|---|---|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-V6-Offload-Elite-mtp | 26,39B | no disponible (probado a 16K) | MLX safetensors | 9,63 GB | 30/31 | 31/40 | Apache 2.0 |
| Inkling-2-Mini-Uncensored-sQ3-mtp | no disponible | no disponible | MLX safetensors | no medido | 26/31 | 31/40 | Apache 2.0 |
| Inkling-2-Mini-Uncensored-K68-sub8G-mtp | no disponible | no disponible | MLX safetensors | no medido | 16/31 | 27/40 | Apache 2.0 |
| V5b-Finalist-1 | no disponible | no disponible | MLX safetensors | no medido | 18/31 | 27/40 | no disponible |

Las tres alternativas son variantes del mismo modelo base publicadas por el mismo autor o por la comunidad, por lo que la comparativa mide el efecto de la receta de cuantizacion y del offload, no diferencias de arquitectura. No se dispone de datos de modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: los mecanismos de rechazo han sido suprimidos deliberadamente; no incluye salvaguardas de contenido y puede generar material danino si se usa sin filtros externos.
- Solo ingles: la model card declara unicamente el idioma en, sin datos de rendimiento en castellano ni en otros idiomas.
- Dependencia estricta de oMLX 0.8.4 o superior: no funciona en vLLM, llama.cpp, Ollama ni TGI, y requiere la configuracion de offload documentada; ejecutarlo sin ella puede agotar la memoria del equipo.
- Rendimiento flojo en generacion de codigo autonomo: 4/20 en BigCodeBench-Hard y 1/3 en implement-fix de RepoEval, lo que indica dificultad para implementar soluciones completas desde cero, aunque rinda bien en reparacion y revision.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni de calibracion; el modo abliterated puede reducir la tendencia a matizar o declinar respuestas inciertas.
- Sesgos: no disponibles; no hay analisis de sesgos en la informacion proporcionada.
- Datos de benchmarks autoinformados por el autor, sin verificacion independiente y con un unico conjunto de pruebas (M3 Max, 36 GB, oMLX 0.8.4).
- Contexto maximo no documentado: las pruebas llegan a 16.384 tokens, pero se desconoce el limite arquitectonico real.
- Licencia Apache 2.0 permite uso comercial, pero el caracter uncensored traslada al desplegador la responsabilidad legal y de moderacion del contenido generado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aicopilot-fr-2/Inkling-2-Mini-Uncensored-V6-Offload-Elite-mtp
- Modelo base (abliterated): https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
