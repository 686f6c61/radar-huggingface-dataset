# claudeisnotgod/chinese-macbert-base-cluener2020

## Resumen

`claudeisnotgod/chinese-macbert-base-cluener2020` es un modelo de reconocimiento de entidades nombradas (NER) en chino, obtenido mediante ajuste fino completo de `hfl/chinese-macbert-base` (102M parámetros) sobre el conjunto de datos CLUENER2020. Lo publica el usuario `claudeisnotgod` en Hugging Face con licencia Apache 2.0 y está pensado para extraer diez categorías de entidades de grano fino en texto chino: dirección, título de libro, empresa, videojuego, institución gubernamental, película, nombre de persona, organización, cargo y lugar de interés.

El modelo emplea la arquitectura estándar `BertForTokenClassification` con 21 etiquetas BIO y es compatible de forma nativa con el pipeline `token-classification` de Transformers. Su relevancia radica en que ofrece un punto de partida listo para usar en tareas de extracción de información en chino sin necesidad de entrenar desde cero, con un rendimiento declarado de 76,77 % de F1 a nivel de entidad en la validación de CLUENER2020.

El repositorio ocupa 0,4 GB y los pesos están en formato safetensors, lo que facilita su carga en entornos de producción con `transformers`. Al ser un modelo de 102M parámetros, puede ejecutarse en GPU de consumo e incluso en CPU para cargas moderadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (MacBERT-base), `BertForTokenClassification` con 21 etiquetas BIO |
| Parametros totales | 101.693.205 (aproximadamente 102M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base MacBERT-base usa habitualmente 512 tokens, pero no se especifica en la información proporcionada) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; admite cuantización estándar de Transformers, pero no se documenta) |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `hfl/chinese-macbert-base`, un transformer encoder tipo BERT de 102M parámetros desarrollado por el Joint Laboratory of HIT and iFLYTEK (HFL). Sobre esa base se realizó un ajuste fino completo con una cabeza de clasificación de tokens de 21 clases (esquema BIO para 10 tipos de entidad). La alineación de las anotaciones a nivel de carácter con los tokens WordPiece se hizo mediante el `offset_mapping` del Fast Tokenizer.

El entrenamiento utilizó una estrategia de tasas de aprendizaje diferenciadas: `lr=3e-05` para el encoder y `lr=0.0003` (10x) para la cabeza de clasificación inicializada aleatoriamente, con `weight_decay=0.01`, programación coseno y un 10 % de calentamiento lineal. Se ejecutó durante 5 épocas en una Tesla T4 con precisión mixta bf16, con un tiempo total de aproximadamente 750,76 segundos. El conjunto de datos es CLUENER2020 (`nlhappy/CLUE-NER`), un corpus chino de NER de grano fino con 10 categorías.

## Capacidades

- Reconocimiento de entidades nombradas en chino con 10 categorías de grano fino: dirección, libro, empresa, videojuego, gobierno, película, nombre, organización, cargo y lugar de interés.
- Clasificación de tokens a nivel de entidad con etiquetas BIO y agregación configurable (`aggregation_strategy`) en el pipeline de Transformers.
- Extracción de entidades en texto libre en chino, incluyendo noticias, textos administrativos y contenido mixto.
- Integración directa con `pipeline("token-classification")` de Hugging Face.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio: es un modelo exclusivamente de clasificación de tokens.
- Capacidad multilingüe limitada al chino; no se documenta soporte para otros idiomas.

## Casos de uso

- Extracción de entidades en noticias chinas: el modelo identifica nombres de personas, empresas, cargos y organizaciones en titulares y cuerpos de noticia, lo que permite alimentar bases de datos de seguimiento de actualidad y sistemas de alertas.
- Procesamiento de documentos administrativos o gubernamentales: detecta instituciones gubernamentales, cargos y direcciones en comunicados y resoluciones, útil para clasificación documental y archivado automático.
- Enriquecimiento de catálogos editoriales y audiovisuales: reconoce títulos de libros, películas y videojuegos en reseñas o fichas, facilitando la vinculación con bases de datos externas.
- Anonimización y trazabilidad de datos: al detectar nombres de personas, direcciones y organizaciones, puede emplearse como paso previo a la seudonimización de textos antes de almacenarlos o compartirlos.
- Análisis de opiniones y reseñas: extrae nombres de juegos, películas y empresas mencionados en reseñas de usuarios para construir índices de entidades y análisis de sentimiento por entidad.
- Sistemas de búsqueda y recuperación de información: la extracción de entidades permite indexar documentos chinos por entidad y mejorar la precisión de consultas estructuradas en motores de búsqueda internos.
- Preprocesado para pipelines de RAG: el modelo puede etiquetar entidades en fragmentos recuperados para filtrar, agrupar o resumir contexto antes de pasarlo a un modelo generativo.

