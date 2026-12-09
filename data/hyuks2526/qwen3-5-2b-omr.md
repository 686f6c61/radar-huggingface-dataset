# Hyuks2526/qwen3.5-2b-omr

## Resumen

Qwen3.5-2B-OMR es un ajuste fino supervisado (LoRA fusionado) del modelo multimodal Qwen3.5-2B, desarrollado por el usuario independiente Hyuks2526, orientado a reconocimiento optico de partituras musicales (OMR, optical music recognition). El modelo recibe la imagen de un sistema de piano impreso y genera LMX (Linearized MusicXML), una representacion linealizada que puede convertirse de vuelta a MusicXML. Resuelve un problema concreto y tradicionalmente costoso: la transcripcion automatica de partituras escaneadas a formato digital estructurado, sin necesidad de etiquetado manual.

El modelo tiene 2.274.069.824 parametros (aproximadamente 2,27 mil millones) y se distribuye bajo licencia CC BY-SA 4.0, heredada de los datos de entrenamiento. Se entreno en una unica GPU de portatil de 12 GB (RTX 5070 Ti Laptop), lo que lo convierte en un ejemplo de ajuste fino eficiente sobre un modelo base pequeno. Su relevancia actual radica en que demuestra que un modelo de 2B ajustado con datos sinteticos y aumentacion realista puede acercarse a modelos especialistas dedicados en una tarea de vision estructurada, y superar ampliamente a modelos generalistas de gran escala en zero-shot.

La arquitectura subyacente es la de Qwen3.5-2B, un transformer multimodal de tipo image-text-to-text, con un codificador de vision congelado durante el ajuste y un modulo merger vision-lenguaje que si se entreno. El contexto maximo no esta especificado en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (base Qwen3.5-2B) |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, bfloat16 en uso) |
| Idiomas soportados | no disponible |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B, un transformer multimodal que combina un codificador de vision con un modelo de lenguaje. El ajuste fino se realizo mediante LoRA con rango 64 aplicado al modelo de lenguaje y al merger vision-lenguaje, manteniendo el codificador de vision congelado. La perdida se calculo unicamente sobre la respuesta (loss on the answer only), lo que es habitual en tareas de transcripcion condicionada por imagen. Los adaptadores LoRA se fusionaron en los pesos finales, de modo que el repositorio contiene un modelo unico listo para inferencia con `AutoModelForImageTextToText`.

El entrenamiento utilizo el conjunto sintetico OLiMPiC train, con 15.014 sistemas de piano grabados (engraved) y etiquetas exactas, mas aumentacion de simulacion de escaneo (tono de papel, grosor de tinta, desenfoque, inclinacion, compresion JPEG y fragmentos de sistemas vecinos). Se realizaron 3 epocas con learning rate 2e-4 en la primera y 1e-4 en las dos siguientes, con scheduler coseno y batch efectivo de 16, totalizando aproximadamente 13,5 horas de GPU en una RTX 5070 Ti Laptop. Se probo una etapa adicional de GRPO con recompensa basada en TEDn, que no mejoro los resultados del SFT. No se menciona uso de RLHF ni DPO.

## Capacidades

- Transcripcion de imagenes de sistemas de piano impresos a LMX (Linearized MusicXML).
- Conversion de LMX a MusicXML y a PNG grabado mediante los scripts del repositorio GitHub.
- Procesamiento de imagenes de hasta 1600 px de ancho (redimensionado recomendado).
- Generacion determinista con `do_sample=False` para transcripcion reproducible.
- Soporte de prompt conversacional mediante `apply_chat_template` con la opcion `enable_thinking=False`.
- Capacidad de operar en modo batch (con precauciones sobre prefix caching en vLLM).
- No se documentan capacidades de tool calling, agentes, matematicas, codigo ni audio en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Digitalizacion de archivos de partituras escaneadas: el modelo transcribe sistemas de piano de ediciones del siglo XIX a LMX, que luego se convierte a MusicXML para su edicion en software como MuseScore o Finale. Es adecuado porque se entreno especificamente con aumentacion de escaneo realista.
- Investigacion en OMR: sirve como linea base reproducible y ligera (2B) para comparar con modelos especialistas como Zeus o con modelos generalistas en zero-shot, usando la metrica TEDn sobre el benchmark OLiMPiC.
- Pipeline de bajo coste en hardware de consumo: al caber en una GPU de portatil de 12 GB, permite desplegar transcripcion de partituras en estaciones de trabajo sin infraestructura de centro de datos.
- Preprocesado para edicion musical asistida: la salida LMX estructurada facilita la correccion manual y la integracion en flujos de trabajo de transcripcion asistida por humano.
- Generacion de datasets musicales: a partir de corpus de imagenes escaneadas se pueden producir pares imagen-MusicXML para entrenar o evaluar otros sistemas.
- Analisis musicologico a escala: la transcripcion automatica de colecciones como OpenScore Lieder permite busquedas y analisis estadistico sobre el contenido musical sin transcripcion manual.
- Prototipado de aplicaciones de lectura de partituras: integracion en apps que reciben una foto de un sistema de piano y devuelven una representacion editable.

