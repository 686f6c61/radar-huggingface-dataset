# AbusedCookies/Muse-Glimmer-1.5-30B-Uncensored-MLX-oQ4e

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-MLX-oQ4e es una cuantizacion mixta en formato MLX del modelo multimodal Muse-Glimmer 1.5 30B de Meta, publicada por el usuario AbusedCookies. Se trata de un checkpoint de 20,56 GB de pesos (19,15 GiB) pensado para ejecutarse en Apple Silicon mediante la libreria oMLX, con cuantizacion de 4 bits y precision mixta por matriz. El modelo base es un transformer denso de 52 capas con un codificador de percepcion visual denominado Glimmer 1.5 y plantilla de chat propia.

La particularidad de esta variante es que incorpora un adaptador de rango uno de Atomic Chat (escala 1,1, fila residual 32) fusionado sobre el checkpoint BF16 original de Meta antes de cuantizar, con el objetivo de reducir las tasas de rechazo (abliterated). El adaptador se aplico a 52 matrices de salida de atencion, 52 proyecciones down del feed-forward y al embedding de tokens, excluyendo la torre de vision y la cabeza de lenguaje separada.

Es relevante porque demuestra un flujo completo de edicion de pesos y cuantizacion de precision mixta para hardware Apple, aunque el propio autor advierte de que los numeros de evaluacion del modelo original no son transferibles a esta cuantizacion y de que la eliminacion deliberada de medidas de seguridad puede entrar en conflicto con la politica de uso de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 52 capas con codificador de percepcion visual Glimmer 1.5 |
| Parametros totales | 30B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX mixed-precision oQ4e (objetivo 4 bits, grupo por defecto de 64) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con politica de uso de Meta adicional) |
| Formato de pesos | MLX safetensors (shards), tamano de repo 20,6 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 52 capas desarrollado por Meta, con un codificador de percepcion visual Glimmer 1.5 que habilita la entrada de imagen y texto (pipeline image-text-to-text) y una plantilla de chat nativa con niveles de esfuerzo de razonamiento (`low`, `medium`, `high`, `xhigh`, siendo `xhigh` el valor por defecto). El paquete no incluye el drafter especulativo separado del modelo original.

Sobre el checkpoint BF16 de Meta se fusiono el adaptador de rango uno revisado de Atomic Chat a escala 1,1, aplicando factores post-normalizacion a 52 matrices de salida de atencion, 52 proyecciones down del feed-forward y el embedding de tokens. Los cambios se calcularon en FP32, se redondearon a BF16 y despues se paso la cuantizacion mejorada de oMLX: 128 secuencias de calibracion de 512 tokens, grupo de 64, proxy de 4 bits en la pasada de calibracion de Muse y lectura de las matrices BF16 editadas en la cuantizacion final. oMLX registro datos de importancia para 416 proyecciones y uso redondeo por defecto para 1 sin estadisticas de entrada registradas. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat propia.
- Entrada multimodal imagen-texto mediante el codificador de percepcion Glimmer 1.5.
- Razonamiento configurable por peticion con `reasoning_effort` en cuatro niveles (`low`, `medium`, `high`, `xhigh`).
- Modo de respuesta directa sin canal de razonamiento separado mediante `direct_answer: true` o `enable_thinking: false` en las opciones de plantilla (solo en peticiones de chat sin herramientas).
- Soporte de tool calling en niveles de esfuerzo nativos (el modo direct answer no esta pensado para llamadas a herramientas).
- Capacidades de agente y razonamiento multi-paso segun la plantilla nativa; no verificadas en esta cuantizacion.
- Capacidades multilingues: no disponible.
- Comportamiento abliterated: el adaptador fusionado modifica la conducta de rechazo del modelo base.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede cargarse en oMLX sobre Apple Silicon con 20,56 GB de pesos y gestionar chat multi-turno sin salida a red, adecuado para entornos con requisitos de privacidad.
- Analisis de imagenes en escritorio: al ser un modelo image-text-to-text, permite describir, resumir o extraer informacion de capturas y documentos escaneados en flujos locales.
- Generacion de texto con razonamiento graduado: el parametro `reasoning_effort` permite usar `low` para respuestas rapidas y `high` o `xhigh` para tareas complejas, ajustando coste y latencia por peticion.
- Prototipado de agentes con tool calling: la plantilla nativa admite llamadas a herramientas en niveles de esfuerzo nativos, util para experimentar con agentes en local antes de pasar a produccion.
- Investigacion sobre edicion de pesos y abliteration: el paquete documenta el adaptador, la escala, las matrices afectadas y las sumas de verificacion, lo que lo convierte en un caso reproducible para estudiar el efecto de la eliminacion de rechazos.
- Evaluacion de cuantizacion de precision mixta en Apple Silicon: incluye informe de calibracion (`oq_imatrix_report.json`), detalles de build y checksums, util para comparar niveles oQ4e frente a otros niveles de oMLX.
- Generacion creativa sin filtros de rechazo: para casos donde el modelo base rechaza contenido legitimo, aunque requiere revision humana por el aumento de errores confiados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta dos pruebas de humo con generacion greedy en esfuerzo bajo sobre un Apple M5 Max con 128 GB: 391 para 17 × 23 y Madrid para la capital de Espana. Vision, uso de herramientas, contextos largos y tasas de rechazo no fueron evaluados, y los numeros del modelo original no son transferibles a esta cuantizacion.

