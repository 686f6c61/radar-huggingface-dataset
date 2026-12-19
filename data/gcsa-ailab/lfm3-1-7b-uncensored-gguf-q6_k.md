# GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q6_K

## Resumen

LFM3-1.7B-Uncensored-GGUF-Q6_K es una cuantizacion GGUF en formato Q6_K del modelo LiquidAI/LFM3-1.7B, publicado por el usuario GCSA-AiLab. Se trata de una variante "uncensored" (abliterada) del modelo original de Liquid AI, es decir, con el comportamiento de rechazo reducido mediante tecnicas de modificacion de pesos. El modelo base es un transformer hibrido de 1.728.801.600 parametros (1,73B) disenado para despliegue en el borde y agentes locales.

La relevancia de esta ficha radica en dos aspectos: por un lado, ofrece una version cuantizada en Q6_K (aproximadamente 1,33 GiB en disco) que puede ejecutarse en hardware modesto; por otro, la modificacion de rechazos introduce caveats importantes de seguridad y calidad que conviene evaluar antes de usarla en produccion. El modelo base soporta 16 idiomas segun la documentacion upstream, aunque los metadatos del Hub solo declaran chino e ingles.

El contexto declarado por el modelo original es de 262.144 tokens (256K), compartido entre entrada y salida, lo que lo hace atractivo para tareas de extraccion de campos y generacion de llamadas a herramientas con contexto largo. No obstante, el autor advierte que este modelo pequeno esta pensado para tareas acotadas y puede tener dificultades con razonamiento multi-paso complejo o programacion autonoma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 24 capas con 13 convoluciones cortas con compuerta (gated short convolutions), 5 capas de atencion de ventana deslizante y 6 capas de atencion global |
| Parametros totales | 1.728.801.600 (1,73B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K) compartidos entre entrada y salida (especificacion upstream) |
| Tipos de cuantizacion | Q6_K (unica variante en este repositorio) |
| Idiomas soportados | zh, en (metadatos del Hub); el modelo base declara 16 idiomas segun la documentacion upstream |
| Licencia | lfm-open-license-v1.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base LFM3-1.7B emplea una arquitectura hibrida que combina convoluciones cortas con compuerta y capas de atencion (ventana deslizante y global) a lo largo de 24 capas. Esta mezcla busca reducir el coste computacional frente a un transformer de atencion completa, manteniendo capacidad de modelado de contexto largo. El entrenamiento del modelo original incluye datos para uso de herramientas y salida estructurada, lo que permite extraer campos de conversaciones y generar argumentos que se ajustan a una definicion de funcion.

La variante publicada por GCSA-AiLab aplica una modificacion de comportamiento de rechazo mediante tecnicas de abliteracion (etiquetado como "abliterix"). Segun la model card, sobre un conjunto fijo de 100 prompts de Abliterix, el modelo BF16 de origen rechazo 15. Ademas, en 100 prompts benignos separados se comparo la distribucion de siguiente token a vocabulario completo en una posicion por prompt, obteniendo una divergencia KL media de aproximadamente 0,022028 entre el original y el exportado. El autor aclara que esta metrica no mide diferencias en respuestas completas ni el porcentaje de capacidad retenida, y que los resultados solo aplican a la configuracion evaluada (BF16), pudiendo diferir en variantes cuantizadas.

## Capacidades

