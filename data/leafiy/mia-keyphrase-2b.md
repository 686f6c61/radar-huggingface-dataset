# leafiy/mia-keyphrase-2b

## Resumen

Mia Keyphrase 2B es un modelo de extraccion de frases clave en chino desarrollado por leafiy, obtenido mediante ajuste fino (LoRA, r=32) del modelo generativo Qwen/Qwen3.5-2B. Resuelve un problema concreto: dada una porcion de texto en chino de hasta 500 caracteres, devuelve directamente una lista JSON de frases clave ordenadas por importancia, sin necesidad de segmentacion previa, definiciones de tipo ni vocabulario candidato.

La innovacion practica reside en unificar extraccion y ordenacion en una unica generacion autoregresiva: el modelo emite las frases en orden descendente de relevancia, eliminando el pipeline clasico de generacion de candidatos y reranking posterior. Esta especializacion le permite superar ampliamente a alternativas genericas en la tarea.

Es relevante ahora por su licencia Apache-2.0, su tamano compacto (apto para hardware consumer) y su documentacion publica de evaluacion y entrenamiento, que incluye comparativas detalladas con otro modelo chino de la misma categoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only generativo (base Qwen/Qwen3.5-2B) |
| Parametros totales | no disponible (base de ~2B; no se especifica el recuento exacto) |
| Parametros activos | no es MoE |
| Longitud de contexto | no disponible como ventana del modelo; entrada recomendada de hasta 500 caracteres chinos |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | BF16 (formato de fichero no especificado en la model card); pesos publicados en Hugging Face y ModelScope |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer decoder-only generativo, y se ajusta con LoRA de rango 32, learning rate 1e-4, batch de 8 durante 3 epocas, completado en 439 segundos sobre una RTX 4090. El adaptador LoRA se fusiona directamente en los pesos BF16 publicados. La funcion de perdida (entropia cruzada) se calcula unicamente sobre los tokens de la secuencia objetivo.

Los datos de entrenamiento son 3.796 segmentos y 200 de desarrollo, provenientes de articulos, informes y colecciones de comentarios en chino, con un maximo de 3 segmentos por fichero fuente y una separacion estricta de train/test por fichero. Durante la construccion del dataset, un modelo anotador selecciona fragmentos literales del texto original (preservando conceptos completos y nombres propios) y los ordena por importancia; solo se conservan las frases localizables literalmente en la fuente y se escriben en el campo `keyphrases` de la salida JSON. Un detalle relevante: se eligio el checkpoint de la tercera epoca pese a que la primera tenia menor perdida de desarrollo (0.5914 frente a 0.7617), porque la metrica de precision/recall literales aumentaba de 49.9% a 52.1%.

## Capacidades

- Extraccion de frases clave en chino y devolucion en JSON (`{"keyphrases": [...]}`), hasta 10 frases por segmento.
- Ordenacion por importancia integrada en la generacion (no requiere reranking posterior).
- Seleccion de fragmentos continuos y literales presentes en el texto original, sin segmentacion previa.
- Manejo en un unico campo de entidades heterogeneas: personas, lugares, organizaciones, productos u obras, terminos tecnicos, palabras clave tematicas y eventos o medidas.
- Operacion en modo sin razonamiento explicito (`enable_thinking=False`), con decodificacion determinista (`do_sample=False`).
- Sin soporte documentado de tool calling, agentes, vision, audio ni capacidades multilingues: solo zhi.

## Casos de uso

- Indexacion y etiquetado automatico de corpus chinos: procesar articulos, informes y comentarios por segmentos de hasta 500 caracteres para poblar metadatos de busqueda; su salida literal permite originar expresiones exactas para indices invertidos.
- Extraccion de palabras clave para resumenes o fichas de noticias: enviar un texto o segmento y obtener 3-10 frases relevantes ya ordenadas, aprovechable en portales de contenido y agregadores.
- Analisis de opiniones y comentarios de usuarios: segmentar cuentas de comentarios, extraer terminos recurrentes por grupo y medir temas dominantes a escala.
- Pipeline de busqueda y SEO en chino: enriquecer documentos con frases clave para expansion de consultas y clustering de contenidos; la salida en JSON simplifica la integracion.
- Clasificacion y topic modeling sin etiquetas previas: usar las frases devueltas como features para alimentar clasificadores de topicos o sistemas de routing documental.
- Procesado de longitudes legales o administrativas: dividir en ventanas (por ejemplo 300 caracteres con solapamiento de 30) y deduplicar por relevancia, como se recomienda para textos largos.
- Servicio de extraccion en produccion: desplegar en una RTX 4090, con 16.6 segmentos por segundo segun el autor, para procesar medianos volumenes en lote.

## Benchmarks y rendimiento

Evaluacion sobre 298 segmentos con referencia no vacia (2.453 frases), coincidencia exacta literal, hasta 10 frases por elemento, micro-F1 promediado:

| Modelo y ajuste | Precision | Recall | F1 exacto | Cobertura top-3 ref. |
|---|---:|---:|---:|---:|
| Mia Keyphrase 2B | 53.16% | 51.77% | 52.46% | 62.86% |
| Chinese Decision Unified 0.8B, 7 tipos, ajuste dev | 21.07% | 25.44% | 23.05% | 31.10% |
| Chinese Decision Unified 0.8B, 7 tipos, por defecto | 23.96% | 10.07% | 14.18% | 13.76% |
| Chinese Decision Unified 0.8B, 1 tipo, por defecto | 32.00% | 0.33% | 0.65% | 0.45% |
| Chinese Decision Unified 0.8B, 7 tipos, con ventana | 20.42% | 24.70% | 22.36% | 29.08% |

