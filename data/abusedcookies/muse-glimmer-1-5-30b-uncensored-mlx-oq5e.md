# AbusedCookies/Muse-Glimmer-1.5-30B-Uncensored-MLX-oQ5e

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-MLX-oQ5e es una cuantizacion en formato MLX (mixed-precision, nivel objetivo 5 bits) del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicada por el usuario AbusedCookies. El modelo base es un transformer denso de 52 capas con un codificador de percepcion visual denominado Glimmer 1.5 y plantilla de chat propia, orientado a tareas de image-text-to-text. Esta variante concreta aplica una modificacion de tipo "abliterated" (eliminacion de comportamiento de rechazo) mediante la fusion de un adaptador de rango uno de Atomic Chat sobre el checkpoint BF16 original, seguida de cuantizacion mejorada con oMLX.

El paquete esta pensado exclusivamente para Apple Silicon: requiere el runtime oMLX y ocupa 23,69 GB de pesos (22,07 GiB) en disco, a los que hay que sumar memoria unificada para el runtime, la cache de contexto y las entradas de imagen. No incluye el drafter especulativo separado del modelo base. La licencia declarada es Apache 2.0, aunque la propia model card advierte de que la politica de uso de Meta prohibe la eliminacion intencionada de medidas de seguridad, lo que afecta directamente a esta modificacion.

Es relevante ahora porque permite ejecutar localmente en hardware Apple un modelo multimodal de 30B con niveles de esfuerzo de razonamiento configurables, a costa de asumir los riesgos asociados a una variante sin censura y con precision reducida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 52 capas con codificador de percepcion visual Glimmer 1.5 |
| Parametros totales | 30B (segun nombre del modelo base; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX mixed-precision, nivel objetivo 5 bits (oQ5e); matrices individuales pueden usar formatos distintos |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con politica de uso de Meta adjunta) |
| Formato de pesos | MLX safetensors (shards), tokenizer, template, config e index |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 52 capas con un codificador de percepcion visual Glimmer 1.5 integrado, disenado para entrada de imagen y texto y salida conversacional. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Si se documenta que el modelo soporta niveles de esfuerzo de razonamiento (`low`, `medium`, `high`, `xhigh`, siendo `xhigh` el valor por defecto) y una ruta de respuesta directa mediante `chat_template_kwargs` con `direct_answer: true` o `enable_thinking: false`.

Esta variante concreta se construyo fusionando el adaptador de rango uno revisado de Atomic Chat sobre el checkpoint BF16 de Meta con escala 1,1, usando la fila residual 32. Los factores post-normalizacion se aplicaron a 52 matrices de salida de atencion, 52 proyecciones down del feed-forward y al embedding de tokens; la torre de vision y la cabeza de lenguaje separada quedaron excluidas. Los cambios se calcularon en FP32, se redondearon a BF16 y despues se cuantizaron con oMLX enhanced quantization. La calibracion solicito 128 secuencias de 512 tokens con grupo de 64, usando un proxy de 4 bits para la pasada de calibracion de Muse; la cuantizacion final leyo las matrices BF16 editadas. oMLX registro datos de importancia para 416 proyecciones y uso su redondeo por defecto para 1 sin estadisticas de entrada registradas.

## Capacidades

- Generacion de texto conversacional y multimodal image-text-to-text.
- Razonamiento con niveles de esfuerzo configurables (`low`, `medium`, `high`, `xhigh`).
- Modo de respuesta directa sin canal de razonamiento separado mediante `direct_answer: true` o `enable_thinking: false`.
- Soporte de tool calling, aunque la model card recomienda usar un nivel de esfuerzo nativo para llamadas a herramientas.
- Capacidad de agente y razonamiento multi-paso (no verificada en benchmarks de esta cuantizacion).
- Capacidades multilingues: no disponibles (no se documentan idiomas soportados).
- Entrada de imagenes a traves del codificador de percepcion Glimmer 1.5.
- Comportamiento de rechazo reducido por la modificacion abliterated (sin garantia de cero rechazos).

## Casos de uso

