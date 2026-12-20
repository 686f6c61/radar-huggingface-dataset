# AbusedCookies/Muse-Glimmer-1.5-30B-Uncensored-MLX-oQ2e

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-MLX-oQ2e es una cuantizacion mixta de muy baja precision (objetivo de 2 bits) del modelo denso Muse-Glimmer 1.5 30B de Meta, distribuida por el usuario AbusedCookies en formato MLX para Apple Silicon. El paquete parte del checkpoint BF16 original de Meta (commit 4bc2b4050e) y le aplica un adaptador rank-one revisado de Atomic Chat (escala 1.1, fila residual 32) orientado a reducir rechazos, seguido de la cuantizacion mejorada de oMLX con 128 secuencias de calibracion de 512 tokens y tamano de grupo 64.

El modelo base es un transformer denso de 52 capas con un codificador de percepcion Glimmer 1.5 y plantilla de chat propia, orientado a tareas de imagen-texto a texto y conversacion. El checkpoint ocupa 14,29 GB de pesos (13,31 GiB) y esta pensado para ejecutarse en memoria unificada de Apple Silicon mediante oMLX. No incluye el drafter especulativo separado del modelo original.

Su relevancia practica es limitada pero concreta: permite probar un modelo de 30B en equipos Apple con memoria unificada moderada, a costa de una perdida de precision reconocida por el propio autor, que recomienda comparar contra la variante oQ4e antes de confiar en esta build. La modificacion de comportamiento de rechazo anade implicaciones legales y de seguridad que conviene revisar antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 52 capas con codificador de percepcion Glimmer 1.5 |
| Parametros totales | No disponible (el recuento de parametros del repo esta sin verificar; el nombre indica 30B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX mixed-precision con objetivo de 2 bits (oQ2e), grupo por defecto de 64 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con politica de uso de Meta adicional) |
| Formato de pesos | safetensors en formato MLX, con tokenizer, plantilla, configuracion, indice y shards separados |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 52 capas desarrollado por Meta, con un codificador de percepcion Glimmer 1.5 que habilita la entrada de imagenes (pipeline image-text-to-text) y una plantilla de chat con niveles de esfuerzo de razonamiento `low`, `medium`, `high` y `xhigh` (este ultimo por defecto). El paquete no incluye el drafter especulativo separado que acompana al modelo original.

Esta build concreta no se ha entrenado desde cero: parte del checkpoint BF16 de Meta en el commit 4bc2b4050e y le fusiona el adaptador rank-one revisado de Atomic Chat con escala 1.1, usando la fila residual 32. Los factores post-normalizacion se aplicaron a 52 matrices de salida de atencion, 52 proyecciones down del feed-forward y al embedding de tokens; la torre de vision y la cabeza de lenguaje separada quedaron excluidas. Los cambios se calcularon en FP32, se redondearon a BF16 y despues se paso la cuantizacion mejorada de oMLX: 128 secuencias de calibracion de 512 tokens, grupo de 64, una pasada de calibracion con proxy de 4 bits de oMLX, datos de importancia registrados para 416 proyecciones y redondeo por defecto para 1 proyeccion sin estadisticas de entrada registradas. El nivel oQ2e es un objetivo del cuantizador: matrices individuales pueden usar formatos distintos.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat propia.
- Entrada de imagenes (pipeline image-text-to-text) mediante el codificador de percepcion Glimmer 1.5.
- Razonamiento configurable por peticion con `reasoning_effort` en cuatro niveles (`low`, `medium`, `high`, `xhigh`).
- Modo de respuesta directa sin canal de razonamiento separado mediante `direct_answer: true` en `chat_template_kwargs`, o `enable_thinking: false` si se omite `reasoning_effort`; solo para peticiones de chat sin herramientas.
- Soporte de tool calling con niveles de esfuerzo nativos (el modo directo no es compatible con herramientas).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no verificadas en esta build; el autor indica que no se han evaluado.

## Casos de uso

- Prototipado local en Apple Silicon: cargar el checkpoint en oMLX sobre un Mac con memoria unificada suficiente (el autor lo probo en un M5 Max de 128 GB) para evaluar el comportamiento del modelo base antes de invertir en una cuantizacion de mayor precision como oQ4e.
- Asistente conversacional de escritorio con entrada de imagen: usar el pipeline image-text-to-text para describir capturas o documentos escaneados en flujos locales sin salida a la nube, aceptando la perdida de precision de la cuantizacion a 2 bits.
- Pruebas de plantilla de chat y niveles de razonamiento: validar la integracion de `reasoning_effort` y `direct_answer` en clientes compatibles con la API de chat antes de desplegar el modelo original en BF16.
- Generacion de texto con presupuesto de memoria ajustado: escenarios donde 14,29 GB de pesos encajan en el equipo disponible y una build de 4 bits no cabe, con la advertencia de que la fidelidad de instrucciones puede degradarse.
- Evaluacion comparativa de cuantizaciones: usar esta build junto a oQ4e para medir la caida de precision en tareas concretas (matematicas, seguimiento de instrucciones) y decidir el nivel de cuantizacion para produccion.
- Investigacion sobre comportamiento de rechazo: el adaptador modifica la tasa de rechazos, por lo que puede servir para estudiar como afecta la edicion de pesos a la seguridad y a la tasa de errores confiados, siempre con revision humana y respetando la politica de uso de Meta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta dos pruebas de humo con generacion greedy a esfuerzo bajo: 391 para 17 x 23 y "Madrid" para la capital de Espana. Indica explicitamente que vision, uso de herramientas, contextos largos y tasas de rechazo no se han evaluado en esta build, y que los numeros de evaluacion de los autores originales no son transferibles a esta cuantizacion.

