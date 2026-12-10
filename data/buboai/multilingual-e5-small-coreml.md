# BuboAI/multilingual-e5-small-coreml

## Resumen
BuboAI/multilingual-e5-small-coreml es una conversión a Core ML del modelo de embeddings intfloat/multilingual-e5-small, optimizada para ejecutarse en la Apple Neural Engine (ANE) de dispositivos Apple. El autor, BuboAI, la publica como `bubo_embedder_v1` con el objetivo declarado de habilitar enrutamiento semántico de habilidades, descubrimiento de herramientas y RAG sobre conocimiento personal en la aplicación Bubo, incluyendo turnos en segundo plano en iPhone bloqueado y Apple Watch sin uso de la GPU Metal.

Se trata de un modelo de embeddings de 384 dimensiones (salida media-pooled con máscara y normalizada L2), derivado del E5 small multilingüe de intfloat. La conversión emplea unidades de cómputo `.cpuAndNeuralEngine` sin búferes de comandos GPU, con buckets de secuencia de 64, 256 y 512 tokens que comparten un único fichero de pesos `encoder.mlmodelc` en int8. La tabla de embeddings de tokens se sirve mediante mapeo de memoria en INT8 (`embed_tokens_q8.bin` más `embed_tokens_scales.bin`) y un tensor de posiciones y tipo 0 en f16.

Es relevante para desarrolladores que necesitan embeddings multilingües totalmente en dispositivo, sin dependencia de servidores ni de GPU, en el ecosistema Apple. La licencia MIT y el reducido tamaño del repositorio (0,1 GB) facilitan su integración, aunque la información publicada sobre el modelo es escasa y muy centrada en su uso dentro de Bubo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (derivado de intfloat/multilingual-e5-small), convertido a Core ML para Apple Neural Engine |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Buckets de secuencia de 64, 256 y 512 tokens |
| Tipos de cuantizacion | Pesos del encoder en int8; tabla de embeddings de tokens en INT8 con escalas; posiciones y tipo 0 en f16 |
| Idiomas soportados | Multilingüe (heredado de multilingual-e5-small); lista concreta no disponible |
| Licencia | MIT |
| Formato de pesos | Core ML (`encoder.mlmodelc`), `embed_tokens_q8.bin`, `embed_tokens_scales.bin`, `pos_and_type0_f16.bin` |

## Arquitectura y entrenamiento
El modelo es una conversión de intfloat/multilingual-e5-small, un encoder transformer de la familia E5 orientado a embeddings de frases multilingües. La conversión a Core ML mantiene el encoder con pesos cuantizados a int8 y organiza la inferencia en tres buckets de secuencia (64, 256 y 512) que comparten un único fichero de pesos. La tabla de embeddings de tokens se almacena aparte en INT8 con escalas por token y se carga mediante mapeo de memoria, mientras que los embeddings de posición y el tipo 0 se guardan en f16.

La model card no detalla el proceso de entrenamiento original (número de tokens, composición del dataset, fases de RLHF o DPO), por lo que esa información no está disponible en la documentación publicada. La innovación destacable es la conversión sin estado (`MLState` cero) y con cero búferes de comandos GPU, pensada para ejecutar inferencia en la ANE incluso con el dispositivo bloqueado o en segundo plano. No se documentan técnicas como decodificación especulativa ni atención lineal; al ser un modelo de embeddings, la salida es un vector de 384 dimensiones.

## Capacidades
- Generación de embeddings de frases multilingües de 384 dimensiones, con media-pooling enmascarado y normalización L2.
- Enrutamiento semántico de habilidades (skill routing) en aplicaciones: asignar una consulta al skill o herramienta más adecuada por similitud de embeddings.
- Descubrimiento de herramientas (tool discovery) mediante comparación de descripciones frente a embeddings de consultas.
- RAG sobre conocimiento personal (Personal Knowledge RAG) en dispositivo, indexando y recuperando fragmentos por similitud vectorial.
- Ejecución en Apple Neural Engine con unidades `.cpuAndNeuralEngine`, sin uso de GPU Metal.
- Funcionamiento en segundo plano en iPhone bloqueado y en Apple Watch, según la model card.
- Soporte multilingüe heredado del modelo base; la lista concreta de idiomas no está disponible.
- No se documentan capacidades de tool calling generativo, agentes multi-paso, visión ni audio, ya que el modelo solo produce embeddings.

