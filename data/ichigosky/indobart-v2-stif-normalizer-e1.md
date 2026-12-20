# IchigoSky/indobart-v2-stif-normalizer-e1

## Resumen

IndoBART-v2 informal-to-formal query normalizer (E1) es un modelo de generacion texto-a-texto obtenido mediante fine-tuning de `indobenchmark/indobart-v2` sobre el conjunto de datos STIF-Indonesia. Su tarea es la normalizacion de consultas en indonesio: convertir preguntas o frases escritas en registro informal (coloquial, con abreviaturas y ortografia laxa) en su equivalente formal y estandarizado. Lo desarrolla IchigoSky como proyecto de curso de Deep Learning en la Universidad Binus (grupo 15, LE01).

El modelo parte de la arquitectura mBART de 131.583.044 parametros y se ha entrenado con 2.114 pares de entrenamiento durante 3 epocas, con el codificador descongelado, tasa de aprendizaje 5e-5 y semilla 42. El resultado reportado por el autor es un chrF de 78,46 sobre 150 consultas en forma de pregunta en el conjunto de prueba, frente a 65,45 para la entrada informal sin normalizar.

Su relevancia es acotada pero concreta: cubre un paso de preprocesado linguistico especifico del indonesio (normalizacion de queries) que suele ser necesario antes de tareas de recuperacion de informacion, generacion aumentada por recuperacion o clasificacion de intenciones en sistemas conversacionales en ese idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mBART (transformer encoder-decoder, base `indobenchmark/indobart-v2`) |
| Parametros totales | 131.583.044 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | indonesio (`id`) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,5 GB |
| Tarea (pipeline) | text2text-generation / text-normalization |
| Tokenizador | `sentencepiece.bpe.model` del modelo base, con empaquetado propio (token de idioma id 40002, vocabulario redimensionado a 40004) |
| Conjunto de datos de entrenamiento | `haryoaw/stif-indonesia` (2.114 pares) |
| Hiperparametros de entrenamiento | 3 epocas, lr 5e-5, semilla 42, codificador descongelado |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mBART del punto de partida `indobenchmark/indobart-v2`: un transformer encoder-decoder con atencion completa, disenado originalmente para traduccion automatica multilingue y adaptado al indonesio. El fine-tuning se realizo sobre STIF-Indonesia con 2.114 pares de entrada informal y salida formal, descongelando el codificador y manteniendo el resto de la configuracion del modelo base. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion adicionales.

Un detalle tecnico relevante es el manejo del tokenizador: se emplea el `sentencepiece.bpe.model` del modelo base, pero con un empaquetado personalizado en el cuaderno del proyecto que fija el token de idioma en el id 40002 y redimensiona el vocabulario a 40004 entradas. Esto implica que la integracion en produccion debe reproducir exactamente esa configuracion de tokenizador y `vocab_size`; de lo contrario, los ids de los tokens no coincidiran con los pesos entrenados.

## Capacidades

- Generacion de texto texto-a-texto orientada a normalizacion de consultas en indonesio: transforma registro informal en formal.
- Reescritura de preguntas manteniendo la intencion original (el autor reporta evaluacion especifica sobre 150 consultas en forma de pregunta).
- Procesamiento de un unico idioma: indonesio (`id`).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta modo thinking, vision, audio ni capacidades multimodales.
- No se documenta capacidad multilingue mas alla del indonesio.

## Casos de uso

- Normalizacion previa a motores de busqueda o RAG en indonesio: las consultas coloquiales de los usuarios se convierten a forma estandar antes de la recuperacion, lo que reduce el desajuste lexico entre la consulta y los documentos indexados.
- Clasificacion de intenciones en chatbots: al normalizar la entrada informal a una forma canonica, los clasificadores posteriores reciben texto mas homogeneo y con menos variacion ortografica.
- Preprocesado de conjuntos de datos de preguntas y respuestas: limpieza y estandarizacion de corpus de consultas informales antes de entrenar otros modelos o de construir evaluaciones.
- Moderacion y analisis de contenido generado por usuarios: convertir texto coloquial a registro formal para revision humana o para alimentar pipelines de analisis linguistico.
- Sistemas de atencion al cliente en indonesio: estandarizar la formulacion de la consulta del usuario para enrutarla al departamento o base de conocimiento adecuados.
- Generacion de pares de entrenamiento para tareas auxiliares: usar el modelo para producir versiones formales de consultas informales y ampliar datasets de normalizacion o de parafraseo controlado.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| chrF en test (entrada informal normalizada) | 78,46 | 150 consultas en forma de pregunta |
| chrF en test (entrada informal sin normalizar) | 65,45 | Linea base de comparacion del autor |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,5 GB solo de pesos, mas memoria de activaciones y cache de atencion; en la practica, alrededor de 1-2 GB para secuencias cortas.
- En fp16/bf16: aproximadamente 0,26 GB de pesos, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada de gama alta; funciona en CPU y en GPU consumer como RTX 3060, RTX 4090 o superiores sin problema. En entornos de servidor, A100 o H100 son innecesarias para este tamano.
- Opciones de despliegue: al ser un modelo mBART con pesos safetensors, es compatible con `transformers` (pipeline de text2text-generation) y con servidores tipo TGI o vLLM si se exporta correctamente. La integracion con llama.cpp u Ollama no esta documentada y requeriria conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IndoBART-v2 STIF normalizer (E1) | 131,6 M | no disponible | Normalizacion informal a formal (indonesio) | MIT | Hugging Face |
| `indobenchmark/indobart-v2` (modelo base) | ~131,6 M | no disponible | Generacion texto-a-texto general en indonesio | no disponible en esta ficha | Hugging Face |
| mBART-50 (base multilingue) | ~610 M | no disponible | Traduccion multilingue | MIT | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada; la unica referencia cuantitativa es el chrF del propio modelo frente a la entrada sin normalizar (78,46 frente a 65,45).

## Limitaciones y advertencias

- Proyecto academico de curso: el entrenamiento se limita a 2.114 pares y 3 epocas, por lo que la cobertura de fenomenos informales es probablemente reducida y puede degradarse fuera del dominio de STIF-Indonesia.
- Solo indonesio: no hay soporte documentado para otros idiomas, incluido el castellano.
- Configuracion de tokenizador personalizada (token de idioma 40002, vocabulario 40004): cualquier uso debe replicar exactamente ese empaquetado o los resultados seran invalidos.
- Riesgo de alucinacion y de reescrituras que alteren la intencion original de la consulta, especialmente en entradas muy coloquiales o con errores ortograficos no vistos en entrenamiento.
- No se documentan sesgos conocidos ni evaluaciones de robustez; al tratarse de un fine-tuning pequeno, no hay garantias de comportamiento estable en produccion.
- Licencia MIT: permite uso comercial y modificacion, pero conviene verificar las condiciones del modelo base `indobenchmark/indobart-v2` y del dataset `haryoaw/stif-indonesia` antes de un despliegue comercial.
- No se documenta longitud maxima de contexto soportada; las entradas largas pueden truncarse segun la configuracion del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso o validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IchigoSky/indobart-v2-stif-normalizer-e1
- Modelo base: https://huggingface.co/indobenchmark/indobart-v2
- Conjunto de datos: https://huggingface.co/datasets/haryoaw/stif-indonesia
- Codigo del proyecto: https://github.com/IchigoSky21/deep-learning
