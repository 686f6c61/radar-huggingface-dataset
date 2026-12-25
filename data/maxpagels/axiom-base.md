# maxpagels/axiom-base

## Resumen

Axiom Discovery (empaquetado en el repositorio `maxpagels/axiom-base`) es un modelo de descubrimiento causal para datos tabulares. En una única pasada hacia delante sobre una tabla completa (filas x variables), etiqueta cada par de variables como `causes` (a -> b), `caused_by` (b -> a), `undirected` (vinculadas pero sin direccion identificable), `confounded` (sin arista directa pero con causa comun oculta) o `none`, con probabilidades asociadas, y ensambla el resultado en un grafo aciclico.

Lo desarrolla maxpagels y se distribuye bajo el parche `axiom`, con pesos de 9,1 millones de parametros en safetensors fp32 (36 MB). Su relevancia radica en que sustituye los pipelines clasicos de descubrimiento causal (algoritmos tipo PC, GES o LiNGAM con multiples pruebas de independencia condicional) por una inferencia amortizada de un solo paso que, ademas, admite valores ausentes y filas procedentes de experimentos conocidos (intervenciones).

La model card insiste en que la salida debe interpretarse como hipotesis ordenadas que validar con conocimiento de dominio, no como un veredicto definitivo, especialmente en lo relativo a la direccion de las aristas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo neuronal especializado de descubrimiento causal tabular (detalles internos no disponibles; libreria `axiom` sobre PyTorch) |
| Parametros totales | 9.090.635 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa tablas de filas x variables; recomendado 256-2048 filas, 2-50 variables) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32 safetensors) |
| Idiomas soportados | no disponible (modelo no linguistico, trabaja sobre datos tabulares) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32, 36 MB) |

## Arquitectura y entrenamiento

No se proporciona informacion detallada sobre la arquitectura interna (numero de capas, mecanismo de atencion o funcion de perdida). La model card indica que es un modelo PyTorch empaquetado en la libreria `axiom` que opera de manera amortizada: recibe una matriz (n filas, d variables) estandarizada segun el preprocesamiento de entrenamiento (`axiom.preprocess`) y devuelve una distribucion de probabilidad de cinco clases para cada par de variables. A partir de esas probabilidades, `decode_graph` aplica una decodificacion en dos pasos: primero decide si existe arista (por defecto umbral Bayes-optimo de F1 sobre P(causes)+P(caused_by)+P(undirected), con guarda para grafo vacio; o MAP de 3 clases escalado si se pasa un umbral numerico), y despues orienta la arista si una direccion supera 0,5 de la probabilidad condicionada y mantenerla conserva la aciclicidad (Lipton et al., 2014).

El modelo esta entrenado para aceptar datos con valores ausentes (NaN) y filas procedentes de experimentos etiquetadas por columna objetivo (intervenciones), lo que informa la orientacion de las aristas. Los metadatos de entrenamiento (numero de tokens o ejemplos, composicion del dataset, uso de RLHF/DPO o metodos equivalentes) no estan disponibles en la informacion facilitada. El identificador arXiv asociado es 2609.11897.

## Capacidades

- Descubrimiento causal por pares sobre datos tabulares en una sola pasada hacia delante.
- Clasificacion de relaciones en cinco categorias: `causes`, `caused_by`, `undirected`, `confounded` y `none`, con probabilidades calibradas por clase.
- Ensamblaje de un grafo aciclico dirigido a partir de las relaciones mas probables.
- Manejo de valores ausentes (NaN) de forma nativa.
- Soporte de filas de intervenciones experimentales: un objetivo por fila (lista de columnas o `None` para observacional) o mascara booleana (n, d).
- Agregacion automatica en tablas grandes: con mas de 2048 filas divide en subconjuntos aleatorios de 2048 y promedia predicciones; `n_subsets` configurable.
- API de inspeccion de resultados: `g.relations`, `g.edges`, `g.relation(a, b)`, `g.to_frame()` y `g.to_frame(all_pairs=True)` con columna `top`.
- Soporte de decodificacion configurable (`thresh="f1"` por defecto o umbral numerico).
- No dispone de capacidades generativas, de vision, de audio ni de tool calling.

## Casos de uso

