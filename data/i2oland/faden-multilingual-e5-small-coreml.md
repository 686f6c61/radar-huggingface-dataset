# I2olanD/faden-multilingual-e5-small-coreml

## Resumen

faden-multilingual-e5-small-coreml es una conversión a Core ML del modelo de embeddings intfloat/multilingual-e5-small, publicada por el usuario I2olanD para su uso en la aplicación de notas faden. No se trata de un modelo generativo ni de un modelo entrenado desde cero: es un artefacto de despliegue que empaqueta los pesos del modelo base en formato `.mlmodelc`, cuantizados a int8, con las operaciones de mean pooling y normalización L2 ya integradas en el grafo. El resultado es un encoder de frases que produce vectores de 384 dimensiones ejecutable de forma local en dispositivos Apple.

La relevancia de esta ficha es acotada: el modelo base multilingual-e5-small es un sentence-embedding multilingüe de la familia E5 de Microsoft (intfloat), pensado para recuperación semántica y búsqueda. Esta conversión concreta permite ejecutar esa búsqueda semántica en el dispositivo, sin llamadas a servidor, en una app de notas. El repositorio es pequeño (0,1 GB), no tiene descargas ni likes y no incluye evaluación propia; toda la calidad funcional hereda del modelo base.

Conviene subrayar que la model card es muy escueta y no documenta el proceso de conversión, el conjunto de evaluación ni el rendimiento en hardware Apple. Los datos que figuran a continuación provienen de la model card y de los metadatos de Hugging Face; lo que no aparece ahí se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (modelo base multilingual-e5-small), convertido a Core ML |
| Parametros totales | no disponible en la model card (el modelo base E5-small tiene ~118 M; dato no verificado en esta ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | secuencias de 32, 64, 128, 256 y 512 tokens (formas de entrada fijas) |
| Tipos de cuantizacion | int8, lineal simetrica |
| Idiomas soportados | no disponible en la model card (el modelo base E5 es multilingue) |
| Licencia | MIT |
| Formato de pesos | Core ML (`.mlmodelc`); tokenizer en `tokenizer.json` |
| Dimension del embedding | 384 valores float32 |
| Entradas | `input_ids` y `attention_mask` (int32, shape `[1, n]`) |
| Salidas | `embedding` (float32, 384) |
| Pooling y normalizacion | mean pooling y L2 incluidas en el modelo |
| Revision del modelo base | `614241f622f53c4eeff9890bdc4f31cfecc418b3` |

## Arquitectura y entrenamiento

El artefacto no entrena nada: es una compilación del modelo base intfloat/multilingual-e5-small a Core ML. La arquitectura subyacente es un transformer encoder tipo BERT small, que produce representaciones de frase mediante mean pooling sobre los tokens y normalización L2, ambas operaciones incorporadas al grafo convertido. La cuantización es int8 lineal simétrica, lo que reduce el tamaño y acelera la inferencia en el Neural Engine o la GPU de Apple, a costa de una pérdida de precisión no cuantificada en la model card.

No se documentan en el repositorio ni el número de tokens de entrenamiento, ni la composición del dataset, ni si hubo ajuste con RLHF o DPO; esos detalles corresponden al modelo base y no se reproducen aquí. Tampoco se describe el pipeline de conversión (versión de coremltools, calibración de la cuantización, tolerancias). La única innovación técnica declarada es la integración de pooling y normalización dentro del modelo y la fijación de cinco longitudes de secuencia (32 a 512) para permitir trazado estático en Core ML.

## Capacidades

- Generación de embeddings de frase de 384 dimensiones para búsqueda semántica y similitud coseno.
- Recuperación multilingüe heredada del modelo base E5 (idiomas concretos no verificados en esta ficha).
- Soporte de prefijos `query: ` y `passage: `, tal como especifica el modelo base, para distinguir consultas de documentos.
- Ejecución totalmente local en dispositivos Apple mediante Core ML, sin dependencia de red.
- Entradas de longitud fija (32, 64, 128, 256, 512), lo que simplifica el despliegue pero limita la flexibilidad.
- No soporta generación de texto, tool calling, razonamiento multi-paso, visión ni audio: es exclusivamente un encoder de embeddings.

## Casos de uso

- Búsqueda semántica en una app de notas: indexar las notas como pasajes con prefijo `passage: ` y las consultas con `query: `, y recuperar por similitud coseno en el dispositivo. Es el caso para el que se creó el artefacto.
- Asistente de búsqueda offline en macOS/iOS: al ejecutarse en Core ML, funciona sin conexión y sin enviar contenido del usuario a servidores, lo que ayuda al cumplimiento de privacidad.
- Deduplicación y agrupación de notas: calcular embeddings de todos los documentos y agrupar por cercanía para detectar duplicados o temas relacionados.
- Clasificación zero-shot ligera: comparar el embedding de un texto con embeddings de etiquetas descriptivas para asignar categorías sin entrenamiento adicional.
- Filtrado previo en un pipeline RAG local: usar el modelo para recuperar candidatos y reservar un modelo mayor (en servidor) solo para la generación.
- Búsqueda multilingüe en colecciones personales: si el modelo base cubre los idiomas del usuario, permite consultar en un idioma y recuperar notas en otro; la cobertura concreta debe validarse, pues la model card no la detalla.
- Prototipado rápido en Xcode: al ser un `.mlmodelc` con formas de entrada fijas, se integra directamente en apps Swift sin infraestructura de servidores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de recuperación (Recall@k, nDCG), comparaciones con el modelo base en float32 ni mediciones de latencia o throughput en hardware Apple. Tampoco se cuantifica la degradación introducida por la cuantización int8.

## Requisitos de hardware

- VRAM: no aplica en el sentido de GPU dedicada; el modelo se ejecuta en el Neural Engine, la GPU o la CPU de Apple mediante Core ML.
- Tamaño del repositorio: 0,1 GB, coherente con un encoder small cuantizado a int8.
- Hardware recomendado: dispositivos Apple con Neural Engine (iPhone, iPad, Apple Silicon). No es ejecutable en GPU NVIDIA ni en CPU x86 sin una nueva conversión.
- Cabe en cualquier dispositivo Apple moderno; el consumo de memoria es reducido por la cuantización int8 y las dimensiones de entrada acotadas.
- Opciones de despliegue: Core ML (`.mlmodelc`) en apps Swift/Objective-C. No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, que esperan formatos GGUF o safetensors.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Uso |
|---|---|---|---|---|---|
| faden-multilingual-e5-small-coreml | no disponible (base E5-small) | 32-512 tokens (fijo) | Core ML int8 | MIT | Embeddings en dispositivo Apple |
| intfloat/multilingual-e5-small (base) | ~118 M (no verificado) | hasta 512 tokens | safetensors/PyTorch | MIT | Embeddings en servidor/GPU |
| Otras conversiones Core ML de sentence-transformers | variable | variable | Core ML | variable | Embeddings en dispositivo Apple |

La comparación relevante es contra el modelo base: esta conversión ofrece el mismo objetivo funcional (embeddings de 384 dimensiones) con menor tamaño y ejecución local, pero sin garantías publicadas de equivalencia numérica. Frente a alternativas como all-MiniLM-L6-v2, la diferencia principal es la cobertura multilingüe del modelo base E5, aunque no se ha verificado en esta ficha.

## Limitaciones y advertencias

- Artefacto de despliegue, no un modelo nuevo: cualquier limitación del modelo base (sesgos, calidad multilingüe desigual) se hereda sin cambios.
- No hay evaluación publicada de la degradación por cuantización int8; la similitud con el modelo original en float32 es desconocida.
- Longitudes de entrada fijas (32, 64, 128, 256, 512): los textos deben truncarse o rellenarse, lo que puede perder información en documentos largos.
- Solo ejecutable en el ecosistema Apple; requiere reconversión para otros entornos.
- Repositorio sin descargas ni validación de la comunidad; el autor no documenta el proceso de conversión, lo que dificulta reproducirlo o auditarlo.
- Licencia MIT heredada del modelo base; conviene revisar los términos del modelo original y citar a sus autores (intfloat / Liang Wang et al.).
- Riesgo de alucinación no aplica (no genera texto), pero sí de recuperaciones irrelevantes si los prefijos `query:`/`passage:` no se usan correctamente.
- La cobertura de idiomas no está declarada en la model card; no asumir multilingüismo completo sin probarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/I2olanD/faden-multilingual-e5-small-coreml
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Paper de la familia E5 (referencia del modelo base): https://arxiv.org/abs/2212.03533
- Documentación de Core ML: https://developer.apple.com/documentation/coreml
- Repositorio de coremltools: https://github.com/apple/coremltools
