# Blam23/DoubleAgent

## Resumen

DoubleAgent es un modelo publicado en Hugging Face por el usuario Blam23 bajo licencia MIT. Por los metadatos disponibles (los datasets referenciados son `deepset/prompt-injections` y `xTRam1/safe-guard-prompt-injection`), se trata de un modelo orientado a la deteccion y mitigacion de inyecciones de prompt, es decir, un clasificador o guardrail de seguridad para aplicaciones basadas en modelos de lenguaje.

La informacion publica es extremadamente limitada: el repositorio tiene un tamano de 0.0 GB, no declara pipeline, no especifica idiomas soportados y no incluye ningun contenido en la model card mas alla de los campos de licencia y datasets. No se dispone de datos sobre arquitectura, numero de parametros, longitud de contexto ni proceso de entrenamiento.

Por tanto, esta ficha debe interpretarse como una descripcion de un artefacto en fase muy temprana o incompleta. Su relevancia potencial radica en el area de seguridad de LLM (prompt injection), pero sin especificaciones tecnicas publicadas no es posible evaluar su calidad ni recomendarlo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio figura con 0.0 GB) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo. No hay datos sobre el tipo de transformer, numero de capas, dimensiones ocultas ni mecanismos de atencion. Tampoco se especifica si se trata de un modelo generativo, un clasificador de secuencias o un componente de filtrado.

Respecto al entrenamiento, la unica informacion disponible son los datasets referenciados en los metadatos: `deepset/prompt-injections` y `xTRam1/safe-guard-prompt-injection`. Ambos son conjuntos de datos publicos empleados habitualmente para entrenar y evaluar detectores de inyeccion de prompt. Se desconoce el numero de tokens de entrenamiento, la composicion exacta del dataset, si hubo ajuste fino supervisado, RLHF o DPO, y cualquier innovacion tecnica asociada.

## Capacidades

- No se han documentado capacidades especificas en la model card.
- Por los datasets de entrenamiento referenciados, la funcion prevista parece ser la deteccion de intentos de inyeccion de prompt (prompt injection) en entradas de usuario.
- No hay evidencia publicada de soporte de tool calling, function calling ni razonamiento multi-paso.
- No se especifican capacidades multilingues.
- No se indica soporte de modos especiales (thinking mode, vision, audio).

## Casos de uso

- Filtrado de entradas en un chatbot: si el modelo funciona como clasificador de inyecciones, podria colocarse delante de un LLM para bloquear prompts maliciosos antes de que lleguen al modelo principal. La idoneidad no puede confirmarse sin benchmarks.
- Guardrail en pipelines RAG: permitiria inspeccionar las consultas del usuario antes de recuperar documentos, reduciendo el riesgo de manipulacion del contexto. Requiere validacion previa del modelo.
- Moderacion en APIs publicas: como capa adicional de defensa en endpoints expuestos a terceros, aunque su licencia MIT facilita la integracion, la falta de documentacion obliga a una evaluacion propia.
- Investigacion en seguridad de LLM: util como punto de partida reproducible para experimentar con deteccion de prompt injection sobre los datasets citados.
- Evaluacion comparativa de guardrails: podria servir como baseline en estudios que comparen clasificadores de inyeccion, siempre que se midan sus metricas de forma independiente.
- Prototipado academico: por su licencia permisiva y su orientacion a un problema concreto, es apto para experimentos docentes sobre defensas frente a inyecciones, con la advertencia de que no hay garantias de rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible, al desconocerse el tamano del modelo.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; dependera del formato de pesos, que tampoco se especifica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se dispone de datos de parametros, contexto ni rendimiento del modelo, y no se han identificado en la informacion proporcionada alternativas concretas con las que compararlo de forma rigurosa.

## Limitaciones y advertencias

- La model card no contiene descripcion funcional: se desconoce que hace exactamente el modelo y como debe invocarse.
- El repositorio figura con 0.0 GB, lo que sugiere que los pesos podrian no estar subidos o que el artefacto esta incompleto.
- No hay informacion sobre sesgos, tasas de falsos positivos o robustez frente a ataques adversariales.
- Riesgo de alucinacion y de comportamiento impredecible no evaluado.
- No se especifican idiomas soportados; el rendimiento en castellano es desconocido.
- La licencia MIT permite uso comercial, pero la ausencia de documentacion y de garantias hace desaconsejable su uso en produccion sin una evaluacion propia exhaustiva.
- Cualquier despliegue como guardrail de seguridad exige validar su tasa de deteccion y de falsos positivos sobre datos propios antes de confiar en el.

## Enlaces

- Hugging Face: https://huggingface.co/Blam23/DoubleAgent
- Dataset deepset/prompt-injections: https://huggingface.co/datasets/deepset/prompt-injections
- Dataset xTRam1/safe-guard-prompt-injection: https://huggingface.co/datasets/xTRam1/safe-guard-prompt-injection
