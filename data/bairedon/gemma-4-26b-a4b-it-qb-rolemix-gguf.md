# BaireDon/gemma-4-26B-A4B-it-QB-RoleMix-GGUF

## Resumen

Gemma 4 26B-A4B-it es un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) desarrollado por Google, con 25.233 millones de parametros totales y aproximadamente 4.000 millones de parametros activos por token (de ahi el sufijo A4B). Este repositorio concreto, publicado por el usuario BaireDon, no contiene el modelo original sino una cuantizacion GGUF de precision mixta generada con su propio motor de cuantizacion denominado QuantBase, bajo la receta QB-RoleMix. El resultado ocupa 16,26 GB —practicamente lo mismo que un Q4 uniforme— pero conserva una fidelidad respecto al modelo original mucho mayor, con una divergencia KL de 0,0420 frente a 0,1782 del Q4 uniforme.

La innovacion principal de esta ficha es la estrategia de asignacion de bits por rol de tensor: en lugar de cuantizar todos los pesos por igual, se sube a Q8_0 la ruta compartida (atencion y MLP denso, aproximadamente el 7% de los pesos pero atravesada por todos los tokens) y se baja a Q4_0 las proyecciones down de los expertos (que suponen cerca del 93% de los pesos pero solo se activan parcialmente por token). De este modo se mantiene el tamano de un Q4 a la vez que se reduce drasticamente el error acumulado.

