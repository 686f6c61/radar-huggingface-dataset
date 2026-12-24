# flintStoneflintStone/lean-compass-oss-v1

## Resumen

Lean-Compass-OSS-v1 es un ajuste fino (LoRA) del modelo Qwen/Qwen3.5-2B desarrollado por el usuario de Hugging Face flintStoneflintStone. Su proposito no es demostrar teoremas en Lean 4, sino actuar como asesor auxiliar de estrategia de demostracion y enrutamiento de esfuerzo computacional para el asistente de demostracion Lean. Genera salidas JSON estructuradas que predicen la dificultad de un teorema, el esfuerzo recomendado para resolverlo, las tacticas y premisas que probablemente se necesiten, y un esquema de demostracion de 1 a 5 pasos.

El modelo se ha entrenado exclusivamente sobre 6.353 ejemplos de demostraciones Lean 4 verificadas por kernel en repositorios con licencia MIT y Apache-2.0, y se distribuye en cuantizaciones GGUF (Q4_K_M de 1,22 GiB y Q8_0 de 1,92 GiB) y como adaptador LoRA BF16 de 120 MiB. Su relevancia practica radica en que se ejecuta localmente con una latencia mediana de 266–379 ms en una GPU RTX, lo que permite integrarlo como componente de bajo coste en combinacion con modelos demostradores mucho mayores o con modelos frontera en la nube. El modelo es apache-2.0 e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tuning LoRA sobre Qwen/Qwen3.5-2B; no se especifica variante interna de Qwen3.5) |
| Parametros totales | No disponible (la ficha de HF indica explicitamente que el recuento de parametros no esta verificado; tamano del repo: 3,4 GB) |
| Parametros activos | No aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (1,22 GiB) y Q8_0 (1,92 GiB); adaptador LoRA en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador LoRA), GGUF |

## Arquitectura y entrenamiento

Lean-Compass-OSS-v1 es un adaptador LoRA BF16 con rango r=32 y alpha=64 montado sobre Qwen/Qwen3.5-2B. El entrenamiento se realizo durante 2 epocas con enmascaramiento estricto de la perdida solo en las respuestas del asistente (assistant-only loss masking), pasando de una val_loss de 1,8129 a 0,4294 sobre 135 ejemplos de validacion puros con licencia OSS. El corpus de entrenamiento son 6.353 ejemplos verificados por kernel repartidos en tres tareas: 3.382 de route_and_plan, 2.000 de estimate_progress y 971 de discover_helpers. No se uso ningun dato propietario ni de benchmarks publicos.

El modelo no modifica el motor de verificacion: actua como sidecar de solo consejo, y toda demostracion final sigue siendo verificada exclusivamente por el kernel de Lean 4. Esto lo convierte en un componente de orquestacion mas que en un prover autonomo. La cuantizacion GGUF se genera para ejecucion local con llama-server (backend CUDA, Metal o CPU) y las salidas se restringen con JSON Schema estricto. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Tres tareas de salida JSON estructurada: `route_and_plan` (dificultad en trivial/easy/medium/hard/frontier, esfuerzo recomendado en fast_local/low/medium/xhigh, lineas estimadas de prueba, tacticas principales, premisas clave y esquema de prueba de 1 a 5 pasos), `discover_helpers` (propuesta de firmas de lemas auxiliares necesarios y nombres de helpers) y `estimate_progress` (porcentaje de avance, lineas restantes y siguientes pasos a partir de una prueba parcial).
- Prediccion calibrada por casos: en el split test_oss obtuvo 55,0 % de exactitud en tier con Q4_K_M y 96,7 % en tier +-1.
- Capacidad de descubrimiento de lemas auxiliares mediante ablaciones verificadas por kernel, con F1 de firma de helper de hasta 0,604 en test_oss.
- Enrutamiento de esfuerzo computacional (effort routing) para decidir si un teorema conviene resolverlo con un modelo local rapido o delegar en un prover grande.
- Soporte de salida en formato JSON estricto compatible con OpenAI `/v1/chat/completions` mediante `response_format` de tipo JSON Schema.
- Modelo base conversacional en ingles; el resto de capacidades generales del Qwen3.5-2B subyacente no estan documentadas para esta ficha.
- No se documentan capacidades de vision, audio ni tool calling nativo.