## Benchmarks y rendimiento

Resultados sobre 299 escaneos reales del conjunto de test OLiMPiC (piezas no vistas en entrenamiento), metrica TEDn (menor es mejor):

| Modelo | TEDn |
|---|---|
| Este modelo (Qwen3.5-2B-OMR) | 16,0 |
| Zeus (modelo especialista de los autores de OLiMPiC) | 14,3 |
| Gemini 3.8 Flash (zero-shot) | 47,0 |
| Gemini 3.1 Pro (zero-shot) | 53,3 |

El modelo comete aproximadamente 3 veces menos errores que Gemini 3.8 Flash y 3.1 Pro, incluso cuando a estos se les proporcionan ejemplos resueltos y la especificacion de LMX, y queda 1,7 puntos por detras del modelo especialista Zeus. Las tablas completas, intervalos de confianza y metodologia estan en el repositorio GitHub del autor.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 4,5-5 GB para los pesos (2,27B parametros a 2 bytes) mas overhead de activaciones y del codificador de vision.
- Cabe en GPUs de consumo con 8 GB o mas; el autor lo entreno en una RTX 5070 Ti Laptop de 12 GB.
- GPUs recomendadas: RTX 4090, RTX 4080, RTX 3090, RTX 5070 Ti, A100 o H100 para mayor throughput.
- Despliegue con transformers (`AutoModelForImageTextToText`) segun el ejemplo de la model card.
- Despliegue con vLLM posible, pero con `enable_prefix_caching=False`; con prefix caching activado el autor observo degradacion de las respuestas a mitad de lotes grandes.
- No se documentan latencia ni throughput concretos en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | TEDn (OLiMPiC test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-OMR | 2,27B | no disponible | 16,0 | CC BY-SA 4.0 | Hugging Face |
| Zeus (especialista OMR) | no disponible | no disponible | 14,3 | no disponible | no disponible |
| Gemini 3.8 Flash (zero-shot) | no disponible (propietario) | no disponible | 47,0 | propietaria | API |
| Gemini 3.1 Pro (zero-shot) | no disponible (propietario) | no disponible | 53,3 | propietaria | API |

Zeus es el modelo especialista de los autores de OLiMPiC y obtiene el mejor TEDn, pero no se dispone de detalles de parametros, contexto ni licencia en la informacion proporcionada. Los modelos Gemini son alternativas generalistas propietarias que, en zero-shot, rinden mucho peor en esta tarea especifica.

## Limitaciones y advertencias

- Solo cubre partituras de piano impresas del siglo XIX y vocal-piano (OpenScore Lieder); no se ha validado en otros repertorios, generos ni notaciones.
- Transcribe sistemas individuales, no paginas completas; es necesario segmentar la imagen antes de la inferencia.
- No transcribe dinamicas, letra ni marcas de pedal.
- Riesgo de alucinacion y de errores de transcripcion en simbolos ambiguos o escaneos de baja calidad; el TEDn de 16,0 implica un margen de error no despreciable.
- Licencia CC BY-SA 4.0: impone atribucion y compartir igual, lo que puede limitar su uso en productos propietarios que no quieran liberar obras derivadas.
- El modelo base Qwen3.5-2B es Apache-2.0, pero la licencia del ajuste y de los datos es CC BY-SA 4.0.
- Con prefix caching activado en vLLM se observo degradacion en lotes grandes; es necesario desactivarlo.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento fuera de la tarea de OMR.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hyuks2526/qwen3.5-2b-omr
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio GitHub del autor (tablas completas, metodologia, scripts): https://github.com/Abhi-2526/sheet-music-vlm
- Dataset de benchmark: https://huggingface.co/datasets/Hyuks2526/olimpic-scanned-omr-benchmark
- Repositorio OLiMPiC (Mayer et al., ICDAR 2024): https://github.com/ufal/olimpic-icdar24