## Requisitos de hardware

- Pesos: 20,56 GB (19,15 GiB) en disco; el repo completo ocupa 20,6 GB.
- Memoria unificada: el autor indica que hay que reservar memoria adicional para el runtime, la cache de contexto y las entradas de imagen; se verifico en un Apple M5 Max con 128 GB.
- GPU recomendadas: Apple Silicon (serie M) con memoria unificada suficiente; no hay soporte CUDA para este formato.
- Cabe en GPU de consumo: si, en Mac con memoria unificada de al menos 32 GB (estimacion propia a partir del tamano de pesos, no confirmada por el autor); no aplica a GPUs NVIDIA/AMD por ser MLX.
- Opciones de despliegue: oMLX (libreria de referencia), descarga con `hf download` a SSD local y carga del directorio padre en oMLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-MLX-oQ4e | 30B (no verificado) | no disponible | MLX oQ4e | Apache 2.0 + politica de uso de Meta | Abliterated, solo Apple Silicon |
| meta-models/Muse-Glimmer-1.5-30B (original) | 30B | no disponible | BF16 | Apache 2.0 + politica de uso de Meta | Sin edicion de rechazos, incluye drafter especulativo |
| AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF | 30B | no disponible | GGUF | no disponible | Misma edicion abliterated en formato GGUF para llama.cpp |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La edicion abliterated puede reducir rechazos pero tambien aumentar errores confiados y producir respuestas inseguras; no garantiza cero rechazos.
- Los numeros de evaluacion del modelo original no son transferibles a esta cuantizacion.
- La seccion 1.8 de la politica de uso de Meta incluye la eliminacion intencionada de medidas de seguridad entre los usos prohibidos; revisar antes de usar o redistribuir.
- Vision, tool calling, contextos largos y tasas de rechazo no estan evaluados en este build.
- El modo `direct_answer` puede reducir la precision en tareas complejas y no garantiza que el modelo no genere texto de razonamiento.
- La cuantizacion de 4 bits introduce perdida de precision frente al BF16 original; el nivel oQ4e es un objetivo del cuantizador y cada matriz puede usar formatos distintos.
- Requiere mantener juntos tokenizer, plantilla, configuracion, indice y todos los shards; no es un checkpoint portable a otros runtimes.
- Exigir aprobacion humana antes de que un agente ejecute acciones consecuentes.
- No hay informacion sobre sesgos, idiomas soportados ni longitud de contexto.

## Enlaces

- Hugging Face: https://huggingface.co/AbusedCookies/Muse-Glimmer-1.5-30B-Uncensored-MLX-oQ4e
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Adaptador de Atomic Chat (GGUF): https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF/tree/8ef2a4b676103e8541a885c86f28203a9b0e49d4
- oMLX: https://github.com/jundot/omlx/tree/ac72c2f80a8d4d4888c8d7765382e117b39c8361
- Plantilla original: templates/original.jinja (en el repositorio del modelo)
- Informe de calibracion: oq_imatrix_report.json (en el repositorio del modelo)
- Detalles de build: build.json (en el repositorio del modelo)
- Checksums: SHA256SUMS (en el repositorio del modelo)
- Licencia: LICENSE (Apache 2.0, en el repositorio del modelo)
- Politica de uso: USAGE_POLICY.md (en el repositorio del modelo)
