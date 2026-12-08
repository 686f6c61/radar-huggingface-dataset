# liminalplanes/axiom-discovery

## Resumen

Axiom Discovery es un modelo de descubrimiento causal para datos tabulares desarrollado por liminalplanes. A diferencia de los modelos de lenguaje, su tarea es inferir la estructura causal entre variables de una tabla: en una sola pasada hacia delante sobre una matriz de filas por variables, etiqueta cada par de variables como `causes`, `caused_by`, `undirected`, `confounded` o `none`, con probabilidades asociadas, y ensambla el resultado en un grafo acíclico dirigido.

El modelo tiene 11,9 millones de parámetros y se distribuye en safetensors fp32 (48 MB), con licencia Apache 2.0. Es relevante porque aborda el descubrimiento causal tabular con un enfoque aprendido y de una sola pasada, en lugar de los métodos clásicos iterativos basados en tests de independencia condicional o en búsqueda sobre el espacio de grafos, y admite valores ausentes y filas procedentes de experimentos conocidos (intervenciones).

La salida debe interpretarse como un conjunto de hipótesis ordenadas por confianza, no como un veredicto: los pares inciertos son candidatos a experimentos y los pares con alta probabilidad pueden alimentar la identificación y estimación de efectos causales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de descubrimiento causal tabular, librería `axiom`) |
| Parametros totales | 11.933.003 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de filas recomendada de 256 a 2048 (usable desde ~100), variables de 2 a 50 en entrenamiento |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | no aplica (entrada tabular, no texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (fp32, 48 MB) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que se trata de un modelo de descubrimiento causal para datos tabulares implementado en PyTorch y cargado mediante la librería `axiom`. El modelo procesa la tabla completa en una única pasada hacia delante y produce, para cada par de variables, una distribución de probabilidad sobre cinco relaciones causales, que después se decodifica en un grafo acíclico.

El preprocesado estandariza cada columna tal como se hizo en entrenamiento (función `axiom.preprocess`), admite valores ausentes representados como NaN y acepta etiquetas de intervención por fila, ya sea como lista con una entrada por fila o como máscara booleana de forma (n, d). El modelo fue entrenado con tablas de entre 2 y 50 variables; en datos simulados mantuvo la precisión hasta 100 variables, aunque en datos reales por encima de 50 no está probado. No se dispone de información sobre el número de tokens, la composición del dataset ni el uso de RLHF o DPO, que no aplican a este tipo de modelo.

La decodificación del grafo se realiza en dos pasos controlados por el parámetro `thresh`. Por defecto (`thresh="f1"`) se calcula el umbral Bayes-óptimo exacto de F1 sobre la probabilidad de arista (suma de `causes`, `caused_by` y `undirected`) por grafo, junto con un MAP grueso de tres vías sobre `none`, `linked` y `confounded`; con un valor numérico se aplica MAP de tres vías escalado por `thresh / (1 - thresh)`. Después, un par enlazado recibe dirección si esa dirección supera 0,5 de la probabilidad de enlace y mantiene el grafo acíclico; en caso contrario queda como `undirected`.

## Capacidades

- Descubrimiento causal sobre datos tabulares: clasifica cada par de variables en cinco relaciones (`causes`, `caused_by`, `undirected`, `confounded`, `none`) con probabilidades que suman 1.
- Construcción de un grafo acíclico dirigido a partir de las relaciones detectadas, con ordenación de las relaciones de mayor a menor confianza.
- Manejo de valores ausentes mediante NaN en la tabla de entrada.
- Soporte de intervenciones: acepta filas procedentes de experimentos conocidos mediante una lista de objetivos por fila o una máscara booleana (n, d).
- Gestión de tablas grandes: por encima de 2048 filas, `discover` promedia 8 subconjuntos aleatorios de 2048 filas y permite aumentar `n_subsets`; conserva además las predicciones de cada subconjunto para evaluar estabilidad.
- Consulta de resultados por par concreto (`g.relation`), extracción de solo las aristas dirigidas (`g.edges`) y exportación a DataFrame (`g.to_frame`, con opción `all_pairs=True` para ver todos los pares y la clase más probable).
- No dispone de generación de texto, código, matemáticas, visión, audio, tool calling ni capacidades multilingües.

## Casos de uso

- Análisis exploratorio en ciencia de datos: dada una tabla con decenas de variables, el modelo propone en una pasada qué pares están directamente relacionados y en qué dirección, lo que sirve como punto de partida para revisar hipótesis con conocimiento de dominio.
- Priorización de experimentos: los pares clasificados como `undirected` o con probabilidad intermedia son candidatos naturales a intervención experimental, ya que el modelo indica explícitamente dónde los datos no permiten identificar la dirección.
- Detección de confusión oculta: filtrar las relaciones de tipo `confounded` permite identificar pares sin enlace directo pero con una causa común no medida, útil para evitar conclusiones causales erróneas en estudios observacionales.
- Identificación y estimación de efectos causales: las aristas dirigidas con alta probabilidad pueden alimentar pipelines posteriores de identificación (por ejemplo, selección de conjuntos de ajuste) y estimación de efectos.
- Análisis de datos de experimentos: cuando parte de las filas proviene de experimentos con objetivos conocidos, etiquetarlas mediante `interventions` permite al modelo aprovechar esa información y evitar que las filas experimentales actúen como causas ocultas.
- Análisis de datos biológicos y de señalización: la model card ejemplifica con variables como PKA, PKC y PIP3, un escenario típico de redes de señalización celular donde el descubrimiento de direccionalidad a partir de datos tabulares es relevante.
- Auditoría de pipelines de datos: comparar la estructura inferida entre subconjuntos de filas (estabilidad entre subconjuntos) para detectar relaciones inestables antes de incorporarlas a un modelo downstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta indicaciones cualitativas de uso: funciona mejor con 256 filas o más, es usable desde ~100 filas y por debajo de esa cifra los resultados dejan de ser fiables; el entrenamiento cubre de 2 a 50 variables y en datos simulados mantuvo la precisión hasta 100 variables.

## Requisitos de hardware

- El modelo tiene 11,9 millones de parámetros en fp32 (48 MB de pesos), por lo que la inferencia cabe holgadamente en CPU y en cualquier GPU consumer.
- El consumo de memoria crece rápidamente con el número de variables: aproximadamente 1 GB en CPU con 100 variables y unos 3 GB con 200 variables.
- GPU recomendadas: no se especifican; dado el tamaño, cualquier GPU con suficiente memoria para la tabla y el grafo resultante es suficiente, y la CPU es una opción viable.
- Cabe en GPU consumer (por ejemplo, RTX 4090 y modelos inferiores) sin problema por el tamaño de los pesos; el límite práctico es la memoria necesaria para el número de variables.
- Opciones de despliegue: instalación vía `pip install "git+https://huggingface.co/liminalplanes/axiom-discovery"` y uso de la API de Python (`Axiom.from_pretrained`, `model.discover`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los métodos clásicos de descubrimiento causal tabular (basados en tests de independencia condicional o en búsqueda sobre grafos) son alternativas conceptuales, pero no se aportan datos de rendimiento que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- La salida debe tratarse como hipótesis ordenadas por confianza, especialmente las direcciones de las aristas, y no como un veredicto; la model card recomienda verificarlas con conocimiento de dominio.
- Solo se detectan enlaces directos: en una cadena a -> b -> c, el par a, c se clasifica como `none` aunque exista efecto indirecto; qué cuenta como directo depende de las variables incluidas en la tabla.
- Con menos de ~100 filas los resultados dejan de ser fiables; por encima de 2048 filas se promedian subconjuntos aleatorios, lo que puede diluir relaciones locales.
- El entrenamiento cubre de 2 a 50 variables; por encima de 50 en datos reales no está probado, y el consumo de memoria crece rápido con el número de variables.
- Las filas de experimentos deben etiquetarse todas: las filas experimentales sin etiquetar actúan como causas ocultas y pueden producir aristas erróneas o invertidas.
- En datos lineales-gaussianos la dirección no es identificable y el modelo devuelve `undirected`, lo que limita la utilidad en ese régimen.
- No se dispone de información sobre sesgos del modelo ni sobre riesgos de alucinación en el sentido habitual, ya que no genera texto.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y la atribución correspondiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/liminalplanes/axiom-discovery
- Página del proyecto: https://liminalplanes.com/axiom
- Paper referenciado en los tags: arxiv:2609.11897 (no se dispone de URL verificada en la información proporcionada)
- Referencia metodológica citada en la model card: Lipton et al., 2014 (umbral Bayes-óptimo de F1)
