# maxpagels/axiom-discovery

## Resumen

Axiom Discovery es un modelo de descubrimiento causal para datos tabulares desarrollado por maxpagels (publicado en el Hub bajo la organizacion liminalplanes). A diferencia de los LLM, su tarea es inferir la estructura causal entre variables de una tabla: en un unico forward pass sobre una matriz de filas x variables, etiqueta cada par de variables como `causes`, `caused_by`, `undirected`, `confounded` o `none`, con probabilidades asociadas, y ensambla el resultado en un grafo aciclico dirigido.

El modelo tiene 9.090.635 parametros, se distribuye en safetensors fp32 (36 MB) bajo licencia Apache 2.0 y soporta valores faltantes asi como filas procedentes de experimentos conocidos (intervenciones). Su relevancia actual radica en que ofrece una alternativa automatica y ligera a los metodos clasicos de descubrimiento causal (PC, GES, LiNGAM), funcionando como generador de hipotesis que se contrastan con conocimiento de dominio antes de alimentar tareas de identificacion y estimacion de efectos causales.

La libreria asociada (`axiom`) y el modelo estan vinculados por version: desde la version 0.3.0 el paquete carga los pesos publicados con esa misma release, lo que evita desajustes entre codigo y pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo especifico de descubrimiento causal para datos tabulares; no se detalla la arquitectura interna en la model card) |
| Parametros totales | 9.090.635 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible; opera sobre tablas de filas x variables (recomendado 256-2048 filas; 2-50 variables en entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos publicados en fp32) |
| Idiomas soportados | No disponible (modelo sobre datos tabulares, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32, 36 MB) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna (tipo de red, numero de capas, mecanismo de atencion ni datos de entrenamiento en cuanto a volumen de tokens o composicion del dataset). Lo que si se documenta es el comportamiento funcional: el modelo procesa una tabla completa (filas x variables) en un unico forward pass y produce, para cada par de variables `(a, b)`, una distribucion de probabilidad sobre cinco clases de relacion causal: `causes` (a -> b), `caused_by` (b -> a), `undirected` (vinculadas pero sin direccion identificable), `confounded` (sin arista directa, con causa comun oculta) y `none` (sin vinculo directo).

La decodificacion del grafo se realiza en dos pasos controlados por el parametro `thresh` (por defecto `"f1"`). Primero se decide si existe arista: con `thresh="f1"` se calcula el umbral exacto de F1 optimo de Bayes sobre `P(causes) + P(caused_by) + P(undirected)` por grafo (Lipton et al., 2014, con guarda para grafo vacio), junto con un MAP grueso de tres clases (`none` / `linked` / `confounded`); si se pasa un valor numerico (por ejemplo `thresh=0.5` o `0.3`), se usa un MAP de tres clases escalado por `thresh / (1 - thresh)`. En segundo lugar se decide la direccion: un par vinculado recibe direccion si esa direccion concentra mas de 0.5 (o el umbral numerico) de la probabilidad de vinculacion y mantiene el grafo aciclico; en caso contrario se etiqueta como `undirected`.

El imputado de la estandarizacion de columnas se hace con `axiom.preprocess`, replicando el preprocesado de entrenamiento. Para tablas de mas de 2048 filas, `discover` divide la tabla en subconjuntos aleatorios de 2048 filas y promedia las predicciones, conservando tambien las predicciones individuales de cada subconjunto para analisis de estabilidad. El modelo admite filas procedentes de experimentos (intervenciones) mediante una lista con un objetivo por fila o una mascara booleana de forma `(n, d)`.

## Capacidades

- Descubrimiento causal sobre datos tabulares: etiqueta cada par de variables con una de cinco relaciones y probabilidad asociada.
- Ensamblaje de un grafo aciclico dirigido a partir de las relaciones inferidas.
- Manejo de valores faltantes (`NaN`) en la tabla de entrada.
- Soporte de datos intervencionales: filas procedentes de experimentos conocidos, indicadas mediante lista de objetivos por fila o mascara booleana `(n, d)`.
- Analisis de estabilidad mediante submuestreo aleatorio en tablas grandes (>2048 filas).
- Salida estructurada: objeto grafo con `relations`, `edges`, `relation(a, b)` y `to_frame(all_pairs=...)`.
- No dispone de capacidades linguisticas, de generacion de texto, vision, audio ni tool calling.

## Casos de uso