## Casos de uso
- Enrutamiento de intenciones en asistentes móviles: comparar el embedding de la consulta del usuario con los embeddings de las descripciones de cada skill y seleccionar la más cercana; adecuado por su baja latencia en ANE y su funcionamiento sin GPU.
- Búsqueda semántica en conocimiento personal: indexar notas o documentos del usuario en vectores de 384 dimensiones y recuperar los fragmentos más relevantes para una pregunta, ejecutándose en dispositivo sin enviar datos a servidores.
- Descubrimiento de herramientas en agentes: mantener un catálogo de herramientas con embeddings precalculados y resolver en tiempo de ejecución cuál encaja con la petición del usuario.
- Deduplicación y agrupación de textos multilingües: calcular similitud coseno entre embeddings para detectar duplicados o agrupar mensajes por tema en aplicaciones de mensajería.
- Clasificación zero-shot ligera: comparar la consulta con descripciones de etiquetas y asignar la categoría más próxima, útil en triaje de correos o tickets en el propio dispositivo.
- Funcionalidad en Apple Watch y turnos en segundo plano: al no usar GPU Metal y ser sin estado, permite tareas de recuperación semántica en contextos de recursos limitados o con la pantalla bloqueada.
- Filtrado previo en pipelines RAG en la nube: usar el modelo en el cliente para preseleccionar candidatos y reducir el volumen de datos enviados al servidor.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no aplica en el sentido tradicional; el modelo se ejecuta en Apple Neural Engine y CPU, sin uso de GPU Metal.
- GPU recomendadas: ninguna; la conversión está diseñada para `.cpuAndNeuralEngine` con cero búferes de comandos GPU.
- Cabe en hardware de consumo Apple: sí, en iPhone y Apple Watch según la model card; el repositorio ocupa 0,1 GB.
- Opciones de despliegue: Core ML en el ecosistema Apple; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BuboAI/multilingual-e5-small-coreml | no disponible | Buckets de 64/256/512 tokens | 384 | MIT | Hugging Face (Core ML) |
| intfloat/multilingual-e5-small | no disponible en la informacion | no disponible | 384 | MIT | Hugging Face (modelo base) |
| Otros modelos de embeddings multilingües | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación se limita al modelo base del que deriva; no se dispone de datos de rendimiento ni de especificaciones de alternativas en la información proporcionada.

## Limitaciones y advertencias
- La información publicada es escasa: no hay datos de parámetros totales, composición del entrenamiento ni benchmarks.
- Al ser un modelo de embeddings, no genera texto ni realiza razonamiento; no debe usarse para tareas generativas.
- La longitud de entrada está limitada a los buckets de 64, 256 y 512 tokens; textos más largos requieren truncado o troceado.
- La lista concreta de idiomas soportados no está disponible; el comportamiento multilingüe se hereda del modelo base y no está verificado en esta conversión.
- Riesgo de sesgos y de alucinación semántica: los embeddings pueden producir similitudes engañosas en dominios especializados o con vocabulario fuera de distribución.
- La conversión está atada al ecosistema Core ML y Apple Neural Engine; no es portable a otras plataformas sin reconversión.
- Aunque la licencia es MIT, conviene verificar las condiciones del modelo base intfloat/multilingual-e5-small antes de uso comercial.
- No hay evidencia publicada de calidad de la cuantización int8 frente al modelo original; se recomienda evaluar en el dominio objetivo antes de producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/BuboAI/multilingual-e5-small-coreml
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
