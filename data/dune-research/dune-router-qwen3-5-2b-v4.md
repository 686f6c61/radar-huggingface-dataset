# Dune-Research/Dune-Router-Qwen3.5-2B-v4

## Resumen

Dune-Router-Qwen3.5-2B-v4 es un ajuste fino (finetune) del modelo Qwen/Qwen3.5-2B desarrollado por Dune-Research, orientado a una tarea muy concreta: detectar el momento en el que el trabajo restante de un agente de codificacion puede delegarse a un modelo mas pequeno. No es un modelo de proposito general, sino un clasificador binario de "handoff" (traspaso) que, dada una instruccion de tarea y el historial publico de llamadas a herramientas, predice si el trabajo pendiente esta listo para pasar a otro modelo.

El modelo parte de la arquitectura Qwen3.5-2B (transformer multimodal de tipo image-text-to-text) y conserva sus 2.213.241.664 parametros totales, pero el ajuste se ha realizado congelando los parametros de vision y audio y entrenando sobre secuencias de hasta 32.768 tokens. La salida es un unico objeto JSON con el juicio `HANDOFF_READY` o `HANDOFF_NOT_READY`, lo que lo convierte en un componente de enrutamiento dentro de pipelines de agentes mas que en un generador de texto libre.

Su relevancia actual es acotada pero tecnica: se inspira en el trabajo de investigacion AgentBaton de NVIDIA (reconstruccion independiente, no oficial) y publica metricas de validacion retenida sobre 881 trayectorias y 22.888 decisiones a nivel de turno. Es un checkpoint de investigacion, con 0 descargas y 0 likes en el momento de la consulta, y el propio autor advierte que requiere validacion especifica por aplicacion antes de usarse en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Qwen3.5-2B |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | 32.768 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un finetune del checkpoint `Qwen/Qwen3.5-2B` (revision `15852e8c16360a2fea060d615a32b45270f8a8fc`), por lo que hereda su arquitectura transformer multimodal. Durante el ajuste se congelaron los parametros de vision y audio, de modo que el entrenamiento se concentra en la cabeza de decision sobre el historial de herramientas. El entrenamiento se realizo en BF16 con FSDP2 sobre ocho GPUs NVIDIA L40S, con longitud de secuencia de 32.768, batch global de 16, AdamW con learning rate constante de 1e-5, betas (0.9, 0.95) y weight decay de 0.1. Los limites de documentos empaquetados se aislaron para atencion y convolucion.

Los datos proceden de las rollouts de codificacion consolidadas en `Dune-Research/swe-rollout-cloud/consolidated`, excluyendo las tareas FeatureBench con etiquetas DeepSeek. Se usaron unicamente etiquetas v4 de handoff: el turno etiquetado y todos los posteriores son READY, los anteriores NOT_READY, y las trayectorias sin handoff etiquetado quedan como NOT_READY. El split es aproximadamente 90/10 agrupado por tarea (semilla 42, IDs congelados), resultando en 7.922 trayectorias de entrenamiento y 881 de validacion sobre 606 tareas retenidas. El checkpoint publicado corresponde a la primera epoca, paso de optimizador 5.455; la segunda epoca (10.912 actualizaciones en total) se reporta solo a efectos comparativos y sus pesos no se incluyen.

## Capacidades

- Clasificacion binaria de handoff: dado un prompt de tarea y el historial observado de llamadas a herramientas, emite un unico JSON con `HANDOFF_READY` o `HANDOFF_NOT_READY`.
- Deteccion de punto de traspaso en agentes de codificacion: identifica si el trabajo restante puede delegarse a un modelo menor.
- Procesamiento de historial de herramientas: consume turnos serializados como JSON compacto con `tool_calls` y `tool_responses`, introducidos como `Observed tool turn {i}:`.
- Salida estructurada estricta: en validacion produjo 0 salidas JSON invalidas.
- Capacidad multimodal heredada del modelo base (image-text-to-text), aunque los parametros de vision y audio estan congelados y no se reporta su uso en esta tarea.
- No es un generador de texto libre ni un modelo de razonamiento general: su uso previsto es el enrutamiento.

## Casos de uso

