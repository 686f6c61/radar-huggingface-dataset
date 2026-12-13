# kelloggt/Inkling-2-Mini-Zap

## Resumen

Inkling 2 Mini · Zap es un adaptador de tipo residual publicado por el usuario kelloggt sobre el modelo base thinkingmachines/Inkling-2-Mini. Su funcion no es mejorar la generacion de texto, sino dotar al modelo de una capacidad operativa concreta: liberar de forma selectiva partes de su memoria de trabajo (la cache de atencion) durante una tarea, conservando solo la informacion relevante (una nota de progreso, el resultado de una herramienta) y descartando miles de tokens que ya no son utiles. El adaptador se distribuye como arrays NPZ personalizados para MLX, no como pesos PEFT estandar.

El repositorio incluye tres artefactos: `autonomy/memory-head.npz`, que actua como cabecera de decision para iniciar una llamada de liberacion de memoria en conversacion; dos ficheros en `focused-desk/` que soportan una herramienta opcional de consejo para tareas de despacho; y `endurance/mixed.e10.npz`, un adaptador residual de 5.216.688 parametros entrenado para el experimento de resistencia con memoria acotada. Los adaptadores usan ganchos distintos y deben cargarse de uno en uno.

La relevancia del proyecto es experimental: propone un mecanismo de gestion de memoria en tiempo de inferencia que modifica la cache de atencion en vivo, algo que los cargadores PEFT genericos y las APIs de inferencia alojadas no soportan. Requiere un runner local propio (Zap) sobre Apple Silicon con macOS 15 o superior y oMLX 0.8.6rc1, ademas del checkpoint base distribuido por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador residual sobre transformer (modelo base Inkling-2-Mini); modifica la cache de atencion en tiempo de inferencia |
| Parametros totales | 5.216.688 (adaptador `endurance/mixed.e10.npz`); resto de adaptadores no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en el adaptador; el estudio usa un objetivo suave de 8.192 tokens vivos |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (adaptadores y codigo); el modelo base y dependencias conservan sus propios terminos |
| Formato de pesos | NPZ (arrays MLX personalizados); no compatible con safetensors ni GGUF |

## Arquitectura y entrenamiento

El adaptador `endurance/mixed.e10.npz` es un modulo residual de 5,2 millones de parametros que lee seis estados internos del modelo base, los ultimos 80 tokens de la peticion en curso y una medida de uso de memoria. Con esa entrada decide que tokens conservar y cuales liberar de la cache de atencion activa. El adaptador `autonomy/memory-head.npz` funciona de forma distinta: lee la segunda y tercera pasada por las capas compartidas de Inkling y ajusta la puntuacion para iniciar una llamada de liberacion; los argumentos los elige el propio modelo base.

El entrenamiento se realizo sobre ejemplos generados de uso de herramientas, retencion selectiva, presion de memoria variable y referencias a fuentes. No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica central es la manipulacion directa de la cache de atencion durante la inferencia, validada por un runner local (Zap) que comprueba cada llamada antes de aplicarla.

## Capacidades

- Liberacion selectiva de memoria: el modelo puede mantener una nota de progreso o un resultado de herramienta y descartar miles de tokens en una sola llamada.
- Uso de herramientas (tool use): entrenado explicitamente con ejemplos de invocacion y retencion de resultados de herramientas.
- Razonamiento multi-paso con memoria acotada: el experimento de resistencia simula tareas prolongadas (hasta 12 dias simulados) con reinicios de proceso.
- Retencion por referencia: puede retirar tickets antiguos y conservar un fichero original por referencia.
- Herramienta de consejo opcional para tareas de despacho (adaptadores de `focused-desk/`).
- Capacidades del modelo base (generacion, razonamiento, codigo) heredadas de thinkingmachines/Inkling-2-Mini, no documentadas en esta ficha.
- Soporte multilingue limitado al ingles segun la etiqueta de idioma del repositorio.

## Casos de uso

