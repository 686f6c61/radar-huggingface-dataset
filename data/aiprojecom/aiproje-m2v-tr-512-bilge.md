# aiprojecom/aiproje-m2v-tr-512-bilge

## Resumen

aiproje-m2v-tr-512-bilge es un modelo de embeddings estaticos en turco desarrollado por el equipo AIPROJE. Se trata de un derivado destilado del modelo transformer BILGEM-AI/Bilge-embedding-1B (1.300 millones de parametros), del que se transfiere el conocimiento a una tabla de vectores estatica de aproximadamente 3 millones de parametros y 512 dimensiones. El resultado es un modelo que no requiere inferencia de transformer: cada texto se convierte en un vector L2-normalizado calculando la media de los embeddings de sus tokens, lo que permite obtener representaciones en milisegundos incluso sobre CPU.

El modelo esta pensado para el ecosistema de IA en turco: ofrece un embedder ligero, de codigo abierto y ejecutable sin GPU, orientado a busqueda semantica, similitud de frases y flujos de RAG. Se integra en el servidor MCP Tilek de AIPROJE junto a otros modelos turcos y multilingues. Su licencia es la bilge-community-1.0, derivada del modelo base de TUBITAK BILGEM, aunque el autor declara explicitamente que no esta respaldado ni certificado por dicha institucion.

La relevancia actual reside en su relacion calidad/tamano: un vocabulario de 143.745 tokens adaptado a la morfologia del turco, un fichero de pesos de 294 MB en F32 y ausencia de limite practico de longitud de entrada, lo que lo hace apto para despliegues con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Model2Vec estatico (StaticEmbedding + Normalize) |
| Parametros totales | 73.597.440 (metadatos del Hub); ~3M segun la model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | sin limite practico (media de embeddings de tokens; no se aplica truncamiento) |
| Tipos de cuantizacion | no disponible (pesos F32; al ser una tabla estatica admite reduccion a F16/int8 sin perdida estructural) |
| Idiomas soportados | turco (principal), ingles (secundario) |
| Licencia | bilge-community-1.0 (license_name: bilge-community-1.0) |
| Formato de pesos | safetensors (model.safetensors, F32, 294 MB, forma [143745, 512]) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Model2Vec: una unica matriz de embeddings de forma [143745, 512] combinada con una capa de normalizacion L2. No hay atencion ni capas transformer en inferencia; el vector de un texto es la media (EmbeddingBag) de los vectores de sus tokens. El vocabulario deriva del tokenizer nativo del modelo profesor, lo que preserva la segmentacion morfologica del turco.

El entrenamiento consistio en destilar las salidas del profesor sin instrucciones (prompts), de modo que consultas y documentos comparten el mismo espacio simetrico. El procedimiento fue: generacion de vectores objetivo reducidos a 512 dimensiones mediante PCA; inicializacion por Ridge en forma cerrada; ajuste fino con EmbeddingBag durante 6 epocas (4.883 pasos por epoca); funcion de perdida combinando distancia coseno y InfoNCE con temperatura 0,05 y peso 0,1. Se aplico replay de texto general (proporcion aproximada de 0,666) para mitigar el olvido catastrofico.

El corpus consta de 5.000.000 de textos turcos: aproximadamente 3.328.000 (66,6%) de corpus generales (Wikipedia TR, CulturaX-tr, BellaTurca, prensa, web y resumenes cientificos) y aproximadamente 1.672.000 (33,4%) de datos propios de AIPROJE (unos 1.646.630 nombres unicos de repuestos de automocion y conjuntos de pregunta-respuesta del sector). No se aplico truncamiento. La curva de entrenamiento muestra mejora monotona: perdida de 0,2204 a 0,1994 y cosine de holdout de 0,1576 a 0,1520 entre la epoca 1 y la 6, sin senales de sobreajuste.

## Capacidades

- Generacion de embeddings de frases y parrafos con salida L2-normalizada de 512 dimensiones.
- Similitud semantica y busqueda semantica sobre texto en turco.
- Recuperacion de informacion para pipelines de RAG (retrieval-augmented generation).
- Representacion simetrica de consultas y documentos en un mismo espacio vectorial.
- Cobertura de terminologia especializada en repuestos de automocion (codigos OEM, marcas, modelos y nombres de piezas) poco representada en corpus abiertos.
- Inferencia sobre CPU con latencia de milisegundos y sin necesidad de GPU.
- Capacidades multilingues limitadas: turco como idioma principal e ingles como secundario.
- No soporta tool calling, function calling, razonamiento multi-paso ni modo thinking: es un modelo de embeddings, no generativo.

## Casos de uso