- Analisis exploratorio de datos biomedicos: dada una tabla con expresiones proteicas o marcadores clinicos y filas de drogas aplicadas etiquetadas como intervenciones, el modelo propone un grafo de dependencias causales que prioriza que pares validar experimentalmente, aprovechando el soporte nativo de intervenciones.
- Ingenieria de fiabilidad industrial: con registros de sensores (temperatura, presion, vibracion) de una linea de produccion, identificar aristas directas que sustenten modelos de mantenimiento predictivo antes de ajustar un modelo causal de estimacion de efectos.
- Analisis economico y de politicas publicas: sobre series tabulares agregadas por region, separar pares con relacion directa de pares meramente confundidos por una variable no observada (por ejemplo, estacionalidad) usando la etiqueta `confounded` como filtro de descarte.
- Deteccion de factores de confusion en estudios observacionales: seleccionar los pares marcados como `confounded` para incluirlos en analisis de sensibilidad o disenar recogida de variables adicionales.
- Priorizacion de experimentos en laboratorio: ordenar las aristas `causes` por probabilidad y disenar intervenciones dirigidas a los pares `undirected` con mayor probabilidad de enlace, donde la orientacion no es identificable solo con datos observacionales.
- Analisis de datos de encuestas y ciencias sociales: manejar tablas con valores faltantes frecuentes (NaN) sin imputacion previa y obtener un conjunto de hipotesis causales ordenadas para contrastar con literatura.
- Punto de partida para estimacion de efectos causales: las aristas con alta confianza alimentan la identificacion de conjuntos de ajuste y la posterior estimacion de efectos con metodos como backdoor o do-calculus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos cuantitativos de rendimiento operativo son las recomendaciones de la model card: funcionamiento optimo con 256 filas o mas (utilizable desde ~100, poco fiable por debajo), entrenamiento sobre 2-50 variables (en datos simulados mantiene precision hasta 100 variables; en datos reales sin probar por encima de 50), y consumo aproximado de 1 GB de RAM en CPU con 100 variables y ~3 GB con 200.

## Requisitos de hardware

- Inferencia en CPU: viable para tablas moderadas; la model card cifra el consumo en aproximadamente 1 GB de RAM con 100 variables y 3 GB con 200, con un crecimiento rapido en el numero de variables.
- Inferencia en GPU: no se especifica requisito de VRAM, pero con 9,1 M de parametros en fp32 (36 MB de pesos) el modelo cabe sin problemas en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y tambien en GPUs de centro de datos (A100, H100) si se busca reducir latencia.
- Tamano en disco: 0,2 GB de repositorio; pesos fp32 de 36 MB.
- Opciones de despliegue: instalacion via `pip install "git+https://huggingface.co/liminalplanes/axiom-discovery"` y uso de la clase `Axiom` de la libreria `axiom` (PyTorch). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (el modelo no es un modelo de lenguaje).
- Latencia y throughput: no disponibles. La agregacion por subconjuntos de 2048 filas introduce coste lineal con el numero de subconjuntos.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Contexto / tablas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Axiom Discovery | Neuronal amortizado, descubrimiento causal sobre tablas | 9,1 M | Recomendado 256-2048 filas, 2-50 variables | Apache 2.0 | Hugging Face (libreria `axiom`) |
| Algoritmos clasicos (PC, GES) | Pruebas de independencia condicional / puntuacion | no aplica | Coste alto con muchas variables | Librerias open source | Amplia |
| LiNGAM | Identificacion mediante no-gaussianidad y modelos lineales | no aplica | Asunciones lineales estrictas | Varía por libreria | Amplia |
| Modelos generativos de series/grafos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparativas numericas publicadas entre Axiom Discovery y alternativas en la informacion facilitada.

## Limitaciones y advertencias

- Las aristas y, en especial, sus direcciones deben tratarse como hipotesis ordenadas a validar con conocimiento de dominio, no como un veredicto.
- Con tablas por debajo de ~100 filas los resultados son poco fiables; el rendimiento optimo comienza a partir de 256 filas.
- El modelo esta entrenado sobre 2-50 variables; por encima de 50 en datos reales no se ha probado y el consumo de memoria crece rapidamente.
- Las filas de experimentos no etiquetadas actuan como causas ocultas y pueden producir aristas erroneas o invertidas: es obligatorio etiquetar todas las filas intervenidas.
- Solo detecta enlaces directos: en a -> b -> c, el par (a, c) se marca como `none`; el resultado depende del conjunto de variables incluido.
- Los datos lineales-gaussianos tienden a producir enlaces `undirected`, ya que la direccion no es identificable.
- La model card no documenta sesgos especificos ni comportamiento multilingue porque el modelo no procesa texto.
- Riesgo de alucinacion en el sentido de aristas espurias con alta confianza: el umbral por defecto optimiza F1 y puede favorecer falsos positivos en tablas ruidosas; se recomienda revisar `probs` y no solo `kind`.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantia; no se indican clausulas adicionales.
- Cambios de version relevantes: el paquete se llamo `axiom-causal` hasta la 1.0.0; instalaciones anteriores a 0.3.0 cargan los pesos de `main` y producen resultados incorrectos sin aviso, por lo que es necesario actualizar o fijar una version concreta.
- La libreria se instala desde un repositorio de Hugging Face, no desde PyPI, lo que implica dependencia de la disponibilidad de ese repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maxpagels/axiom-base
- Paquete de la libreria: https://huggingface.co/liminalplanes/axiom-discovery
- Pagina del proyecto: https://liminalplanes.com/axiom
- Articulo asociado (arXiv 2609.11897): https://arxiv.org/abs/2609.11897