- Generacion de texto conversacional en chino e ingles (16 idiomas declarados en el modelo base).
- Extraccion de campos y generacion de salida estructurada (JSON) a partir de conversaciones.
- Soporte de tool calling / function calling, segun la documentacion del modelo original.
- Capacidad de ajuste fino sobre datos de dominio para terminologia y formatos especificos.
- Contexto largo de hasta 262.144 tokens (segun especificacion upstream; el contexto usable depende de los ficheros, el runtime y la memoria).
- Comportamiento de rechazo reducido respecto al modelo original (15 rechazos en 100 prompts de Abliterix en la evaluacion BF16).
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Extraccion estructurada de informacion: el modelo puede recibir una conversacion o documento y devolver JSON con campos como propietario, tarea y fecha limite, usando `null` para valores ausentes. Su entrenamiento en salida estructurada y tool calling lo hace adecuado para este tipo de tareas acotadas.
- Asistentes locales en el borde: con un peso de aproximadamente 1,33 GiB en Q6_K, puede desplegarse en dispositivos con recursos limitados para tareas de generacion de texto y conversacion en ingles y chino.
- Generacion de llamadas a funciones en pipelines de automatizacion: el soporte de tool calling permite integrarlo como componente que decide que funcion invocar y con que argumentos a partir de la entrada del usuario.
- Clasificacion y etiquetado de texto: para tareas de extraccion de campos o categorizacion con contexto moderado, el modelo puede procesar lotes de entradas y devolver resultados estructurados.
- Prototipado de agentes con contexto largo: su ventana de 256K tokens permite mantener historiales extensos o documentos de referencia, aunque el autor advierte que el modelo puede tener dificultades con razonamiento multi-paso complejo.
- Evaluacion de comportamiento sin rechazos: en escenarios de investigacion donde se necesita estudiar respuestas del modelo sin filtros de seguridad, esta variante permite observar el comportamiento base, siempre que se cumplan las condiciones legales y eticas aplicables.
- Ajuste fino sobre dominio especifico: al ser un modelo pequeno, puede reentrenarse o adaptarse con datos propios para terminologia y formatos concretos, segun indica la documentacion del modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica evaluacion documentada es la comparacion de rechazos y divergencia KL descrita en la seccion de arquitectura y entrenamiento, que no constituye un benchmark de capacidades.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q6_K ocupa aproximadamente 1,33 GiB en disco; el uso de memoria depende del runtime y de la longitud de contexto. Para contexto corto, la huella de pesos ronda los 1,4-1,6 GB, a los que hay que sumar la cache KV, que crece con el contexto.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, el modelo es apto para GPU de consumo, aunque no hay datos oficiales de rendimiento.
- Cabe en GPU de consumo: si, por el tamano de pesos (aproximadamente 1,33 GiB en Q6_K), es compatible con GPU de gama media y alta con suficiente VRAM; no se dispone de cifras concretas por modelo de GPU.
- Opciones de despliegue: el autor indica que se debe usar un runtime de texto con soporte explicito para LFM3. El formato GGUF es compatible con runtimes tipo llama.cpp y Ollama, aunque la informacion no confirma compatibilidad probada con cada uno.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-Uncensored-GGUF-Q6_K (este) | 1,73B | 262.144 tokens (upstream) | lfm-open-license-v1.0 | GGUF Q6_K | Variante abliterada, rechazos reducidos |
| LiquidAI/LFM3-1.7B | 1,73B | 262.144 tokens | lfm-open-license-v1.0 | safetensors (BF16) | Modelo original sin modificacion de rechazos |
| Otros modelos de ~1,7B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- La modificacion de rechazos puede debilitar las salvaguardas del modelo original; el autor recomienda revisar la calidad y seguridad de las salidas para cada tarea.
- El autor advierte que este modelo pequeno esta pensado para tareas acotadas y puede tener dificultades con razonamiento multi-paso complejo o programacion autonoma.
- La evaluacion de divergencia KL (0,022028) se realizo sobre una posicion por prompt en 100 prompts benignos y no mide diferencias en respuestas completas ni el porcentaje de capacidad retenida.
- Los resultados de evaluacion corresponden al modelo BF16 de origen; las variantes cuantizadas pueden diferir.
- Los idiomas declarados en los metadatos del Hub son solo chino e ingles, aunque el modelo base declara 16 idiomas; el soporte real de otros idiomas no esta verificado en esta variante.
- La licencia lfm-open-license-v1.0 es una licencia "other" con terminos propios; es necesario revisar el fichero LICENSE para conocer las restricciones de uso comercial y redistribucion.
- El contexto usable depende de los ficheros, el runtime y la memoria; los 262.144 tokens son una especificacion upstream y no una garantia en esta cuantizacion.
- No se debe usar el modelo para causar dano o infringir la ley; el autor lo indica explicitamente.
- Al redistribuir, deben conservarse los avisos de licencia, copyright y atribucion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q6_K
- Fichero de pesos: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q6_K/blob/main/LFM3-Q6_K.gguf
- Licencia: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q6_K/blob/main/LICENSE
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q6_K/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q6_K/blob/main/docs/zh-CN.md
- Documentacion en chino tradicional: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q6_K/blob/main/docs/zh-TW.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q6_K/blob/main/docs/ja.md
- Documentacion en coreano: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q6_K/blob/main/docs/ko.md
- Documentacion en frances: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q6_K/blob/main/docs/fr.md
- Documentacion en portugues: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q6_K/blob/main/docs/pt.md
- Modelo original: https://huggingface.co/LiquidAI/LFM3-1.7B
- Configuracion del modelo original: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/config.json
- Tablas de evaluacion originales: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-Archive/blob/main/docs/technical-en.md#modification-and-bf16-evaluation
- Guia original: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Archive/blob/0d4a72bead862f4d8af4b887877e41c0c9e616ef/README.md
- Ficheros fuente: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Archive/tree/0d4a72bead862f4d8af4b887877e41c0c9e616ef
