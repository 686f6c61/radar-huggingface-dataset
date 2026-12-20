# AbusedCookies/Muse-Glimmer-1.5-30B-Uncensored-MLX-oQ3e

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-MLX-oQ3e es una cuantizacion de precision mixta en formato MLX del modelo denso de 30.000 millones de parametros Muse-Glimmer 1.5 de Meta, modificado para reducir los rechazos (variante "uncensored" o abliterated) y empaquetado por el usuario AbusedCookies para Apple Silicon. El modelo base combina un backbone denso de 52 capas con el codificador de percepcion Glimmer 1.5 y una plantilla de chat propia, lo que le permite procesar entradas de imagen y texto (pipeline image-text-to-text) ademas de generar respuestas conversacionales y razonamiento en varios niveles de esfuerzo.

La relevancia de esta ficha es doble: por un lado, muestra el estado de las tecnicas de cuantizacion de muy bajo bit (objetivo de 3 bits, con matrices individuales en formatos distintos) para llevar modelos de 30B a un unico equipo Apple Silicon; por otro, documenta un caso de edicion de pesos (fusion de un adaptador rank-one) que altera el comportamiento de seguridad del modelo original. El repositorio ocupa 17,1 GB y declara licencia Apache 2.0, aunque la politica de uso de Meta prohibe explicitamente la eliminacion intencionada de medidas de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 52 capas con codificador de percepcion Glimmer 1.5 (image-text-to-text) |
| Parametros totales | 30B (segun nombre del modelo base; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX mixed-precision con objetivo oQ3e (3 bits), group size por defecto 64 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con politica de uso de Meta adicional) |
| Formato de pesos | safetensors (MLX), 17,08 GB (15,90 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 52 capas de Meta con un codificador de vision denominado Glimmer 1.5 y una plantilla de chat que soporta niveles de razonamiento (`low`, `medium`, `high`, `xhigh`, siendo `xhigh` el valor por defecto). Esta build concreta no incluye el drafter especulativo separado del modelo original. La cuantizacion se realizo con oMLX enhanced quantization: se pidieron 128 secuencias de calibracion de 512 tokens con group size 64, usando un proxy de 4 bits para la pasada de calibracion de Muse y registrando estadisticas de importancia en 416 proyecciones (una proyeccion uso el redondeo por defecto sin estadisticas de entrada). El resultado es un checkpoint de precision mixta donde cada matriz puede tener un formato distinto, por lo que el nivel oQ3e es solo un objetivo del cuantizador.

Antes de cuantizar, el autor fusiono en el checkpoint BF16 de Meta un adaptador rank-one revisado de Atomic Chat (escala 1,1, fila residual 32). Los factores post-normalizacion se aplicaron a 52 matrices de salida de atencion, 52 proyecciones down del feed-forward y al embedding de tokens; la torre de vision y la cabeza de lenguaje separada quedaron excluidas. Los cambios se calcularon en FP32, se redondearon a BF16 y despues se paso la cuantizacion. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat propia.
- Razonamiento configurable por peticion mediante `reasoning_effort` con cuatro niveles (`low`, `medium`, `high`, `xhigh`).
- Modo de respuesta directa sin canal de razonamiento separado mediante `chat_template_kwargs` con `direct_answer: true` o `enable_thinking: false` (solo en peticiones de chat sin herramientas).
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias al codificador de percepcion Glimmer 1.5.
- Soporte de tool calling y function calling, con la restriccion de usar un nivel de esfuerzo nativo (no el modo directo).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Comportamiento "uncensored": el adaptador fusionado reduce los rechazos, sin garantia de eliminarlos por completo.

## Casos de uso

- Asistente conversacional local en Apple Silicon: el checkpoint cabe en un Mac con memoria unificada amplia (probado en un M5 Max de 128 GB) y permite conversaciones con razonamiento ajustable por peticion, util para prototipos sin conexion a la nube.
- Analisis de imagenes con preguntas en lenguaje natural: al ser un modelo image-text-to-text, puede recibir una imagen junto con una instruccion de texto y generar una descripcion o respuesta; adecuado para tareas de accesibilidad o catalogacion en local.
- Experimentacion en investigacion sobre seguridad y alineacion: la variante abliterated permite estudiar tasas de rechazo y comportamiento bajo edicion de pesos, comparando contra el modelo base de Meta.
- Evaluacion de cuantizacion de muy bajo bit: el propio autor recomienda comparar contra oQ4e; este checkpoint sirve como referencia para medir la perdida de precision y de seguimiento de instrucciones en 3 bits.
- Generacion de codigo asistida en local con tool calling: integrable en flujos de desarrollo en macOS mediante oMLX, siempre que se use un nivel de esfuerzo nativo y se revise la salida.
- Pipelines de agentes con aprobacion humana: el modelo puede encadenar pasos y llamadas a herramientas, pero la model card exige revision humana antes de acciones con consecuencias.
- Chat de bajo esfuerzo para tareas simples: con `low` y contexto corto, el modelo responde consultas directas (las pruebas del autor verificaron 17 x 23 = 391 y la capital de Espana), adecuado para asistentes ligeros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta dos pruebas de humo con generacion greedy y esfuerzo bajo (17 x 23 = 391 y Madrid como capital de Espana) y advierte que los numeros de evaluacion de los autores originales no son transferibles a esta cuantizacion. Vision, tool use, contextos largos y tasas de rechazo no fueron evaluados.

## Requisitos de hardware

- VRAM/memoria unificada: 17,08 GB de pesos (15,90 GiB) mas memoria adicional para el runtime, la cache de contexto y las entradas de imagen.
- Hardware objetivo: Apple Silicon con memoria unificada; el autor lo cargo en un Apple M5 Max con 128 GB.
- GPU consumer: no aplica en el sentido habitual; al ser un formato MLX, no esta pensado para GPUs NVIDIA. En Apple Silicon, un equipo con 32 GB o mas deberia poder cargarlo, aunque no hay datos publicados de latencia.
- Despliegue: oMLX (libreria MLX); descarga con `hf download` a un SSD local y carga desde el directorio padre. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI en esta build.
- Latencia y throughput: no disponibles. El autor recomienda empezar con esfuerzo de razonamiento bajo y contexto corto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-MLX-oQ3e | 30B (sin verificar) | No disponible | MLX safetensors, 3 bits | Apache 2.0 + politica de uso de Meta | Variante abliterated, solo Apple Silicon |
| Muse-Glimmer-1.5-30B-Uncensored-GGUF (Atomic Chat) | 30B | No disponible | GGUF | No disponible | Adaptador de origen; probablemente ejecutable en llama.cpp |
| Muse-Glimmer-1.5-30B (Meta, base) | 30B | No disponible | BF16 safetensors | Apache 2.0 + politica de uso de Meta | Modelo original sin edicion de seguridad |
| Build oQ4e del mismo autor | 30B | No disponible | MLX safetensors, 4 bits | Apache 2.0 | Recomendada por el autor para comparar precision |

## Limitaciones y advertencias

- La edicion abliterated puede reducir rechazos pero tambien aumentar errores confiados y respuestas inseguras; no garantiza cero rechazos.
- La cuantizacion a muy bajo bit (objetivo 3 bits) puede degradar la precision y la capacidad de seguir instrucciones; el autor recomienda comparar contra oQ4e antes de confiar en esta version.
- La seccion 1.8 de la politica de uso de Meta prohibe la eliminacion intencionada de medidas de seguridad; esta modificacion cambia especificamente el comportamiento de rechazo, por lo que hay que revisar los terminos antes de usar o redistribuir.
- El modo `direct_answer` puede reducir la precision en tareas complejas y no garantiza que el modelo deje de generar texto de razonamiento.
- No hay datos publicados de vision, tool use, contextos largos ni tasas de rechazo; las dos pruebas de humo no validan esas capacidades.
- El checkpoint es de precision mixta: no se debe separar el tokenizer, la plantilla, la configuracion, el indice y los shards.
- No se incluye el drafter especulativo del modelo original, por lo que no se puede usar decodificacion especulativa con esta build.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingue.
- Requiere revision humana antes de acciones consecuenciales en agentes.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos o VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbusedCookies/Muse-Glimmer-1.5-30B-Uncensored-MLX-oQ3e
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Adaptador de origen (Atomic Chat, GGUF): https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF/tree/8ef2a4b676103e8541a885c86f28203a9b0e49d4
- oMLX: https://github.com/jundot/omlx/tree/ac72c2f80a8d4d4888c8d7765382e117b39c8361
- Informe de calibracion, detalles de build y checksums: archivos `oq_imatrix_report.json`, `build.json` y `SHA256SUMS` en el repositorio del modelo