- Asistente multimodal local en Apple Silicon: el modelo acepta imagenes y texto y puede gestionarse desde oMLX en un Mac con memoria unificada suficiente (se verifico en un M5 Max de 128 GB), lo que permite prototipar aplicaciones de vision-lenguaje sin depender de la nube.
- Generacion de codigo y respuestas tecnicas con razonamiento controlado: ajustando `reasoning_effort` entre `low` y `xhigh` se puede equilibrar latencia y profundidad segun la tarea, con la ruta `direct_answer` para respuestas rapidas sin canal de pensamiento.
- Automatizacion de agentes con tool calling: el modelo puede invocar funciones en flujos multi-paso, aunque la model card exige revision humana antes de acciones consecuentes dado el comportamiento sin censura.
- Analisis de documentos con imagenes: al soportar image-text-to-text, sirve para extraer y razonar sobre contenido visual combinado con texto, siempre que el contexto disponible lo permita (longitud de contexto no documentada).
- Evaluacion de comportamiento de rechazo en investigacion: la variante abliterated es util para estudiar tasas de refusal y sesgos en modelos de 30B, aunque la model card advierte de que no se han medido tasas de rechazo en esta cuantizacion.
- Prototipado offline en portatiles Apple: el formato MLX y el tamano de 23,69 GB permiten ejecutar el modelo en un SSD local sin conexion, util para entornos con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta dos pruebas de humo con generacion greedy a esfuerzo bajo en un Apple M5 Max con 128 GB: la multiplicacion 17 × 23 devolvio 391 y la capital de Espana devolvio Madrid. Vision, uso de herramientas, contextos largos y tasas de rechazo no fueron evaluados. Los numeros de evaluacion de los autores originales no son transferibles a esta cuantizacion.

## Requisitos de hardware

- VRAM/memoria unificada: 23,69 GB (22,07 GiB) solo de pesos, mas memoria adicional para runtime, cache de contexto e imagenes.
- Hardware verificado: Apple M5 Max con 128 GB de memoria unificada, cargado en oMLX.
- GPU recomendadas: exclusivamente Apple Silicon (requiere runtime MLX/oMLX); no hay soporte documentado para GPU NVIDIA.
- Cabe en GPU consumer: si, en equipos Apple Silicon con memoria unificada suficiente (el autor sugiere usar oQ4e para un equilibrio entre tamano y precision).
- Opciones de despliegue: oMLX (descarga con `hf download` y carga desde el directorio padre); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-MLX-oQ5e | 30B (sin verificar) | No disponible | MLX mixed-precision 5 bits | Apache 2.0 + politica de uso de Meta | Hugging Face, 26 descargas |
| Muse-Glimmer-1.5-30B (base) | 30B | No disponible | BF16 | Apache 2.0 + politica de uso de Meta | Hugging Face (meta-models) |
| Muse-Glimmer-1.5-30B-Uncensored-GGUF (Atomic Chat) | 30B | No disponible | GGUF | No disponible | Hugging Face (AtomicChat) |
| Muse-Glimmer-1.5-30B-Uncensored-MLX-oQ4e | 30B | No disponible | MLX 4 bits | Apache 2.0 | Mencionado en la model card |

## Limitaciones y advertencias

- La modificacion abliterated puede reducir rechazos pero tambien aumentar errores confiados y producir respuestas inseguras; no garantiza cero rechazos.
- La seccion 1.8 de la politica de uso de Meta prohibe la eliminacion intencionada de medidas de seguridad; esta variante cambia especificamente el comportamiento de rechazo, por lo que debe revisarse antes de uso o redistribucion.
- La cuantizacion mixed-precision de 5 bits degrada la precision respecto al BF16 original; los numeros de evaluacion del modelo base no son transferibles.
- La ruta de respuesta directa puede reducir la precision en tareas complejas y no garantiza que el modelo no genere texto de razonamiento.
- No se han evaluado vision, tool calling, contextos largos ni tasas de rechazo en esta cuantizacion.
- El paquete no incluye el drafter especulativo separado del modelo base.
- Requiere mantener juntos tokenizer, template, configuracion, index y todos los shards.
- Exclusivo para Apple Silicon mediante MLX/oMLX; no hay soporte documentado para otros runtimes.
- Longitud de contexto e idiomas soportados no disponibles.
- La model card exige revision humana antes de que un agente ejecute acciones consecuentes.

## Enlaces

- Hugging Face: https://huggingface.co/AbusedCookies/Muse-Glimmer-1.5-30B-Uncensored-MLX-oQ5e
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Pesos originales (revision 4bc2b4050e): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Adaptador de Atomic Chat (GGUF): https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF/tree/8ef2a4b676103e8541a885c86f28203a9b0e49d4
- oMLX (revision ac72c2f80a): https://github.com/jundot/omlx/tree/ac72c2f80a8d4d4888c8d7765382e117b39c8361
- Plantilla original: templates/original.jinja (en el repositorio del modelo)
- Informe de calibracion: oq_imatrix_report.json (en el repositorio del modelo)
- Detalles de build: build.json (en el repositorio del modelo)
- Checksums: SHA256SUMS (en el repositorio del modelo)
- Licencia: LICENSE (Apache 2.0, en el repositorio del modelo)
- Politica de uso: USAGE_POLICY.md (en el repositorio del modelo)
