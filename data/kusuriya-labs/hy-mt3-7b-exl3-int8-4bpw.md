# kusuriya-labs/Hy-MT3-7B-EXL3-INT8-4bpw

## Resumen

Hy-MT3-7B-EXL3-INT8-4bpw es una cuantizacion del modelo de traduccion tencent/Hy-MT3-7B, publicada por el usuario kusuriya-labs. El modelo base es un transformer denso de la familia Hunyuan (arquitectura `hunyuan_v1_dense`) orientado a traduccion automatica, y esta derivacion aplica cuantizacion de 4 bits en formato EXL3-INT8 con multiplicador mul24. El resultado ocupa 4.939.777.987 bytes en safetensors (5.0 GB de repositorio), lo que permite ejecutar un modelo de traduccion de gran tamano en hardware mas modesto.

La relevancia de esta ficha es doble. Por un lado, documenta un modelo de traduccion especializado con licencia Apache-2.0, lo que facilita su uso comercial. Por otro, ilustra un caso poco habitual: el formato EXL3-INT8 con mul24 no es cargable por Transformers, vLLM ni ExLlamaV3, y requiere el motor de inferencia Shelf, disenado especificamente para GPUs AMD RDNA4 con ROCm. Es, por tanto, una pieza pensada para un stack de hardware concreto (AMD) mas que para un despliegue generico en NVIDIA.

El dato de parametros del repositorio safetensors es de 2.469.831.936, inferior a los 7B que sugiere el nombre del modelo base. Esta discrepancia no se explica en la informacion disponible y debe tenerse en cuenta al planificar el despliegue. El modelo acumula 23 descargas y ningun like en el momento de la consulta, lo que indica una adopcion todavia muy temprana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, familia Hunyuan (`hunyuan_v1_dense`) |
| Parametros totales | 2.469.831.936 (segun safetensors del repo); el nombre del base indica 7B, discrepancia no explicada |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3-INT8, mul24 (`0x00DCD12D`), decoder 4.0 bpw, head_bits 6, out_scales always |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3-INT8); total 4.939.777.987 bytes |

## Arquitectura y entrenamiento

El modelo base tencent/Hy-MT3-7B emplea la arquitectura `hunyuan_v1_dense`, un transformer denso (no mezcla de expertos) de la familia Hunyuan de Tencent. La model card de esta derivacion no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO; esa informacion corresponderia al modelo original y no esta incluida en la informacion disponible.

La innovacion tecnica de esta publicacion no esta en el entrenamiento, sino en la cuantizacion. Se aplica EXL3-INT8 con multiplicador mul24 (`0x00DCD12D`), un esquema de cuantizacion por bloques con escalas de salida siempre activas (`out_scales always`), 4.0 bits por peso en el decoder y 6 bits en la cabeza. La calibracion se realizo con 250 filas por 2048 columnas. El resultado es un artefacto que solo carga el motor Shelf, orientado a AMD RDNA4 y ROCm; los frameworks habituales (Transformers, vLLM, ExLlamaV3) no lo soportan directamente.

## Capacidades