- Agentes de larga duracion con contexto acotado: en pipelines donde la ventana crece sin control, el adaptador permite liberar tokens obsoletos y mantener solo el estado relevante, reduciendo el coste de atencion.
- Gestion de tickets o incidencias: el experimento de escritorio de despacho simulado (660 trabajos completados de 660) demuestra el patron de retirar tickets antiguos y conservar referencias a ficheros originales.
- Atencion al cliente multi-turno con herramientas: el modelo puede conservar el resultado de una consulta a una API y descartar el resto de la conversacion intermedia, manteniendo el hilo util.
- Investigacion sobre gestion de memoria en LLM: el codigo y los adaptadores sirven como banco de pruebas reproducible para estudiar politicas de retencion y liberacion en la cache de atencion.
- Tareas de recuperacion con referencias a fuentes: el adaptador `endurance` fue entrenado con ejemplos de referencias a fuentes, adecuado para flujos que citan documentos y deben conservar punteros en lugar del contenido completo.
- Despliegue local en Apple Silicon para prototipado: el runner Zap permite experimentar con estas politicas de memoria en un Mac con macOS 15 o superior, sin depender de APIs alojadas.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Trabajos de despacho completados | 660 de 660 |
| Preguntas de seguimiento respondidas | 186 de 197 |
| Preguntas sobre ficheros de un solo uso | 131 planteadas, 10 falladas |
| Preguntas de archivo | 66 planteadas, 1 fallada |
| Tokens liberados en el estudio | 919.094 |
| Objetivo suave de tokens vivos | 8.192 |
| Reinicios de proceso | 2 |
| Decodificacion | Greedy |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores corresponden exclusivamente al experimento de resistencia descrito en la model card y no son extrapolables a otros escenarios.

## Requisitos de hardware

- Plataforma objetivo: Apple Silicon con macOS 15 o superior y oMLX 0.8.6rc1.
- No se especifican requisitos de VRAM ni de memoria unificada en la informacion disponible.
- GPU recomendadas: no disponible; el runner actual esta orientado a Apple Silicon, no a A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no documentada.
- Opciones de despliegue: exclusivamente el runner Zap (repositorio github.com/tkellogg/zap) con las banderas `--pin --locator` para el adaptador de resistencia. Los cargadores PEFT genericos, vLLM, llama.cpp, Ollama y TGI no soportan las operaciones de cache necesarias.
- Latencia y throughput: no disponibles.
- Requiere el checkpoint base thinkingmachines/Inkling-2-Mini en la revision 1fb4134b9a74f9681054f4ef82e4bf1f458a2337, distribuido por separado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling 2 Mini · Zap (este) | 5,2 M (adaptador) | No disponible (objetivo 8.192 tokens vivos) | Gestion selectiva de cache de atencion | Apache 2.0 (adaptador) | Hugging Face + GitHub |
| thinkingmachines/Inkling-2-Mini | No disponible | No disponible | Modelo base sin gestion de memoria | Terminos propios | Hugging Face |
| Adaptadores PEFT estandar (LoRA) | Variable | Limitado por el modelo base | Ajuste fino de pesos | Segun autor | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada. La comparativa con alternativas de la misma categoria (mecanismos de gestion de memoria en inferencia) no esta disponible.

## Limitaciones y advertencias

- El resultado de 660 de 660 trabajos aplica unicamente a ese experimento concreto; no es una garantia de rendimiento general.
- Se fallaron 10 de 131 preguntas sobre ficheros de un solo uso y 1 de 66 preguntas de archivo: es necesario verificar los detalles criticos contra las fuentes.
- Borrar tokens activos no elimina de forma segura la informacion previa: los estados supervivientes, checkpoints, transcripciones y registros de herramientas pueden retenerla.
- El chat ordinario protege los turnos del usuario, por lo que su memoria puede crecer sin control.
- Los adaptadores usan ganchos distintos y deben cargarse de uno en uno; cargarlos juntos no esta soportado.
- No compatible con cargadores PEFT genericos ni con APIs de inferencia alojadas.
- Idioma limitado al ingles.
- El modelo base y las dependencias conservan sus propios terminos, que pueden restringir el uso comercial aunque el adaptador sea Apache 2.0.
- Riesgo de alucinacion y sesgos del modelo base: no documentados en la informacion disponible.
- Proyecto experimental con 0 descargas y 0 likes en el momento de la consulta; sin validacion externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/kelloggt/Inkling-2-Mini-Zap
- Repositorio del runner Zap: https://github.com/tkellogg/zap
- Instrucciones para agentes: https://github.com/tkellogg/zap/blob/main/AGENT-INSTALL.md
- Receta de entrenamiento: https://github.com/tkellogg/zap/tree/main/zap/study/endurance
- Checkpoint base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/1fb4134b9a74f9681054f4ef82e4bf1f458a2337
