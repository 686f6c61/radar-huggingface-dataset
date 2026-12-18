# metafloor-ai/manifest-agent-4b-v0.7

## Resumen

manifest-agent-4b-v0.7 es un adaptador LoRA (PEFT) publicado por metafloor-ai sobre el modelo base Qwen/Qwen3.5-4B, disenado especificamente como agente de cadena de suministro. Su proposito es ejecutar tareas multi-paso en las que el modelo debe leer datos, calcular con herramientas, emitir o acelerar ordenes de compra, delegar en especialistas y mantener memoria entre pasos, terminando siempre con una respuesta final delimitada por la etiqueta de cierre answer.

El adaptador se distribuye como repo de 0,3 GB en formato safetensors con libreria peft, bajo licencia Apache 2.0 y solo en ingles. Segun la model card, con la parada de generacion en la etiqueta de cierre answer completa el 86,5% de 297 tareas multi-paso retenidas frente al 7,7% del Qwen3.5-4B base, y el 99,96% de sus llamadas a herramientas son validas. Es relevante ahora porque demuestra que un ajuste LoRA de rango 32 sobre un modelo de 4B puede convertir un modelo generalista en un agente de dominio con enrutado a especialistas casi perfecto (F1 de 98,9%) sin necesidad de reentrenar el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-4B con atencion lineal y MLP |
| Parametros totales | No disponible (adaptador LoRA de rango 32; archivo de 244 MB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos del adaptador en bf16; cuantizacion del base no especificada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 32 con dropout 0,05 aplicado sobre Qwen/Qwen3.5-4B. Las capas adaptadas son q_proj, k_proj, v_proj y o_proj en la atencion, in_proj_qkv, in_proj_z y out_proj en la atencion lineal, y gate_proj, up_proj y down_proj en el MLP. El entrenamiento se realizo con transformers 5.5.0, peft 0.20.0, kernels de flash-linear-attention y precision bf16. El archivo del adaptador ocupa 244 MB y el repo completo 0,3 GB.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El conjunto de herramientas sobre el que se entreno es explicito: lectura (get_sku, list_skus, get_inventory, get_supplier, list_open_orders, get_demand_history, get_lane_options), calculo (forecast_demand, safety_stock, days_of_cover, eoq), accion (place_po, expedite_po), delegacion (ask_specialist) y memoria (memory_write, memory_read, memory_list). La innovacion principal es el formato de salida controlado: llamadas a herramientas en sintaxis Qwen3.5 y respuesta final delimitada por la etiqueta answer, con parada de generacion recomendada en su cierre.

## Capacidades

- Generacion de texto conversacional en ingles con soporte de plantilla de chat y modo thinking desactivable.
- Llamada a herramientas y function calling con esquemas JSON pasados mediante el parametro tools; 99,96% de llamadas validas segun la model card.
- Razonamiento multi-paso y ejecucion de agentes: hasta 20 pasos y 512 tokens nuevos por paso en las pruebas del autor.
- Enrutado a especialistas mediante ask_specialist, con F1 de 98,9% al elegir el especialista correcto.
- Memoria persistente entre pasos mediante memory_write, memory_read y memory_list.
- Calculo de metricas de cadena de suministro: prevision de demanda, stock de seguridad, dias de cobertura y cantidad economica de pedido (EOQ).
- Acciones transaccionales: creacion y aceleracion de ordenes de compra (place_po, expedite_po).
- Mejora sobre el base en tareas financieras (+14,7 puntos) y de senal (+19,0 puntos) sin herramientas.

## Casos de uso

- Planificacion de reposicion automatica: el agente consulta get_inventory y get_demand_history, calcula safety_stock y eoq, y emite place_po con el pedido resultante; es adecuado porque encadena lectura, calculo y accion en un mismo bucle con hasta 20 pasos.
- Aceleracion de pedidos urgentes: ante una rotura de stock, el modelo consulta list_open_orders y get_lane_options y ejecuta expedite_po; la tasa de llamadas validas del 99,96% reduce el riesgo de acciones mal formadas en produccion.
- Enrutado a especialistas de area: el modelo delega en el especialista adecuado mediante ask_specialist con F1 de 98,9%, util en mesas de ayuda internas donde cada consulta debe ir al equipo correcto.
- Gestion de contexto de proveedores: usar memory_write y memory_read para recordar condiciones y datos de proveedores entre pasos de una tarea larga; la puntuacion en tareas de memoria es del 94,4% frente al 12,4% del base.
- Analisis financiero asistido sin herramientas: el adaptador mejora al base en +14,7 puntos en FIN-300, por lo que sirve para responder consultas financieras directas del dominio.
- Analisis de senales de demanda: con +19,0 puntos en SIG-200, es util para interpretar senales y tendencias de demanda antes de decidir compras.
- Orquestacion de flujos de compra multi-paso: combina lectura, calculo, accion, delegacion y memoria en una sola politica de agente, adecuada para automatizar el ciclo completo de una orden de compra.

## Benchmarks y rendimiento

Resultados publicados en la model card (escala 0-100; ganancia como diferencia media por item con IC del 95% por bootstrap de 2.000 remuestreos):

| Test | Base Qwen3.5-4B | Este modelo | Ganancia (IC 95%) | Mejor / igual / peor |
|---|---|---|---|---|
| Tareas multi-paso AGENT-297 con parada en answer | 7,7 | 86,5 | +78,8 (+74,1 a +83,5) | 79% / 21% / 0% |
| Tareas multi-paso AGENT-297 sin parada | 7,7 | 45,5 | +37,7 (+31,3 a +44,4) | 43% / 51% / 6% |
| Finanzas FIN-300 (sin herramientas) | 23,8 | 38,5 | +14,7 (+11,1 a +19,0) | 43% / 41% / 16% |
| Senales SIG-200 (sin herramientas) | 18,6 | 37,6 | +19,0 (+13,9 a +24,2) | 56% / 32% / 12% |

Desglose por tipo de tarea en AGENT-297:

| Tipo de tarea | Tareas | Base | Con parada | Sin parada |
|---|---|---|---|---|
| Uso de herramientas (leer, calcular, actuar) | 119 | 10,1% | 91,6% | 53,8% |
| Orquestacion (elegir especialista) | 89 | 0,0% | 71,9% | 74,2% |
| Memoria (escribir, recuperar) | 89 | 12,4% | 94,4% | 5,6% |

F1 de enrutado al especialista correcto: 98,9% (base 89,8%).

Comparacion con la version anterior Manifest v0.6 4B (manifest-orchestrator-4b), emparejada por item:

| Test | v0.6 4B | Este modelo | Diferencia (IC 95%) | Mejor / igual / peor |
|---|---|---|---|---|
| AGENT-297 con parada | 18,9 | 86,5 | +67,7 (+62,6 a +73,1) | 68% / 32% / 0% |
| FIN-300 | 34,5 | 38,5 | +3,9 (-1,1 a +9,2) | 38% / 33% / 30% |
| SIG-200 | 27,0 | 37,6 | +10,6 (+5,3 a +15,9) | 42% / 36% / 22% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un adaptador LoRA sobre un modelo base de 4B en bf16, se requiere cargar el base completo mas 244 MB de adaptador, lo que situa la huella en el orden de varios GB, aunque el autor no publica cifras.
- GPU recomendadas: no disponibles; la model card usa device_map="auto" sin especificar GPU.
- Cabe en GPU de consumo: no confirmado por el autor, pero un base de 4B en bf16 es compatible con GPU de consumo de gama alta; no hay mediciones publicadas.
- Opciones de despliegue: transformers con peft (codigo de ejemplo en la model card), kernels de flash-linear-attention; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AGENT-297 con parada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| manifest-agent-4b-v0.7 | LoRA rango 32 sobre Qwen3.5-4B | No disponible | 86,5 | Apache 2.0 | Hugging Face (4 descargas) |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | 7,7 | No disponible | Hugging Face |
| manifest-orchestrator-4b (Manifest v0.6 4B) | LoRA sobre base de 4B | No disponible | 18,9 | No disponible | Hugging Face |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evaluacion en otros idiomas.
- Riesgo de alucinacion no cuantificado; las metricas publicadas son del autor y sobre sus propios conjuntos de prueba.
- Requiere parada de generacion en la etiqueta de cierre answer: sin ella la tasa de exito cae de 86,5% a 45,5% y el modelo puede emitir una llamada a herramienta espuria tras la respuesta final.
- Debe ejecutarse con thinking desactivado; la model card indica que con thinking activado la puntuacion baja.
- Solo se ha probado con el conjunto de herramientas listado; otras herramientas no han sido evaluadas.
- La puntuacion en orquestacion con parada (71,9%) es inferior a la de memoria y uso de herramientas, por lo que el enrutado a especialistas es el punto mas debil.
- El modelo esta orientado a cadena de suministro; su uso fuera de dominio no esta validado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe verificarse por separado.
- Repo con 4 descargas y 0 likes en el momento de la consulta; sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/metafloor-ai/manifest-agent-4b-v0.7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
