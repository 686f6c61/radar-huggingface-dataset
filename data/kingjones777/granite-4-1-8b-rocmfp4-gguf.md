# kingjones777/Granite-4.1-8B-ROCmFP4-GGUF

## Resumen

Granite-4.1-8B-ROCmFP4-GGUF es una cuantizacion en formato GGUF de 4 bits del modelo ibm-granite/granite-4.1-8b, publicada por el usuario kingjones777. El objetivo del repositorio no es proponer un modelo nuevo, sino una build de inferencia optimizada especificamente para las GPU integradas AMD gfx1151 (Ryzen AI MAX+ 395, tambien conocido como Strix Halo), mediante el formato de cuantizacion ROCmFP4.

El modelo subyacente es un transformer denso de aproximadamente 8.790 millones de parametros, con pesos almacenados en unos 5,162 GB y una media de 4,69 bits por peso. Es relevante porque demuestra una mejora medible de velocidad (39,90 tok/s frente a 35,27 tok/s del Q4_K_M de referencia, cerca de un 13% mas rapido y un 3,5% mas pequeno) en hardware unified memory de consumo profesional.

Sin embargo, la build depende de un fork de llama.cpp denominado ROCmFPX que no esta en el repositorio oficial (el ftype 102, Q4_0_ROCMFP4_COHERENT, no existe en upstream), por lo que el stock de llama.cpp no puede cargarla. El autor no ha publicado evaluacion de perplejidad, pruebas de contexto largo ni de tool calling: la verificacion se limita a cuatro preguntas de hechos memorizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base: ibm-granite/granite-4.1-8b); sin estado SSM ni MoE |
| Parametros totales | 8.791.592.960 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ROCmFP4 en capas feed-forward y atencion (4,5 bits/peso, 4,48 GB); Q6_K en embedding de entrada y cabeza de salida (6,56 bits/peso, 0,67 GB); FP32 en norms y escalas; media de 4,69 bits por peso; ftype 102 (Q4_0_ROCMFP4_COHERENT) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (requiere build con tipos ROCmFP4, ftype 102); cuantizado desde GGUF BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 8.791.592.960 parametros. La build de cuantizacion no introduce cambios arquitectonicos: aplica ROCmFP4 al bloque principal (capas de feed-forward y atencion), mantiene Q6_K en los tensores sensibles (token_embd y cabeza de salida) y preserva en FP32 los norms y las escalas. ROCmFP4 es un formato de 4 bits disenado para GPU AMD con dos escalas por cada 32 pesos, lo que arroja 4,5 bits por peso en el cuerpo del modelo.

Segun la model card, la cuantizacion parte de un GGUF en BF16, es decir, de una fuente sin perdida y no de una recuantizacion de una build de menor precision. La auditoria manual del archivo final confirma los tipos por tensor (token_embd en Q6_K, norms en F32, grueso en Q4_0_ROCMFP4). El autor no detalla datos de entrenamiento (tokens, composicion del dataset ni si hubo RLHF o DPO), porque no entrena el modelo base, solo lo cuantiza.

## Capacidades

- Generacion de texto en ingles, en modo conversacional segun el pipeline declarado (text-generation).
- Razonamiento aritmetico y de conocimiento general: en las pruebas del autor responde correctamente 17×23 = 391, "capital of Japan" = Tokyo y "days in 2024" = 366.
- Inferencia local en GPU AMD integrada con memoria unificada.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Tool calling y function calling: no evaluado por el autor, no disponible.
- Agentes y razonamiento multi-paso: no evaluado por el autor, no disponible.
- Vision y audio: no disponibles (modelo solo de texto).
- Capacidades multilingues: limitadas al ingles segun los metadatos (language: en).

## Casos de uso

- Asistente local en portatiles con Ryzen AI MAX+ 395: el modelo corre en GPU integrada con unos 5,16 GB de memoria unified, lo que permite generar texto en un portatil sin GPU dedicada a 39,90 tok/s en decodificacion.
- Despliegue en equipos con recursos ajustados: la cuantizacion a 4,69 bits por peso reduce el peso a 5,162 GB, un 3,5% menos que el Q4_K_M (5,348 GB), lo que deja mas memoria disponible para KV cache y contexto.
- Prototipos de generacion de codigo en ingles: el modelo base Granite se usa para asistencia de codigo; esta build sirve para pruebas locales en gfx1151 sin depender de un servidor externo.
- Bancos de pruebas comparativos de cuantizacion: el rango de decodificacion medido ([39,87 - 39,93] tok/s frente a [35,22 - 35,28] del Q4_K_M) es un conjunto de datos reproducible para evaluar el impacto de ROCmFP4 en velocidad.
- Chat conversacional en ingles de un solo turno o pocos turnos: el pipeline tag conversational y el tag endpoints_compatible permiten integrarlo en una API compatible con OpenAI en local mediante llama.cpp.
- Validacion de tooling de llama.cpp para AMD: sirve como caso de prueba de ftype 102 (Q4_0_ROCMFP4_COHERENT) para proyectos que necesitan verificar la carga y la integridad de tensores ROCmFP4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo reporta mediciones de velocidad y cuatro comprobaciones de hechos.

