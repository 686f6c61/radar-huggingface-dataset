# hansenvalueinvesting/firefly-lumen

## Resumen

firefly-lumen es un modelo de embeddings de frases (sentence-similarity) publicado por el usuario hansenvalueinvesting, derivado mediante fine-tuning de sentence-transformers/all-MiniLM-L6-v2. Su proposito es actuar como el motor de busqueda semantica del proyecto firefly, una libreria local de memoria para agentes de IA distribuida como paquete npm (firefly-memory). Convierte tanto una consulta corta como un fragmento de memoria guardada en vectores de 384 dimensiones para recuperar la memoria o frase relevante.

El modelo mantiene la arquitectura BERT de 6 capas del modelo base, con pooling por media y normalizacion L2, y se distribuye en formato ONNX con cuantizacion de 8 bits (23 MB), pensado para ejecutarse en el navegador o en Node mediante transformers.js. El fine-tuning se realizo sobre 13.692 pares consulta-memoria generados sinteticamente a partir de 2.193 memorias ficticias en 25 mundos inventados, sin datos reales de usuarios ni benchmarks.

Es relevante porque ejemplifica una tendencia practica: modelos de embeddings pequenos, cuantizados y especializados en tareas concretas de memoria de agentes, que pueden ejecutarse localmente sin GPU y sin enviar datos a servicios externos. La ganancia frente al modelo base es modesta en la primera version, pero el caso de uso esta bien delimitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (derivado de all-MiniLM-L6-v2, 6 capas) |
| Parametros totales | no disponible (modelo base MiniLM-L6 de ~22,7 M; el repo pesa 0,1 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX con pesos de 8 bits (onnx/model_quantized.onnx, 23 MB) |
| Idiomas soportados | no disponible (el modelo base es multilingue parcial; no se especifica) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (transformers.js) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de sentence-transformers/all-MiniLM-L6-v2: un transformer BERT de 6 capas con embedding de 384 dimensiones, pooling por media sobre la secuencia y normalizacion L2 de la salida. El autor no documenta cambios en la arquitectura, solo el ajuste fino de los pesos para la tarea de recuperacion de memoria.

El entrenamiento se realizo sobre 13.692 pares de consulta y texto de memoria que deberia recuperarse, construidos a partir de 2.193 memorias ficticias repartidas en 25 mundos inventados. Los ejemplos negativos (respuestas incorrectas) se tomaron de otras memorias del mismo mundo, lo que fuerza al modelo a discriminar dentro de un contexto tematicamente cercano. No se emplearon datos reales de usuarios ni conjuntos de benchmark, y la model card no detalla hiperparametros, numero de epocas ni funcion de perdida.

## Capacidades

- Generacion de embeddings de frases de 384 dimensiones, normalizados, para similitud coseno.
- Recuperacion semantica de fragmentos de memoria a partir de consultas cortas o conversacionales.
- Discriminacion entre memorias del mismo dominio o "mundo" simulado.
- Soporte de consultas en lenguaje natural con intenciones como busqueda o peticion de olvido ("forget that the launch is in May").
- Ejecucion en transformers.js (navegador y Node) mediante ONNX.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso por si mismo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Memoria local para agentes de IA: integrado en firefly-memory, el modelo indexa y recupera recuerdos almacenados localmente sin salida a la nube, adecuado para agentes que necesitan persistencia entre sesiones en entornos de escritorio o navegador.
- Busqueda semantica en asistentes conversacionales: convierte consultas cortas ("when is the launch?") en vectores para localizar la frase relevante en un historial, gracias a su entrenamiento especifico en pares consulta-memoria.
- Gestion de olvido selectivo: el modelo permite identificar que frase concreta debe eliminarse cuando el usuario pide olvidar un dato, un caso documentado en el test de olvido de firefly.
- Clasificacion y deduplicacion de notas: al generar embeddings normalizados de 384 dimensiones, puede agrupar notas o entradas de memoria similares mediante similitud coseno en pipelines ligeros.
- Despliegue en navegador o extension: al distribuirse en ONNX de 23 MB con pesos de 8 bits, cabe en aplicaciones web con transformers.js sin servidor dedicado.
- Prototipado rapido de RAG local: util como recuperador inicial en sistemas de recuperacion aumentada de baja latencia donde no se requiere un modelo de embeddings grande.

## Benchmarks y rendimiento

Resultados publicados en la model card (version 1 frente al modelo base, ambos con pesos de 8 bits):

| Test | Modelo base | Lumen |
|---|---|---|
| Memorias ficticias no vistas en entrenamiento: memoria correcta en primera posicion | 45% | 68% |
| Test de busqueda de firefly, 98 busquedas sobre 521 memorias: memoria correcta devuelta | 78 | 79 |
| Mismo test, solo el modelo: memoria correcta en el top 3 | 83 | 91 |
| Test de olvido de firefly, 35 casos: frase correcta eliminada | 26 | 31 |

El propio autor senala que la mejora en el test de busqueda de firefly es pequena en esta primera version.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en inferencia; el archivo cuantizado de 8 bits ocupa 23 MB.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (por ejemplo RTX 3060 o superior) es mas que suficiente si se desea acelerar.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU (navegador, Raspberry Pi, portatiles).
- Opciones de despliegue: transformers.js (libreria oficial del repo), ONNX Runtime; compatible con el paquete npm firefly-memory.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| firefly-lumen | ~22,7 M (base MiniLM-L6) | no disponible | 68% acierto top-1 en memorias sinteticas no vistas | apache-2.0 | Hugging Face, ONNX 23 MB |
| sentence-transformers/all-MiniLM-L6-v2 | ~22,7 M | 256 tokens (segun documentacion del base) | 45% en el mismo test; referencia general de embeddings | apache-2.0 | Hugging Face, ampliamente usado |
| Otros modelos de embeddings pequenos (p. ej. BGE-small, E5-small) | 33-118 M | 512 tokens tipicamente | no disponible en la informacion proporcionada | MIT o apache-2.0 segun variante | Hugging Face |

La comparativa con alternativas fuera del modelo base no esta respaldada por datos proporcionados; los valores de contexto y rendimiento de terceros deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos (25 mundos inventados); el rendimiento en dominios reales puede degradarse respecto a los tests publicados.
- La ganancia frente al modelo base en el test de busqueda propio de firefly es marginal (78 frente a 79), por lo que el autor lo describe como primera version.
- No es un modelo generativo: no puede responder preguntas ni generar texto, solo producir embeddings.
- Idiomas soportados no documentados; al derivar de MiniLM-L6, el soporte multilingue es limitado y no garantizado.
- Longitud de contexto no especificada en la model card; conviene consultar la del modelo base.
- Riesgo de alucinacion no aplica directamente (no genera texto), pero la recuperacion puede devolver memorias incorrectas si la similitud coseno es ambigua.
- Licencia apache-2.0 permite uso comercial, pero el proyecto firefly y sus datos sinteticos no incluyen garantias de calidad para produccion.
- No se han publicado evaluaciones independientes ni benchmarks estandar (MTEB, etc.).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hansenvalueinvesting/firefly-lumen
- Web del proyecto: https://hansenvalueinvesting.github.io/firefly/
- Documentacion de Lumen: https://hansenvalueinvesting.github.io/firefly/documentation.html#lumen
- Codigo fuente: https://github.com/hansenvalueinvesting/firefly
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
