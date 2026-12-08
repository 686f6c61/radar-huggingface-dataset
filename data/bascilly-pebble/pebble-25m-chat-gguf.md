# bascilly-pebble/Pebble-25M-Chat-GGUF

## Resumen

Pebble-25M-Chat-GGUF es la distribucion en formato GGUF del modelo Pebble-25M-Chat, un modelo de lenguaje de tipo chat de tan solo 24,5 millones de parametros desarrollado por bascilly AI. El repositorio analizado es un espejo oficial de la suborganizacion bascilly-pebble del repositorio original de bascilly-ai, y no introduce cambios en pesos ni arquitectura. Su interes principal radica en su tamano extremadamente reducido, que lo situa en la categoria de modelos ejecutables en cualquier dispositivo, incluso en CPU y en hardware de muy bajos recursos.

El modelo emplea una arquitectura hibrida con una proporcion 3:1 entre capas Mamba2 y capas de atencion, una combinacion que busca reducir el coste computacional y de memoria asociado a la atencion clasica manteniendo la capacidad de modelado de secuencias. Esta orientado a generacion de texto conversacional y declara soporte unicamente para ingles. La cuantizacion en GGUF facilita su despliegue en herramientas como llama.cpp u Ollama.

Su relevancia actual es la de un modelo de referencia para experimentacion, prototipado rapido y entornos con restricciones severas de memoria, mas que un candidato para tareas de razonamiento complejo. La informacion publicada sobre datos de entrenamiento, contexto y benchmarks es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba2 + atencion (proporcion 3:1 Mamba2:Attention) |
| Parametros totales | 24.486.710 (24,5 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no disponibles) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 0,1 GB) |

## Arquitectura y entrenamiento

La arquitectura es un modelo hibrido que intercala capas Mamba2 y capas de atencion en una proporcion 3:1, segun la model card. Mamba2 es una familia de modelos de espacio de estados (SSM) que procesa secuencias con coste lineal en lugar del coste cuadratico de la atencion, lo que resulta especialmente ventajoso en modelos pequenos y en despliegues con memoria limitada. La combinacion con capas de atencion busca compensar las limitaciones de los SSM puros en tareas que requieren recuperacion precisa de informacion dentro del contexto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones adicionales como decodificacion especulativa. La model card del repositorio es un espejo y remite integramente al repositorio original de bascilly-ai para cualquier detalle de entrenamiento.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a tareas de chat.
- Modelado de secuencias con coste lineal gracias a las capas Mamba2.
- Ejecucion en entornos de muy bajos recursos por su tamano de 24,5 M de parametros.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: limitadas al ingles declarado.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Prototipado rapido de pipelines de generacion de texto: permite validar integraciones de inferencia y formateo de prompts sin consumir recursos de GPU, al ser ejecutable en CPU.
- Educacion y experimentacion con arquitecturas hibridas: util para estudiar el comportamiento de una mezcla 3:1 Mamba2:atencion en un modelo de escala manejable.
- Despliegue en dispositivos embebidos o de bajas prestaciones: su tamano de 24,5 M de parametros y su formato GGUF permiten ejecutarlo en hardware con memoria muy limitada.
- Generacion de respuestas cortas en ingles para asistentes simples: adecuado para tareas de conversacion acotada donde no se requiere razonamiento profundo.
- Pruebas de integracion con llama.cpp u Ollama: sirve como modelo de humo para validar el flujo de carga y generacion antes de pasar a modelos mayores.
- Filtrado o clasificacion ligera de texto: puede emplearse como base para tareas de etiquetado simple en ingles, siempre con validacion previa de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cuantizaciones GGUF de baja precision; el repo completo ocupa 0,1 GB.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer (por ejemplo, GTX 1050 o superior) es mas que suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Pebble-25M-Chat | 24,5 M | no disponible | Apache 2.0 | GGUF |
| Modelos de chat de menos de 100 M | no disponible | no disponible | no disponible | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para establecer una comparativa con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Con 24,5 M de parametros, la capacidad de razonamiento, el conocimiento factual y la coherencia en conversaciones largas son muy limitadas en comparacion con modelos de mayor escala.
- Solo soporta ingles; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Riesgo elevado de alucinacion y de respuestas incoherentes, especialmente en tareas que requieren conocimiento del mundo.
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- La longitud de contexto no esta documentada, lo que dificulta planificar su uso en produccion.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la ausencia de benchmarks y de documentacion de entrenamiento desaconseja su uso en produccion sin una evaluacion propia previa.
- El repositorio es un espejo; conviene consultar el repositorio original de bascilly-ai para obtener informacion actualizada.

## Enlaces

- Repositorio Hugging Face (espejo): https://huggingface.co/bascilly-pebble/Pebble-25M-Chat-GGUF
- Repositorio original: https://huggingface.co/bascilly-ai/Pebble-25M-Chat-GGUF
- Organizacion bascilly AI: https://huggingface.co/bascilly-ai
