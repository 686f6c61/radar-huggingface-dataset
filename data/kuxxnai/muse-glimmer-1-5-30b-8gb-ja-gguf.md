# kuxxnai/Muse-Glimmer-1.5-30B-8GB-JA-GGUF

## Resumen

Muse-Glimmer-1.5-30B-8GB-JA-GGUF es una suite de cuantizaciones GGUF del modelo denso Muse-Glimmer-1.5-30B (desarrollado por meta-models, licencia Apache-2.0), publicada por el usuario kuxxnai y orientada a ejecutar un modelo de 30B de parametros en GPU de consumo con 8 GB de VRAM. El modelo base es un transformer denso de 30B en BF16 (55,73 GB) especializado en japones e ingles, con ventana de contexto de 16K y soporte de tool calling estructurado mediante etiquetas `atem:function_calls`.

El paquete comprime el modelo hasta 7,31-8,21 GiB (2,25-2,53 bpw efectivos) mediante cuantizacion con imatrix fusionada (bartowski + corpus japones y de herramientas), offload hibrido de capas CPU/GPU y una tecnica propia de escalado post-cuantizacion de bloques ("SBSB-v2") que reduce la divergencia KL frente a la referencia Q8_0 sin anadir bytes. Incluye decodificacion especulativa por n-gramas sin VRAM adicional, que alcanza 36-45 tok/s en tareas de herramientas y resumen sobre una RTX 4060 Laptop de 8 GB.

