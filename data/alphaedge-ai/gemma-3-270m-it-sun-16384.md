# alphaedge-ai/gemma-3-270m-it-sun-16384

## Resumen

`alphaedge-ai/gemma-3-270m-it-sun-16384` es una version recortada (trimmed) del modelo `google/gemma-3-270m-it` de Google, especializada en el idioma sundanés mediante reduccion de vocabulario. El modelo reduce el vocabulario original de 262.144 tokens a 16.384 tokens, lo que supone una reduccion del 93,75% en la tabla de embeddings y una disminucion del 58,67% en el numero total de parametros (de 268.098.176 a 110.811.776). El resultado es un modelo de 0,2 GB en el repositorio, pensado para inferencia en entornos con recursos muy limitados.

La tecnica de trimming, documentada por Loïck Bourdois y colaboradores en el blog de Hugging Face, elimina los tokens poco frecuentes en el idioma objetivo y reindexa los embeddings y la cabeza de salida. Para el minado de tokens se emplearon 102.316 textos del dataset `lbourdois/fineweb-2-trimming`. El modelo conserva la naturaleza conversacional (sufijo `-it`) del modelo base y se distribuye bajo los Terminos de Uso de Gemma.

Su relevancia radica en que demuestra una via practica para adaptar modelos compactos a idiomas de bajos recursos sin reentrenar desde cero: se mantiene el comportamiento del modelo original en el idioma objetivo con una huella de memoria mucho menor, a costa de perder capacidad en otros idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (gemma3_text) |
| Parametros totales | 110.811.776 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | sundanés (`su`) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `gemma3_text` del modelo base `google/gemma-3-270m-it`, un transformer decoder-only de la familia Gemma 3. La modificacion principal es la reduccion del vocabulario de 262.144 a 16.384 tokens mediante la tecnica de trimming: se identifican los tokens mas frecuentes en el corpus objetivo (102.316 textos de `lbourdois/fineweb-2-trimming`) y se eliminan el resto, reindexando la matriz de embeddings y la proyeccion de salida. Esto explica la reduccion del 58,67% en parametros totales, ya que la tabla de embeddings de un modelo de 270M representa una fraccion muy significativa de su peso.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de preentrenamiento original ni si hubo fases de RLHF o DPO en el modelo base. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) en la informacion proporcionada. El modelo se presenta como una version cuantizada/recortada del base, con relacion `base_model_relation: quantized`.

## Capacidades

- Generacion de texto conversacional en sundanés, con plantilla de chat (`apply_chat_template`).
- Razonamiento basico y respuesta a instrucciones heredadas del modelo `-it` original.
- Generacion de codigo y matematicas: capacidad residual del modelo base, aunque degradada por la reduccion de vocabulario.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al sundanés; el propio autor advierte que el rendimiento en otros idiomas puede degradarse al haberse eliminado tokens no frecuentes en el idioma objetivo.
- Capacidad especial: no se documentan modos de pensamiento, vision ni audio.

## Casos de uso

- Procesamiento de texto en sundanés en entornos embebidos: el modelo ocupa 0,2 GB y 110M de parametros, lo que permite ejecutarlo en dispositivos con memoria muy limitada (moviles, Raspberry Pi, microcontroladores con suficiente RAM) para tareas de generacion de texto y respuesta a instrucciones en sundanés.
- Atencion al cliente en sundanés: puede gestionar conversaciones multi-turno mediante la plantilla de chat del modelo base, aunque la longitud de contexto no esta documentada y conviene validarla antes de produccion.
- Clasificacion y etiquetado de textos en sundanés: al ser un modelo pequeno y rapido, es adecuado para tareas de extraccion de informacion, resumen o categorizacion en pipelines de procesamiento por lotes.
- Prototipado rapido de aplicaciones NLP para idiomas de bajos recursos: sirve como punto de partida para experimentar con tecnicas de trimming y evaluar el impacto de la reduccion de vocabulario antes de invertir en modelos mayores.
- Generacion de contenido en sundanés para webs o aplicaciones locales: su bajo coste de inferencia permite desplegarlo en servidores modestos con TGI o transformers.
- Investigacion sobre compresion de vocabulario: el modelo es un caso de estudio reproducible para medir la relacion entre tamano de vocabulario, parametros totales y calidad en el idioma objetivo.
- Educacion y demostraciones: al caber en cualquier GPU consumer, permite mostrar en aula o demo como funciona un modelo conversacional sin requerir infraestructura costosa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de tamano (vocabulario y parametros) y no incluye evaluaciones de calidad (MMLU, HumanEval, GSM8K u otras) ni comparaciones numericas con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 110M de parametros en safetensors (0,2 GB), la inferencia en fp32 requiere aproximadamente 0,5 GB de VRAM; en fp16/bf16, alrededor de 0,25 GB; en cuantizacion de 8 bits o 4 bits, por debajo de 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien funciona en CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer e incluso en CPU y dispositivos embebidos.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (`endpoints_compatible`), y previsiblemente llama.cpp/Ollama si se genera el GGUF correspondiente (no documentado).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una latencia muy baja en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-270m-it-sun-16384 | 110.811.776 | 16.384 | no disponible | Gemma Terms of Use | Hugging Face |
| google/gemma-3-270m-it | 268.098.176 | 262.144 | no disponible | Gemma Terms of Use | Hugging Face |
| Otros modelos trimmed de Gemma 3 270M | no disponible | no disponible | no disponible | Gemma Terms of Use | Hugging Face |

La comparativa principal es con el modelo base `google/gemma-3-270m-it`: el modelo recortado reduce parametros un 58,67% y vocabulario un 93,75%, a cambio de especializarse en sundanés y perder cobertura multilingue. No se dispone de datos de rendimiento comparativo entre ambos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Gemma 3, hereda los sesgos del modelo base.
- Riesgo de alucinacion: presente como en cualquier modelo de 110M de parametros; la reduccion de vocabulario puede incrementar errores en dominios tecnicos o con terminologia fuera del vocabulario recortado.
- Limitaciones de contexto o idioma: el modelo esta optimizado exclusivamente para sundanés; el autor advierte explicitamente que el rendimiento en otros idiomas puede degradarse porque se eliminaron tokens no frecuentes en el idioma objetivo. La longitud de contexto no esta documentada.
- Restricciones de licencia: uso gobernado por los Gemma Terms of Use; el modelo no esta afiliado ni respaldado por Google. Es necesario revisar los terminos antes de uso comercial.
- Caveats para produccion: no hay benchmarks publicados que validen la calidad tras el trimming; conviene evaluar en el caso de uso concreto antes de desplegar. El modelo tiene solo 36 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es escasa. La relacion `base_model_relation: quantized` indica que es una version recortada, no un modelo entrenado desde cero.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-270m-it-sun-16384
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Gemma 3: https://arxiv.org/abs/2503.19786
- Terminos de Uso de Gemma: https://ai.google.dev/gemma/terms
