# Anshulgada/tabman-embeddinggemma-2-740m

## Resumen

Tabman EmbeddingGemma 2 (740M) es un modelo de embeddings de frases y documentos derivado de `google/embeddinggemma-2`, afinado por Anshulgada para la organizacion semantica de pestanas de navegador, busqueda semantica e historial web dentro de la extension Tabman (Brave Tab Manager). Resuelve un problema muy concreto: agrupar y recuperar pestanas abiertas por significado en lugar de por coincidencia literal de titulo o URL, con un coste de memoria lo bastante bajo como para ejecutarse dentro del propio navegador.

El modelo mantiene la arquitectura transformer del checkpoint base (~744 millones de parametros, 768 dimensiones nativas, ventana de 8.192 tokens) y anade un entrenamiento contrastivo con Matryoshka Representation Learning (MRL), de modo que las representaciones pueden truncarse a 512, 256 o 128 dimensiones conservando practicamente la misma geometria semantica. El autor reporta que el truncado a 128 dimensiones no degrada la precision en su suite de evaluacion y reduce el almacenamiento y el coste de calculo de distancias en un 83,3%.

Es relevante ahora por dos motivos: la posibilidad de ejecutar inferencia en el navegador mediante ONNX INT8 y WebGPU con Transformers.js, y la existencia de una version cuantizada del modelo base. La licencia Apache 2.0 facilita su integracion en productos comerciales, aunque el alcance real del afinado es estrecho (dominio de gestion de pestanas y verticales web) y el modelo solo declara soporte de ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (derivado de google/embeddinggemma-2), con Matryoshka Representation Learning |
| Parametros totales | 744.371.512 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (el autor indica 512 tokens probados para titulos y URLs) |
| Tipos de cuantizacion | INT8 ONNX (WebGPU y CPU); pesos PyTorch en bfloat16 para servidor |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

Dimensiones de salida: 768 nativas, con truncado MRL a 512, 256 y 128 (recomendada en tiempo de ejecucion). Funcion de perdida: `MultipleNegativesRankingLoss` envuelta en `MatryoshkaLoss`. Tamano del repositorio: 2,4 GB.

## Arquitectura y entrenamiento

El modelo parte del checkpoint `google/embeddinggemma-2` y conserva su backbone transformer de ~740M parametros con salida de 768 dimensiones. Sobre esa base se aplico un afinado contrastivo con 18.000 tripletas estratificadas en 18 verticales web distintas, usando `MultipleNegativesRankingLoss` combinada con `MatryoshkaLoss` para calcular penalizaciones de forma simultanea en 768, 512, 256 y 128 dimensiones. El entrenamiento se realizo en precision bfloat16 sobre una NVIDIA RTX A6000 de 48 GB de VRAM.

La innovacion tecnica principal es la combinacion de MRL con un dominio de entrenamiento muy segmentado por tipo de sitio (documentacion de API, DevOps, frontend, bases de datos, productividad, foros, finanzas, streaming, comercio electronico, investigacion academica, etc.). Esto produce un espacio de embeddings en el que las representaciones truncadas mantienen la geometria de agrupacion, lo que permite almacenar vectores de 128 dimensiones en el navegador sin reentrenar ni recalcular indices. La model card menciona un backbone multimodal (texto, vision y audio) heredado del modelo base, pero no se documenta ningun uso efectivo de vision o audio en este afinado.

## Capacidades

- Generacion de embeddings de frases y documentos para similitud semantica y recuperacion (pipeline `sentence-similarity`, tarea `feature-extraction`).
- Truncado Matryoshka a 768, 512, 256 y 128 dimensiones sin reentrenamiento.
- Agrupacion semantica de pestanas de navegador y URLs por vertical y por tema.
- Busqueda semantica sobre historial web y marcadores.
- Clasificacion zero-shot (etiqueta declarada en el repositorio).
- Ejecucion en navegador mediante Transformers.js con WebGPU y fallback a CPU con ONNX Runtime.
- Inferencia en servidor con PyTorch CUDA en bfloat16 para indexacion centralizada.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de embeddings, no generativo.
- Capacidad multilingue: no disponible; solo se declara ingles.

## Casos de uso

- Agrupacion automatica de pestanas en el navegador: la extension calcula el embedding de titulo y URL de cada pestana, lo trunca a 128 dimensiones y agrupa por similitud coseno. Con 8-15 ms por pestana en WebGPU INT8, el agrupado se percibe como instantaneo al abrir o cerrar pestanas.
- Busqueda semantica en el historial: el usuario escribe una consulta en lenguaje natural y el modelo recupera paginas visitadas por significado, no por coincidencia de palabras clave, gracias a la ventana de 8.192 tokens y al indice de vectores de 128 dimensiones.
- Deduplicacion de pestanas: detecta pestanas que apuntan al mismo contenido (por ejemplo, distintas URLs de un mismo issue de GitHub o de una misma pregunta de StackOverflow) comparando distancias coseno sobre los embeddings truncados.
- Clasificacion zero-shot de URLs por categoria: asigna cada pestana a un vertical (finanzas, DevOps, investigacion, comercio electronico) comparando su embedding con el de descripciones de categoria, util para reglas de agrupado o para etiquetado automatico.
- Indexacion centralizada multi-navegador: desplegando la version PyTorch CUDA bfloat16 en un servidor local (mas de 1.500 pestanas por segundo, menos de 2 ms por pestana) se puede mantener un indice unico para varios navegadores o perfiles.
- Sistemas sin GPU: el fallback INT8 en CPU con onnxruntime (30-45 ms por pestana, unas 25 pestanas por segundo) permite ofrecer la funcionalidad en equipos sin WebGPU ni GPU dedicada.
- Filtrado y recomendacion de contenido dentro de una extension: ordenar enlaces sugeridos o resultados de un panel lateral por similitud semantica con la pestana activa.