## Casos de uso

- Orquestacion de pipeline de demostracion Lean 4: antes de invocar un prover costoso (local de 30B o modelo frontera en la nube), Compass clasifica la dificultad del teorema y decide el esfuerzo y el presupuesto de razonamiento adecuados, evitando gastar tokens innecesarios en teoremas triviales.
- Generacion de esquemas iniciales de prueba: el modelo produce un `proof_outline` de 1 a 5 pasos y una lista de tacticas candidatas que sirven como andamiaje para el prover posterior, reduciendo el numero de intentos fallidos.
- Descubrimiento de lemas auxiliares: ante teoremas sin andamiaje, `discover_helpers` propone firmas de helpers que el asistente de demostracion puede intentar cerrar primero, con F1 de firma de 0,604 en el split OSS.
- Seguimiento de pruebas en curso: `estimate_progress` estima el porcentaje de avance, las lineas restantes y los siguientes pasos de una prueba parcial, permitiendo abortar intentos estancados o priorizar la siguiente tactica.
- Ejecucion en portatil o estacion de trabajo sin GPU dedicada: el GGUF Q4_K_M de 1,22 GiB funciona con llama-server en CPU y proporciona respuestas JSON en menos de un segundo, adecuado para entornos de desarrollo offline.
- Coexistencia con un prover local grande en una sola GPU: la documentacion indica un consumo de aproximadamente 1,8 GiB de VRAM con c=8192 y np=4, lo que permite ejecutar Compass junto a un prover de 30B en la misma tarjeta.
- Validacion en integracion continua de repositorios Lean: como la salida es JSON Schema estricto y reproducida por kernel en la fase final, los resultados del router pueden registrarse y auditarse automaticamente en CI.
- Clasificacion previa de dificultad sobre conjuntos OOD: los resultados sobre 180 ejemplos de repositorios DeFi externos no vistos indican que el router generaliza fuera del dominio de entrenamiento, util para triaje de teoremas nuevos.

## Benchmarks y rendimiento

Resultados publicados en la model card con llama-server sobre RTX PRO 5000 Blackwell, JSON Schema estricto y max_new_tokens=384:

| Artefacto | Split | JSON valido | Latencia mediana | Aciertos router | Tier exacto | Tier +-1 | MAE lineas | F1 tacticas | MAE % progreso | F1 firma helper |
|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3.5-2B zero-shot | test_ood_defi (180) | — | — | 0,0 % | 0,0 % | 0,0 % | — | 0,033 | — | 0,000 |
| Q4_K_M (1,22 GiB) | test_ood_defi (180) | 96,7 % | 306 ms | 75,0 % | 51,7 % | 90,0 % | 7,43 | 0,569 | 13,7 % | 0,506 |
| Q8_0 (1,92 GiB) | test_ood_defi (180) | 97,2 % | 379 ms | 71,7 % | 53,3 % | 86,7 % | 7,40 | 0,573 | 14,2 % | 0,515 |
| Q4_K_M (1,22 GiB) | test_oss (174) | 100,0 % | 266 ms | 75,0 % | 55,0 % | 96,7 % | 2,83 | 0,508 | 13,6 % | 0,604 |
| Q8_0 (1,92 GiB) | test_oss (174) | 99,4 % | 332 ms | 70,0 % | 51,7 % | 95,0 % | 2,90 | 0,507 | 11,7 % | 0,592 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales; los unicos datos disponibles son los de las tareas especificas del modelo. La comparacion contra Qwen3.5-2B zero-shot muestra una mejora de 0,0 % a 75,0 % en aciertos del router y de 0,033 a 0,569 en F1 de tacticas en el split OOD de DeFi.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,8 GiB con Q4_K_M y contexto 8192, np=4 (dato de la model card); Q8_0 ocupa 1,92 GiB de pesos mas overhead de contexto.
- GPU recomendadas: cualquier GPU con CUDA y al menos 2–4 GiB libres; los benchmarks se obtuvieron en una RTX PRO 5000 Blackwell. En CPU funciona con llama-server sin CUDA.
- Cabe en GPU de consumo: si, incluidas tarjetas de gama media con 4 GB o mas; el adaptador LoRA puede ejecutarse con transformers y Qwen3.5-2B en BF16 si hay memoria suficiente para el modelo base.
- Opciones de despliegue: llama-server (documentado, con CUDA, Metal o CPU) y transformers con el adaptador PEFT; no se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: medianas de 266–379 ms por peticion en RTX PRO 5000 con max_new_tokens=384; no se documenta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lean-Compass-OSS-v1 | no disponible (repo de 3,4 GB) | no disponible | Router y planificador de pruebas Lean 4 | Apache-2.0 | Hugging Face, GGUF y LoRA |
| Qwen/Qwen3.5-2B | no disponible en la informacion | no disponible | Modelo base conversacional | Apache-2.0 | Hugging Face |
| Qwen3.5-2B zero-shot | no disponible en la informacion | no disponible | Base sin ajuste para tareas Lean | Apache-2.0 | Hugging Face |
| lean-beacon-oss-v1 | no disponible | no disponible | Asistente companion del mismo autor | no disponible en la informacion | Hugging Face |

No se han proporcionado datos de otros modelos de enrutamiento Lean 4 comparables; la unica comparativa cuantitativa disponible es la mencionada en la seccion de benchmarks frente al base zero-shot.

## Limitaciones y advertencias

- El modelo es exclusivamente asesor: no produce demostraciones verificables por si mismo y toda salida debe pasar por el kernel de Lean 4.
- Soporta unicamente ingles (en) y no se documentan capacidades multilingues.
- El entrenamiento se limita a 6.353 ejemplos de dominio Lean 4 con licencia MIT/Apache-2.0; el rendimiento fuera de dominios de prueba cercanos puede degradarse, como muestra la diferencia de MAE de lineas entre test_oss (2,83) y test_ood_defi (7,43) con Q4_K_M.
- La exactitud en prediccion exacta de tier es moderada (51,7–55,0 %); para decisiones criticas conviene usar tolerancia +-1 (90,0–96,7 %) o heuristicas complementarias.
- El MAE en estimacion de progreso (11,7–14,2 %) indica que los porcentajes estimados tienen incertidumbre apreciable.
- Riesgo de alucinacion de nombres de lemas o tacticas inexistentes en repositorios Lean desconocidos; validate siempre las firmas generadas contra el entorno Lean.
- La licencia Apache-2.0 permite uso comercial, pero la informacion sobre el modelo base Qwen3.5-2B solo esta reflejada en la model card; conviene revisar la licencia del modelo base y de los repositorios del corpus antes de redistribuir pesos o derivados.
- El recuento de parametros del modelo no esta verificado en la ficha de Hugging Face y no se ha publicado el contexto maximo soportado, datos relevantes para planificar el despliegue en produccion.
- No se documentan evaluaciones de sesgo ni pruebas con datos fuera del dominio Lean.

## Enlaces

- [Modelo en Hugging Face: flintStoneflintStone/lean-compass-oss-v1](https://huggingface.co/flintStoneflintStone/lean-compass-oss-v1)
- [Modelo base: Qwen/Qwen3.5-2B](https://huggingface.co/Qwen/Qwen3.5-2B)
- [Modelo companion: flintStoneflintStone/lean-beacon-oss-v1](https://huggingface.co/flintStoneflintStone/lean-beacon-oss-v1)
- No se han encontrado en la busqueda papers, repositorios de codigo, blogs ni demos adicionales del modelo.