El modelo base es multimodal en origen, pero esta distribucion GGUF es solo de texto: no incluye proyector de vision (`mmproj`). Los idiomas declarados son ingles y coreano. La licencia es Apache 2.0, heredada del modelo base de Google, y el formato esta pensado para ejecutarse con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), 128 expertos, 8 activos por token |
| Parametros totales | 25.233.142.046 (25,23 B) |
| Parametros activos | Aproximadamente 4 B por token (sufijo A4B) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de uso emplea `-c 8192`) |
| Tipos de cuantizacion | GGUF de precision mixta: Q8_0 (atencion y MLP denso), Q4_K / Q5_K (gate/up de expertos), Q4_0 (down de expertos) |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | Apache 2.0 (Gemma 4 license) |
| Formato de pesos | GGUF (un unico archivo: `gemma-4-26B-A4B-it-QB-RoleMix-Q4.gguf`, 16,26 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer con capas de mezcla de expertos: 128 expertos en total, de los cuales cada token activa 8. Alrededor del 93% de los pesos reside en los expertos y solo un 7% en la ruta compartida (mecanismo de atencion y MLP denso). Los detalles de entrenamiento del modelo original (numero de tokens, composicion del corpus, si hubo RLHF o DPO) no estan disponibles en la informacion proporcionada.

La aportacion tecnica de esta distribucion no esta en el entrenamiento sino en la cuantizacion. QB-RoleMix asigna tipos de cuantizacion GGUF estandar por rol de tensor: la atencion y el MLP denso pasan a Q8_0; las proyecciones gate/up de los expertos de las capas 0 a 27 se mantienen en Q4_K y las dos ultimas capas suben a Q5_K; las proyecciones down de los expertos bajan a Q4_0. La razon de este ultimo paso es tecnica: esas matrices tienen filas de 704 valores, que no es multiplo de 256, por lo que no admiten K-quants; el Q4 uniforme las almacena como Q5_0 y esta receta las baja un escalon a Q4_0 para financiar la subida a 8 bits de la ruta compartida sin aumentar el tamano total. La receta se selecciono midiendo cada candidata contra el modelo original mediante divergencia KL de logits y acuerdo top-k dentro de QuantBase, y se empaqueto directamente a GGUF.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y coreano.
- Razonamiento y respuesta a instrucciones, con soporte de modo instruct (`-it`).
- Capacidad de seguir instrucciones verificables, medida con IFEval en la model card.
- Eficiencia de inferencia propia de un MoE: solo se activan 8 de 128 expertos por token, lo que reduce el coste de computo frente a un modelo denso de 25 B.
- Capacidades multimodales del modelo base no incluidas en esta distribucion: no hay vision, al no incorporar proyector `mmproj`.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: al ocupar 16,26 GB, el archivo cabe en GPUs con 24 GB de VRAM (RTX 3090, RTX 4090) y permite ejecutar un MoE de 25 B con calidad cercana al original sin infraestructura de servidor.
- Servicio de chat en ingles o coreano: la ventana de contexto configurable (el ejemplo usa 8192 tokens) y el formato conversacional lo hacen apto para atencion al cliente o asistentes multi-turno en esos dos idiomas.
- Sustitucion de un Q4 uniforme en produccion sin cambiar el presupuesto de memoria: al mantener el mismo tamano pero con perplexity un 1,7% superior al original frente al 13,4% del Q4 uniforme, es una actualizacion directa para pipelines existentes con llama.cpp.
- Tareas de seguimiento estricto de instrucciones: los resultados de IFEval (44 de 50 prompts estrictos superados, frente a 42 del original y 41 del Q4 uniforme) lo hacen adecuado para generacion con formato controlado, extraccion estructurada o plantillas.
- Prototipado e investigacion sobre cuantizacion: sirve como referencia practica de cuantizacion por rol y como punto de comparacion frente a recetas uniformes en experimentos de fidelidad de logits.
- Inferencia en CPU o entornos con poca VRAM: el formato GGUF y el soporte de llama.cpp permiten descargar capas a RAM (`-ngl`) y ejecutar el modelo en equipos sin GPU dedicada, a costa de menor throughput.

## Benchmarks y rendimiento

Datos publicados en la model card, comparando el original en BF16, un Q4 uniforme y QB-RoleMix sobre los mismos textos:

| Metrica | Original (BF16) | Q4 uniforme | QB-RoleMix |
|---|---:|---:|---:|
| Tamano GGUF | 50,51 GB | 16,28 GB | 16,26 GB |
| KLD de logits vs original (menor es mejor) | 0 | 0,1782 | 0,0420 |
| Acuerdo top-1 de token | 100% | 85,3% | 93,1% |
| Acuerdo top-10 | 100% | 77,8% | 89,7% |
| Cambio de perplexity | — | +13,4% | +1,7% |
| IFEval-50 prompts superados (estricto) | 42 / 50 | 41 / 50 | 44 / 50 |
| IFEval-50 instrucciones superadas (estricto) | 67 / 76 | 66 / 76 | 69 / 76 |
| Prompts que el original superaba y se siguen superando | — | 39 / 42 | 42 / 42 |

El autor advierte que, con solo 50 prompts, una diferencia de uno o dos aciertos esta dentro del ruido; la senal mas clara es que QB-RoleMix conserva los 42 prompts que superaba el original, mientras que el Q4 uniforme pierde tres. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 16,3 GB solo para los pesos; con contexto de 8192 tokens y cache KV hay que prever margen adicional, por lo que se recomienda al menos 20-24 GB de VRAM para carga completa en GPU.
- GPU recomendadas: RTX 3090 o RTX 4090 (24 GB) para carga completa; A100, H100 o L40S para despliegue de mayor throughput y contexto.
- GPU de consumo: cabe en RTX 3090, RTX 4090 y, con margen ajustado, en modelos de 24 GB; en GPUs de 16 GB o menos habria que descargar capas a RAM.
- Opciones de despliegue: llama.cpp (`llama-server` o `llama-cli`) con una build que soporte Gemma 4; tambien es compatible con endpoints de Hugging Face segun los tags del repositorio.
- Comando de referencia de la model card: `llama-server -m gemma-4-26B-A4B-it-QB-RoleMix-Q4.gguf -c 8192 -ngl 99`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma 4 26B-A4B-it QB-RoleMix (este) | 25,23 B totales, ~4 B activos | No disponible | 16,26 GB | Apache 2.0 | KLD 0,0420, perplexity +1,7% |
| Gemma 4 26B-A4B-it Q4 uniforme | 25,23 B totales, ~4 B activos | No disponible | 16,28 GB | Apache 2.0 | KLD 0,1782, perplexity +13,4% |
| Gemma 4 26B-A4B-it original (BF16) | 25,23 B totales, ~4 B activos | No disponible | 50,51 GB | Apache 2.0 | Referencia de calidad, mayor coste de memoria |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo texto: esta distribucion no incluye proyector de vision, por lo que no puede procesar imagenes aunque el modelo base sea multimodal.
- Idiomas limitados a ingles y coreano; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion; la model card no documenta evaluaciones de veracidad.
- Sesgos conocidos del modelo base no documentados en la informacion proporcionada.
- Requiere una build de llama.cpp que soporte Gemma 4; versiones anteriores no cargaran el archivo.
- La cuantizacion introduce una desviacion medible respecto al original (KLD 0,0420, perplexity +1,7%); para tareas de altisima sensibilidad conviene validar contra el modelo completo.
- El repositorio tiene muy poca traccion (237 descargas, 0 likes) y una unica revision, sin validacion independiente de los resultados declarados por el autor.
- Licencia Apache 2.0 heredada, pero conviene revisar la Gemma 4 license enlazada por Google para confirmar terminos de uso comercial y atribucion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BaireDon/gemma-4-26B-A4B-it-QB-RoleMix-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