- Traduccion automatica: es la tarea declarada en el pipeline (`translation`) y la funcion principal del modelo base.
- Generacion de texto multilingue: heredada del modelo base Hy-MT3, aunque la lista concreta de idiomas no esta disponible.
- Conversacion y generacion condicionada: al ser un modelo de lenguaje completo, puede usarse para generacion de texto general, si bien su ajuste esta orientado a traduccion.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Traduccion de documentacion tecnica en pipelines de CI/CD: el modelo puede integrarse como paso de traduccion de ficheros Markdown o reStructuredText en un flujo de publicacion, generando versiones en varios idiomas de forma automatizada. Su licencia Apache-2.0 permite el uso en productos comerciales.
- Traduccion por lotes en servidores AMD: dado que el formato EXL3-INT8 solo carga en Shelf sobre ROCm, encaja en infraestructuras con GPUs AMD RDNA4 donde se quiera procesar grandes volumenes de texto sin depender de NVIDIA.
- Localizacion de interfaces y cadenas de aplicacion: el modelo puede traducir ficheros de recursos (JSON, YAML, .po) en un proceso por lotes, con revision humana posterior, aprovechando el bajo coste de inferencia de la cuantizacion a 4 bits.
- Traduccion de articulos y contenidos editoriales: util para medios o blogs que necesiten versiones multilingues de sus publicaciones, con el modelo ejecutandose en hardware local y sin enviar contenido a servicios externos.
- Investigacion en cuantizacion: sirve como caso de estudio para evaluar la perdida de calidad de EXL3-INT8 a 4 bpw frente al modelo en precision completa, comparando traducciones sobre un corpus de referencia.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en hardware propio con un motor local, permite traducir documentos sensibles sin salida a la nube, algo relevante en sectores regulados.
- Prototipado de asistentes de traduccion en tiempo real: con un modelo de este tamano cuantizado, es viable montar un servicio de traduccion interactiva en una estacion de trabajo con GPU AMD, aunque la latencia concreta no esta documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de calidad de traduccion (BLEU, COMET, chrF) ni comparaciones con el modelo base sin cuantizar, por lo que no es posible cuantificar la perdida de calidad introducida por la cuantizacion a 4 bits.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 5.0 GB en safetensors, por lo que se necesita al menos ese espacio en VRAM o memoria unificada, mas overhead del motor Shelf y de la cache KV.
- GPU recomendadas: el formato EXL3-INT8 con mul24 esta disenado para AMD RDNA4 (por ejemplo, Radeon RX 9000 series) con ROCm; el motor Shelf es el unico que carga este formato.
- Compatibilidad con GPU de consumo: si, en GPUs AMD RDNA4 con al menos 8 GB de VRAM, aunque el dato exacto de VRAM necesaria no esta documentado.
- Opciones de despliegue: Shelf (motor oficial de kusuriya-labs para AMD RDNA4 / ROCm). Transformers, vLLM y ExLlamaV3 no pueden cargar el modelo directamente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| Hy-MT3-7B-EXL3-INT8-4bpw | 2.469.831.936 (safetensors) | no disponible | EXL3-INT8, 4 bpw | Apache-2.0 | AMD RDNA4 / ROCm (Shelf) |
| tencent/Hy-MT3-7B (base) | 7B (segun nombre) | no disponible | safetensors FP/BF16 | Apache-2.0 | NVIDIA/AMD generico |
| Otros modelos de traduccion de ~7B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion mas directa es con el modelo base tencent/Hy-MT3-7B, del que esta publicacion es una derivacion cuantizada: mismo dominio de uso (traduccion) y misma licencia, pero con un formato de pesos restringido a Shelf. No se dispone de datos de rendimiento para comparar la calidad de traduccion entre ambos.

## Limitaciones y advertencias

- Compatibilidad muy restringida: el formato EXL3-INT8 con mul24 no carga en Transformers, vLLM ni ExLlamaV3; solo funciona con Shelf sobre AMD RDNA4 y ROCm. Esto excluye practicamente todo el ecosistema NVIDIA y los servidores estandar.
- Discrepancia en el numero de parametros: el safetensors declara 2.469.831.936 parametros frente a los 7B del nombre del modelo base; conviene verificar el artefacto antes de usarlo en produccion.
- Perdida de calidad por cuantizacion: al ser 4.0 bpw en el decoder, es esperable cierta degradacion en la calidad de traduccion respecto al modelo original, aunque no hay metricas publicadas que la cuantifiquen.
- Idiomas no documentados: la model card no especifica la lista de idiomas soportados, por lo que no se puede confirmar la cobertura de pares de traduccion.
- Riesgo de alucinacion: como modelo generativo, puede producir traducciones inventadas o alterar el significado en textos ambiguos o muy tecnicos; se recomienda revision humana en contenidos criticos.
- Sesgos: no hay informacion sobre sesgos del modelo base ni sobre como la cuantizacion los afecta.
- Adopcion muy baja: 23 descargas y 0 likes, sin senales de validacion por parte de la comunidad; el proyecto Shelf es de un autor independiente.
- Licencia: Apache-2.0 permite uso comercial, pero se debe conservar el aviso de licencia y verificar la licencia del modelo base original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kusuriya-labs/Hy-MT3-7B-EXL3-INT8-4bpw
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B
- Motor de inferencia Shelf: https://github.com/kusuriya-labs/shelf
