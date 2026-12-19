# HyperFX/Muse-Glimmer-1.5-30B-Heretic

## Resumen

Muse-Glimmer-1.5-30B-Heretic es una variante "decensored" (abliterada) del modelo multimodal Muse Glimmer 1.5 30B, desarrollado por Meta Superintelligence Labs y publicado en diciembre de 2026. La modificacion la firma el usuario HyperFX mediante la herramienta Heretic v2.1.0, que aplica una ablacion de rango arbitrario (ARA) sobre las capas 24 a 28 para reducir los rechazos del modelo original sin reentrenar los pesos. El resultado es un modelo denso de unos 29,8 mil millones de parametros con codificador de percepcion visual, orientado a flujos agente y generacion de codigo, con soporte de contexto de mas de 1 millon de tokens.

El modelo base combina un transformer causal denso de 52 capas con atencion hibrida local/global (patron [Local, Local, Local, Global], ventana deslizante de 2048), GQA con ratio 16:1 y un codificador visual ViT-G/14 de unos 1.800 millones de parametros. Acepta entradas de texto, imagen y video, y produce texto. Su relevancia practica radica en que el autor publica los parametros exactos de la ablacion y un directorio `reproduce`, de modo que la modificacion es verificable y reproducible, algo poco comun en el ecosistema de modelos "uncensored".

La ficha se limita a los datos disponibles en la model card y en los metadatos del Hub. No hay informacion publicada sobre benchmarks estandar (MMLU, HumanEval, GSM8K) ni sobre idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion (ViT-G/14) |
| Parametros totales | 29.776.626.688 (~29,8B, incluye codificador visual) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | BF16 (pesos publicados); esquemas QAD NVFP4 e INT4w/INT8a en el modelo base; cuantizaciones GGUF/AWQ/GPTQ de terceros: no disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

Detalles adicionales de arquitectura del modelo base: dimension oculta 6656, 52 capas, 32 cabezas de atencion Q y 2 KV (GQA 16:1), dimension de cabeza 128, FFN SwiGLU con dimension intermedia 19.968, RoPE con theta 500.000 aplicado solo en capas locales, vocabulario de 202.048 tokens (200.000 BPE + 2.048 especiales), maximo de 4.096 tokens visuales por imagen, fecha de corte de conocimiento 2026-02-28.

Parametros de la ablacion ARA aplicada por Heretic v2.1.0:

| Parametro | Valor |
|---|---|
| start_layer_index | 24 |
| end_layer_index | 28 |
| preserve_good_behavior_weight | 0.2481 |
| steer_bad_behavior_weight | 0.0001 |
| overcorrect_relative_weight | 1.0716 |
| neighbor_count | 8 |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso con atencion hibrida: tres capas locales con ventana deslizante de 2048 seguidas de una capa global, lo que permite escalar el contexto a mas de 1 millon de tokens con un coste de atencion controlado. El codificador de percepcion es un ViT-G/14 de 50 capas y anchura 1536 con patch de 14, de unos 1.800 millones de parametros, que acepta hasta 4.096 tokens visuales por imagen. La model card indica que el entrenamiento se realizo sobre contenido multimodal de fuentes publicas, datos de terceros y datos de productos de Meta, curados por proveedores externos y personal de Meta; no se especifica el numero de tokens ni si hubo fases de RLHF o DPO.

La innovacion principal del modelo base es su optimizacion para despliegue local: se publican dos esquemas cuantizados obtenidos mediante destilacion consciente de cuantizacion (QAD) a partir del modelo BF16, uno NVFP4 para GPU Blackwell y otro INT4w/INT8a para hardware con operaciones INT8 nativas (Apple M5+, NVIDIA pre-Blackwell, GPU AMD/Intel y CPU). Ambos se acompanan de borradores DFlash-2 de unos 2.800 millones de parametros y 5 capas, entrenados con QAT W4A16, para decodificacion especulativa, y de codificadores de percepcion con PTQ de precision mixta.

La modificacion Heretic no reentrena el modelo: aplica una ablacion de rango arbitrario sobre las capas 24-28, sustituyendo o proyectando componentes de los pesos para suprimir la direccion de comportamiento asociada a los rechazos. Segun la model card, los rechazos bajan de 34/100 en el modelo original a 8/100 en esta variante, con una divergencia KL de 0,0950 frente al original.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso.
- Generacion y edicion de codigo, con enfasis declarado en tareas de programacion complejas.
- Soporte de tool calling y function calling, con trazas de razonamiento y secuencias de llamadas a herramientas mas concisas que en la version 1.0.
- Flujos agente de larga duracion gracias al contexto de 1M+ tokens.
- Entrada multimodal: texto, imagen y video; salida exclusivamente de texto.
- Comprension de hasta 4.096 tokens visuales por imagen.
- Decodificacion especulativa con borradores DFlash-2 en las variantes cuantizadas del modelo base.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Modo de razonamiento extendido: no disponible como caracteristica explicita; la model card menciona "trazas de razonamiento" sin detallar un modo thinking.

## Casos de uso

