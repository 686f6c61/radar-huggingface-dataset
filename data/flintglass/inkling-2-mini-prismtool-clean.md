# flintglass/Inkling-2-Mini-PrismTool-Clean

## Resumen
Inkling-2-Mini-PrismTool-Clean es un ajuste fino (fine-tune) del modelo thinkingmachines/Inkling-2-Mini, desarrollado por Flintglass Labs. Se trata de un modelo de tipo Looped-MoE de 26.388.641.280 parametros (26,4B) especializado en function calling, uso de herramientas (tool use) y abstención de llamadas (tool abstention), es decir, decidir correctamente cuando no debe invocar ninguna herramienta. El modelo parte de una base con licencia Apache-2.0 y mantiene esa misma licencia, lo que lo hace plenamente utilizable en entornos comerciales sin restricciones adicionales.

La relevancia de este ajuste radica en su metodología de entrenamiento: un RLVR (Reinforcement Learning with Verifiable Rewards) basado en GRPO puramente on-policy, entrenado exclusivamente sobre el corpus sintetico flintglass/PrismTool-Clean-Corpus (5.000 tareas en 14 dominios), sin datos de terceros como Salesforce xLAM ni material CC BY 4.0. El autor publica una comparativa con la base sin ajustar bajo decodificacion greedy identica, reportando una mejora de +0,60 puntos en exactitud global y +1,00 puntos en validez de JSON.

El modelo esta pensado para pipelines de agentes y sistemas que requieren generar llamadas a funciones estructuradas en JSON de forma fiable, con contextos multi-turno y con la capacidad de abstenerse cuando la peticion del usuario no requiere ninguna herramienta. Su tamano de 26,4B y su naturaleza MoE lo sitúan en un rango intermedio que permite despliegue en una sola GPU de gama alta o en configuraciones multi-GPU con cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped-MoE (Mixture of Experts con bucles), transformer |
| Parametros totales | 26.388.641.280 (26,4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M, Q6_K, Q8_0 (con mmproj); pesos base en BF16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16 fusionado) + LoRA independiente en lora/; GGUF en repo separado |

## Arquitectura y entrenamiento
El modelo se basa en la arquitectura Looped-MoE de Inkling-2-Mini, una variante de transformer con mezcla de expertos que aplica bucles de computo recurrentes sobre capas compartidas, lo que incrementa la capacidad efectiva sin disparar linealmente el coste por token. El ajuste fino se realizo mediante GRPO (Group Relative Policy Optimization) con recompensas verificables (RLVR), en regimen puramente on-policy, sobre el corpus sintetico PrismTool-Clean-Corpus: 5.000 tareas de entrenamiento repartidas en 14 dominios, con un conjunto de validacion de 500 tareas y un conjunto de test de 500 tareas en 4 dominios disjuntos.

El checkpoint final corresponde al paso 20, seleccionado estrictamente sobre validacion (100,00% de exactitud en validacion). Se publican tanto los pesos fusionados en BF16 como un adaptador LoRA independiente en el directorio lora/. La evaluacion se realizo con decodificacion greedy identica para base y modelo ajustado (temperature=0.0, max_tokens=512, reasoning_effort=0.0), lo que permite una comparacion limpia del efecto del RLVR. No se detalla en la informacion disponible el numero total de tokens de entrenamiento ni la composicion exacta del dataset mas alla de los dominios y el recuento de tareas.

## Capacidades
- Generacion de llamadas a funciones (function calling) en formato JSON estructurado, con validacion de esquema.
- Uso de herramientas (tool use) en pipelines de agentes, incluyendo seleccion de herramienta y construccion de argumentos.
- Abstención de llamadas (tool abstention): el modelo decide correctamente no invocar ninguna herramienta cuando la peticion no lo requiere.
- Razonamiento multi-paso orientado a agentes, con soporte de etiquetas think segun la model card.
- Generacion de texto conversacional multi-turno.
- Capacidades multilingues limitadas al ingles (language: en).
- No se documentan capacidades de vision, audio ni otras modalidades en la informacion disponible.

## Casos de uso
- Agentes de atencion al cliente con invocacion de herramientas: el modelo genera llamadas JSON a APIs de CRM, consulta de pedidos o gestion de tickets, y se abstiene cuando el usuario solo pide informacion general, reduciendo llamadas innecesarias.
- Orquestacion de agentes en produccion: integrado como planificador que decide que herramienta invocar en cada paso de un flujo multi-paso, gracias a su entrenamiento especifico en tool use y abstention.
- Generacion de JSON valido en pipelines de automatizacion: su 99,60% de validez JSON en el conjunto de test lo hace adecuado para sistemas que parsean salidas estructuradas sin post-procesado agresivo.
- Integracion en CI/CD para tareas de codigo asistido por herramientas: el modelo puede emitir llamadas a funciones de compilacion, test o despliegue dentro de un agente de desarrollo.
- Enrutamiento de consultas en asistentes virtuales: la capacidad de abstention permite clasificar si una consulta requiere herramienta o puede responderse directamente, como paso previo a un sistema RAG o a un LLM mayor.
- Despliegue en entornos con requisitos de licencia estrictos: al ser Apache-2.0 en pesos y datos de entrenamiento, puede usarse en productos comerciales sin obligaciones de atribucion adicionales mas alla de la licencia.
- Evaluacion de robustez de agentes: sirve como referencia para comparar el comportamiento de tool calling frente a la base Inkling-2-Mini bajo decodificacion identica.