## Benchmarks y rendimiento

Resultados declarados por el autor en la validación de CLUENER2020 (1.343 muestras), con métricas a nivel de entidad según seqeval (coincidencia estricta):

| Metrica | Valor |
|---|---|
| F1 global | 0,7677 |
| Precision global | 0,7372 |
| Recall global | 0,8008 |
| F1 macro promedio | 0,7652 |

Desglose por tipo de entidad:

| Entidad | Precision | Recall | F1 | Entidades en validación |
|---|---|---|---|---|
| `address` (dirección) | 57,55 % | 64,34 % | 60,76 % | 373 |
| `book` (libro) | 79,35 % | 79,87 % | 79,61 % | 154 |
| `company` (empresa) | 75,85 % | 82,28 % | 78,93 % | 378 |
| `game` (videojuego) | 78,66 % | 87,46 % | 82,83 % | 295 |
| `government` (gobierno) | 73,48 % | 83,00 % | 77,95 % | 247 |
| `movie` (película) | 76,51 % | 75,50 % | 76,00 % | 151 |
| `name` (nombre) | 84,18 % | 89,25 % | 86,64 % | 465 |
| `organization` (organización) | 72,25 % | 78,75 % | 75,36 % | 367 |
| `position` (cargo) | 73,70 % | 81,52 % | 77,41 % | 433 |
| `scene` (lugar de interés) | 66,96 % | 72,73 % | 69,72 % | 209 |

Estos resultados no están verificados de forma independiente (`verified: false` en el model-index).

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,4 GB para los pesos, más overhead de activaciones; en la práctica, menos de 1 GB en GPU.
- En bf16/fp16: alrededor de 0,2 GB de pesos, apto para cualquier GPU moderna.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en Tesla T4, RTX 3060, RTX 4090, A100 o H100 sin problemas.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer actual e incluso en CPU para cargas moderadas.
- Opciones de despliegue: `transformers` (pipeline `token-classification`), servidores de inferencia compatibles con Transformers como TGI o vLLM (aunque el modelo es encoder-only, no generativo), y exportación a ONNX para inferencia optimizada.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el entrenamiento de 5 épocas sobre T4 tardó unos 750,76 segundos, lo que da una idea del coste de ajuste, pero no se documentan métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 en CLUENER2020 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `claudeisnotgod/chinese-macbert-base-cluener2020` | 102M | No disponible | 76,77 % (declarado, no verificado) | Apache 2.0 | Hugging Face |
| `hfl/chinese-macbert-base` (base sin ajustar) | 102M | No disponible | No aplica (no es NER) | Apache 2.0 | Hugging Face |
| Otros modelos NER chinos ajustados sobre BERT/MacBERT | No disponible | No disponible | No disponible | Variable | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que la comparativa se limita a señalar que el modelo base sin ajustar no realiza NER y que no se han documentado resultados de alternativas en este contexto.

## Limitaciones y advertencias

- El rendimiento es desigual entre categorías: `address` (F1 60,76 %) y `scene` (F1 69,72 %) son las clases más débiles, mientras que `name` (86,64 %) y `game` (82,83 %) son las más fiables.
- Los resultados declarados no están verificados de forma independiente; conviene reproducirlos en el conjunto de validación antes de usarlos como referencia en producción.
- El modelo solo soporta chino; no se ha documentado su comportamiento en otros idiomas ni en texto con mezcla de idiomas.
- Al ser un modelo encoder-only de 102M parámetros, su capacidad de generalización a dominios muy alejados de CLUENER2020 (texto técnico, jerga, redes sociales) puede degradarse.
- Riesgo de alucinación bajo en el sentido generativo (no genera texto), pero sí puede producir falsos positivos y falsos negativos en la detección de entidades, especialmente en entidades anidadas o solapadas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `hfl/chinese-macbert-base` también es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- No se documenta la longitud máxima de contexto efectiva; el modelo base MacBERT-base suele usar 512 tokens, pero debe verificarse en la configuración del tokenizer antes de procesar textos largos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/claudeisnotgod/chinese-macbert-base-cluener2020
- Modelo base: https://huggingface.co/hfl/chinese-macbert-base
- Conjunto de datos CLUENER2020: https://huggingface.co/datasets/nlhappy/CLUE-NER