Su relevancia actual radica en que demuestra que un modelo de 30B puede ejecutarse integramente en GPU con 8 GB de VRAM manteniendo calidad aceptable para comprension lectora, extraccion de contexto largo (13,7K tokens) y llamadas a herramientas, con metricas de KLD y evaluaciones de 24 tareas publicadas y reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Muse-Glimmer-1.5-30B) |
| Parametros totales | 30B (modelo base; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 16K tokens (configuracion de referencia de la suite) |
| Tipos de cuantizacion | GGUF con imatrix fusionada (Q4KJA y variantes SBSB-v2; 2,25-2,53 bpw efectivos) |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30B parametros en BF16 (55,73 GB), sin datos publicados en la informacion disponible sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO. La suite GGUF no reentrena el modelo: aplica cuantizacion con una imatrix fusionada de 867 chunks (667 de bartowski mas 200 de corpus japones y de herramientas, fichero de 26,8 MB) y produce variantes con offload hibrido de capas entre CPU y GPU.

La innovacion tecnica destacada es SBSB-v2 (Super-Block Scale Baking), un escalado de bloques aplicado tras la cuantizacion que no anade bytes ni penaliza velocidad: en la variante D-FULLGPU-JA reduce la KLD media frente a la referencia Q8_0 un 23,6% (de 0,4003 a 0,3059, IC 95% [-0,1156, -0,0738]) manteniendo las 52 capas en GPU. Se anade decodificacion especulativa por n-gramas (match=4) con coste cero de VRAM, y el modelo expone modo de razonamiento interno con etiquetas think, controlable mediante `reasoning_effort`.

## Capacidades

- Generacion de texto conversacional en japones e ingles.
- Razonamiento interno con etiquetas think y parametro `reasoning_effort` (recomendado "low" para evitar cortes por `finish=length`).
- Tool calling / function calling estructurado mediante etiquetas `atem:function_calls`; la variante C-Q4KJA logra 24/24 coincidencias en la evaluacion de 24 tareas.
- Comprension lectora y extraccion en contexto largo (hasta 13,7K tokens dentro de la ventana de 16K).
- Generacion de codigo (26,82 tok/s con especulacion n-gram en la variante D-FULLGPU-JA).
- Resumen de documentos (36,59 tok/s con especulacion n-gram).
- Decodificacion especulativa autocontenida por n-gramas sin VRAM adicional.
- No se documentan capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Asistente de escritorio local en japones e ingles: con 7,31 GiB en GPU (`off0`) y 16K de contexto, el modelo cabe en una RTX 4060 Laptop de 8 GB y responde a 20,69 tok/s en decodificacion simple, adecuado para chat multi-turno sin conexion.
- Automatizacion de tool calling en agentes: la variante C-Q4KJA obtiene 24/24 en la evaluacion de 24 tareas con cero respuestas vacias, por lo que es la opcion por defecto cuando el pipeline depende de llamadas a funciones estructuradas.
- Extraccion de informacion de documentos largos: la ventana de 16K permite procesar contratos o informes de hasta 13,7K tokens en una sola pasada, con la salvedad de que la verificacion de hechos requiere herramientas de busqueda.
- Generacion de codigo asistida en local: 26,82 tok/s con especulacion n-gram en la variante full-GPU, util para autocompletado y refactorizacion en entornos sin GPU de datacenter.
- Resumen y destilacion de notas: 36,59 tok/s con n-gram en tareas de resumen, adecuado para procesar colas de documentos en un portatil.
- Servidor de inferencia ligero con `llama-server`: las variantes son compatibles con endpoints y permiten despliegue local con `max_tokens` de 1024-2048 y `reasoning_effort: "low"` para evitar truncamientos.
- Evaluacion comparativa de cuantizaciones: el repositorio de investigacion incluye recetas, codigo SBSB-v2, harness y registros crudos de las 24 tareas, util para reproducir estudios de KLD y throughput.

## Benchmarks y rendimiento

Referencia: Q8_0 de unsloth (29,61 GB, PPL base 2,039865), evaluado sobre un conjunto congelado de 32 x 512 tokens (16.384 tokens) separado por documentos.

| Variante | Tamano (bpw ef.) | Offload (16K, KV q8_0) | Decodificacion simple | Cold 1st-run + ngram (match=4) | VRAM libre minima | PPL / KLD medio / Top-1 vs Q8_0 | 24 tareas (raw) |
|---|---|---|---|---|---|---|---|
| Referencia Q8_0 | 29,61 GB (8,50) | Solo referencia | — | — | — | 2,0399 / 0,0000 / 100,00% | — |
| D-FULLGPU-JA-SBSBv2-both | 7,85 GB / 7,31 GiB (2,25) | off0 (52/52 GPU) | 20,69 bench / 19,97 srv (~78W) | Tool 45,08 / Sum 36,59 / Code 26,82 | 425 MiB (409 con ngram) | 2,5566 / 0,3059 (-23,6%) / 83,53% | 23/24 |
| C-Q4KJA | 8,82 GB / 8,21 GiB (2,53) | off4 (48/52 GPU) | 12,53 srv / 12,62 bench (45W) | Tool 21,60 / Sum 17,83 (45W) | 317 MiB (309 con ngram) | 2,5434 / 0,3107 / 83,51% | 24/24 |
| C-Q4KJA-SBSBv2-both | 8,82 GB / 8,21 GiB (2,53) | off4 (48/52 GPU) | 12,59 srv (45W) | — | 317 MiB | 2,462 / 0,2615 (-15,8%) / 84,83% | 23/24 raw (24/24 con harness) |

Notas de medicion: la variante D-FULLGPU-JA-SBSBv2 reduce la KLD un 23,6% frente a D-FULLGPU-JA previo a la aplicacion de SBSB (0,400291 a 0,305894, delta -0,094400, IC 95% [-0,115583, -0,073823]). Subir el limite de potencia de 45W a ~78W aporta +28,4% de throughput (16,11 a 20,69 tok/s). Entorno de prueba: RTX 4060 Laptop 8GB, Core i9-13900HX, 31 GiB DDR5-4800, llama.cpp b13559.

## Requisitos de hardware

- VRAM para inferencia: 7,31 GiB (variante D-FULLGPU-JA, off0) a 8,21 GiB (variante C-Q4KJA, off4), con KV cache en q8_0 para 16K de contexto; VRAM libre minima medida de 317-425 MiB.
- GPU recomendadas: RTX 4060 Laptop 8GB es el entorno validado; por tamano, cabe en cualquier GPU consumer de 8 GB o mas (RTX 3060/4060/4070, RTX 4060 Ti 16GB) y en GPUs de datacenter (A100, H100) con margen amplio.
- Cabe en GPU consumer de 8 GB con offload hibrido; la variante full-GPU requiere ~7,31 GiB, por lo que en tarjetas de 8 GB con escritorio grafico conviene mover la composicion a la iGPU.
- Opciones de despliegue: llama.cpp (b13559 o superior), `llama-server` con endpoints compatibles, y cuantizacion GGUF reutilizable en entornos basados en llama.cpp; no se documenta soporte de vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: 20,69 tok/s en decodificacion simple a ~78W; 12,53-12,62 tok/s en la variante hibrida a 45W; 36,59-45,08 tok/s con especulacion n-gram en resumen y herramientas; 18,9-29,7 s por tarea en la evaluacion de 24 tareas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-8GB-JA-GGUF (esta ficha) | 30B denso | 16K | KLD 0,3059 vs Q8_0; 23-24/24 en 24 tareas; 20,69 tok/s en 8 GB | Apache-2.0 | GGUF en Hugging Face |
| Muse-Glimmer-1.5-30B Q8_0 (unsloth) | 30B denso | 16K | Referencia de fidelidad (PPL 2,0399) | Apache-2.0 | GGUF de 29,61 GB |
| Muse-Glimmer-1.5-30B BF16 | 30B denso | 16K | Sin cuantizar (55,73 GB) | Apache-2.0 | Pesos originales |
| Otras cuantizaciones de 30B en 8 GB | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- No son reemplazos sin perdida de BF16 ni de pesos INT4 QAT oficiales: el recall de trivia de cola larga sin asistencia se degrada.
- Riesgo de alucinacion en datos facticos (nombres propios, numeros de modelo); la model card exige verificacion con herramientas de busqueda.
- El modo de razonamiento interno puede provocar cortes con `finish=length`; es necesario fijar `max_tokens >= 1024` (recomendado 1024-2048) y `reasoning_effort: "low"`.
- La variante C-Q4KJA-SBSBv2-both queda retenida para promocion por un bucle detectado en la evaluacion raw (23/24, aunque 24/24 con harness).
- Idiomas limitados a japones e ingles; no se documenta cobertura de otros idiomas.
- La cuantizacion a 2,25-2,53 bpw efectivos implica perdida de fidelidad medible (KLD 0,3059-0,3107 frente a Q8_0).
- Las mediciones de throughput dependen del perfil de potencia (45W vs ~78W) y de si la especulacion n-gram es cold o warm; no mezclar condiciones.
- El recuento de parametros de 30B procede del nombre del modelo y no esta verificado.
- Licencia Apache-2.0 permite uso comercial, pero las condiciones del modelo base deben verificarse en su repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/kuxxnai/Muse-Glimmer-1.5-30B-8GB-JA-GGUF
- Repositorio de investigacion (recetas, codigo SBSB-v2, harness, evaluacion de 24 tareas y logs): https://github.com/KURENAI-beat/Muse-Glimmer-1.5-30B-8GB-Research
- Modelo base: meta-models/Muse-Glimmer-1.5-30B (referenciado en la model card; no se proporciona URL directa)
- Referencia Q8_0 de unsloth: no disponible como URL en la informacion proporcionada
