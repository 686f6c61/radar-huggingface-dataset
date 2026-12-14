# alphaedge-ai/multilingual-e5-small-tam-32768

## Resumen

multilingual-e5-small-tam-32768 es un modelo de embeddings de frases derivado de intfloat/multilingual-e5-small mediante la tecnica de *trimming* (reduccion del vocabulario). Lo publica el usuario alphaedge-ai en Hugging Face y esta especializado en tamil (codigo ISO `ta`). El proceso elimina del vocabulario original los tokens poco frecuentes en tamil y reajusta la matriz de embeddings, lo que reduce el modelo de 117.653.760 a 34.222.464 parametros (un 70,91 % menos) y el vocabulario de 250.037 a 32.768 tokens (un 86,89 % menos). El modelo resultante ocupa unos 0,1 GB en el repositorio.

La utilidad principal es desplegar busqueda semantica y recuperacion de informacion (RAG) en tamil con una huella de memoria mucho menor que el modelo original, manteniendo un comportamiento esperado similar en ese idioma. La contrapartida es que el recorte del vocabulario degrada el rendimiento en el resto de idiomas que cubria el modelo multilingue original.

Se distribuye bajo licencia MIT, con pesos en safetensors y compatibilidad con sentence-transformers y text-embeddings-inference. El contexto de entrada no se especifica en la informacion disponible, aunque el modelo base multilingual-e5-small admite secuencias de hasta 512 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (encoder), derivado de intfloat/multilingual-e5-small |
| Parametros totales | 34.222.464 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base admite 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar en el repo) |
| Idiomas soportados | tamil (`ta`); el resto de idiomas del modelo original quedan degradados por el recorte de vocabulario |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Vocabulario | 32.768 tokens (original: 250.037) |
| Dimension de embedding | no disponible |
| Tamano del repositorio | 0,1 GB |
| Libreria | sentence-transformers |
| Pipeline | sentence-similarity |

## Arquitectura y entrenamiento

El modelo es un encoder transformer BERT de la familia E5, heredado de intfloat/multilingual-e5-small. No se reentrena desde cero: se aplica *trimming*, una tecnica que selecciona un subconjunto del vocabulario (los 32.768 tokens mas relevantes para tamil) y recorta las matrices de embedding de entrada y de la cabeza de salida en consecuencia. El resto de pesos del transformer se conserva del modelo original.

La seleccion de tokens se hizo minando 200.000 textos del dataset lbourdois/fineweb-2-trimming, segun indica la model card. No se documentan en la informacion disponible fases adicionales de entrenamiento, ajuste fino, RLHF ni datos de evaluacion propios. El modelo base E5 se entreno originalmente con pares de texto debilmente supervisados y ajuste contrastivo, pero esos detalles corresponden al modelo original y no se reproducen aqui.

## Capacidades

- Generacion de embeddings de frases para similitud semantica y ranking.
- Codificacion separada de consultas (`encode_query`) y documentos (`encode_document`), siguiendo la convencion de la familia E5.
- Busqueda semantica y recuperacion densa (dense retrieval) en tamil.
- Soporte para RAG: indexacion de chunks y recuperacion por similitud coseno.
- Integracion con sentence-transformers, text-embeddings-inference y endpoints compatibles.
- Capacidad multilingue residual muy limitada: el recorte de vocabulario elimina tokens de otros idiomas, por lo que no se recomienda su uso fuera del tamil.
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-paso.

## Casos de uso

- Busqueda semantica en tamil: indexar un corpus de documentos tamiles y recuperar los fragmentos mas relevantes para una consulta, con una huella de memoria de unos 0,1 GB que permite desplegarlo en entornos con recursos limitados.
- RAG sobre documentacion en tamil: generar embeddings de chunks y de la pregunta del usuario para alimentar un LLM generativo con el contexto recuperado.
- Deduplicacion y agrupacion de textos: calcular similitudes entre pares de documentos tamiles para detectar duplicados o clusterizar noticias y articulos.
- Clasificacion zero-shot por similitud: comparar embeddings de textos con embeddings de etiquetas descriptivas para tareas de moderacion o etiquetado sin entrenamiento adicional.
- Busqueda interna en aplicaciones moviles o edge: al reducir el modelo un 70,91 %, cabe en dispositivos con poca RAM y permite busqueda offline en tamil.
- Sistemas de recomendacion de contenido: medir similitud entre el historial del usuario y el catalogo de articulos en tamil para ordenar resultados.
- Filtrado previo en pipelines de datos: descartar documentos irrelevantes antes de pasarlos a un modelo mayor, reduciendo coste computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de recuperacion (MTEB, MIRACL u otras) ni comparaciones cuantitativas con el modelo original; solo afirma que el modelo recortado "deberia comportarse de forma similar" al original en tamil.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,14 GB (34,2 M de parametros × 4 bytes); en fp16, unos 0,07 GB.
- Cabe holgadamente en cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) y tambien en CPU.
- Despliegue recomendado con sentence-transformers, text-embeddings-inference o los endpoints compatibles de Hugging Face.
- Al ser un encoder pequeno, el throughput es alto y la latencia baja, aunque no se publican cifras concretas de tokens por segundo en la informacion disponible.
- Apropiado para entornos edge y contenedores con limites estrictos de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| alphaedge-ai/multilingual-e5-small-tam-32768 | 34,2 M | 32.768 | tamil | MIT | no disponible |
| intfloat/multilingual-e5-small (original) | 117,7 M | 250.037 | multilingue | MIT | 512 tokens |
| intfloat/multilingual-e5-base | no disponible en esta ficha | no disponible | multilingue | MIT | 512 tokens |

Frente al original, este modelo reduce un 70,91 % los parametros y un 86,89 % el vocabulario, a cambio de perder cobertura en idiomas distintos del tamil. No se dispone de datos de rendimiento comparado (MTEB) en la informacion proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens de otros idiomas: el rendimiento fuera del tamil puede degradarse de forma notable.
- No se han publicado evaluaciones propias; la afirmacion de rendimiento similar al original es una expectativa del autor, no un resultado medido.
- Riesgo de sesgos heredados del corpus de minado (fineweb-2) y del modelo base, sin documentacion especifica al respecto.
- Al ser un modelo de embeddings, no genera texto y no debe usarse para tareas generativas.
- La longitud maxima de entrada no se documenta; se asume la del modelo base (512 tokens), pero conviene verificarla antes de indexar documentos largos.
- Aunque la licencia es MIT y permite uso comercial, conviene revisar las condiciones del modelo base y del dataset de minado.
- Modelo con muy poca adopcion (24 descargas, 0 likes) y sin mantenimiento documentado; evaluar su estabilidad antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/multilingual-e5-small-tam-32768
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Multilingual E5: https://arxiv.org/abs/2402.05672
