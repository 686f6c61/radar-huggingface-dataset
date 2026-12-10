# masahiroid/ruri-v3-130m-coreai

## Resumen

ruri-v3-130m-coreai es una conversion no oficial del modelo de embeddings de frases cl-nagoya/ruri-v3-130m al formato Core AI de Apple, el runtime de IA en dispositivo que sustituye a Core ML en iOS y macOS 27 en adelante. Lo publica el desarrollador independiente masahiroid y su proposito es permitir la inferencia de un modelo de similitud semantica japones en el Neural Engine y la GPU de dispositivos Apple sin depender de un servidor. El modelo base lo desarrollaron investigadores de la Universidad de Nagoya (organizacion cl-nagoya) y esta construido sobre la arquitectura ModernBERT-Ja.

El modelo original es un encoder bidireccional de 132 millones de parametros especializado en embeddings de frases para japones, con soporte secundario de ingles, y se emplea en tareas de recuperacion de informacion, similitud semantica, clasificacion y clustering. La conversion mantiene la precision float16 y ofrece tres cubos de longitud de secuencia fija (128, 256 y 512 tokens), cada uno con su propio fichero `.aimodel`. El resultado es un vector de embedding de 512 dimensiones normalizado en L2.

La relevancia de esta ficha reside en que demuestra un flujo de conversion a un runtime muy reciente (Core AI) para un modelo de embeddings japones, con reescritura completa de la arquitectura para adaptarse al layout BC1S que exige el Neural Engine. Es una pieza practica para quienes quieran ejecutar busqueda semantica o RAG en local en dispositivos Apple, aunque conviene tener en cuenta que se trata de una conversion de la comunidad y no de un lanzamiento oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-Ja (encoder transformer bidireccional), 19 capas con atencion completa y de ventana deslizante alternadas cada 3 capas |
| Parametros totales | 132 millones (130M segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (tres cubos fijos: 128, 256 y 512) |
| Tipos de cuantizacion | float16 (unica precision incluida en el repo) |
| Idiomas soportados | japones (principal), ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aimodel` (Core AI), con script Python `ruri_ane.py` para reproducir la conversion |

## Arquitectura y entrenamiento

El modelo base es ModernBERT-Ja, un encoder transformer bidireccional de 19 capas que alterna atencion completa y atencion de ventana deslizante cada tercera capa, con un valor de RoPE theta distinto segun el tipo de atencion y una mascara de ventana deslizante bidireccional de radio 65. Sobre esa base, ruri-v3 aplica un esquema de prefijos "1+3" para orientar el embedding segun la tarea: cadena vacia para similitud general, "トピック: " para clasificacion y clustering, "検索クエリ: " para el lado de consulta en recuperacion y "検索文書: " para el lado de documento.

La conversion a Core AI no es un simple volcado del modelo original: el autor reescribio la arquitectura desde cero para el Neural Engine, ya que el layout estandar de matmul de PyTorch no carga en ese motor. La implementacion usa el layout BC1S (Batch, Channel, 1, Sequence) de Apple, proyecciones basadas en Conv2d y atencion explicita por cabeza. Los detalles de entrenamiento del modelo original (numero de tokens, composicion del dataset, si hubo RLHF o DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de embeddings de frases de 512 dimensiones, normalizados en L2, para similitud semantica y recuperacion de informacion.
- Extraccion de caracteristicas (feature extraction) sobre texto japones e ingles.
- Soporte del esquema de prefijos para distinguir consulta, documento, topico y similitud general.
- Ejecucion en Neural Engine y GPU de Apple, ambas validadas por el autor.
- Tres cubos de longitud fija (128, 256 y 512 tokens) para ajustar coste y cobertura.
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Busqueda semantica local en aplicaciones iOS y macOS: el modelo genera embeddings de consulta y documento con los prefijos correspondientes y permite ordenar resultados por similitud coseno sin enviar datos a un servidor.
- RAG en dispositivo para asistentes japoneses: indexar fragmentos de documentacion o notas con el prefijo de documento y recuperar los mas relevantes para una consulta escrita por el usuario, todo dentro del dispositivo.
- Clustering y clasificacion de textos: agrupar tickets, correos o articulos en japones usando el prefijo de topico y algoritmos como k-means sobre los embeddings.
- Deduplicacion y deteccion de near-duplicates: comparar embeddings de registros de una base de datos local para identificar entradas casi identicas.
- Filtrado de prompt injection en demos interactivas: el autor incluye en su demo Ruri Atlas la visualizacion de donde cae un prompt injection en el espacio de embeddings, util para estudiar la separacion semantica de entradas maliciosas.
- Motor de recomendacion de contenido: calcular similitud entre articulos o productos descritos en japones para sugerir items relacionados en una app nativa.
- Analisis offline de corpus japones: procesar lotes de texto en un Mac sin conexion para construir indices vectoriales que luego se consulten en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, JMTEB u otros) en la informacion disponible. El autor unicamente reporta la fidelidad numerica de la conversion frente a la referencia en PyTorch fp32, medida como ratio de similitud coseno:

| Objetivo | seq128 | seq256 | seq512 |
|---|---|---|---|
| Especializacion GPU | 1.0001926 | 1.0002351 | 1.0001947 |
| Especializacion Neural Engine | 1.0002038 | 1.0002038 | 1.0002571 |

Durante el proceso de conversion, la ejecucion en Neural Engine mostro una precision degradada (coseno 0.954) por un fallo sutil: `nn.Parameter` y `nn.Conv2d` se inicializan en fp32 y `.copy_()` solo sobrescribe valores, no el dtype; se corrigio forzando `model.half()` antes de cargar los pesos.

## Requisitos de hardware

- VRAM o memoria unificada estimada: al ser un modelo de 132M parametros en float16, el peso ronda los 0,26 GB; el repositorio completo ocupa 0,8 GB.
- Plataformas objetivo: dispositivos Apple con Neural Engine y GPU compatibles con Core AI (iOS y macOS 27 o superior).
- Cabe en hardware de consumo Apple: iPhone y Mac recientes con Neural Engine son el destino previsto.
- Despliegue: runtime `coreai.runtime` (paquete `coreai-core==1.0.0b3`) para Python; el fichero `.aimodel` puede integrarse directamente en una app Swift sin el script Python.
- No hay datos publicados de latencia ni throughput concretos en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / runtime |
|---|---|---|---|---|---|
| ruri-v3-130m-coreai | 132M | 512 tokens | ja, en | Apache 2.0 | `.aimodel` (Core AI) |
| cl-nagoya/ruri-v3-130m | 132M | 512 tokens | ja, en | Apache 2.0 | safetensors (PyTorch / Transformers) |
| Otros embeddings japoneses de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa con alternativas de la misma categoria no esta disponible en la informacion proporcionada. La diferencia principal frente al modelo base es el runtime y el formato: la version Core AI esta pensada para inferencia en dispositivo en plataformas Apple, mientras que el original se ejecuta en PyTorch.

## Limitaciones y advertencias

- Conversion no oficial de la comunidad: no cuenta con el respaldo del equipo de Ruri ni de cl-nagoya.
- Modelo no generativo: no sirve para chat, generacion de texto ni razonamiento; solo produce embeddings.
- Longitudes de secuencia fijas: hay que elegir el cubo de 128, 256 o 512 tokens; no admite longitudes arbitrarias sin reexportar.
- Dependencia de un runtime muy reciente (Core AI, iOS/macOS 27+), con paquete Python en version beta (`coreai-core==1.0.0b3`).
- Cobertura limitada a japones e ingles; el rendimiento en otros idiomas no esta documentado.
- Riesgo de sesgos y alucinaciones del modelo base no evaluado en la informacion disponible; al ser un encoder, el riesgo de alucinacion se traslada a la calidad de los vecinos recuperados.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base y del runtime de Apple.
- El autor incluye una auditoria con model-audit-lite y un ML-BOM en SECURITY.md; se recomienda verificar los checksums antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masahiroid/ruri-v3-130m-coreai
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-130m
- Demo interactiva Ruri Atlas: https://huggingface.co/spaces/masahiroid/ruri-atlas
- Documentacion de Core AI: https://developer.apple.com/documentation/coreai
- Toolkit de conversion mlx-coreml: https://github.com/masahiroid/mlx-coreml-conversion-toolkit
- Herramienta de auditoria model-audit-lite: https://github.com/masahiroid/model-audit-lite
- README en japones: README.ja.md (en el repositorio del modelo)
