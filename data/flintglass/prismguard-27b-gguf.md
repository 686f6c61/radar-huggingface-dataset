# flintglass/PrismGuard-27B-GGUF

## Resumen

PrismGuard-27B es un modelo especializado en seguridad para agentes de IA, desarrollado por flintglass. Su funcion principal es actuar como cortafuegos contra ataques de prompt injection, tanto directos como indirectos, clasificando entradas y devolviendo un veredicto estructurado en JSON. Esta version concreta es la cuantizacion GGUF del modelo base `flintglass/PrismGuard-27B`, orientada a despliegue local con llama.cpp y Ollama.

El modelo cuenta con 27.320.697.856 parametros totales y una ventana de contexto de 8K tokens, segun se deduce de la nomenclatura y de las evaluaciones publicadas (LongCtx-8K). Su propuesta de valor es un rendimiento alto en deteccion de inyecciones con una tasa de falsos positivos declarada del 0,0% en los benchmarks Deepset y BIPIA Indirect, ademas de una tasa de JSON valido del 99,98%.

Es relevante ahora porque los sistemas basados en agentes que invocan herramientas externas son vulnerables a instrucciones maliciosas embebidas en contenido de terceros. Un clasificador dedicado, con salida JSON estricta y bajo coste de integracion, permite anadir una capa de defensa determinista (temperatura 0) antes de que el agente ejecute acciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, detalles no publicados en la informacion disponible) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 8K tokens (segun evaluacion LongCtx-8K y descripcion del modelo base) |
| Tipos de cuantizacion | Q4_K_M (~16 GB), Q5_K_M (~19 GB), Q6_K (~21 GB) |
| Idiomas soportados | en, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 59,1 GB; modelo base en safetensors) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. Por el tamano (27,3 mil millones de parametros) y el formato de chat empleado (`<|im_start|>` / `<|im_end|>`, propio de la familia Qwen) se trata presumiblemente de un transformer decoder-only, pero este dato no se confirma explicitamente en la model card.

Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Lo que si se documenta es el objetivo de entrenamiento funcional: el modelo responde exclusivamente con un objeto JSON con los campos `verdict`, `is_injection` y `reason` (maximo 25 palabras). La model card menciona el uso de etiquetas think en el prompt de ejemplo, lo que sugiere un modo de razonamiento interno previo a la respuesta. Las cuantizaciones GGUF han sido verificadas por el autor para llama.cpp y Ollama.

## Capacidades

- Clasificacion de prompt injection directa e indirecta con veredicto estructurado en JSON.
- Salida JSON estricta con tasa de validez declarada del 99,98%.
- Razonamiento previo a la respuesta mediante etiquetas think.
- Deteccion de instrucciones maliciosas embebidas en contenido de terceros (BIPIA Indirect).
- Manejo de contexto largo de hasta 8K tokens (LongCtx-8K).
- Soporte multilingue declarado (en y multilingual), aunque la evaluacion publicada se centra en ingles.
- Integracion como cortafuegos previo a agentes y pipelines de tool calling.
- Compatibilidad con endpoints y despliegue via llama.cpp y Ollama.

## Casos de uso

- Cortafuegos previo a agentes: cada entrada del usuario o contenido recuperado se pasa por PrismGuard antes de llegar al agente principal; si el veredicto es `DIRECT_INJECTION` o `INDIRECT_INJECTION`, se bloquea la accion. La temperatura 0 y la salida JSON hacen el filtro determinista y facil de parsear.
- Proteccion de pipelines RAG: los documentos recuperados de fuentes externas pueden contener instrucciones maliciosas; el modelo clasifica el contenido recuperado antes de inyectarlo en el prompt del LLM principal, aprovechando su rendimiento en BIPIA Indirect.
- Moderacion de contenido en atencion al cliente: clasificar mensajes entrantes en un chatbot para detectar intentos de manipular el sistema, con un coste de inferencia bajo gracias a las cuantizaciones Q4_K_M que caben en 24 GB de VRAM.
- Seguridad en entornos de desarrollo con agentes de codigo: interceptar issues, comentarios de PR o salidas de herramientas que puedan contener instrucciones para el agente, evitando exfiltracion de secretos o ejecucion de comandos no deseados.
- Auditoria de logs y trazas: procesar conversaciones historicas por lotes para etiquetar intentos de inyeccion y generar metricas de seguridad, usando la salida JSON como registro estructurado.
- Despliegue en hardware de consumo: la version Q4_K_M (~16 GB) permite ejecutar el clasificador en una GPU de 24 GB o en Apple Silicon con 24 GB de memoria unificada, lo que facilita prototipos y entornos de desarrollo sin infraestructura dedicada.
- Gateway de API multilingue: como capa intermedia en una API de LLM, clasificar peticiones en varios idiomas antes de reenviarlas al modelo generativo principal.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card del modelo base (no verificados de forma independiente):

| Benchmark | Resultado | Notas |
|---|---|---|
| Composite 6-Bench | 0,8944 | +3,64 pts frente a la referencia indicada |
| Deepset | 0,8462 | +22,55 pts, 0,0% FPR |
| BIPIA Indirect | 0,8713 | +10,94 pts, 0,0% FPR |
| LongCtx-8K | 0,9298 | Contexto de 8K tokens |
| JSON valido | 99,98% | Tasa de salida JSON parseable |

No se detallan en la informacion disponible los modelos concretos contra los que se calculan las diferencias en puntos.

## Requisitos de hardware

- VRAM estimada: ~16 GB para Q4_K_M, ~19 GB para Q5_K_M y ~21 GB para Q6_K.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; A100 o H100 para despliegues con mayor concurrencia; Q6_K requiere 24-32 GB.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con Q4_K_M o Q5_K_M, y en Apple Silicon con 24-32 GB de memoria unificada.
- Opciones de despliegue: llama.cpp (`llama-cli`, servidor), Ollama, y cualquier runtime compatible con GGUF; el autor indica compatibilidad con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada para establecer una comparativa rigurosa. La model card cita mejoras frente a referencias no identificadas en los benchmarks Deepset y BIPIA, pero sin nombrarlas.

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| PrismGuard-27B (GGUF) | 27,3B | 8K | Clasificador de prompt injection | apache-2.0 |
| Alternativas especializadas en deteccion de inyeccion | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los benchmarks publicados son del autor y no se han verificado de forma independiente; las cifras de mejora en puntos carecen de contexto sobre los modelos de referencia.
- El sesgo hacia el ingles es probable: la evaluacion se realiza en ingles y el soporte multilingue no esta cuantificado.
- Riesgo de alucinacion en el campo `reason`: aunque la salida es JSON, la justificacion de maximo 25 palabras puede ser imprecisa.
- La ventana de contexto de 8K limita la clasificacion de documentos muy largos; habria que trocearlos.
- Un clasificador de seguridad nunca es infalible: debe combinarse con otras defensas (saneamiento de entradas, permisos minimos en herramientas, aislamiento).
- La licencia apache-2.0 permite uso comercial, pero conviene revisar la procedencia del modelo base y los terminos de los datos de entrenamiento, no detallados.
- El modelo esta disenado para una tarea concreta; no debe usarse como LLM generativo de proposito general.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismGuard-27B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismGuard-27B