| Metrica | Esta build (Q4_0_ROCMFP4_COHERENT) | Q4_K_M | Diferencia |
|---|---:|---:|---:|
| Tamano del archivo | 5,162 GB | 5,348 GB | -3,5% |
| Decodificacion mediana (tok/s) | 39,90 | 35,27 | +13,1% |
| Rango de decodificacion (tok/s) | 39,87 - 39,93 | 35,22 - 35,28 | rangos disjuntos |
| 17×23 | 391 (correcto) | no disponible | - |
| Capital de Japon | Tokyo (correcto) | no disponible | - |
| Dias de 2024 | 366 (correcto) | no disponible | - |

Hardware de las mediciones: Ryzen AI MAX+ 395 (gfx1151, 128 GB unified memory, ROCm 7.2.4), mediana de 3 o mas ejecuciones, warm-up descartado, equipo en reposo. No hay mediciones de perplejidad, de contexto largo ni de tool calling.

## Requisitos de hardware

- VRAM/unified memory: el archivo pesa 5,162 GB; la memoria necesaria para inferencia es ese tamano mas la KV cache y los buffers de llama.cpp (no publicados).
- GPU objetivo: AMD gfx1151, es decir Ryzen AI MAX+ 395 / Strix Halo. La model card no reporta pruebas en otras GPU ni en NVIDIA.
- GPU de consumo: el modelo esta disenado para memoria unificada en AMD; su ejecucion en GPU dedicadas de consumo (RTX 4090, etc.) no se ha verificado y ademas depende de que esas builds incluyan los tipos ROCmFP4.
- Software: obligatorio un fork de llama.cpp con soporte para ROCmFP4, concretamente charlie12345/ROCmFPX; la version stock de llama.cpp no carga el ftype 102. No se menciona soporte en vLLM, TGI ni Ollama.
- Altas prestaciones (A100, H100): no disponible; no hay evaluacion publicada.
- Latencia y throughput: 39,90 tok/s de decodificacion (mediana) en Ryzen AI MAX+ 395 con ROCm 7.2.4; no se reporta latencia de prefill.
- Despliegue: llama.cpp (fork ROCmFPX); el autor advierte de que los comandos autogenerados por Hugging Face no son validos para esta build.

## Comparativa con modelos similares

| Build | Tamano | BPW/quantizacion | Decodificacion en gfx1151 | Licencia | Compatibilidad |
|---|---:|---|---|---:|---|
| Q4_0_ROCMFP4_COHERENT (esta build) | 5,162 GB | 4,69; ROCmFP4 + Q6_K | 39,90 tok/s | apache-2.0 | solo fork ROCmFPX |
| Q4_K_M | 5,348 GB | 4 bits (aprox. 4,8 BPW) | 35,27 tok/s | apache-2.0 | llama.cpp upstream |
| Modelo base ibm-granite/granite-4.1-8b | no disponible (pesos BF16) | BF16 | no disponible | apache-2.0 | llama.cpp, vLLM y otros |

No se han encontrado en la informacion proporcionada otras cuantizaciones ROCmFP4 del mismo modelo base para comparar; el unico punto de comparacion directo es el Q4_K_M.

## Limitaciones y advertencias

- Requiere un fork no oficial de llama.cpp (charlie12345/ROCmFPX): la version stock de llama.cpp no puede cargar el ftype 102 (Q4_0_ROCMFP4_COHERENT).
- Los comandos "Use this model" autogenerados por Hugging Face son incorrectos para este repositorio.
- La etiqueta de precision del Hub puede ser inexacta porque Hugging Face no reconoce los tipos ROCmFP4; los datos fiables son los cabeceros del archivo.
- No hay evaluacion de perplejidad ni comparacion de calidad A/B frente al Q4_K_M o al modelo en BF16; las pruebas de hechos memorizados son necesarias pero no suficientes para descartar degradacion.
- No se ha probado contexto largo: la longitud de contexto soportada no esta documentada.
- No se ha evaluado tool calling ni razonamiento de varios pasos: no se recomienda asumir estas capacidades en produccion sin pruebas propias.
- Idioma: solo ingles; el comportamiento en castellano no esta verificado.
- Riesgo de alucinacion inherente a modelos de 8B, no medido de forma especifica para esta cuantizacion.
- Sesgos: no se publica informacion sobre sesgos en la model card.
- Licencia: Apache 2.0 heredada del modelo base; el credito del modelo corresponde a sus autores (IBM / ibm-granite).
- Produccion: al ser una build comunitaria con 130 descargas y 0 likes, no hay garantia de mantenimiento ni de convalidacion externa de la integridad de los pesos.
- Uso limitado al hardware y al software indicados: no hay evidencia de que la build funcione en GPU NVIDIA, vLLM, TGI u Ollama.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Granite-4.1-8B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-8b
- Fork de llama.cpp con tipos ROCmFP4: https://github.com/charlie12345/ROCmFPX
- Paper, blog, demo: no disponible en la informacion proporcionada.