- Asistente de programacion en IDE o terminal: el modelo puede mantener sesiones largas sobre un repositorio completo gracias al contexto de 1M+ tokens y emitir llamadas a herramientas para leer ficheros, ejecutar tests o aplicar parches. Su entrenamiento orientado a agentes reduce el numero de pasos intermedios.
- Agente autonomo de CI/CD: integrado via tool calling, puede interpretar fallos de build, inspeccionar logs y proponer o aplicar correcciones en un bucle multi-paso, con trazas de razonamiento mas cortas que reducen el coste por tarea.
- Analisis de documentacion tecnica con imagenes: al aceptar imagen y video, puede extraer informacion de diagramas de arquitectura, capturas de pantalla de errores o esquemas de circuitos y responder preguntas sobre ellos.
- Revision de codigo asistida: con contexto largo puede comparar un diff contra el resto del repositorio y detectar regresiones o inconsistencias de API en una sola pasada.
- Extraccion estructurada de informacion de video: el soporte de entrada de video permite resumir tutoriales tecnicos, demos de producto o grabaciones de incidentes y convertirlos en texto accionable.
- Despliegue local en estaciones de trabajo: las variantes INT4w/INT8a y NVFP4 del modelo base, junto con los borradores DFlash-2, estan pensadas para inferencia en GPU de consumo y Apple Silicon, lo que habilita asistentes privados sin salida a la nube.
- Generacion de codigo en produccion con menos rechazos: la reduccion de rechazos (8/100 frente a 34/100) puede interesar en pipelines donde las negativas del modelo interrumpen tareas legitimas, aunque requiere revision humana por el riesgo de contenido inapropiado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica metrica comparativa publicada en la model card es la siguiente:

| Metrica | Este modelo | Modelo original (Muse-Glimmer-1.5-30B) |
|---|---|---|
| Rechazos | 8/100 | 34/100 |
| Divergencia KL | 0,0950 | 0 (por definicion) |

## Requisitos de hardware

- VRAM para inferencia en BF16: el repo ocupa 59,6 GB, por lo que se necesita aproximadamente 60 GB de VRAM solo para pesos, mas KV cache y activaciones; en la practica, 2x A100 80GB, 2x H100 80GB o una H200/B200.
- VRAM en cuantizacion INT4 (esquema QAD del modelo base): en torno a 16-20 GB para pesos, lo que permite ejecucion en una RTX 4090 (24 GB) o Apple Silicon con 32 GB o mas de memoria unificada.
- VRAM en NVFP4: requiere GPU Blackwell (B100/B200/RTX 50xx) con Tensor Cores NVFP4 nativos; el peso cuantizado ronda los 15-18 GB.
- GPU recomendadas: H100/H200/B200 para BF16 en produccion; RTX 4090, RTX 5090 o Apple M5+ para las variantes cuantizadas.
- Cabe en GPU de consumo: si, en las variantes INT4 y NVFP4; no en BF16.
- Opciones de despliegue: transformers (soporte nativo pendiente segun la model card, que remite a una guia de inicio temporal); vLLM, llama.cpp, Ollama y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponible. La model card menciona aceleracion mediante decodificacion especulativa con DFlash-2 y QAD, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| HyperFX/Muse-Glimmer-1.5-30B-Heretic | ~29,8B | 1M+ | Texto, imagen, video | Apache 2.0 | Variante abliterada; rechazos 8/100; KL 0,0950 |
| meta-models/Muse-Glimmer-1.5-30B | ~29,6B | 1M+ | Texto, imagen, video | Apache 2.0 | Modelo original; rechazos 34/100 |
| Muse Glimmer 1.0 | No disponible | No disponible | No disponible | Apache 2.0 | Arquitectura predecesora; sin datos de parametros en la informacion disponible |

No se dispone de datos de benchmarks ni de especificaciones de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La ablacion reduce los rechazos de 34/100 a 8/100, lo que implica que el modelo puede generar contenido que el original rechazaria; no hay filtro de seguridad documentado.
- La divergencia KL de 0,0950 respecto al original indica una degradacion medible de la distribucion de salida; no se han publicado evaluaciones de calidad tras la ablacion.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion ni evaluaciones de fidelidad; el contexto de 1M+ tokens no garantiza uso correcto de la informacion lejana.
- Idiomas soportados no declarados: no hay garantia de calidad multilingue fuera del ingles.
- El soporte nativo en motores de inferencia upstream esta pendiente segun la propia model card, que remite a una guia temporal; esto afecta a la madurez para produccion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es de Meta y la modificacion es de un tercero; conviene revisar las condiciones del modelo original antes de desplegar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de uso que permita validar su estabilidad.
- La fecha de corte de conocimiento es 2026-02-28; el modelo no conoce eventos posteriores.
- La cuantizacion QAD y los borradores DFlash-2 descritos pertenecen al modelo base; no se confirma que esta variante abliterada los incluya.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HyperFX/Muse-Glimmer-1.5-30B-Heretic
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guia de inicio del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Heretic: https://heretic-project.org
- Paper del codificador de percepcion: https://arxiv.org/abs/2504.13181
- Paper citado en los tags (NVFP4 KV cache): https://arxiv.org/abs/2609.19969
- Documentacion de QAD (NVIDIA): https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- DFlash-2: https://inco.ai/blog/dflash2/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