## Requisitos de hardware

- VRAM/memoria: 14,29 GB de pesos (13,31 GiB) en memoria unificada, mas memoria adicional para el runtime, la cache de contexto y las entradas de imagen.
- GPU recomendadas: Apple Silicon exclusivamente (formato MLX); el autor lo probo en un Apple M5 Max con 128 GB.
- Compatibilidad con GPU consumer: no aplica a GPU NVIDIA/AMD; el formato MLX no se ejecuta en ellas.
- Opciones de despliegue: oMLX (libreria `mlx`); descarga con `hf download AbusedCookies/Muse-Glimmer-1.5-30B-Uncensored-MLX-oQ2e --local-dir ./models/Muse-Glimmer-1.5-30B-Uncensored-MLX-oQ2e`, seleccionando el directorio padre en oMLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-MLX-oQ2e (esta build) | 30B indicados en el nombre, sin verificar | No disponible | MLX safetensors, oQ2e | Apache 2.0 + politica de uso de Meta | Hugging Face, 0 descargas, 0 likes |
| Muse-Glimmer-1.5-30B (base de Meta) | 30B indicados en el nombre | No disponible | BF16 | Apache 2.0 + politica de uso de Meta | Hugging Face, commit 4bc2b4050e |
| Muse-Glimmer-1.5-30B-Uncensored-GGUF (Atomic Chat) | 30B indicados en el nombre | No disponible | GGUF | No disponible en la informacion | Hugging Face, commit 8ef2a4b676 |
| Variante oQ4e del mismo autor | 30B indicados en el nombre | No disponible | MLX safetensors, oQ4e | Apache 2.0 | Mencionada en la model card, sin enlace |

## Limitaciones y advertencias

- La cuantizacion a 2 bits puede degradar la precision y la capacidad de seguir instrucciones; el propio autor recomienda comparar contra oQ4e antes de confiar en esta build.
- La edicion de pesos orientada a reducir rechazos puede aumentar los errores confiados y producir respuestas inseguras; no garantiza cero rechazos.
- La seccion 1.8 de la politica de uso de Meta incluye la eliminacion intencional de medidas de seguridad entre los usos prohibidos; esta modificacion cambia especificamente el comportamiento de rechazo, por lo que hay que revisar esos terminos antes de usar o redistribuir.
- No se han evaluado vision, tool calling, contextos largos ni tasas de rechazo en esta build; las pruebas de humo son solo dos y de generacion greedy.
- El modo `direct_answer` puede reducir la precision en tareas complejas y no garantiza que el modelo no genere texto de razonamiento; no es compatible con tool calling.
- El paquete no incluye el drafter especulativo del modelo original, por lo que no se puede usar decodificacion especulativa con el.
- Dependencia estricta de MLX y Apple Silicon: no hay ruta de despliegue en GPU NVIDIA ni en servidores x86 con los artefactos incluidos.
- Hay que mantener juntos tokenizer, plantilla, configuracion, indice y todos los shards; el nivel oQ2e es un objetivo y las matrices individuales pueden tener formatos distintos.
- El recuento de parametros del repo esta sin verificar y no debe usarse para inferir tamano de pesos ni VRAM.
- Riesgo de alucinacion y sesgos: no hay datos especificos en la informacion disponible; aplican los del modelo base, no evaluados aqui.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbusedCookies/Muse-Glimmer-1.5-30B-Uncensored-MLX-oQ2e
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Adaptador de Atomic Chat: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF/tree/8ef2a4b676103e8541a885c86f28203a9b0e49d4
- oMLX: https://github.com/jundot/omlx/tree/ac72c2f80a8d4d4888c8d7765382e117b39c8361
- Informe de calibracion: oq_imatrix_report.json (en el repositorio del modelo)
- Detalles de build: build.json (en el repositorio del modelo)
- Sumas de comprobacion: SHA256SUMS (en el repositorio del modelo)
- Plantilla original: templates/original.jinja (en el repositorio del modelo)
- Licencia: LICENSE (Apache 2.0, en el repositorio del modelo)
- Politica de uso de Meta: USAGE_POLICY.md (en el repositorio del modelo)
