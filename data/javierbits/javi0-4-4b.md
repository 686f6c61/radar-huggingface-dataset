# javierbits/Javi0.4-4B

## Resumen

Javi0.4-4B es un modelo multimodal de tipo image-text-to-text desarrollado por javierbits, derivado directamente de Javi0.3-4B mediante una edicion en el espacio de pesos (weight-space). Concretamente, la unica modificacion respecto al modelo base es la multiplicacion por 0.84 de la fila de embedding correspondiente al token 51187 (`=open_page`), un token unico en el tokenizador de Qwen3.5. No hay fine-tuning, ni nuevos datos, ni gradientes: el resto de pesos es byte a byte identico a Javi0.3-4B.

El modelo se presenta explicitamente como el control de 4B dentro del experimento Javi0.4, que aplica la misma edicion de fila a un modelo de mayor tamano. Su relevancia es metodologica: sirve para aislar el efecto de una unica direccion de embedding sobre el comportamiento agentico de busqueda y recuperacion tras fallos de herramientas. La torre de vision es la de Qwen3.5-4B, sin cambios, y la edicion afecta solo al modelo de lenguaje.

El modelo cuenta con 4.659.865.088 parametros (aproximadamente 4,66 mil millones) y se distribuye en safetensors bf16 en dos shards (8,8 GB), con tokenizer, ficheros de procesador y plantilla de chat. La licencia es Apache 2.0, heredada de Qwen3.5-4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Qwen3.5-4B; edicion en espacio de pesos sobre Javi0.3-4B |
| Parametros totales | 4.659.865.088 (aproximadamente 4,66B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 en safetensors; GGUF disponible en repo separado (Javi0.4-4B-GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, dos shards); GGUF en repo aparte |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.5-4B: un transformer multimodal con torre de vision para entrada image-text-to-text. Sobre esa base, javierbits publico Javi0.3-4B como fine-tune orientado a uso de herramientas y comportamiento agentico, y Javi0.4-4B es una edicion posterior de ese fine-tune. La unica intervencion en Javi0.4-4B es la modificacion de una fila de embedding: `embed_tokens[51187] *= 0.84`, donde el token 51187 corresponde a `=open_page`. Como la fila esta atada entre embeddings de entrada y de salida, la edicion reduce el logit de salida de ese token.

No se realizo entrenamiento adicional: no hay nuevos datos, ni gradientes, ni pasos de RLHF o DPO en esta version. La innovacion tecnica es precisamente el enfoque de edicion en espacio de pesos para modular la preferencia del modelo por una accion concreta (abrir una pagina) frente a otras rutas de herramienta. El modelo base declara tags de tool-use, agent y weight-space, y se ejecuta con thinking desactivado, temperatura 0.2, top-p 0.8 y top-k 20.

## Capacidades

- Generacion de texto conversacional en ingles.
- Entrada multimodal image-text-to-text (torre de vision de Qwen3.5-4B).
- Uso de herramientas (tool-use): el modelo esta orientado a decidir entre acciones como `web_search` y `open_page`.
- Comportamiento agentico multi-paso con recuperacion tras fallos de herramienta.
- Capacidad de seguir instrucciones y responder preguntas con busqueda web en el bucle.
- Compatible con endpoints (tag `endpoints_compatible`) y con la libreria transformers.
- Soporte de plantilla de chat con opcion de thinking desactivado (`enable_thinking=False`).
- Idiomas: solo ingles declarado.

## Casos de uso

- Agentes de busqueda web: el modelo puede decidir entre lanzar una busqueda o abrir una URL concreta, y la edicion de la fila `=open_page` modula esa eleccion; util en pipelines de investigacion automatizada donde interesa reducir la tendencia a abrir paginas innecesariamente.
- Recuperacion tras fallos de herramienta: con una tasa de recuperacion medida de 0.75 (n=12) frente a 0.58 del modelo base, es adecuado en flujos donde una API de busqueda puede devolver errores 403 o respuestas vacias y el agente debe reintentar con otra ruta.
- Control experimental y ablacion: sirve como referencia de 4B para medir el efecto aislado de una edicion de embedding en experimentos de interpretabilidad y edicion de pesos.
- Asistentes conversacionales en ingles con contexto de herramientas: integrable via transformers o llama.cpp para prototipos de chat con acceso a funciones.
- Evaluacion de robustez agentica: util para reproducir el banco eval-v3 con 175 semillas y comparar tasas de exito, enlaces inventados y bucles.
- Despliegue ligero en hardware consumer: al ser un modelo de aproximadamente 4,66B en bf16 o GGUF, puede ejecutarse en estaciones de trabajo y GPUs de gama alta consumer para demos de agentes.
- Analisis de imagenes con texto: al conservar la torre de vision de Qwen3.5-4B, puede procesar entradas image-text en tareas de descripcion o respuesta a preguntas visuales.

## Benchmarks y rendimiento

Datos de la model card sobre eval-v3 (175 semillas retenidas, 3 ejecuciones, fecha fijada 2026-10-07, resultados de busqueda en cache; jueces DeepSeek-V4.1-Flash-1017 y mimo-v26-dual):

| Metrica | Javi0.3-4B | Javi0.4-4B |
|---|---:|---:|
| core pass (media de jueces) | 0.50 [0.45, 0.55] | 0.56 [0.52, 0.61] |
| core pass (deepseek) | 0.64 | 0.74 |
| core pass (mimo) | 0.36 | 0.39 |
| recuperacion tras fallo de herramienta | 0.58 (n=12) | 0.75 (n=12) |
| enlaces inventados | 0.01 | 0.00 |
| bucles | 0.03 | 0.02 |

Diferencia pareada de core pass: +0.06 [0.03, 0.10] (deepseek +0.10 [0.05, 0.14], mimo +0.04 [0.00, 0.07]), bootstrap al 95% sobre 175 semillas. El intervalo de deepseek no toca cero; el de mimo lo roza. Las preguntas de conflicto bajan (0.26 frente a 0.40, n=7, direccional a ese tamano muestral); las preguntas no resolubles suben (0.55 frente a 0.32, n=10). Dos episodios de respuesta (2 semillas, uno por ejecucion) no tienen veredicto de deepseek por omision de la clave `tools` o `style` en el juez; ambas semillas se juzgan en las otras ejecuciones. Los episodios incompletos (7 en total) se puntuan 0 en core pass y se omiten por los jueces.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 9,3 GB de pesos (repo de 9,3 GB, dos shards de 8,8 GB), mas overhead de activaciones y KV cache.
- En cuantizacion GGUF (disponible en Javi0.4-4B-GGUF) puede reducirse por debajo de los 4-5 GB segun el nivel de cuantizacion.
- GPU recomendadas: A100 o H100 para bf16 con contexto largo; RTX 4090 (24 GB) para bf16 con margen; GPUs consumer de 8-12 GB viables con GGUF cuantizado.
- Cabe en GPU consumer: si, en RTX 4090 en bf16 y en GPUs de 8-12 GB con GGUF.
- Opciones de despliegue: transformers (`AutoModelForImageTextToText`), llama.cpp, lmdeck (`lmdeck use javi0.4-4b`), y endpoints compatibles.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Javi0.4-4B | 4,66B | no disponible | Multimodal agentico con edicion de pesos | Apache 2.0 | Hugging Face |
| Javi0.3-4B | no disponible | no disponible | Multimodal agentico (base del anterior) | Apache 2.0 | Hugging Face |
| Javi0.4-2B | no disponible | no disponible | Version 2B del mismo experimento | Apache 2.0 | Hugging Face |
| Qwen3.5-4B | no disponible | no disponible | Multimodal base original | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos externos a la familia Javi en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles de forma declarada; el rendimiento en otros idiomas no esta documentado.
- La ganancia medida (+0.06 en core pass) no puede atribuirse de forma aislada a la fila `=open_page`; el propio autor lo indica.
- Persiste una brecha de recuperacion en la ruta `webfetch`/`web_fetch` que la edicion no corrige.
- Riesgo de alucinacion: aunque los enlaces inventados bajan a 0.00, la metrica se midio sobre un conjunto concreto y no garantiza ausencia de alucinaciones en produccion.
- El rendimiento en preguntas de conflicto empeora (0.26 frente a 0.40, n=7), con muestra pequena y resultado direccional.
- Es un modelo de control experimental, no un modelo de produccion pulido; conviene evaluar en el dominio propio antes de desplegar.
- Licencia Apache 2.0 permite uso comercial, heredada de Qwen3.5-4B; verificar obligaciones de atribucion.
- Longitud de contexto no documentada en la informacion disponible.
- El modo thinking debe desactivarse segun la model card; el comportamiento con thinking activado no esta evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/javierbits/Javi0.4-4B
- GGUF: https://huggingface.co/javierbits/Javi0.4-4B-GGUF
- Modelo base y 4B recomendado: https://huggingface.co/javierbits/Javi0.3-4B
- Experimento 2B: https://huggingface.co/javierbits/Javi0.4-2B
- Qwen3.5-4B (origen de la licencia y torre de vision): https://huggingface.co/Qwen/Qwen3.5-4B
