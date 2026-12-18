# metafloor-ai/manifest-supply-chain-2b-v0.7

## Resumen

manifest-supply-chain-2b-v0.7 es un adaptador LoRA publicado por metafloor-ai sobre el modelo base Qwen/Qwen3.5-2B, orientado a responder preguntas de escenario en el dominio de la cadena de suministro. Forma parte de la familia Manifest v0.7 y cubre ocho areas: planificacion de la demanda, compras, gestion de proveedores, inventario, almacenaje, transporte, gestion de pedidos y riesgo.

El adaptador se distribuye como pesos PEFT en formato safetensors (63 MB) y requiere cargar el modelo base Qwen3.5-2B en bfloat16. Segun la model card, mejora al base en 12,2 puntos sobre 400 preguntas retenidas (30,4 a 42,6 en escala 0-100), con mejoras en las ocho areas y un rendimiento equivalente al Qwen3.5-4B en la misma prueba.

Es relevante porque demuestra que un ajuste LoRA de bajo coste (2,4 GPU-horas en una GPU de 16 GB o mas) puede especializar un modelo de 2B en un dominio vertical concreto y acercarlo a un modelo del doble de tamano, lo que abarata el despliegue en produccion frente a alternativas mayores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion lineal (adaptador LoRA sobre Qwen3.5-2B) |
| Parametros totales | No disponible (adaptador de 63 MB; el base Qwen3.5-2B no reporta cifra en la informacion) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se entrena y evalua en bf16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-2B, un transformer con capas de atencion lineal (se mencionan kernels flash-linear-attention en el entrenamiento). El LoRA tiene rango 16, alpha 16 y dropout 0,05, aplicado a q_proj, k_proj, v_proj y o_proj (atencion), a in_proj_qkv, in_proj_z y out_proj (atencion lineal) y a gate_proj, up_proj y down_proj (MLP). El archivo del adaptador ocupa 63 MB.

El entrenamiento consistio en un unico stage de SFT sobre 34.695 filas (mas 665 de desarrollo) de preguntas y respuestas de cadena de suministro en ocho areas, con escenarios realistas unicamente. Se realizaron 2 epocas sobre 23,2 millones de tokens por epoca, con learning rate 2e-4, 1.336 pasos y un coste total de 2,4 GPU-horas en una GPU alquilada de 16 GB o mas. La perdida final de entrenamiento fue 1,613 y la de desarrollo 1,639. Se uso transformers 5.5.0, peft 0.20.0 y bf16. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto y respuesta a preguntas de escenario en el dominio de cadena de suministro.
- Cobertura de ocho areas: planificacion de la demanda, compras, gestion de proveedores, inventario, almacenaje, transporte, gestion de pedidos y riesgo.
- Razonamiento de tipo experto con un system prompt especifico ("You are a senior supply chain expert. Answer correctly and concisely.").
- Modo de pensamiento desactivado por defecto en la evaluacion (etiquetas think desactivadas via enable_thinking=False).
- Conversacional multi-turno segun el pipeline declarado (text-generation, conversational).
- Capacidad multilingue limitada al ingles.
- No se documentan tool calling, function calling, capacidades de agente, vision ni audio.

## Casos de uso

- Asistente interno de planificacion de demanda: el modelo responde preguntas de escenario sobre previsiones y planificacion con un system prompt de experto, y segun la model card mejora al base en +15,2 puntos en esta area, lo que lo hace adecuado para consultas operativas de planificadores.
- Soporte a compras y aprovisionamiento: puede resolver preguntas sobre sourcing y seleccion de proveedores con un incremento de +12,0 puntos sobre el base, util para equipos de compras que consultan escenarios con numeros explicitos en la pregunta.
- Gestion de inventario y optimizacion: con +14,8 puntos sobre el base, sirve para consultas sobre niveles de stock, politicas de reposicion y trade-offs de inventario en un asistente de operaciones.
- Operaciones de almacen: el modelo responde preguntas sobre procesos de almacenaje (+11,4 puntos), integrable en herramientas internas de consulta para responsables de almacen.
- Logistica y transporte: con +12,6 puntos en transporte y logistica, es adecuado para resolver escenarios de rutas, modos de transporte y planificacion de envios en un chatbot de operaciones.
- Gestion de pedidos y cumplimiento: mejora de +12,4 puntos en esta area, util para consultas sobre estado de pedidos, priorizacion y cumplimiento en atencion a operaciones.
- Analisis de riesgo y resiliencia de la cadena: con +11,8 puntos, puede apoyar evaluaciones de escenarios de riesgo y planes de contingencia en un asistente de gestion de riesgos.
- Despliegue de bajo coste en produccion: al ser un LoRA de 63 MB sobre un modelo de 2B, puede servirse en una GPU de 16 GB o mas, lo que permite especializar el asistente por dominio sin desplegar modelos mayores.

## Benchmarks y rendimiento

Resultados publicados en la model card (escala 0-100, 400 preguntas retenidas QA-SC-400):

| Test | Base | Items | Base score | Este modelo | Ganancia (IC 95%) | Relativa | Mejor / igual / peor |
|---|---|---|---|---|---|---|---|
| Supply-chain Q&A (QA-SC-400) | Qwen3.5-2B | 400 | 30,4 | 42,6 | +12,2 (+10,6 a +13,8) | +40% | 74% / 16% / 10% |
| Supply-chain Q&A (QA-SC-400) | Qwen3.5-4B | 400 | 41,9 | 42,6 | +0,7 (-1,0 a +2,4) | +2% | 40% / 32% / 28% |

