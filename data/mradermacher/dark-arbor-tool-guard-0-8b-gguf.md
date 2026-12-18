# mradermacher/dark-arbor-tool-guard-0.8b-GGUF

## Resumen

`dark-arbor-tool-guard-0.8b-GGUF` es una coleccion de cuantizaciones GGUF estaticas generadas por el usuario mradermacher a partir del modelo base `Trelis/dark-arbor-tool-guard-0.8b`. Se trata, por tanto, de una ficha de redistribucion en formato GGUF y no de un modelo entrenado desde cero: el autor original del checkpoint es Trelis y mradermacher solo realiza la conversion y cuantizacion.

El modelo base tiene 0,8 mil millones de parametros y, por su nombre, esta orientado a la proteccion o validacion de llamadas a herramientas (tool calling) en flujos de agentes. Es relevante porque los modelos pequenos especializados en tareas de guardarrail permiten ejecutar verificaciones de seguridad o validacion de argumentos en local, con latencia baja y sin depender de APIs externas.

La informacion disponible es minima: no hay model card descriptiva, ni licencia declarada, ni idiomas, ni datos de entrenamiento o benchmarks. Esta ficha documenta lo que se puede verificar y marca explicitamente como no disponible todo lo demas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de 0,8B; familia no especificada) |
| Parametros totales | 0,8 mil millones (segun el nombre del repositorio) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas; convert_type: hf) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base `Trelis/dark-arbor-tool-guard-0.8b`: no se especifica si es un transformer denso, MoE o hibrido, ni el numero de capas, dimensiones o mecanismo de atencion. Tampoco hay datos sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

Lo unico verificable es el proceso de cuantizacion: la model card indica `quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf` y una lista de 12 variantes de cuantizacion generadas con llama.cpp. No se indica si se omitio el tensor `mmproj` (`skip_mmproj` vacio), lo que sugiere que no hay proyector multimodal, aunque no es concluyente.

## Capacidades

- Generacion de texto: capacidad basica esperable en un modelo de 0,8B, aunque no documentada.
- Tool calling / function calling: el nombre del modelo (`tool-guard`) sugiere especializacion en validacion o proteccion de llamadas a herramientas, pero no hay documentacion que lo confirme.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Razonamiento, codigo y matematicas: no disponible.

## Casos de uso

- Validacion de argumentos en agentes: un modelo de 0,8B puede actuar como filtro previo que comprueba si los parametros de una llamada a herramienta cumplen el esquema esperado antes de ejecutarla, reduciendo ejecuciones erroneas en pipelines de agentes.
- Guardarrail de seguridad en tool calling: integrado como paso intermedio entre el LLM principal y las herramientas reales, podria bloquear llamadas potencialmente peligrosas (borrado de ficheros, peticiones a dominios no permitidos) con latencia de milisegundos.
- Clasificacion rapida de intenciones: al ser un modelo pequeno, es adecuado para enrutar peticiones de usuario hacia la herramienta o el flujo correcto en arquitecturas multi-agente.
- Despliegue en local y edge: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo en CPU o en GPUs de consumo con poca VRAM, util para entornos sin acceso a la nube.
- Prototipado de pipelines de agentes: sirve para iterar rapidamente sobre logicas de validacion antes de sustituir el componente por un modelo mayor o por reglas deterministas.
- Evaluacion comparativa de cuantizaciones: la disponibilidad de 12 variantes (desde Q2_K hasta f16) permite medir el impacto de la cuantizacion en la precision de la tarea de guardarrail sobre un mismo checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; como referencia orientativa para un modelo de 0,8B, las cuantizaciones Q4 rondarian 0,5-0,7 GB y la variante f16 en torno a 1,6 GB, sin contar overhead de contexto.
- GPU recomendadas: no disponible. Por tamano, cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) seria suficiente; tambien cabe en CPU.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con 2 GB o mas de VRAM para cuantizaciones Q4-Q8.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF (llama-cpp-python, text-generation-webui). vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de rendimiento ni caracteristicas del modelo base que permitan una comparacion rigurosa con alternativas de la misma categoria (modelos de 0,8B especializados en tool calling).

## Limitaciones y advertencias

- Ausencia total de model card: no hay informacion sobre entrenamiento, datos, sesgos ni evaluaciones, lo que impide auditar el comportamiento del modelo.
- Licencia no declarada: no se puede asumir uso comercial permitido; es necesario consultar el repositorio del modelo base `Trelis/dark-arbor-tool-guard-0.8b` antes de cualquier uso en produccion.
- Riesgo de alucinacion: inherente a modelos de 0,8B, especialmente en tareas de validacion donde un falso negativo puede tener consecuencias de seguridad.
- Contexto e idiomas desconocidos: no se puede garantizar el soporte de conversaciones largas ni de castellano.
- Cuantizaciones agresivas (Q2_K, Q3_K_S): pueden degradar notablemente la precision en tareas de clasificacion o validacion; se recomienda Q4_K_M o superior para uso real.
- Repositorio sin descargas ni likes: no hay evidencia de uso en la comunidad ni de validacion externa.
- Es una redistribucion: los problemas de calidad o licencia deben resolverse en el modelo base, no en esta copia GGUF.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/dark-arbor-tool-guard-0.8b-GGUF
- Modelo base: https://huggingface.co/Trelis/dark-arbor-tool-guard-0.8b
