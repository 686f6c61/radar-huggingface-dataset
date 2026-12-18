# metafloor-ai/manifest-supply-chain-4b-v0.7

## Resumen

`manifest-supply-chain-4b-v0.7` es un adaptador LoRA (PEFT) desarrollado por metafloor-ai sobre el modelo base Qwen/Qwen3.5-4B. Su proposito es especializar al modelo base en preguntas y respuestas sobre cadena de suministro, cubriendo ocho areas: planificacion de la demanda, compras y aprovisionamiento, gestion de proveedores, inventario, almacenes, transporte, gestion de pedidos y riesgos.

El adaptador se distribuye como un fichero de 122 MB (repositorio de 0,1 GB) y se aplica sobre los pesos del modelo base sin modificarlos, lo que permite desplegarlo con el mismo coste de inferencia que Qwen3.5-4B. Segun la model card, mejora al modelo base en 7,7 puntos (de 41,9 a 49,5 sobre 100) en un conjunto de 400 preguntas de evaluacion reservadas, con mejoras en las ocho areas.

Es relevante porque muestra un caso de ajuste fino de bajo coste (4,0 GPU-horas) para un dominio vertical concreto, con evaluacion estadisticamente documentada (intervalos de confianza por bootstrap) y comparacion frente a la version anterior del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-4B; rank 16, alpha 16, dropout 0,05 |
| Parametros totales | No disponible (adaptador de 122 MB sobre modelo base de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3.5-4B) |
| Tipos de cuantizacion | No disponible (adaptador en bf16; cuantizacion del base no especificada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | Qwen/Qwen3.5-4B |
| Libreria | peft |
| Tamano del repo | 0,1 GB |
| Modulos adaptados | q_proj, k_proj, v_proj, o_proj (atencion); in_proj_qkv, in_proj_z, out_proj (atencion lineal); gate_proj, up_proj, down_proj (MLP) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 16 con dropout 0,05 aplicado sobre Qwen3.5-4B. Los modulos adaptados incluyen las proyecciones de atencion estandar (q_proj, k_proj, v_proj, o_proj), las proyecciones de atencion lineal (in_proj_qkv, in_proj_z, out_proj) y las capas MLP (gate_proj, up_proj, down_proj), lo que indica que el modelo base emplea un mecanismo de atencion lineal o hibrido junto con atencion clasica.

El entrenamiento consistio en una fase unica de SFT (supervised fine-tuning) sobre 34.695 filas de preguntas y respuestas de cadena de suministro en ocho areas, con 665 filas de desarrollo, 23,2 millones de tokens por epoca y 2 epocas. Se uso una tasa de aprendizaje de 2e-4, 2.480 pasos, bf16, kernels de flash-linear-attention, transformers 5.5.0 y peft 0.20.0. El tiempo total de entrenamiento fue de 4,0 GPU-horas en una GPU alquilada de 24 GB o mas. La perdida de entrenamiento final fue 1,360 (media de la ejecucion) y la de desarrollo 1,375. Las respuestas de entrenamiento fueron generadas por Claude; las preguntas de test, respuestas de referencia y checklists por DeepSeek.

## Capacidades

- Generacion de texto y respuesta a preguntas en el dominio de cadena de suministro, con especializacion en ocho areas: planificacion de la demanda, aprovisionamiento, gestion de proveedores, inventario, almacenes, transporte, gestion de pedidos y riesgos.
- Razonamiento sobre escenarios realistas de supply chain con datos numericos explicitos en la pregunta (el modelo espera que los numeros relevantes se incluyan en el enunciado).
- Conversacion multi-turno mediante plantilla de chat de Qwen, con modo "thinking" desactivado (la model card indica ejecutar con thinking off).
- Capacidades heredadas del modelo base Qwen3.5-4B (no detalladas en la informacion proporcionada).
- No se documenta soporte explicito de tool calling, function calling, vision, audio ni agentes multi-paso en la informacion disponible.

## Casos de uso

- **Asistente de planificacion de la demanda**: el modelo puede responder preguntas sobre previsiones, estacionalidad y ajustes de planificacion cuando se le proporcionan los datos numericos en el enunciado; es el area con mayor ganancia frente al base (+9,6 puntos).
- **Soporte a compras y aprovisionamiento**: ayuda a evaluar escenarios de sourcing, comparativas de proveedores y decisiones de compra con datos explicitos; segunda area con mayor mejora (+9,2 puntos).
- **Gestion de inventario y almacenes**: responde consultas sobre niveles de stock, politicas de reabastecimiento y operaciones de almacen, con ganancias de +8,6 y +6,6 puntos respectivamente.
- **Analisis de riesgos de cadena de suministro**: evalua escenarios de disrupcion y resiliencia a partir de los datos aportados en la pregunta (+6,2 puntos sobre el base).
- **Formacion y consulta interna**: puede actuar como asistente de consulta para equipos de operaciones que necesitan respuestas rapidas sobre procesos logisticos, transporte y gestion de pedidos.
- **Prototipado de asistentes verticales**: al ser un adaptador LoRA sobre un modelo de 4B, permite desplegar un asistente especializado con el mismo coste de inferencia que el modelo base, util para validar productos de IA en logistica antes de invertir en modelos mayores.

## Benchmarks y rendimiento

Los resultados provienen de la model card y se evaluaron sobre 400 preguntas reservadas (QA-SC-400, 50 por area), con puntuacion de 0 a 100 asignada por Claude Sonnet contra respuestas de referencia y checklists.

| Test | Modelo base | Items | Base | Este modelo | Ganancia (IC 95%) | Relativa | Mejor / igual / peor |
|---|---|---|---|---|---|---|---|
| Supply-chain Q&A (QA-SC-400) | Qwen3.5-4B | 400 | 41,9 | 49,5 | +7,7 (+6,2 a +9,2) | +18% | 60% / 26% / 14% |

Desglose por area (50 preguntas cada una):

| Area | Base | Este modelo | Ganancia (IC 95%) | Relativa |
|---|---|---|---|---|
| Planificacion de la demanda | 41,0 | 50,6 | +9,6 (+4,0 a +14,6) | +23% |
| Compras y aprovisionamiento | 41,6 | 50,8 | +9,2 (+4,6 a +13,6) | +22% |
| Gestion de proveedores | 46,6 | 53,8 | +7,2 (+3,2 a +11,2) | +15% |
| Inventario | 44,8 | 53,4 | +8,6 (+3,0 a +14,0) | +19% |
| Operaciones de almacen | 42,0 | 48,6 | +6,6 (+2,0 a +11,4) | +16% |
| Transporte y logistica | 38,6 | 46,8 | +8,2 (+4,4 a +12,0) | +21% |
| Gestion de pedidos | 38,4 | 44,0 | +5,6 (+2,8 a +8,6) | +15% |
| Riesgo y resiliencia | 42,2 | 48,4 | +6,2 (+2,2 a +10,0) | +15% |

Comparacion con la version anterior del mismo autor:

| Test | Comparado con | Items | Su puntuacion | Este modelo | Diferencia (IC 95%) | Mejor / igual / peor |
|---|---|---|---|---|---|---|
| QA-SC-400 | Manifest v0.6 4B (`manifest-orchestrator-4b`) | 400 | 40,3 | 49,5 | +9,2 (+8,0 a +10,6) | 65% / 26% / 10% |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el adaptador ocupa 122 MB y se suma al modelo base Qwen3.5-4B. El entrenamiento se realizo en una GPU de 24 GB o mas.
- GPU recomendadas: no especificadas en la informacion proporcionada; por el tamano del base (4B) y el uso de bf16, es esperable que quepa en GPUs consumer de gama alta, aunque no se confirma en la model card.
- Despliegue: la model card proporciona codigo con transformers y peft (`PeftModel.from_pretrained`), con `device_map="auto"`, `dtype=torch.bfloat16` y `enable_thinking=False`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Decodificacion recomendada: greedy (`do_sample=False`) con `max_new_tokens=1536`.
- Prompt de sistema obligatorio segun la model card: "You are a senior supply chain expert. Answer correctly and concisely."

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en QA-SC-400 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| manifest-supply-chain-4b-v0.7 | Adaptador LoRA sobre 4B | No disponible | 49,5 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | 41,9 | No disponible en la informacion | Hugging Face |
| manifest-orchestrator-4b (Manifest v0.6 4B) | Adaptador LoRA sobre 4B | No disponible | 40,3 | No disponible en la informacion | Hugging Face |

No se dispone de datos de otros modelos comparables de dominio supply chain en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta entrenado unicamente en ingles; no se documenta soporte multilingue.
- Las respuestas de entrenamiento fueron generadas por Claude y la evaluacion fue puntuada por Claude Sonnet, lo que introduce un sesgo potencial de familia de modelos en la evaluacion (la model card lo reconoce como limitacion).
- El modelo espera que todos los numeros relevantes aparezcan explicitamente en la pregunta, tal como en el conjunto de test; el rendimiento puede degradarse con preguntas abiertas sin datos numericos.
- Debe ejecutarse con el modo "thinking" desactivado y con el prompt de sistema especifico de entrenamiento; otros ajustes pueden reducir el rendimiento.
- Riesgo de alucinacion no cuantificado de forma independiente; la evaluacion usa checklists y canarios (3,6% de falsos positivos del juez sobre canarios), pero no se reportan tasas de alucinacion en produccion.
- Licencia Apache 2.0 para el adaptador; la licencia del modelo base Qwen3.5-4B no se detalla en la informacion proporcionada y debe verificarse antes de uso comercial.
- El repositorio tiene 4 descargas y 0 likes en el momento de la consulta; es un modelo reciente (creado el 16 de diciembre de 2026) con poca validacion externa.
- La model card aparece truncada en la seccion de limitaciones, por lo que puede haber caveats adicionales no recogidos aqui.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/metafloor-ai/manifest-supply-chain-4b-v0.7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Version anterior mencionada: `manifest-orchestrator-4b` (Manifest v0.6 4B), sin URL directa en la informacion proporcionada.