Resultados adicionales referidos en la model card:

| Metrica | Mia Keyphrase 2B | Anotador Luna | StructBERT |
|---|---:|---:|---:|
| Frases validas por segmento (n=288) | 4.70 | 4.70 | 1.03 |
| Tasa de validez | 58.0% | 57.2% | 17.3% |
| Cobertura de frases nucleares | 80.0% | 80.5% | 47.5% |

- En 2.453 frases de referencia, Mia coincide literalmente en 1.270; el 0.8B en 624.
- Cobertura de las tres primeras frases de referencia: 562 de 894 en Mia frente a 278 en el 0.8B.
- Rendimiento, RTX 3080, BF16, batch 16: 10.71 segmentos/s (Mia) frente a 15.27 segmentos/s (0.8B).
- Rendimiento, RTX 4090: 16.6 segmentos/s.

## Requisitos de hardware

- Pesos BF16 de unos 4.4 GB.
- Inferencia en BF16: una GPU con al menos 8-10 GB de VRAM es aconsejable (los pesos, mas activaciones y batch); en la model card se ha medido en RTX 4090 y RTX 3080.
- Cabe en GPU consumer: RTX 3080 (10 GB), RTX 4090, y con margen en tarjetas de >= 12-16 GB. Las cuantizaciones GGUF no estan publicadas ni documentadas.
- Opciones de despliegue no documentadas en la model card: vLLM, llama.cpp, Ollama o TGI no se mencionan. La unica via documentada es transformers (con `Qwen3_5ForConditionalGeneration`) y descarga desde ModelScope.
- Dependencias: `torch>=2.14`, `transformers>=5.17`.
- Rendimiento medido: 16.6 segmentos/s en RTX 4090, 10.71 segmentos/s en RTX 3080 con batch 16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | F1 exacto (tarea) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mia Keyphrase 2B | base ~2B (no detallado) | hasta 500 caracteres chinos | 52.46% | Apache-2.0 | Hugging Face, ModelScope |
| Chinese Decision Unified 0.8B | 0.8B | no disponible | 23.05% (mejor ajuste) | no disponible | ModelScope |
| StructBERT para frases clave | no disponible | no disponible | 17.3% de validez | no disponible | no disponible |
| Anotador Luna (modelo de anotacion) | no disponible | no disponible | 57.2% de validez | no disponible | no disponible |

Nota: la comparativa con StructBERT y Luna procede de la evaluacion a ciegas del autor (288 segmentos), con criterios parcialmente distintos (validez y cobertura en lugar de F1 exacto).

## Limitaciones y advertencias

- Solo soporta chino; no se documenta capacidad en otros idiomas.
- Entrada recomendada de hasta 500 caracteres por segmento; los textos mas largos deben trocearse y deduplicarse por relevancia.
- Salida determinista y generativa: puede emitir frases que no esten literalmente en el texto si no se verifica; la model card enfatiza que las frases de referencia son fragmentos literales, pero conviene comprobar la presencia en la fuente.
- La evaluacion procede de corpus homogeneos (articulos, informes, comentarios en chino) y con un anotador automatico; el conjunto de referencia presenta un acuerdo inter-anotacion limitado (precision 67.7%, recall 64.5% entre anotaciones), lo que acota el techo de metricas.
- Los modelos de la serie Mia publican F1 exacto moderado (52.46%), insuficiente para tareas que exijan precision altisima sin revision humana.
- Los numeros de throughput dependen de batch, GPU y version de librerias; solo se reportan en BF16.
- Formatos e integracion: no hay versiones GGUF ni soporte documentado en runtimes de inferencia optimizados; el despliegue documentado se limita a transformers y requiere versiones muy recientes (`torch>=2.14`, `transformers>=5.17`).
- Licencia Apache-2.0: el uso comercial es permitido, aunque al derivar de Qwen/Qwen3.5-2B conviene revisar sus terminos aplicables a la base.

## Enlaces

- Hugging Face: https://huggingface.co/leafiy/mia-keyphrase-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- ModelScope: https://modelscope.cn/models/leafiy2/mia-keyphrase-2b
- Repositorio del proyecto (modelos): https://github.com/leafiy/mia/tree/main/models/mia-keyphrase-2b
- Informes de evaluacion: https://github.com/leafiy/mia/tree/main/reports/mia-keyphrase-2b
- Configuracion de entrenamiento: https://github.com/leafiy/mia/blob/main/reports/mia-keyphrase-2b/training-config.json
- Metricas de entrenamiento: https://github.com/leafiy/mia/blob/main/reports/mia-keyphrase-2b/eval.json
- Documentacion de la serie: https://github.com/leafiy/mia/blob/main/docs/mia-series.md
- Modelo comparado (Chinese Decision Unified 0.8B): https://modelscope.cn/models/quincyqiang/chinese-decision-unified-0.8b
- Codigo del modelo comparado: https://github.com/yanqiangmiffy/chinese-decision
