# AlexLi0228/Glancer-4B

## Resumen

Glancer-4B es un modelo vision-lenguaje de 4.000 millones de parametros, ajustado mediante LoRA sobre Qwen/Qwen3.5-4B (con los pesos LoRA fusionados en el modelo base en el paso 12.000), desarrollado por AlexLi0228 y su equipo. Su proposito es actuar como juez online de ejecucion para agentes encarnados en bucle cerrado: dado un historial reciente de fotogramas RGB y un prompt textual conciso, devuelve en un unico forward pass una probabilidad escalar calibrada entre 0 y 1 sobre dos comprobaciones en tiempo de ejecucion: finalizacion de subtarea (`comp`) y anomalia de ejecucion (`anom`).

El modelo resuelve un problema concreto de la robotica y la IA encarnada: determinar si un agente ha completado una subtarea o si su ejecucion se esta desviando, sin depender de la politica que controla al agente (es policy-agnostic). Es relevante porque permite monitorizacion en streaming con latencias muy bajas: 29,0 ms por comprobacion (34,5 FPS) en bucle cerrado y 52,4 ms (19,08 FPS) en consulta aislada sobre una unica GPU NVIDIA A800.

La arquitectura hereda la de Qwen3.5-4B (familia transformer multimodal con soporte image-text-to-text), con un presupuesto de 256x256 pixeles por fotograma y ventanas de 4 fotogramas (separados 0,5 s) para finalizacion o 8 fotogramas (separados 0,25 s) para anomalia. La licencia es de solo investigacion, heredada de los datasets de entrenamiento upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), fine-tune LoRA fusionado sobre Qwen/Qwen3.5-4B |
| Parametros totales | 5.174.964.736 (segun metadatos del Hub) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | research-only-upstream-inherited (uso no comercial, investigacion y evaluacion) |
| Formato de pesos | safetensors (3 shards, bfloat16) + decision_head.json |

## Arquitectura y entrenamiento

Glancer-4B parte de Qwen/Qwen3.5-4B y aplica un ajuste LoRA cuyos pesos se fusionan en el modelo base en el paso 12.000. La entrada combina fotogramas RGB recientes con un prompt de texto; la salida se obtiene en un unico forward pass mediante los logits de las letras de opcion `A` (token 32) y `B` (token 33), a los que se aplica un sesgo escalar por opcion almacenado en `decision_head.json` para calibrar la probabilidad. El modelo se entrena sobre una mezcla de corpus publicos de robotica, egocentricos, razonamiento visual y juicio textual, algunos con terminos no comerciales o share-alike (por ejemplo, CC BY-NC-SA 4.0).

La innovacion tecnica principal es el diseno como juez online policy-agnostic con dos regimenes de muestreo temporal: 4 fotogramas por vista nativa de camara separados 0,5 s (ventana [-1,5 s, 0 s]) para la comprobacion de finalizacion de subtarea, y 8 fotogramas separados 0,25 s (ventana [-1,75 s, 0 s]) para la deteccion de anomalias. El repositorio incluye un motor de inferencia en streaming (`StreamingGlancerJudge`) con aceleracion por CUDA graphs, que reduce la latencia de 52,4 ms en consulta aislada a 29,0 ms por comprobacion en bucle cerrado. No se han publicado detalles sobre el numero total de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Juicio de finalizacion de subtarea (`comp`): estima la probabilidad de que una subtarea robotica se haya completado a partir de 4 fotogramas RGB y un prompt textual.
- Deteccion de anomalias de ejecucion (`anom`): estima la probabilidad de que la ejecucion se haya desviado a partir de 8 fotogramas RGB y un prompt textual.
- Salida calibrada en un unico forward pass mediante logits de opcion `A`/`B` y sesgo escalar por opcion.
- Procesamiento de entrada multimodal image-text-to-text con presupuesto de 256x256 pixeles por fotograma.
- Inferencia en streaming con CUDA graphs para bucle cerrado.
- Compatible con la libreria `transformers` y con endpoints del Hub.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes multi-paso: no disponible como capacidad generica; su rol es precisamente el de juez externo de agentes encarnados.
- Capacidades multilingues: no disponible.
- Modo thinking, vision adicional o audio: no disponible.

## Casos de uso

