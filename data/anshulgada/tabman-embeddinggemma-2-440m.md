# Anshulgada/tabman-embeddinggemma-2-440m

## Resumen

Tabman EmbeddingGemma 2 (440M) es un modelo de embeddings de frases y documentos derivado de `google/embeddinggemma-2`, afinado por Anshulgada para la organización semántica de pestañas de navegador, la búsqueda semántica y la agrupación jerárquica de URLs dentro de la extensión Tabman (Brave Tab Manager). Parte de un backbone transformer de aproximadamente 440 millones de parámetros y produce representaciones vectoriales con dimensiones Matryoshka (768, 512, 256 y 128), lo que permite truncar el vector sin pérdida apreciable de calidad.

El modelo se entrenó con 18.000 tripletas contrastivas estratificadas en 18 verticales web, usando `MultipleNegativesRankingLoss` envuelto en `MatryoshkaLoss` y precisión bfloat16 sobre una NVIDIA RTX A6000. Su ventana de contexto nativa es de 8.192 tokens, aunque el autor indica que las pruebas se realizaron con 512 tokens para títulos y URLs de pestañas.

Su relevancia actual reside en el despliegue en el navegador: se distribuye también en ONNX INT8 para ejecutarse con Transformers.js y WebGPU, con un consumo de aproximadamente 270 MB de VRAM y latencias de 8 a 15 ms por pestaña. La licencia Apache 2.0 y el formato sentence-transformers facilitan su integración en pipelines de recuperación y clasificación zero-shot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (backbone `google/embeddinggemma-2`), embeddings con Matryoshka Representation Learning |
| Parametros totales | 438.760.472 (aproximadamente 440M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (pruebas del autor a 512 tokens para títulos y URLs) |
| Tipos de cuantizacion | BF16 (entrenamiento e inferencia PyTorch), INT8 ONNX (WebGPU y CPU) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de aproximadamente 440M de parámetros heredado de `google/embeddinggemma-2`, con una dimensión nativa de embedding de 768. Sobre esa base se aplicó un ajuste fino con `MatryoshkaLoss`, que calcula penalizaciones de forma simultánea en 768, 512, 256 y 128 dimensiones, de modo que los prefijos truncados del vector conservan la geometría semántica del espacio completo. La función de pérdida interna es `MultipleNegativesRankingLoss`, un esquema contrastivo con negativos en el propio lote.

El conjunto de entrenamiento consta de 18.000 tripletas contrastivas estratificadas en 18 verticales web (documentación de APIs, DevOps, frontend, backend y bases de datos, machine learning, productividad, localhost, foros, empleo, diseño, finanzas, vídeo, audio, comercio electrónico, noticias, viajes y gaming). El entrenamiento se ejecutó en bfloat16 puro sobre una NVIDIA RTX A6000 de 48 GB. La model card describe el backbone como multimodal texto y visión, aunque el uso documentado y los idiomas declarados se limitan a texto en inglés.

## Capacidades

- Generación de embeddings de frases y documentos para similitud semántica y recuperación densa.
- Representaciones Matryoshka truncables a 768, 512, 256 y 128 dimensiones; el autor recomienda 128 dimensiones en tiempo de ejecución.
- Clasificación zero-shot mediante similitud con etiquetas textuales.
- Búsqueda semántica sobre títulos, URLs y descripciones de pestañas.
- Agrupación jerárquica de URLs y clustering de pestañas por dominio y temática.
- Ejecución en navegador mediante Transformers.js con WebGPU y pesos ONNX INT8.
- Soporte de `feature-extraction` y `sentence-similarity` en la librería sentence-transformers.
- Capacidades multilingües: no disponibles; el modelo declara únicamente inglés.
- Tool calling, agentes y razonamiento multi-paso: no disponibles; es un modelo de embeddings, no generativo.

## Casos de uso

- Agrupación automática de pestañas en el navegador: la extensión calcula el embedding de cada título y URL, lo trunca a 128 dimensiones y agrupa por similitud coseno en tiempo real, con 8 a 15 ms por pestaña sobre WebGPU.
- Búsqueda semántica en el historial de navegación: el usuario describe lo que busca en lenguaje natural y el modelo recupera pestañas o URLs por cercanía vectorial, sin depender de coincidencia exacta de palabras clave.
- Deduplicación de pestañas abiertas: detecta páginas equivalentes (por ejemplo, distintas rutas de la misma documentación) comparando embeddings truncados, con un coste de almacenamiento de aproximadamente 5,1 MB por cada 10.000 pestañas a 128 dimensiones.
- Clasificación zero-shot de pestañas por vertical: asigna cada pestaña a categorías como documentación de APIs, foros, comercio electrónico o vídeo comparando el embedding de la pestaña con el de las etiquetas.
- Indexación centralizada multi-navegador: un servidor con PyTorch CUDA BF16 puede procesar más de 1.500 pestañas por segundo con latencias inferiores a 2 ms, útil para sincronizar índices entre dispositivos.
- Filtrado y priorización de resultados en herramientas de investigación: ordena enlaces recuperados de un corpus web por relevancia semántica respecto a una consulta, aprovechando el entrenamiento en 18 dominios verticales.
- Componente de recuperación en pipelines RAG ligeros: al ser un encoder pequeño con salida de 128 dimensiones, sirve como recuperador de primera etapa en entornos con presupuesto de memoria reducido.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a una suite propia de 1.800 tripletas de test estratificadas en 18 dominios web, no a benchmarks estándar de la comunidad.

| Dimension de salida | Precision (%) | Margen coseno medio | Tamano relativo | RAM por 10.000 pestanas |
|---|---|---|---|---|
| 768d (nativa) | 98,50 | +0,6074 | 1,00x | ~30,7 MB |
| 512d | 98,50 | +0,6077 | 0,67x | ~20,5 MB |
| 256d | 98,44 | +0,6051 | 0,33x | ~10,2 MB |
| 128d (recomendada) | 98,67 | +0,6427 | 0,17x | ~5,1 MB |

Por dominio, el autor reporta un 100,0 % de precisión en 17 de las 18 verticales (documentación de APIs, cloud y DevOps, frontend, backend y bases de datos, machine learning, productividad, localhost, foros, empleo, diseño, finanzas, vídeo, audio, comercio electrónico, noticias, viajes y gaming) y entre un 72,7 % y un 75,8 % en investigación académica densa de ArXiv en CS y matemáticas.

Rendimiento de despliegue según el autor:

| Entorno | Formato | Memoria/VRAM | Latencia por pestana | Throughput |
|---|---|---|---|---|
| Extension de navegador | WebGPU INT8 ONNX | ~270 MB | 8-15 ms | ~80 pestanas/s |
| CPU local | INT8 ONNX | ~280 MB | 30-45 ms | ~25 pestanas/s |
| Servidor remoto/LAN | PyTorch CUDA BF16 | ~600 MB | <2 ms | >1.500 pestanas/s |

No se han publicado resultados en benchmarks estándar como MMLU, MTEB o BEIR en la información disponible.

## Requisitos de hardware

- Inferencia en navegador: aproximadamente 270 MB de VRAM con WebGPU e INT8 ONNX; requiere un navegador con soporte de WebGPU.
- Inferencia en CPU: aproximadamente 280 MB con ONNX Runtime en INT8, con latencias de 30 a 45 ms por pestaña.
- Inferencia en GPU: aproximadamente 600 MB de VRAM en BF16 con PyTorch CUDA; cabe holgadamente en cualquier GPU consumer reciente (RTX 3060 en adelante) y en GPUs de datacenter como A100 o H100.
- Entrenamiento: el autor empleó una NVIDIA RTX A6000 de 48 GB en bfloat16.
- Opciones de despliegue: sentence-transformers (PyTorch), ONNX Runtime, Transformers.js con WebGPU, y servidores propios como el `serve_embeddings.py` mencionado en la model card. No se documenta soporte específico para vLLM, TGI, llama.cpp ni Ollama, que están orientados a modelos generativos.
- Throughput estimado: más de 1.500 pestañas por segundo en servidor con GPU y alrededor de 80 pestañas por segundo en navegador con WebGPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de salida | Licencia | Enfoque |
|---|---|---|---|---|---|
| Tabman EmbeddingGemma 2 440M | ~440M | 8.192 tokens | 768 (truncable a 128) | Apache 2.0 | Embeddings afinados para pestañas y web |
| google/embeddinggemma-2 | ~440M | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | Modelo base generalista de embeddings |
| Anshulgada/embeddinggemma-2-440m | ~440M | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | Checkpoint base del ajuste fino |

El modelo base y el checkpoint intermedio pertenecen al mismo linaje, por lo que la comparación relevante es frente al modelo original de Google: el ajuste de Tabman añade entrenamiento específico en 18 verticales web y pérdida Matryoshka multi-dimensión. No se dispone de datos de benchmarks estándar para comparar el rendimiento frente a otros modelos de embeddings de tamaño similar.

## Limitaciones y advertencias

- El modelo declara únicamente inglés; el rendimiento en otros idiomas no está documentado y probablemente sea deficiente.
- Los benchmarks publicados proceden de una suite propia de 1.800 tripletas, no de MTEB ni BEIR, por lo que no son directamente comparables con los de otros modelos de embeddings.
- La precisión cae al 72,7-75,8 % en investigación académica densa de ArXiv, donde la terminología solapada entre papers dificulta la discriminación.
- El ajuste fino está orientado a títulos y URLs de pestañas; su comportamiento en documentos largos o dominios fuera de los 18 verticales de entrenamiento no está evaluado.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de falsos positivos en la agrupación semántica cuando dos pestañas comparten vocabulario sin compartir tema.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `google/embeddinggemma-2` del que deriva.
- El despliegue en navegador depende de WebGPU; sin él, la latencia sube a 30-45 ms por pestaña en CPU.
- El repositorio tiene 42 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- La model card describe el backbone como multimodal texto y visión, pero no se documenta ningún uso o evaluación de la rama de visión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Anshulgada/tabman-embeddinggemma-2-440m
- Checkpoint base del ajuste: https://huggingface.co/Anshulgada/embeddinggemma-2-440m
- Modelo base original: https://huggingface.co/google/embeddinggemma-2
- Repositorio de la extensión Tabman (Brave Tab Manager): https://github.com/Anshulgada/brave-tab-manager
- Paper de Matryoshka Representation Learning: https://arxiv.org/abs/2205.13147
- Documentación de Sentence-Transformers: https://sbert.net/
- Documentación de Transformers.js: https://huggingface.co/docs/transformers.js
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
