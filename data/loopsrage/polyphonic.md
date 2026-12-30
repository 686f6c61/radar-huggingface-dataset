# loopsrage/Polyphonic

## Resumen
Polyphonic v12 es un modelo de lenguaje de generacion de texto de 853.120 parametros, desarrollado por el usuario loopsrage y entrenado desde cero, sin modelo base externo. Se trata de un modelo extremadamente pequeno, disenado para tareas acotadas de salida estructurada: generacion de JSON estricto, enrutamiento por reglas y, segun sus etiquetas, procesamiento OCR. Su proposito principal es resolver tareas de clasificacion y decision condicional con esquemas de salida personalizados, como enrutar peticiones HTTP segun codigos de estado o asignar niveles de servicios a partir de umbrales numericos. La arquitectura declarada es de tipo Llama, con pesos en safetensors y compatibilidad con transformers y text-generation-inference. Su relevancia actual es limitada fuera de nichos muy concretos: por su tamano, ocupa un espacio minimo en memoria y puede ejecutarse en CPU, lo que lo hace adecuado para inferencia embebida o pruebas de concepto de salidas JSON deterministas, aunque no compite en capacidades generales con modelos de miles de millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer causal), entrenado desde cero |
| Parametros totales | 853.120 |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens configurados; 6.126 tokens (7.355 bytes) verificados como efectivos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura de transformer causal de tipo Llama, con un total de 853.120 parametros y entrenamiento desde cero, sin partir de un modelo base preentrenado externo. La ventana de contexto configurada es de 8.192 tokens, aunque el propio autor indica que el contexto efectivo verificado es de 6.126 tokens (7.355 bytes). No se proporcionan detalles sobre el corpus de entrenamiento, el numero de tokens consumidos, la composicion del dataset ni la existencia de fases de ajuste como RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. Los usos de ejemplo de la model card emplean decodificacion greedy (do_sample=False) y fijan max_new_tokens, lo que sugiere que el modelo esta orientado a salidas cortas y deterministas.

## Capacidades
- Generacion de texto en formato JSON estricto, validable con json.loads.
- Enrutamiento condicional basado en reglas explicitas incluidas en el prompt (por ejemplo, mapear un codigo de estado a una accion y un valor float).
- Soporte de esquemas de salida personalizados con claves y conjuntos de valores enumerados definidos por el usuario.
- Capacidad declarada de OCR segun las etiquetas del repositorio, aunque sin documentacion tecnica ni ejemplos en la model card.
- Generacion determinista mediante decodificacion greedy, adecuada para pipelines que exigen repetibilidad.
- No consta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo de razonamiento (etiquetas think).
- Capacidades multilingues no disponibles: no se especifican idiomas soportados.

## Casos de uso
- Enrutamiento de peticiones HTTP: el modelo traduce codigos de estado (201, 429, 502) a acciones y puntuaciones float segun reglas indicadas en el prompt, como muestran los ejemplos de la model card.
- Asignacion de niveles de servicio: a partir de un gasto numerico y umbrales, devuelve el tier (basic o enterprise) y un peso float, util para logica de negocio embebida.
- Validacion de politicas en microservicios: puede actuar como componente ligero que convierte un estado estructurado en una decision JSON, con validacion mediante json.loads.
- Pruebas de concepto de salidas estructuradas: su tamano minimo permite ejecutarlo en CPU o en portatiles para prototipar esquemas JSON antes de escalar a modelos mayores.
- Clasificacion de eventos de cola o mensajeria: los ejemplos con acciones ack, queue y deadletter ilustran su uso para decidir el tratamiento de fallos en pipelines.
- Procesamiento OCR en entornos con recursos limitados: la etiqueta ocr sugiere su aplicacion en extraccion de texto o vision documental, aunque sin benchmarks ni documentacion que lo respalden.
- Control de despliegues: los ejemplos con acciones promote, pause y rollback indican su uso potencial como evaluador de estado con salida estructurada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: al tratarse de 853.120 parametros, los pesos en fp32 ocupan aproximadamente 3,4 MB, por lo que la inferencia cabe en cualquier GPU o incluso en CPU sin requisitos sustanciales.
- GPU recomendadas: no se indica ninguna en concreto; el codigo de ejemplo selecciona mps si esta disponible, despues cuda y, en ultimo caso, cpu.
- Compatibilidad con GPU de consumo: si, cualquier GPU consumer moderna e incluso modelos integrados son suficientes; el cuello de botella no sera la memoria.
- Opciones de despliegue: transformers, text-generation-inference (tag incluido) y endpoints compatibles; no se documentan integraciones con vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles; con 853.120 parametros y salidas tipicamente de hasta 64 tokens, la generacion deberia ser de milisegundos, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Polyphonic v12 (loopsrage) | 853.120 | 8.192 configurados / 6.126 efectivos | Sin benchmarks publicados | Apache 2.0 | Hugging Face (705 descargas) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de tamano o tarea similar en la documentacion proporcionada.

## Limitaciones y advertencias
- Tamano extremadamente reducido (853.120 parametros): no debe esperarse comprension general, razonamiento complejo ni generacion de texto largo fiable.
- Riesgo elevado de alucinacion o de salidas que no cumplen el esquema JSON fuera de los patrones de entrenamiento.
- El contexto efectivo verificado (6.126 tokens) es inferior a los 8.192 configurados; prompts largos pueden degradar el resultado.
- No se documentan sesgos conocidos ni datos de entrenamiento, por lo que no es posible evaluar su comportamiento fuera de dominio.
- No consta soporte de function calling ni de anillo de herramientas; la integracion con agentes requeriria validacion externa de la salida.
- Idiomas soportados no disponibles: no hay garantia de buen funcionamiento en castellano u otros idiomas.
- Licencia Apache 2.0 permite uso comercial y modificacion, con la obligacion de conservar avisos de licencia y atribucion.
- El repositorio indica un tamano de 0.0 GB, lo que dificulta verificar los artefactos publicados; conviene inspeccionar la lista de archivos antes de usarlo en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/loopsrage/Polyphonic
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