- Monitorizacion de tareas de manipulacion robotica: el modelo se integra en el bucle de control de un brazo robotico para evaluar cada 0,5 s si la subtarea en curso (por ejemplo, "Place the drinking cup onto the ceramic plate") se ha completado, gracias a su latencia de 29,0 ms por comprobacion en streaming.
- Deteccion temprana de fallos en ejecucion: con ventanas de 8 fotogramas separados 0,25 s, el juez identifica desviaciones de la tarea (caidas de objetos, colisiones, agarres fallidos) y permite abortar o replanificar antes de que el error se propague.
- Orquestacion de agentes encarnados policy-agnostic: al no depender de la politica del agente, el mismo juez puede evaluar politicas heterogeneas (VLA, planificadores clasicos, politicas aprendidas) en una misma infraestructura de evaluacion.
- Evaluacion offline de datasets de robotica: el modelo puede puntuar trayectorias grabadas en corpus egocentricos o de robotica para construir metricas de exito y anomalia sin anotacion humana adicional.
- Filtrado y curacion de datos de demostracion: aplicar el juez sobre grabaciones para descartar episodios anomalos o etiquetar automaticamente el momento de finalizacion de cada subtarea antes de usarlos en entrenamiento.
- Sistemas de seguridad y supervision en tiempo real: como capa de supervision independiente que consume fotogramas de camara y emite una probabilidad de anomalia calibrada, util en celdas robotizadas o entornos colaborativos.
- Investigacion en juicios de ejecucion online: el modelo y su dataset asociado (Glancer-Anomaly-50K) sirven como linea base reproducible para comparar nuevos metodos de monitorizacion de agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento proporcionados son de latencia y throughput en inferencia:

| Metrica | Valor |
|---|---|
| Latencia en bucle cerrado (streaming, A800) | 29,0 ms por comprobacion (34,5 FPS) |
| Latencia en consulta aislada (A800) | 52,4 ms (19,08 FPS) |
| Hardware de medida | 1x NVIDIA A800 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 5.174.964.736 parametros en bfloat16 los pesos ocupan aproximadamente 10,4 GB (tamano del repo), por lo que se necesita al menos ese margen mas activaciones y buffers de imagen.
- GPU recomendadas: NVIDIA A800 (hardware de referencia usado por el autor); por tamano de pesos, tambien cabria en A100 40/80 GB, H100 y GPUs con 16 GB o mas si se dispone de cuantizacion, aunque no se han publicado pesos cuantizados.
- Cabe en consumer GPU: no confirmado; el repo solo publica bfloat16 y no hay builds GGUF ni cuantizaciones oficiales.
- Opciones de despliegue: paquete `glancer` (`GlancerJudge` y `StreamingGlancerJudge` con CUDA graphs), libreria `transformers`, y endpoints compatibles del Hub. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 29,0 ms/check (34,5 FPS) en streaming y 52,4 ms (19,08 FPS) en consulta aislada sobre una A800.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas frente a otros jueces de ejecucion o modelos vision-lenguaje de tamano comparable. La unica referencia estructural es el modelo base:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Glancer-4B | 5.174.964.736 | No disponible | research-only-upstream-inherited | Hugging Face (AlexLi0228/Glancer-4B) |
| Qwen/Qwen3.5-4B | No disponible en la informacion | No disponible | Apache-2.0 (segun la model card) | Hugging Face |

## Limitaciones y advertencias

- Licencia restringida: los pesos se publican solo para investigacion y evaluacion no comercial, y heredan las condiciones de Qwen3.5-4B y de los datasets upstream (algunos CC BY-NC-SA 4.0). No es apto para uso comercial sin revisar y cumplir todas las licencias implicadas.
- El modelo no es un generador de texto general: su salida esta disenada como probabilidad escalar sobre dos opciones (`A`/`B`), por lo que usarlo fuera de ese contrato requiere recalibracion.
- Riesgo de alucinacion: no se han publicado analisis de calibracion ni tasas de falsos positivos/negativos; la probabilidad se obtiene de logits de opcion con un sesgo escalar, sin garantia de calibracion fuera de la distribucion de entrenamiento.
- Dependencia del muestreo temporal: las ventanas de 4 fotogramas a 0,5 s y 8 fotogramas a 0,25 s estan fijadas por diseno; otros regimens de captura pueden degradar el rendimiento.
- Presupuesto visual reducido (256x256 pixeles por fotograma): objetos pequenos o detalles finos pueden no ser distinguibles.
- Idiomas soportados no disponibles; no se garantiza un comportamiento multilingue del prompt.
- Longitud de contexto no disponible, lo que limita planificar integraciones con historiales largos.
- Modelo con 0 descargas y 0 likes en el Hub en el momento de la consulta; el paper arXiv figura como "coming soon", por lo que no hay evaluacion independiente publicada.
- No se publican pesos cuantizados ni builds para motores de inferencia alternativos, lo que complica el despliegue fuera de GPUs de datacenter.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlexLi0228/Glancer-4B
- Pagina del proyecto: https://glancer-project.github.io
- Codigo: https://github.com/Jackie-Li-0228/Glancer
- Dataset de anomalias: https://huggingface.co/datasets/AlexLi0228/Glancer-Anomaly-50K
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper (arXiv): anunciado como "coming soon", sin enlace disponible
