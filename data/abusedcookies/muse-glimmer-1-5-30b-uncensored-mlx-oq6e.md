# AbusedCookies/Muse-Glimmer-1.5-30B-Uncensored-MLX-oQ6e

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-MLX-oQ6e es una cuantizacion MLX en precision mixta (objetivo de 6 bits, oQ6e) del modelo denso Muse-Glimmer 1.5 30B de Meta, publicada por el usuario AbusedCookies. El checkpoint incorpora un adaptador rank-one de Atomic Chat fusionado a escala 1.1 sobre el modelo base en BF16, orientado a reducir rechazos (comportamiento "abliterated"), y despues se paso por la cuantizacion mejorada de oMLX. El resultado ocupa 27,17 GB de pesos (25,31 GiB) y esta pensado para ejecutarse en Apple Silicon mediante oMLX.

El modelo base es un transformer denso de 52 capas con un codificador de percepcion Glimmer 1.5 y plantilla de chat propia, con capacidad de entrada imagen-texto. Esta distribucion no incluye el drafter especulativo separado del modelo original. La relevancia practica de este paquete es que permite ejecutar un modelo de 30B en memoria unificada de Mac con una cuantizacion de alta precision (6 bits) y un modo de razonamiento configurable (`low`, `medium`, `high`, `xhigh`), ademas de una ruta de respuesta directa sin canal de razonamiento separado.

La licencia declarada es Apache 2.0, pero la model card remite a la politica de uso de Meta, cuya seccion 1.8 prohibe la eliminacion intencionada de medidas de seguridad, algo que esta modificacion realiza explicitamente. Esto condiciona su uso y redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 52 capas con codificador de percepcion Glimmer 1.5 (image-text-to-text) |
| Parametros totales | 30B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX precision mixta oQ6e (objetivo 6 bits, grupo por defecto 64); el autor menciona oQ4e como alternativa |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con politica de uso de Meta asociada) |
| Formato de pesos | MLX safetensors (shards multiples, mixed-precision) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 52 capas de Meta con un codificador de percepcion Glimmer 1.5 y plantilla de chat nativa. El paquete no incluye el drafter especulativo separado que acompania al modelo original, por lo que no se dispone de decodificacion especulativa en esta build.

Sobre el checkpoint BF16 original se fusiono el adaptador rank-one revisado de Atomic Chat a escala 1.1, usando la fila residual 32. Los factores post-normalizacion se aplicaron a 52 matrices de salida de atencion, 52 proyecciones down del feed-forward y el embedding de tokens; la torre de vision y la cabeza de lenguaje separada quedaron excluidas de la edicion. Los cambios se calcularon en FP32, se redondearon de vuelta a BF16 y despues se aplico la cuantizacion mejorada de oMLX: 128 secuencias de calibracion de 512 tokens, grupo de 64, con una pasada de calibracion en proxy de 4 bits. oMLX registro datos de importancia para 416 proyecciones y uso su redondeo por defecto para 1 sin estadisticas de entrada registradas. No se dispone de datos sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional con plantilla de chat propia.
- Razonamiento configurable por peticion mediante `reasoning_effort` con niveles `low`, `medium`, `high` y `xhigh` (por defecto).
- Modo de respuesta directa sin canal de razonamiento separado mediante `direct_answer: true` en `chat_template_kwargs`, o `enable_thinking: false` si se omite `reasoning_effort`.
- Entrada de imagen y texto (pipeline image-text-to-text), gracias al codificador de percepcion Glimmer 1.5.
- Soporte de tool calling en los niveles de esfuerzo nativos (el modo de respuesta directa no esta pensado para llamadas a herramientas).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Comportamiento "abliterated": el adaptador fusionado reduce rechazos, sin garantia de eliminarlos por completo.

## Casos de uso