## Benchmarks y rendimiento
Resultados reportados por el autor sobre el conjunto de test PrismTool-Clean (n=500 tareas, 4 dominios disjuntos), con decodificacion greedy identica (temperature=0.0, max_tokens=512, reasoning_effort=0.0):

| Modelo | Overall exact | Tool call exact | Abstention exact | JSON valido | Tokens medios |
|---|---:|---:|---:|---:|---:|
| thinkingmachines/Inkling-2-Mini (base) | 98,60% | 98,43% | 98,90% | 98,60% | 211,3 |
| flintglass/Inkling-2-Mini-PrismTool-Clean | 99,20% | 99,37% | 98,90% | 99,60% | 198,2 |
| Delta vs base identica | +0,60 pts | +0,94 pts | 0,00 pts | +1,00 pts | -13,1 (-6,2%) |

Baselines de referencia guardados por el autor (mismo prompt y scorer, n=500):

| Modelo de referencia | Overall exact | Tool call exact | Abstention exact | JSON valido |
|---|---:|---:|---:|---:|
| Gemma-4-31B-IT (Gen) | 100,00% | 100,00% | 100,00% | 100,00% |
| GPT-OSS-120B (Ver) | 98,80% | 99,06% | 98,34% | 100,00% |
| Qwen3.8-27B | 98,00% | 99,06% | 96,13% | 99,80% |
| DeepSeek-V3.2 | 95,80% | 99,37% | 89,50% | 100,00% |
| Qwen3.6-35B-A3B | 93,60% | 94,04% | 92,82% | 96,40% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: aproximadamente 52,8 GB solo para pesos, mas overhead de activaciones y cache KV; requiere GPU de 80 GB (A100, H100) o multi-GPU.
- VRAM estimada con GGUF Q8_0: en torno a 28-30 GB, viable en una RTX 4090 (24 GB) solo con cuantizaciones menores o en A6000/RTX 6000 Ada.
- VRAM estimada con GGUF Q4_K_M: en torno a 16-18 GB, cabe en RTX 4090, RTX 4080 Super y GPUs consumer de 24 GB o mas.
- Despliegue recomendado: vLLM o TGI para BF16 en servidor; llama.cpp u Ollama para GGUF en consumer; el repo GGUF incluye mmproj para proyeccion multimodal si se usa esa variante.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Overall exact (test PrismTool) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| flintglass/Inkling-2-Mini-PrismTool-Clean | 26,4B (MoE) | no disponible | 99,20% | Apache-2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B (MoE) | no disponible | 98,60% | Apache-2.0 | Hugging Face |
| Qwen3.8-27B | no disponible | no disponible | 98,00% | no disponible | OpenRouter ref |
| DeepSeek-V3.2 | no disponible | no disponible | 95,80% | no disponible | OpenRouter ref |
| Gemma-4-31B-IT (Gen) | 31B | no disponible | 100,00% | no disponible | OpenRouter ref |

Los modelos de referencia se evaluaron via OpenRouter con el mismo prompt y scorer, pero no se dispone de sus especificaciones completas en la informacion proporcionada.

## Limitaciones y advertencias
- El modelo solo declara soporte de ingles (language: en); el rendimiento en castellano u otros idiomas no esta verificado.
- El conjunto de test comparte la misma pipeline de generacion sintetica que train y validacion, por lo que los resultados pueden no generalizar a distribuciones reales de tool calling.
- La mejora sobre la base es modesta (+0,60 puntos overall) y nula en abstention exact (0,00 pts); parte del margen ya estaba cubierto por el modelo base.
- Riesgo de alucinacion en la generacion de argumentos de herramientas cuando el esquema no esta bien especificado en el prompt.
- Sesgos desconocidos: no se documenta analisis de sesgos en la informacion disponible.
- Aunque la licencia es Apache-2.0 y los datos de entrenamiento tambien, el autor no publica el corpus completo mas alla de su identificador; conviene verificar la procedencia si se requiere trazabilidad estricta.
- El checkpoint se selecciono sobre validacion con exactitud del 100%, lo que puede indicar sobreajuste al generador sintetico; se recomienda evaluacion propia antes de produccion.
- No se dispone de informacion sobre longitud de contexto maxima, lo que limita la planificacion de despliegues con prompts largos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/flintglass/Inkling-2-Mini-PrismTool-Clean
- GGUF del modelo: https://huggingface.co/flintglass/Inkling-2-Mini-PrismTool-Clean-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismTool-Clean-Corpus
- Repositorio de Flintglass Labs: no disponible
- Paper o blog tecnico: no disponible
- Demo: no disponible