- Busqueda semantica en catalogo de repuestos: indexar los aproximadamente 1,6 millones de nombres de producto y recuperar candidatos por similitud vectorial ante consultas de mecanicos, aprovechando la cobertura de codigos OEM y terminologia especifica.
- RAG sobre documentacion tecnica en turco: generar embeddings de manuales y fichas para recuperar fragmentos relevantes antes de pasarlos a un LLM generativo, con coste de inferencia minimo al no requerir transformer.
- Atencion al cliente automatizada: clasificar y enrutar consultas entrantes por similitud con preguntas frecuentes, con latencia de milisegundos que permite procesar grandes volumenes por CPU.
- Deduplicacion y agrupamiento de registros: detectar productos o entradas de catalogo duplicados comparando embeddings coseno, util en tareas de limpieza de datos.
- Moderacion y filtrado de contenido: comparar mensajes contra listas de referencia mediante similitud semantica en entornos con recursos limitados.
- Despliegue en el servidor MCP Tilek: integrar el modelo como herramienta de busqueda y similitud junto a otros modelos turcos y multilingues del ecosistema AIPROJE.
- Sistemas embebidos o edge computing: ejecutar recuperacion semantica en dispositivos sin GPU gracias al tamano reducido del modelo (294 MB en F32).

## Benchmarks y rendimiento

La model card incluye una tabla de evaluacion comparativa con el modelo profesor sobre TR-MTEB, Mizan y STSb-TR, pero en la informacion proporcionada solo aparece el encabezado de dicha tabla (categorias y columnas: profesor Bilge-embedding-1B, base destilado), sin los valores numericos. El autor advierte ademas que ambas evaluaciones usan conjuntos de benchmark distintos, por lo que la comparacion es un perfil de capacidades y no una prueba identica.

| Metrica | Profesor Bilge-embedding-1B | Base destilado | Modelo final |
|---|---|---|---|
| TR-MTEB / Mizan / STSb-TR | valores no disponibles en la informacion proporcionada | no disponible | no disponible |

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo pesa 294 MB en F32; en F16 aproximadamente 147 MB y en int8 alrededor de 74 MB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU (RTX 3060, RTX 4090, A100, H100) acelera el calculo de medias de embeddings, pero no es necesaria.
- Cabe en GPU consumer: si, en practicamente cualquier modelo, e incluso en dispositivos de bajos recursos.
- Opciones de despliegue: libreria model2vec, sentence-transformers, integracion con pipelines de RAG; no aplica vLLM ni TGI al no ser un modelo generativo.
- Latencia y throughput: la model card indica inferencia en milisegundos sobre CPU y soporte de procesamiento por lotes; no se proporcionan cifras concretas de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| aiproje-m2v-tr-512-bilge | ~3M (73,6M en metadatos) | 512 | sin limite practico | bilge-community-1.0 | Estatico, turco, CPU |
| BILGEM-AI/Bilge-embedding-1B (profesor) | 1.300M | no disponible | no disponible | no disponible | Transformer, requiere GPU, turco |
| Otros embeddings estaticos Model2Vec | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion |

No se dispone de informacion suficiente sobre alternativas comparables de embeddings estaticos en turco para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Modelo de embeddings, no generativo: no produce texto, no razona ni soporta tool calling; su uso se limita a representacion vectorial.
- Al promediar embeddings de tokens pierde el orden y la composicion sintactica; puede degradarse en tareas que requieran matices gramaticales finos.
- El sesgo y la calidad dependen de los corpus de origen (Wikipedia, CulturaX, BellaTurca y datos propios de AIPROJE); no se documentan evaluaciones de sesgo.
- La cobertura de terminologia de repuestos de automocion proviene de datos privados de AIPROJE y puede introducir sesgos hacia ese dominio.
- El modelo esta orientado principalmente al turco; su rendimiento en otros idiomas, incluido el castellano, no esta documentado.
- Licencia bilge-community-1.0: es necesario revisar los terminos en https://bilge.gov.tr/license antes de un uso comercial; la model card indica que el modelo no esta respaldado ni certificado por TUBITAK BILGEM.
- Los recuentos de parametros difieren entre los metadatos del Hub (73.597.440) y la model card (~3M); conviene verificar el dato antes de dimensionar un despliegue.
- No se han publicado cifras numericas de benchmarks en la informacion disponible, lo que impide validar el rendimiento de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aiprojecom/aiproje-m2v-tr-512-bilge
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Licencia: https://bilge.gov.tr/license
- Servidor MCP Tilek: https://tilek.aiproje.com
- Dataset de repuestos (pregunta-respuesta): https://huggingface.co/datasets/aiprojecom/turkce-otomobil-yedek-parca-soru-cevap-akil-yurutme
- Dataset de repuestos (YouTube): https://huggingface.co/datasets/aiprojecom/turkce-otomotiv-yedek-parca-youtube-soru-cevap-akil-yurutme
- Dataset sintetico de repuestos: https://huggingface.co/datasets/aiprojecom/turkce-sentetik-otomotiv-yedek-parca-akil-yurutme
