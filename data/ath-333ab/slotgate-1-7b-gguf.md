# Ath-333AB/slotgate-1.7b-GGUF

## Resumen
SlotGate-1.7B es un modelo de 1.700 millones de parametros derivado de Qwen/Qwen3-1.7B mediante fine-tuning con QLoRA de 4 bits sobre un dataset de 26.482 ejemplos, orientado a un proposito muy concreto: actuar como enrutador dinamico de herramientas y generador de JSON estricto. Sustituye llamadas costosas a modelos frontier en tareas rutinarias de routing de API, mapeando una consulta en ingles natural junto a un esquema JSON de herramientas a exactamente una de cuatro acciones JSON: llamada a herramienta, parametros faltantes, sin herramienta o escalado a un modelo superior.

La relevancia del modelo reside en su rendimiento en un escenario muy acotado: con licencia Apache-2.0, un unico T4 de 16 GB permitio el entrenamiento completo y el modelo se distribuye en GGUF para ejecutarse localmente con llama.cpp u Ollama. Su salida es JSON estricto sin bloques de razonamiento, lo que simplifica el parsing en pipelines de agentes y agentes de voz. El autor lo publica como research preview, sin documentacion sobre longitud de contexto ni idiomas mas alla del ingles.

La evaluacion publicada por el autor compara el modelo con Qwen/Qwen3-1.7B base, Hammer2.1-1.5b y una referencia propietaria, con datos de latencia en llama.cpp Q4_K_M sobre T4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3-1.7B (adecuacion QLoRA 4 bits, r=32, lora_alpha=64) |
| Parametros totales | 1.700 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0 (GGUF); adapter LoRA |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q4_K_M, Q8_0) y adapter LoRA |

El recuento de parametros proporcionado por la plataforma no esta verificado, por lo que no se inferira tamano de pesos ni VRAM a partir de el. El tamano del repositorio es de 2,9 GB, coherente con las exportaciones GGUF publicadas.

## Arquitectura y entrenamiento
SlotGate-1.7B parte de Qwen/Qwen3-1.7B en su variante ChatML sin modo pensamiento. El ajuste se realizo con QLoRA de 4 bits (r=32, lora_alpha=64), usando perdida solo en la respuesta (train_on_responses_only), una epoca, 1.656 pasos y una perdida final de entrenamiento de 0.0426. El entrenamiento completo requirio 3 horas y 13 minutos en una T4 de 16 GB de Google Colab thorugh Unsloth.

El dataset de entrenamiento consta de 26.482 ejemplos y 1.200 ejemplos de evaluacion con esquemas estrictamente no vistos. Se compone de glaiveai/glaive-function-calling-v2, Team-ACE/ToolACE y NousResearch/hermes-function-calling-v1, ademas de ejemplos curados de E-commerce, Fintech, CRM, DevOps, muestras negativas y de escalado, y ruido de STT para voz. La innovacion principal no es arquitectonica, sino la restriccion del espacio de salida a un contrato JSON de cuatro tipos sin dialogo abierto.

## Capacidades
- Generacion de JSON estricto conforme a un contrato de cuatro acciones: tool_calls, missing_params, no_tool y escalate.
- Function calling y tool routing a partir de una consulta natural y un esquema JSON de herramientas proporcionado en tiempo de ejecucion.
- Deteccion de parametros faltantes con listado explicito en el campo missing.
- Decision de escalado (escalate) cuando la consulta requiere juicio de alto riesgo o razonamiento frontier.
- Uso en agentes y agentes de voz: las etiquetas incluyen voice-agents y el dataset incorpora ruido de STT.
- Salida sin etiquetas think ni chitchat, lo que reduce el coste de parsing.
- Capacidad multilingue no documentada: la model card declara solo ingles.