- Enrutamiento de agentes de codificacion: colocar el modelo como arbitro antes de cada turno para decidir si la tarea se delega a un modelo mas pequeno y barato, reduciendo coste de inferencia en pipelines multi-modelo.
- Orquestacion de cascadas de modelos: usar la prediccion READY para disparar el traspaso a un modelo menor, con la politica de contexto y serializacion identica a la de entrenamiento.
- Monitorizacion de trayectorias en produccion: analizar el historial de herramientas de agentes desplegados y marcar en que turno se considero listo el handoff, para auditar decisiones de enrutamiento.
- Investigacion sobre delegacion de trabajo: servir como checkpoint de referencia para estudiar definiciones alternativas de "trabajo restante" y su impacto en la tasa de handoffs prematuros.
- Evaluacion de politicas de contexto: al depender de una politica de ventana y serializacion concretas, permite experimentar con distintas politicas de recorte y medir su efecto en la precision de READY.
- Filtrado previo en pipelines de CI/CD para agentes: detectar en pruebas automatizadas si una tarea de codificacion ha alcanzado el punto de traspaso antes de lanzar el modelo mayor, siempre con validacion especifica de la aplicacion.

## Benchmarks y rendimiento

Resultados de validacion retenida publicados por el autor (881 trayectorias, 606 tareas, 22.888 decisiones de turno). No son una estimacion sobre un conjunto de test independiente.

| Metrica | Epoca 1 (publicada) | Epoca 2 (comparativa) |
|---|---:|---:|
| Validation loss | 0,03523054 | 0,03707787 |
| Macro F1 | 0,82035492 | 0,81262828 |
| Precision READY | 0,89692759 | 0,91085637 |
| Recall READY | 0,88147591 | 0,84620685 |
| Tasa de handoff prematuro | 0,35844749 | 0,33447489 |
| Tasa de handoff omitido | 0 | 0 |
| Retraso medio de handoff (no prematuros) | 2,3719 turnos | 2,7324 turnos |
| Salidas JSON invalidas | 0 | 0 |

En la epoca 1, sobre las 876 trayectorias con handoff etiquetado, se produjeron 314 handoffs tempranos, 270 a tiempo y 292 tardios. Las cinco trayectorias sin handoff etiquetado generaron falsos handoffs; el autor senala que este subgrupo es muy pequeno.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2.213 millones de parametros, en BF16 el peso ronda los 4,4 GB, y en cuantizaciones de 8 o 4 bits seria considerablemente menor, aunque no se publican valores.
- GPU de entrenamiento: ocho NVIDIA L40S con FSDP2 y BF16.
- GPU recomendadas para inferencia: no disponibles; por tamano, cabria en GPUs consumer de gama alta, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: transformers (libreria declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de enrutamiento de handoff en la documentacion proporcionada. La unica referencia es el trabajo de investigacion AgentBaton de NVIDIA, del que este modelo es una reconstruccion independiente no oficial, pero no se ofrecen datos comparativos de rendimiento entre ambos.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dune-Router-Qwen3.5-2B-v4 | 2.213.241.664 | 32.768 | Deteccion de handoff | Apache 2.0 | Hugging Face |
| AgentBaton (NVIDIA, referencia) | no disponible | no disponible | Deteccion de handoff | no disponible | no disponible |

## Limitaciones y advertencias

- Los handoffs prematuros siguen siendo frecuentes: tasa de 0,3584 en la epoca publicada.
- El F1 a nivel de turno no demuestra un enrutamiento de agente seguro ni eficaz de extremo a extremo; el exito y el coste de la tarea aguas abajo no se midieron en esta ejecucion.
- Las etiquetas codifican una definicion concreta de "trabajo restante" y pueden contener ruido.
- Los resultados son de validacion retenida, no de un conjunto de test independiente.
- La reproduccion de la evaluacion exige la misma serializacion, plantilla de chat no-thinking y politica de ventana de contexto que en entrenamiento; prompts con solo la tarea no reproducen los resultados.
- El subgrupo de trayectorias sin handoff etiquetado es muy pequeno (cinco trayectorias) y todas produjeron falsos handoffs.
- Es un checkpoint de investigacion que requiere validacion especifica por aplicacion antes de produccion.
- No se dispone de informacion sobre sesgos, idiomas soportados ni restricciones adicionales de licencia (la licencia es Apache 2.0, permisiva para uso comercial, pero no se detallan condiciones especificas).
- El repositorio no incluye trayectorias de entrenamiento ni de validacion, estados de optimizador ni credenciales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dune-Research/Dune-Router-Qwen3.5-2B-v4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de rollouts consolidados: https://huggingface.co/Dune-Research/swe-rollout-cloud/consolidated
- Investigacion de referencia AgentBaton (NVIDIA): https://research.nvidia.com/labs/lpr/agentbaton/