Desglose por area (50 preguntas por area, frente a Qwen3.5-2B):

| Area | Base | Este modelo | Ganancia (IC 95%) | Relativa |
|---|---|---|---|---|
| Planificacion de demanda y prevision | 28,8 | 44,0 | +15,2 (+11,2 a +19,6) | +53% |
| Compras y aprovisionamiento | 29,6 | 41,6 | +12,0 (+8,4 a +15,8) | +41% |
| Gestion de relaciones con proveedores | 36,8 | 44,2 | +7,4 (+1,6 a +12,8) | +20% |
| Gestion y optimizacion de inventario | 30,6 | 45,4 | +14,8 (+10,0 a +19,6) | +48% |
| Operaciones de almacen | 29,8 | 41,2 | +11,4 (+5,2 a +17,0) | +38% |
| Transporte y logistica | 27,8 | 40,4 | +12,6 (+9,4 a +15,6) | +45% |
| Gestion de pedidos y cumplimiento | 26,6 | 39,0 | +12,4 (+8,4 a +16,2) | +47% |
| Riesgo y resiliencia de la cadena | 33,2 | 45,0 | +11,8 (+7,6 a +15,8) | +36% |

Comparativa con la version anterior (Manifest v0.6 2B, `manifest-orchestrator-2b`):

| Test | Comparado con | Items | Su score | Este modelo | Diferencia (IC 95%) | Mejor / igual / peor |
|---|---|---|---|---|---|---|
| Supply-chain questions (QA-SC-400) | Manifest v0.6 2B | 400 | 36,0 | 42,6 | +6,5 (+5,2 a +7,9) | 54% / 33% / 12% |

Metodologia de evaluacion: 400 preguntas retenidas (50 por area) generadas por DeepSeek a partir de semillas de escenario no usadas en entrenamiento; las respuestas de entrenamiento fueron escritas por Claude. La correccion la realiza Claude Sonnet con una rubrica 1-10 frente a referencia y checklist (multiplicada por 10), con contexto nuevo por cada nota y sin herramientas. El 10% de los items incluye un canario con numeros corruptos; el juez solo cuenta si como maximo el 10% de los canarios obtiene 6 o mas (en este caso, 3,1%). Todos los modelos responden con pensamiento desactivado y el mismo system prompt.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el adaptador ocupa 63 MB y el modelo base Qwen3.5-2B en bf16 requiere aproximadamente 4-5 GB de VRAM, mas overhead de activaciones y KV cache.
- GPU recomendadas: el entrenamiento se realizo en una GPU alquilada de 16 GB o mas; para inferencia son suficientes GPU consumer de gama media-alta con 8-16 GB (por ejemplo, RTX 4070/4080/4090), y GPU de datacenter como A100 o H100 para mayor throughput.
- Cabe en GPU consumer: si, en tarjetas con al menos 8 GB en cuantizacion o 16 GB en bf16 (estimacion a partir del tamano del base, no confirmada en la model card).
- Opciones de despliegue: el ejemplo oficial usa transformers + peft (PeftModel.from_pretrained) con dtype bfloat16 y device_map="auto". No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI; al ser un adaptador LoRA sobre un base de 2B, vLLM y TGI permiten cargar adaptadores, pero no hay instrucciones publicadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en QA-SC-400 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| manifest-supply-chain-2b-v0.7 | Adaptador LoRA sobre Qwen3.5-2B | No disponible | 42,6 | Apache 2.0 | Hugging Face (metafloor-ai) |
| Qwen3.5-2B (base) | 2B | No disponible | 30,4 | No disponible en la informacion | Hugging Face (Qwen) |
| Qwen3.5-4B | 4B | No disponible | 41,9 | No disponible en la informacion | Hugging Face (Qwen) |
| Manifest v0.6 2B (`manifest-orchestrator-2b`) | Adaptador LoRA sobre base 2B | No disponible | 36,0 | No disponible en la informacion | Hugging Face (metafloor-ai) |

La comparativa se limita a los modelos reportados en la model card; no se dispone de datos de otros modelos de dominio de cadena de suministro.

## Limitaciones y advertencias

- El modelo solo esta entrenado y evaluado en ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Requiere un system prompt concreto y pensamiento desactivado para reproducir los resultados publicados; desviarse de esa configuracion puede degradar el rendimiento.
- Las preguntas deben incluir explicitamente todos los numeros de los que depende la respuesta, tal como se hizo en la evaluacion; el modelo no esta disenado para recuperar datos externos.
- Riesgo de alucinacion en cifras y referencias: la evaluacion incluye canarios con numeros corruptos, lo que indica que el autor considera relevante controlar este riesgo, aunque no se reporta tasa de alucinacion del modelo.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- La evaluacion se realizo con un juez automatico (Claude Sonnet) y preguntas generadas por DeepSeek; los resultados dependen de esa metodologia y no de evaluacion humana.
- La licencia Apache 2.0 se aplica al adaptador, pero el uso comercial del modelo base Qwen3.5-2B depende de la licencia de dicho base, que no se detalla en la informacion proporcionada.
- El repositorio tiene muy pocas descargas (4) y ningun like, por lo que no hay validacion independiente de la comunidad.
- No se documentan capacidades de tool calling, agentes ni multimodalidad; no debe asumirse su soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/metafloor-ai/manifest-supply-chain-2b-v0.7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