## Casos de uso
- Gateways de optimizacion de coste de IA: el modelo enruta acciones rutinarias en local y escala las ambiguas a un LLM frontier, reduciendo coste de inferencia sin perder cobertura de casos complejos.
- Agentes de voz: procesa transcripciones STT y devuelve una accion JSON concreta con la estructura esperada por el orquestador de herramientas.
- Asistentes de CRM y atencion al cliente: mapea peticiones como "inicia un reembolso del pedido 9821" a la herramienta y argumentos exactos.
- Validacion antes de ejecucion destructiva: cuando faltan parametros, devuelve missing_params en lugar de llamar a la API con datos incompletos.
- Operaciones DevOps internas: sustituye llamadas repetitivas de routing por inferencia local con Ollama o llama.cpp en entornos privados.
- Cumplimiento y revisiones sensibles: emite escalate cuando la consulta exige decisiones regulatorias, como cierre de cuenta o informe SAR.
- Despliegue en hardware propietario: el modelo cabe en T4/consumer GPU y se exporta en Q4_K_M o Q8_0 para inferencia local.

## Benchmarks y rendimiento
La evaluacion se realizo con llama.cpp, cuantizacion Q4_K_M sobre T4 y temperatura 0.

| Modelo | Licencia | Action Macro-F1 | Unseen-Schema EM % (eval_160) | Clean-Paired EM % (voice_clean) | Real Voice-STT EM % (voice_stt) | Wrong Executions % | p50 / p95 Latencia (ms) | Coste est. / 1M llamadas |
|---|---|---|---|---|---|---|---|---|
| SlotGate-1.7B | Apache-2.0 | 87,45 % | 80,00 % | 75,00 % | 61,25 % | 17,70 % | 252,5 / 969,3 | 0 $ en hardware existente (~25 $ en T4) |
| Qwen/Qwen3-1.7B base | Apache-2.0 | 29,97 % | 28,12 % | 22,50 % | 15,00 % | 60,18 % | 452,4 / 1158,8 | 0 $ (~25 $ en T4) |
| Hammer2.1-1.5b (Forced 4-Action) | CC-BY-NC-4.0 | 30,17 % | 28,12 % | 25,00 % | 16,25 % | 41,59 % | 410,4 / 1103,9 | 0 $ (~25 $ en T4) |
| Hammer2.1-1.5b (Native tools=) | CC-BY-NC-4.0 | 23,54 % | 31,87 % | 27,50 % | 16,25 % | 53,98 % | 482,2 / 1589,9 | 0 $ (~25 $ en T4) |
| gemini-3.5-flash-lite | Propietaria | 78,33 % | 70,00 % | 70,00 % | 51,25 % | 6,19 % | no medida (cacheada) | 71,40 $ |

Metricas por accion (eval_160, bootstrap 95 %)

| Modelo | Accion | Precision % | Recall % | F1 % | IC F1 95 % |
|---|---|---|---|---|---|
| SlotGate-1.7B | tool_calls | 69,23 | 95,74 | 80,36 | [70,8; 87,5] |
| SlotGate-1.7B | missing_params | 100,00 | 65,00 | 78,79 | [66,7; 88,5] |
| SlotGate-1.7B | no_tool | 97,14 | 85,00 | 90,67 | [82,9; 96,7] |
| SlotGate-1.7B | escalate | 100,00 | 100,00 | 100,00 | [100,0; 100,0] |
| Qwen/Qwen3-1.7B base | tool_calls | 35,85 | 80,85 | 49,67 | [39,4; 58,8] |
| Qwen/Qwen3-1.7B base | missing_params | 0,00 | 0,00 | 0,00 | [0,0; 0,0] |
| Qwen/Qwen3-1.7B base | no_tool | 32,43 | 30,00 | 31,17 | [17,1; 43,6] |
| Qwen/Qwen3-1.7B base | escalate | 100,00 | 24,24 | 39,02 | [19,0; 55,6] |
| Hammer2.1-1.5b (Forced 4-Action) | tool_calls | 47,19 | 89,36 | 61,76 | [51,5; 70,2] |
| Hammer2.1-1.5b (Forced 4-Action) | missing_params | 14,81 | 20,00 | 17,02 | [6,8; 27,1] |
| Hammer2.1-1.5b (Forced 4-Action) | no_tool | 90,00 | 22,50 | 36,00 | [17,8; 51,4] |
| Hammer2.1-1.5b (Forced 4-Action) | escalate | 100,00 | 3,03 | 5,88 | [0,0; 17,7] |
| Hammer2.1-1.5b (Native tools=) | tool_calls | 40,20 | 87,23 | 55,03 | [44,9; 64,2] |
| Hammer2.1-1.5b (Native tools=) | missing_params | 0,00 | 0,00 | 0,00 | [0,0; 0,0] |

