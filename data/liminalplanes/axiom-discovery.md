# liminalplanes/axiom-discovery

## Resumen

Axiom Discovery es un modelo de descubrimiento causal para datos tabulares desarrollado por liminalplanes. Su tarea no es la generacion de texto, sino etiquetar la relacion causal entre cada par de variables de una tabla (filas x variables) en una sola pasada hacia delante: `causes` (a -> b), `caused_by` (b -> a), `undirected` (vinculadas pero con direccion no identificable), `confounded` (sin arista directa, pero con una causa comun oculta) o `none`, acompanando cada etiqueta con probabilidades y ensamblando el resultado en un grafo aciclico dirigido.

El modelo tiene 9,1 millones de parametros y se distribuye en safetensors de precision fp32 con un tamano aproximado de 36 MB (el repositorio completo ocupa 0,2 GB). Admite valores faltantes (NaN) y filas procedentes de experimentos conocidos mediante una lista de objetivos de intervencion por fila o una mascara booleana de dimensiones (n, d).

Su relevancia reside en que sustituye aproximaciones estadisticas clasicas de descubrimiento causal por un modelo neuronal que decodifica todas las relaciones de la tabla de forma conjunta, devolviendo probabilidades calibradas y un grafo aciclico. La salida debe interpretarse como un conjunto de hipotesis ordenadas que verificar con conocimiento de dominio o mediante experimentos, no como un veredicto definitivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo neuronal de descubrimiento causal sobre datos tabulares; no se detalla en la model card) |
| Parametros totales | 9.090.635 (aproximadamente 9,1 M) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica: procesa tablas de filas x variables. Recomendado a partir de 256 filas (utilizable desde ~100); entrenado con 2-50 variables; las tablas de mas de 2048 filas se dividen en subconjuntos aleatorios de 2048 filas |
| Tipos de cuantizacion | No disponible: solo se publican pesos fp32 en safetensors |
| Idiomas soportados | No disponible (no aplica: no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (fp32, ~36 MB) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo neuronal mas alla de su libreria (`axiom`), su naturaleza tabular y el procesamiento en una unica pasada hacia delante sobre la tabla completa. Lo que si se explicita es el mecanismo de decodificacion: las predicciones por par de variables se decodifican en dos fases. Primero se decide si existe arista, mediante el umbral Bayes-optimo exacto de F1 sobre P(causes) + P(caused_by) + P(undirected) por grafo (segun Lipton et al., 2014, con una guarda para grafos vacios), junto con un MAP grueso de tres clases (`none` / `linked` / `confounded`); si se pasa un `thresh` numerico, se usa el MAP de tres clases escalado por `thresh / (1 - thresh)`. Despues se decide la direccion: un par vinculado recibe direccion si esa direccion concentra mas de 0,5 de la probabilidad de vinculo y mantiene el grafo aciclico; en caso contrario se etiqueta como `undirected`.

No se dispone de datos sobre el numero de tokens o filas de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO (poco habituales en este tipo de modelos). La model card indica que el modelo se entreno con tablas de entre 2 y 50 variables y que en datos simulados mantuvo la precision hasta 100 variables. Tampoco se detallan innovaciones de decodificacion especulativa ni atencion lineal.

## Capacidades

- Descubrimiento causal sobre datos tabulares: etiqueta cada par de variables con una de cinco clases (`causes`, `caused_by`, `undirected`, `confounded`, `none`) y su probabilidad asociada.
- Salida probabilistica completa: para cada par devuelve un objeto `Relation(a, b, kind, p, probs)` con las probabilidades de las cinco clases, que suman 1.
- Ensamblaje en grafo aciclico dirigido: las predicciones se integran en un DAG mediante la decodificacion en dos fases descrita.
- Soporte de valores faltantes: los NaN se interpretan como ausentes.
- Soporte de intervenciones: permite etiquetar filas procedentes de experimentos conocidos mediante una lista de objetivos por fila (None = observacional) o una mascara booleana (n, d).
- Gestion de tablas grandes: las tablas de mas de 2048 filas se dividen en subconjuntos aleatorios de 2048 filas cuyas predicciones se promedian, con la opcion de elevar `n_subsets` para aprovechar mas datos.
- API de consulta: `g.relations`, `g.edges`, `g.relation(a, b)`, `g.to_frame()` y `g.to_frame(all_pairs=True)`.
- No es un modelo de lenguaje: no genera texto, no hace razonamiento simbolico, no soporta codigo ni matematicas, no tiene tool calling, ni vision, ni audio, ni capacidades multilingues.

## Casos de uso

- Analisis exploratorio de datos biologicos o farmacologicos: el modelo propone rela
ciones direccionales entre variables como PKC, PKA y PIP3 en una tabla de senalizacion, con probabilidades que orientan que pares requieren experimentos de validacion.
- Priorizacion de experimentos: las aristas con alta confianza alimentan la identificacion y estimacion de efectos causales, mientras que los pares `confounded` senalan la existencia de variables latentes que conviene medir.
- Analisis causal con datos de experimentos: con una mascara de intervenciones (por ejemplo, filas que corresponden a manipulaciones sobre PKC o PKA), el modelo puede distinguir vinculos directos de asociaciones inducidas por el tratamiento.
- Auditoria de variables en sistemas de produccion: aplicar el modelo a metricas de negocio (ventas, clics, temperatura) para detectar relaciones directas y descartar asociaciones espurias con causas ocultas.
- Filtrado de candidatos antes de modelado predictivo: las relaciones directas de alta probabilidad sugieren variables utiles y los pares `none` ayudan a podar el espacio de caracteristicas.
- Analisis de estabilidad en tablas grandes: para tablas con mas de 2048 filas, el modelo promedia predicciones sobre subconjuntos aleatorios y conserva las predicciones de cada subconjunto, lo que permite comprobar la consistencia de las relaciones antes de darlas por buenas.
- Docencia e investigacion en causalidad: con coste de inferencia muy bajo (9,1 M de parametros, ~1 GB de RAM a 100 variables en CPU) sirve para ilustrar descubrimiento causal sobre datos tabulares con salidas calibradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card menciona, sin cifras, que en datos simulados el modelo mantuvo la precision hasta 100 variables frente a las 50 variables del rango de entrenamiento, y que sobre 50 variables en datos reales no esta probado. No se publican metricas de F1, precision, recall ni SHD sobre datasets estandar de descubrimiento causal.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: los pesos ocupan ~36 MB en fp32. El consumo dominante es la memoria de la matriz filas x variables: aproximadamente 1 GB en CPU con 100 variables y ~3 GB con 200 variables.
- GPU recomendadas: no disponible; el modelo es lo bastante pequeno para ejecutarse en CPU y no se especifican GPU recomendadas.
- Cabe en GPU consumer: si, cualquier GPU con mas de ~1 GB de memoria puede albergarlo; dado el tamano, la CPU es una opcion realista y probablemente preferible para tablas de hasta 50 variables.
- Opciones de despliegue: libreria propia `axiom` (instalable con `pip install "git+https://huggingface.co/liminalplanes/axiom-discovery"`), sobre PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible; la model card indica una unica pasada hacia delante sobre la tabla completa y el promedio de subconjuntos de 2048 filas para tablas mayores.

## Comparativa con modelos similares

No se conoce un modelo neuronal comparable de descubrimiento causal tabular con especificaciones publicadas en la informacion proporcionada. Los metodos alternativos habituales (algoritmos clasicos como PC, GES o LiNGAM) no son modelos con pesos y la model card no incluye comparaciones cuantitativas. Datos disponibles para una comparacion basica:

| Modelo | Parametros | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Axiom Discovery | 9,1 M | Tabla (filas x variables), 2-50 variables recomendado | Par etiquetado de 5 clases con probabilidades + DAG | Apache-2.0 | Hugging Face y pagina del proyecto |
| Metodos clasicos de descubrimiento causal | No disponible (no aplica) | Tabla de datos observacionales | Grafo causal | Segun implementacion | Bibliotecas estadisticas |
| Modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Las relaciones y, en particular, las direcciones son hipotesis ordenadas que deben contrastarse con conocimiento de dominio o experimentos; no son conclusiones definitivas.
- Las filas de experimentos no etiquetadas actuan como causas ocultas y pueden producir aristas erroneas o invertidas; si hay filas experimentales, hay que etiquetarlas todas.
- El modelo solo reconoce enlaces directos: en a -> b -> c, el par (a, c) se marca como `none`; ademas, lo que se considera directo depende de que variables se incluyan en la tabla (si se elimina b, a -> c pasa a ser directo).
- Con menos de ~100 filas los resultados dejan de ser fiables; por encima de 2048 filas se promedian subconjuntos aleatorios de 2048 filas, con la perdida de informacion que ello implica.
- El rango de entrenamiento es de 2 a 50 variables; por encima de 50 variables en datos reales no esta probado, y la memoria crece rapidamente con el numero de variables (~1 GB a 100 variables y ~3 GB a 200 en CPU).
- Los datos de tipo lineal-gaussiano producen relaciones `undirected`, porque ambas direcciones se ajustan igual de bien.
- Existen riesgos de versiones: hasta 1.0.0 el paquete se llamaba `axiom-causal` y ambas instalaciones comparten la carpeta `axiom`, por lo que desinstalar una rompe la otra; antes de 0.3.0 los pesos se descargaban siempre de `main`, de modo que una instalacion 0.2.0 carga los pesos actuales sin error pero da resultados incorrectos.
- La model card no documenta sesgos conocidos, limitaciones de idioma ni advertencias de uso comercial; la licencia Apache-2.0 permite uso comercial sin restricciones adicionales declaradas.
- No se dispone de informacion sobre la arquitectura interna ni sobre el dataset de entrenamiento, lo que dificulta evaluar sesgos de dominio o de muestreo.

## Enlaces

- Hugging Face: https://huggingface.co/liminalplanes/axiom-discovery
- Pagina del proyecto: https://liminalplanes.com/axiom
- Paper de referencia citado en la model card (umbral Bayes-optimo de F1 en decodificacion): Lipton et al., 2014 (no se proporciona URL en la informacion disponible)
- Repositorio PyTorch: no disponible (la instalacion se realiza desde el propio repositorio de Hugging Face)
- Demo: no disponible
