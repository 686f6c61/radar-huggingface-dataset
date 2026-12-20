# AbusedCookies/Muse-Glimmer-1.5-30B-Uncensored-MLX-oQ2.5e

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-MLX-oQ2.5e es una cuantizacion mixta en formato MLX de un modelo multimodal denso de 30B parametros derivado de meta-models/Muse-Glimmer-1.5-30B. El autor, AbusedCookies, ha aplicado sobre el checkpoint BF16 original un adaptador rank-one revisado de Atomic Chat (escala 1.1, fila residual 32) orientado a eliminar comportamiento de rechazo, y despues ha ejecutado la cuantizacion mejorada de oMLX con precision mixta de aproximadamente 2,5 bits por peso. El resultado pesa 15,34 GB (14,28 GiB) y esta pensado para ejecutarse en Apple Silicon mediante oMLX.

El modelo base es un transformer denso de 52 capas con el codificador de percepcion Glimmer 1.5 y plantilla de chat propia, con soporte de entrada image-text-to-text y niveles de esfuerzo de razonamiento configurables (low, medium, high, xhigh). Esta build concreta no incluye el drafter especulativo separado del modelo original. La relevancia de esta ficha es practica: permite ejecutar un modelo de 30B con capacidades multimodales en un Mac con memoria unificada amplia, a costa de una perdida de precision significativa que el propio autor advierte.