- Analisis exploratorio en ciencias experimentales (biologia, quimica): dada una tabla de mediciones por muestra y variable, el modelo propone un grafo de hipotesis causales que el investigador contrasta con literatura y disena experimentos para las aristas inciertas.
- Diseno de experimentos: filtrando las relaciones con `kind == "confounded"` se obtienen candidatos a pares con causa comun oculta, que orientan que variable latente medir o que intervecion realizar a continuacion.
- Identificacion de efectos causales: las aristas con alta probabilidad y direccion confiable alimentan pipelines de identificacion y estimacion (por ejemplo, ajuste por confusores o variables instrumentales) antes de aplicar metodos econometricos o de inferencia causal.
- Analisis de datos industriales y de sensores: con tablas de cientos a miles de filas y decenas de variables, el modelo propone dependencias entre variables de proceso (presion, temperatura, caudal) que se validan con ingenieros de planta para detectar causas raiz de fallos.
- Enriquecimiento de datasets de observacion con informacion de intervenciones: si parte de las filas provienen de experimentos controlados, etiquetarlas con `interventions` mejora la orientacion de aristas que de otro modo quedarian como `undirected`.
- Filtrado previo a modelos predictivos: las relaciones `none` permiten descartar pares de variables sin vinculo directo y reducir el espacio de caracteristicas en estudios de seleccion de variables.
- Analisis de estabilidad en tablas grandes: el submuestreo de 2048 filas y el promedio de predicciones permiten estimar la robustez de cada arista antes de comprometerse con un grafo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona observaciones cualitativas: el modelo fue entrenado con 2-50 variables y, en datos simulados, mantuvo la precision hasta 100 variables; por encima de 50 variables en datos reales no ha sido probado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta. La model card indica un consumo de memoria en CPU de aproximadamente 1 GB con 100 variables y aproximadamente 3 GB con 200 variables; con 9,1 M de parametros en fp32 los pesos ocupan unos 36 MB, por lo que el grueso del consumo proviene de las activaciones y del coste cuadratico en el numero de variables.
- GPU recomendadas: no se especifican. Dado el tamano del modelo, cualquier GPU consumer moderna (por ejemplo RTX 3060 o superior) es mas que suficiente para los pesos; el cuello de botella es la memoria de activaciones al aumentar el numero de variables.
- Cabe en GPU consumer: si, con amplio margen para el rango de variables recomendado (2-50).
- Opciones de despliegue: la libreria oficial `axiom`, instalable con `pip install "git+https://huggingface.co/liminalplanes/axiom-discovery"`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no tratarse de un modelo generativo de texto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| Axiom Discovery | 9,1 M | Descubrimiento causal tabular en un forward pass, cinco clases de relacion | Apache 2.0 | Hugging Face (maxpagels/axiom-discovery) |
| PC / GES (algoritmos clasicos) | No aplica | Tests de independencia condicional / busqueda por puntuacion | Implementaciones abiertas (por ejemplo causal-learn) | Librerias de codigo abierto |
| LiNGAM (metodos de variables latentes) | No aplica | Modelos lineales no gaussianos | Implementaciones abiertas | Librerias de codigo abierto |

No se dispone de comparativas cuantitativas publicadas entre Axiom Discovery y estos metodos en la informacion disponible.

## Limitaciones y advertencias

- Las aristas y, sobre todo, las direcciones deben tratarse como hipotesis ordenadas por probabilidad, no como veredictos; la propia model card recomienda contrastarlas con conocimiento de dominio.
- Las filas de experimentos no etiquetadas actuan como causas ocultas y pueden producir aristas erroneas o invertidas; si hay filas intervencionales, hay que etiquetarlas todas.
- Con menos de aproximadamente 100 filas los resultados dejan de ser fiables; el rango optimo empieza en 256 filas.
- Por encima de 50 variables en datos reales el comportamiento no ha sido probado; la memoria crece rapidamente con el numero de variables.
- Solo se detectan vinculos directos: en una cadena a -> b -> c, el par (a, c) se etiqueta como `none`, y el resultado depende del conjunto de variables incluido.
- La version del paquete debe corresponder a la de los pesos: instalaciones anteriores a 0.3.0 cargan los pesos actuales sin error pero producen resultados incorrectos. El paquete antiguo `axiom-causal` debe desinstalarse antes de instalar `axiom`.
- No se documentan sesgos especificos ni riesgos de alucinacion en el sentido de los LLM, pero si el riesgo de inferir relaciones espurias en datos con ruido, valores faltantes o intervenciones mal etiquetadas.
- Licencia Apache 2.0: permite uso comercial y modificaciones con atribucion y sin garantia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maxpagels/axiom-discovery
- Pagina del proyecto: https://liminalplanes.com/axiom
- Paper referenciado en los tags: arxiv:2609.11897
- Instalacion de la libreria: `pip install "git+https://huggingface.co/liminalplanes/axiom-discovery"`