- Asistente conversacional local en Mac: el checkpoint esta empaquetado para oMLX en Apple Silicon y permite conversaciones multi-turno con razonamiento ajustable por peticion, lo que facilita equilibrar latencia y calidad segun la tarea.
- Analisis de imagenes con preguntas en lenguaje natural: al ser un modelo image-text-to-text, puede describir, resumir o extraer informacion de imagenes en flujos de trabajo locales sin enviar datos a la nube.
- Generacion de codigo con llamadas a herramientas: en los niveles de esfuerzo nativos soporta tool calling, apto para integrarse en asistentes de desarrollo que consultan APIs o ejecutan funciones.
- Investigacion sobre alineacion y rechazos: el adaptador abliterated permite estudiar el comportamiento de rechazo del modelo base y comparar tasas de negativa frente a la version original.
- Prototipado de agentes con razonamiento multi-paso: los niveles `high` y `xhigh` permiten tareas de planificacion, aunque el autor advierte que el modo directo puede reducir la precision en tareas complejas.
- Procesamiento de documentos con imagenes en entornos con privacidad estricta: al ejecutarse localmente en memoria unificada, encaja en escenarios donde no se permite salida de datos a servicios externos.
- Evaluacion de cuantizacion en precision mixta: util para comparar oQ6e frente a oQ4e en calidad y consumo de memoria en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta dos pruebas de humo con generacion greedy en esfuerzo bajo sobre un Apple M5 Max con 128 GB: la multiplicacion 17 x 23 devolvio 391 y la capital de Espana devolvio Madrid. El autor indica explicitamente que vision, uso de herramientas, contextos largos y tasas de rechazo no se evaluaron, y que las cifras de evaluacion de los autores originales no son transferibles a esta cuantizacion.

## Requisitos de hardware

- VRAM/memoria: 27,17 GB de pesos (25,31 GiB) en memoria unificada, mas memoria adicional para el runtime, la cache de contexto y las entradas de imagen.
- Hardware verificado: Apple M5 Max con 128 GB en oMLX.
- GPU consumer: no esta pensado para GPU NVIDIA; el formato MLX requiere Apple Silicon. No se dispone de datos de ejecucion en CUDA.
- Despliegue: oMLX (libreria `mlx`), descargando la carpeta completa con `hf download` a un SSD local y seleccionando el directorio padre en oMLX.
- Alternativa de menor huella: el autor recomienda oQ4e para equilibrar tamano y precision.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-MLX-oQ6e | 30B (no verificado) | no disponible | MLX oQ6e | Apache 2.0 + politica de uso de Meta | Version abliterated cuantizada a 6 bits, 27,17 GB |
| Muse-Glimmer-1.5-30B (base) | 30B | no disponible | BF16 | Apache 2.0 + politica de uso de Meta | Modelo original de Meta, sin edicion de rechazos |
| Muse-Glimmer-1.5-30B-Uncensored-GGUF (Atomic Chat) | 30B | no disponible | GGUF | no disponible | Variante GGUF del mismo adaptador rank-one |
| Muse-Glimmer-1.5-30B-Uncensored-MLX-oQ4e | 30B | no disponible | MLX oQ4e | no disponible | Misma familia con cuantizacion de 4 bits, menor tamano |

## Limitaciones y advertencias

- La edicion abliterated puede reducir rechazos, pero tambien aumentar errores con alta confianza y producir respuestas inseguras; no garantiza cero rechazos.
- La politica de uso de Meta prohibe en su seccion 1.8 la eliminacion intencionada de medidas de seguridad, por lo que el uso comercial o la redistribucion deben revisarse contra esos terminos aunque la licencia declarada sea Apache 2.0.
- El modo `direct_answer` puede reducir la precision en tareas complejas y no garantiza que el modelo deje de generar texto de razonamiento.
- No hay benchmarks de vision, tool calling, contextos largos ni tasas de rechazo para esta cuantizacion.
- La cuantizacion mixta implica que matrices individuales pueden usar formatos distintos; hay que mantener juntos tokenizer, plantilla, configuracion, indice y todos los shards.
- El paquete no incluye el drafter especulativo, por lo que no se beneficia de decodificacion especulativa.
- Requiere Apple Silicon y oMLX; no hay soporte documentado para CUDA ni para otros runtimes.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos o la VRAM a partir del nombre.
- Se recomienda revision humana del contenido generado y aprobacion humana antes de que un agente ejecute acciones con consecuencias.

## Enlaces

- Hugging Face: https://huggingface.co/AbusedCookies/Muse-Glimmer-1.5-30B-Uncensored-MLX-oQ6e
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Adaptador de Atomic Chat: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF/tree/8ef2a4b676103e8541a885c86f28203a9b0e49d4
- oMLX: https://github.com/jundot/omlx/tree/ac72c2f80a8d4d4888c8d7765382e117b39c8361
- Informe de calibracion: oq_imatrix_report.json (en el repositorio)
- Detalles de build: build.json (en el repositorio)
- Sumas de verificacion: SHA256SUMS (en el repositorio)
- Plantilla original: templates/original.jinja (en el repositorio)
- Licencia: LICENSE (en el repositorio)
- Politica de uso de Meta: USAGE_POLICY.md (en el repositorio)