La licencia declarada es Apache 2.0, aunque la politica de uso de Meta prohibe explicitamente la eliminacion intencional de medidas de seguridad (seccion 1.8), lo que genera una tension legal relevante para uso comercial o redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 52 capas con codificador de percepcion Glimmer 1.5 |
| Parametros totales | 30B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX mixed-precision oQ2.5e (objetivo ~2,5 bits, formatos por matriz variables, group size 64) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con politica de uso de Meta adicional) |
| Formato de pesos | safetensors (MLX), repo de 15,4 GB / 15,34 GB de pesos (14,28 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 52 capas con un codificador de vision denominado Glimmer 1.5, disenado para tareas image-text-to-text. La plantilla de chat soporta niveles de esfuerzo de razonamiento (`low`, `medium`, `high`, `xhigh`, siendo `xhigh` el valor por defecto) y una opcion `direct_answer` que prellena el canal de respuesta del usuario para obtener respuestas cortas sin canal de razonamiento separado. El modelo original dispone de un drafter especulativo independiente que no se incluye en este paquete.

El proceso de construccion de esta build parte del checkpoint BF16 de Meta en la revision 4bc2b4050e. Sobre el se fusiona el adaptador rank-one revisado de Atomic Chat a escala 1.1, aplicando factores post-normalizacion a 52 matrices de salida de atencion, 52 proyecciones down del feed-forward y el embedding de tokens; la torre de vision y la cabeza de lenguaje separada quedan excluidas de la edicion. Los cambios se calculan en FP32, se redondean a BF16 y despues se cuantizan con oMLX enhanced quantization: 128 secuencias de calibracion de 512 tokens, group size 64, proxy de 4 bits para la pasada de calibracion de Muse, datos de importancia registrados para 416 proyecciones y redondeo por defecto para 1 proyeccion sin estadisticas de entrada. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre si se uso RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat propia.
- Razonamiento configurable por peticion mediante `reasoning_effort` (low, medium, high, xhigh).
- Modo de respuesta directa sin canal de razonamiento separado (`direct_answer: true` o `enable_thinking: false` en las opciones de plantilla).
- Procesamiento de imagenes (pipeline image-text-to-text) mediante el codificador Glimmer 1.5.
- Soporte de tool calling / function calling, con la restriccion de usar un nivel de esfuerzo nativo en lugar del modo directo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- El autor no ha verificado en esta build el rendimiento en vision, uso de herramientas, contextos largos ni tasas de rechazo.

## Casos de uso

- Asistente conversacional local en Apple Silicon: el modelo puede cargarse en oMLX desde un Mac con memoria unificada amplia (probado en un M5 Max de 128 GB) para mantener conversaciones multi-turno sin depender de la nube, con esfuerzo de razonamiento ajustable por peticion.
- Analisis de imagenes en escritorio: el pipeline image-text-to-text permite describir, resumir o extraer informacion de capturas y documentos escaneados en flujos locales, aunque el autor advierte que la vision no se ha evaluado en esta cuantizacion.
- Generacion de codigo asistida con tool calling: al soportar function calling con niveles de esfuerzo nativos, puede integrarse en asistentes de desarrollo que invocan herramientas externas, siempre que se valide la salida por la perdida de precision de la cuantizacion a 2,5 bits.
- Prototipado de agentes con razonamiento multi-paso: los niveles `high` y `xhigh` permiten activar cadenas de razonamiento mas largas en tareas de planificacion, con la precaucion de exigir aprobacion humana antes de acciones consecuentes.
- Investigacion sobre alineacion y comportamiento de rechazo: al ser una build abliterated, sirve para estudiar como la eliminacion de medidas de seguridad afecta a la tasa de rechazos, la confianza en respuestas erroneas y la seguridad de las salidas.
- Evaluacion comparativa de cuantizaciones: el propio autor recomienda comparar esta build oQ2.5e frente a oQ4e, por lo que es util como punto de referencia en estudios de degradacion por cuantizacion extrema en modelos multimodales.
- Generacion de texto en entornos con memoria limitada: con 15,34 GB de pesos, es una de las pocas formas de ejecutar un modelo de 30B con vision en equipos Apple Silicon de gama alta, aceptando el compromiso de precision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta dos pruebas de humo con generacion greedy a esfuerzo bajo: 391 como resultado de 17 × 23 y Madrid como capital de Espana. El propio autor indica que estas pruebas solo comprueban la generacion basica y que los numeros de evaluacion de los autores originales no son transferibles a esta cuantizacion.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 15,34 GB (14,28 GiB) solo de pesos, mas memoria adicional para el runtime, la cache de contexto y las entradas de imagen.
- Hardware verificado: Apple M5 Max con 128 GB de memoria unificada, cargado en oMLX.
- GPU recomendadas: exclusivamente Apple Silicon (tags apple-silicon, mlx); no hay soporte declarado para CUDA.
- Cabe en GPU consumer: si, en equipos Apple Silicon con memoria unificada suficiente (un Mac de 32 GB o mas deberia poder alojar los pesos, dejando margen para contexto e imagenes; no verificado por el autor).
- Opciones de despliegue: oMLX (probado); el formato MLX no es directamente compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-MLX-oQ2.5e | 30B (sin verificar) | No disponible | MLX mixed-precision ~2,5 bits | Apache 2.0 + politica de uso de Meta | Hugging Face (0 descargas) |
| meta-models/Muse-Glimmer-1.5-30B (base BF16) | 30B | No disponible | safetensors BF16 | Apache 2.0 + politica de uso de Meta | Hugging Face |
| AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF | 30B | No disponible | GGUF | Apache 2.0 (derivado) | Hugging Face |

La comparativa se limita a variantes del mismo modelo base porque no se dispone de datos de benchmarks ni de especificaciones de contexto que permitan contrastar con alternativas de otros autores. La diferencia clave entre las tres es el formato y la precision: BF16 original, GGUF abliterated y MLX cuantizado a 2,5 bits.

## Limitaciones y advertencias

- La cuantizacion a muy bajo bit (objetivo ~2,5 bits) puede degradar la precision y la capacidad de seguir instrucciones; el autor recomienda comparar con oQ4e antes de confiar en esta version.
- La edicion abliterated puede reducir los rechazos pero tambien aumentar los errores confiados y producir respuestas inseguras; no garantiza cero rechazos.
- Vision, tool calling, contextos largos y tasas de rechazo no han sido evaluados en esta build.
- Los numeros de evaluacion del modelo original no son aplicables a esta cuantizacion.
- La seccion 1.8 de la politica de uso de Meta prohibe la eliminacion intencional de medidas de seguridad, lo que afecta al uso y a la redistribucion de esta modificacion.
- El modo `direct_answer` puede reducir la precision en tareas complejas y no garantiza que el modelo no genere texto de razonamiento; para tool calls debe usarse un nivel de esfuerzo nativo.
- El paquete no incluye el drafter especulativo separado del modelo original, por lo que no se puede aplicar decodificacion especulativa.
- Requiere mantener juntos tokenizer, plantilla, configuracion, indice y todos los shards; el formato MLX limita el despliegue a oMLX y entornos Apple Silicon.
- No hay informacion sobre idiomas soportados, sesgos conocidos ni longitud de contexto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbusedCookies/Muse-Glimmer-1.5-30B-Uncensored-MLX-oQ2.5e
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Pesos originales (revision 4bc2b4050e): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Adaptador de Atomic Chat: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF/tree/8ef2a4b676103e8541a885c86f28203a9b0e49d4
- oMLX (revision ac72c2f80a): https://github.com/jundot/omlx/tree/ac72c2f80a8d4d4888c8d7765382e117b39c8361