Evaluacion adicional en PyTorch (200 muestras no vistas): JSON valido 99,50 %, exactitud de accion 93,50 %, latencia media 851,8 ms.

## Requisitos de hardware
- VRAM estimada: no disponible en la informacion proporcionada. El autor indica que el entrenamiento QLoRA completo cupo en una T4 de 16 GB; la inferencia Q4_K_M de un modelo de 1.700 millones deberia ser muy inferior, pero no se documenta cifra exacta.
- GPU recomendadas: Google Colab T4 de 16 GB (utilizada en entrenamiento y evaluacion); no se detallan alternativas.
- GPU consumer: el modelo puede ejecutarse en GPU consumer mediante llama.cpp u Ollama, pero no hay datos de VRAM minima publicados.
- Despliegue: Ollama, llama.cpp y exportaciones GGUF; tags de la plataforma incluyen ollama y llama-cpp, y endpoints_compatible.
- Latencia y throughput: p50 252,5 ms y p95 969,3 ms en T4 con llama.cpp Q4_K_M, temperatura 0. En PyTorch, latencia media de 851,8 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Action Macro-F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SlotGate-1.7B | 1.700 M | no disponible | 87,45 % | Apache-2.0 | GGUF y LoRA |
| Qwen/Qwen3-1.7B base | 1.700 M | no disponible | 29,97 % | Apache-2.0 | Hugging Face |
| Hammer2.1-1.5b | 1.500 M | no disponible | 30,17 % (Forced 4-Action) / 23,54 % (Native tools=) | CC-BY-NC-4.0 | Hugging Face |
| gemini-3.5-flash-lite | no disponible | no disponible | 78,33 % | Propietaria | API |

## Limitaciones y advertencias
- Modelo en research preview: el autor lo declara como tal, por lo que su estabilidad en produccion no esta garantizada.
- Alcance restringido: no es un modelo de chat general, escritura creativa ni razonamiento de largo horizonte.
- No debe ejecutar acciones destructivas de API sin validacion adicional: el propio autor lo marca como fuera de alcance.
- Riesgo de falsos positivos en tool_calls: precision del 69,23 % frente a recall del 95,74 %, lo que implica llamadas a herramientas incorrectas en una parte de los casos. Tasa de ejecuciones erróneas del 17,70 %.
- Riesgo de falsos negativos en missing_params: recall del 65,00 %, por lo que puede omitir parametros requeridos.
- Solo ingles documentado: la model card declara exclusivamente en; su rendimiento en otros idiomas no esta evaluado.
- Longitud de contexto no documentada: limita estimar su uso en conversaciones muy largas o historiales extensos.
- Licencia Apache-2.0: permite uso comercial, pero la base Qwen3-1.7B y el modelo derivado deben cumplir las condiciones de la licencia original.
- Los benchmarks provienen del autor, con evaluacion en Q4_K_M y T4; no hay validacion independiente disponible.
- La linea de la tabla de Hammer2.1-1.5b con equipo nativo tools= presenta datos truncados en la informacion proporcionada; no se han completado.

## Enlaces
- Hugging Face: https://huggingface.co/Ath-333AB/slotgate-1.7b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset glaiveai/glaive-function-calling-v2: no disponible enlace en la informacion proporcionada
- Dataset Team-ACE/ToolACE: no disponible enlace en la informacion proporcionada
- Dataset NousResearch/hermes-function-calling-v1: no disponible enlace en la informacion proporcionada
- Paper, blog o demo: no disponibles en la informacion proporcionada