## Benchmarks y rendimiento

El autor publica resultados sobre 1.800 tripletas de test estratificadas en 18 dominios web. No se comparan con otros modelos en la informacion disponible.

| Dimension de salida | Precision (%) | Margen coseno medio | Ratio de tamano | RAM de vectores / 10.000 pestanas |
|---|---|---|---|---|
| 768 (nativa) | 98,50 | +0,6074 | 1,00x | ~30,7 MB |
| 512 | 98,50 | +0,6077 | 0,67x | ~20,5 MB |
| 256 | 98,44 | +0,6051 | 0,33x | ~10,2 MB |
| 128 (recomendada) | 98,67 | +0,6427 | 0,17x | ~5,1 MB |

Rendimiento por dominio: 100,0 % de precision en 17 de los 18 dominios evaluados (documentacion de API, cloud y DevOps, frontend, backend y bases de datos, machine learning, productividad, localhost y desarrollo interno, foros, empleo, diseno, finanzas, streaming de video, audio y podcasts, comercio electronico, noticias, viajes y gaming). En investigacion academica densa (ArXiv de informatica y matematicas con terminologia solapada) la precision cae al 72,7-75,8 %.

Rendimiento de despliegue segun la model card:

| Entorno | Formato / motor | Memoria / VRAM | Latencia por pestana | Throughput |
|---|---|---|---|---|
| Extension de navegador | WebGPU INT8 ONNX (Transformers.js) | ~270 MB | 8-15 ms | ~80 pestanas/s |
| CPU local | INT8 ONNX (onnxruntime) | ~280 MB | 30-45 ms | ~25 pestanas/s |
| Servidor remoto / LAN | PyTorch CUDA BF16 | ~600 MB | < 2 ms | >1.500 pestanas/s |

## Requisitos de hardware

- VRAM para inferencia: ~600 MB en bfloat16 sobre GPU; ~270-280 MB en INT8 ONNX (WebGPU o CPU).
- GPU recomendadas: NVIDIA RTX A6000 (usada en el entrenamiento), A100 o H100 para indexacion a gran escala; cualquier GPU consumer con soporte CUDA sirve para la version PyTorch.
- GPU consumer: si, cabe holgadamente en tarjetas con 4 GB o mas (RTX 3060, RTX 4060, RTX 4090) e incluso en GPUs integradas con WebGPU.
- Despliegue: Transformers.js con WebGPU en el navegador, onnxruntime en CPU, vLLM no aplica (no es un modelo generativo), sentence-transformers y PyTorch CUDA en servidor. El autor menciona un script `serve_embeddings.py` para el modo servidor.
- Latencia y throughput: 8-15 ms por pestana en WebGPU, 30-45 ms en CPU y menos de 2 ms en servidor CUDA, con mas de 1.500 pestanas por segundo en este ultimo caso.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos de embeddings en la informacion disponible. Como referencia estructural, el modelo hereda la arquitectura y el tamano de `google/embeddinggemma-2` (~740M parametros, 768 dimensiones, 8.192 tokens de contexto), pero no se dispone de datos de rendimiento de ese checkpoint base ni de alternativas como para establecer una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tabman EmbeddingGemma 2 740M | 744M | 8.192 tokens | Apache 2.0 | Hugging Face |
| google/embeddinggemma-2 (base) | ~740M | no disponible | no disponible en la informacion | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El afinado esta especializado en gestion de pestanas y verticales web; su comportamiento en otros dominios (texto juridico, biomedico, conversacional) no esta documentado.
- Solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no se ha evaluado.
- La precision cae al 72,7-75,8 % en investigacion academica densa con terminologia solapada, el punto debil declarado por el propio autor.
- Los resultados de benchmarks proceden del autor y de su propia suite de 1.800 tripletas; no hay evaluacion independiente ni comparacion con MTEB u otros estandares publicos.
- La model card afirma que el backbone es multimodal (texto, vision y audio), pero no se documenta ningun uso ni evaluacion de vision o audio en este checkpoint.
- El repositorio tiene 46 descargas y 0 likes en el momento de la consulta, lo que indica una validacion externa muy limitada.
- Al ser un modelo de embeddings, no genera texto: no debe usarse para tareas generativas, razonamiento o agentes.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del checkpoint base `google/embeddinggemma-2` del que deriva.
- En produccion, el truncado a 128 dimensiones esta validado solo sobre la suite del autor; para dominios fuera de esa distribucion conviene revalidar la precision antes de fijar la dimension de salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Anshulgada/tabman-embeddinggemma-2-740m
- Checkpoint base citado en la model card: https://huggingface.co/Anshulgada/embeddinggemma-2-740m
- Modelo base original: https://huggingface.co/google/embeddinggemma-2
- Repositorio de la extension Tabman (Brave Tab Manager): https://github.com/Anshulgada/brave-tab-manager
- Paper de Matryoshka Representation Learning: https://arxiv.org/abs/2205.13147
- Documentacion de Transformers.js: https://huggingface.co/docs/transformers.js
- Sentence Transformers: https://sbert.net/
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
