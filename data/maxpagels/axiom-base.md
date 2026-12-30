# maxpagels/axiom-base

## Resumen

Axiom Discovery (`maxpagels/axiom-base`) es un modelo de descubrimiento causal para datos tabulares desarrollado por maxpagels (proyecto Liminal Planes). En una sola pasada hacia delante sobre una tabla completa (filas x variables), el modelo etiqueta cada par de variables como `causes`, `caused_by`, `undirected`, `confounded` o `none`, con probabilidades asociadas, y ensambla el resultado en un grafo aciclico. Admite valores ausentes y filas procedentes de experimentos conocidos (intervenciones).

El modelo tiene 9,1 millones de parametros (9.090.635 segun metadatos del Hub) y se distribuye en safetensors en fp32 con un peso de aproximadamente 36 MB (repositorio de 0,2 GB). Se carga mediante la libreria `axiom` y esta pensado para tablas de 256 filas o mas (utilizable desde unas 100) y de 2 a 50 variables como rango de entrenamiento. Su relevancia practica esta en ofrecer una alternativa neuronal a los metodos clasicos de descubrimiento causal (PC, GES, NOTEARS) con inferencia en una unica pasada, probabilidades calibradas por par y soporte explicito de intervenciones.

El modelo se publica bajo licencia Apache 2.0, con 580 descargas y 3 likes en el momento de la ficha, y esta asociado al articulo arXiv:2609.11897. La salida debe interpretarse como un conjunto de hipotesis ordenadas por confianza, no como un veredicto causal definitivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo neuronal de descubrimiento causal para datos tabulares; la model card no detalla la arquitectura interna) |
| Parametros totales | 9.090.635 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible; opera por ventanas de 2048 filas (tablas mayores se dividen en subconjuntos aleatorios de 2048 filas y se promedian las predicciones) |
| Tipos de cuantizacion | No disponible (distribucion en fp32 safetensors) |
| Idiomas soportados | No disponibles (la entrada no es texto, sino tablas numericas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32, ~36 MB) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo (tipo de bloques, atencion o mecanismo de intercambio de informacion entre variables y filas). Lo que si se especifica es el contrato de funcionamiento: el modelo recibe una matriz de filas x variables, estandariza cada columna tal como se hizo en entrenamiento y produce, para cada par de variables, una distribucion de probabilidad sobre cinco clases de relacion causal (`none`, `causes`, `caused_by`, `undirected`, `confounded`). La decodificacion del grafo se realiza en dos pasos: primero decide si existe arista, con un umbral F1 bayes-optimo exacto calculado por grafo (Lipton et al., 2014) con proteccion contra grafo vacio, combinado con un MAP grueso de tres clases (`none` / `linked` / `confounded`); despues orienta la arista si una direccion concentra mas de 0,5 de la probabilidad de enlace y el grafo resultante sigue siendo aciclico. En caso contrario el par queda como `undirected`.

No se dispone de datos sobre el numero de tokens, la composicion del conjunto de entrenamiento, el uso de RLHF o DPO (no aplicables directamente en un modelo tabular) ni innovaciones tecnicas adicionales mas alla del esquema de decodificacion descrito y el soporte de intervenciones etiquetadas por fila. La model card indica que el modelo fue entrenado con 2 a 50 variables y que, en datos simulados, mantuvo la precision hasta 100 variables, aunque mas alla de 50 en datos reales no esta probado. El consumo de memoria crece rapidamente con el numero de variables: aproximadamente 1 GB en CPU con 100 variables y 3 GB con 200.

## Capacidades

- Descubrimiento causal sobre datos tabulares en una unica pasada hacia delante.
- Clasificacion de cada par de variables en cinco relaciones: `causes`, `caused_by`, `undirected`, `confounded` y `none`, con probabilidades por clase.
- Ensamblaje del resultado en un grafo aciclico dirigido (solo aristas directas: en a -> b -> c, el par a, c se etiqueta como `none`).
- Manejo de valores ausentes mediante `NaN` en pandas DataFrame o arrays (n, d).
- Soporte de intervenciones: filas procedentes de experimentos conocidos pueden etiquetarse por fila (un nombre de columna, una lista de columnas o `None` para filas observacionales) o mediante una mascara booleana (n, d).
- Deteccion de confusion: pares sin enlace directo pero con causa comun oculta.
- Analisis de estabilidad: para tablas de mas de 2048 filas se generan subconjuntos aleatorios y se conservan las predicciones de cada subconjunto.
- API de inspeccion: `g.relations`, `g.edges`, `g.relation(a, b)`, `g.to_frame()` y `g.to_frame(all_pairs=True)`.
- No es un modelo de generacion de texto: no tiene capacidades de lenguaje natural, codigo, tool calling ni razonamiento multi-paso en el sentido de un LLM.

## Casos de uso

- Analisis exploratorio en ciencias de la salud: aplicar `model.discover(df)` sobre tablas de biomarcadores para priorizar pares candidatos a relacion directa y separar los que probablemente comparten una causa no medida, antes de disenar ensayos o estudios observacionales adicionales.
- Genomica y biologia de sistemas: el ejemplo de la model card (variables como PKA, PKC, PIP3) ilustra el uso con datos de senalizacion celular, donde las filas procedentes de experimentos de perturbacion pueden etiquetarse como intervenciones para mejorar la orientacion de aristas.
- Analisis de datos experimentales con intervenciones conocidas: pasar `interventions=targets` con un vector por fila (o una mascara booleana) permite aprovechar directamente datos de laboratorio y reducir el riesgo de aristas invertidas, siempre que todas las filas experimentales esten etiquetadas.
- Seleccion de variables para modelado predictivo: usar el grafo resultante para descartar variables con relacion `none` respecto a un objetivo y concentrar el esfuerzo de ingenieria de caracteristicas en los pares con probabilidad alta de enlace directo.
- Identificacion de factores de confusion en analisis economico o de marketing: filtrar `[r for r in g.relations if r.kind == "confounded"]` para detectar pares que correlacionan sin relacion directa (el ejemplo de ventas de helado y ahogamientos con el clima caluroso como causa oculta).
- Generacion de hipotesis para causal effect estimation: las aristas con `p` alta alimentan pipelines de identificacion y estimacion de efectos causales (por ejemplo, ajuste por conjuntos de confusion o variables instrumentales).
- Analisis de estabilidad en tablas grandes: sobre conjuntos de mas de 2048 filas, revisar la dispersion de las predicciones entre subconjuntos para decidir que pares son robustos y cuales requieren mas datos o experimentos.
- Control de calidad en redes de sensores industriales: detectar relaciones directas entre variables de proceso y separar lecturas que solo estan confundidas por una variable de entorno no registrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta recomendaciones cualitativas y umbrales operativos (filas minimas, rango de variables, comportamiento en datos simulados hasta 100 variables), sin metricas numericas de precision, recall o SHD frente a metodos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma desglosada por cuantizacion; los pesos en fp32 ocupan aproximadamente 36 MB, de modo que el cuello de botella es la activacion, no el peso del modelo.
- Memoria de proceso: aproximadamente 1 GB en CPU con 100 variables y aproximadamente 3 GB con 200 variables, segun la model card. El crecimiento con el numero de variables es rapido.
- GPU recomendadas: no se especifican. El modelo se ha probado en CPU segun las cifras anteriores; cualquier GPU consumer (por ejemplo, RTX 4090) dispone de VRAM muy por encima de los requisitos estimados, aunque no hay datos publicados de latencia en GPU.
- Cabe en GPU consumer: si, con amplio margen segun los requisitos de memoria descritos, aunque no hay mediciones oficiales.
- Opciones de despliegue: la via documentada es el paquete `axiom` instalado con `pip install "git+https://huggingface.co/liminalplanes/axiom-discovery"` y carga mediante `Axiom.from_pretrained("liminalplanes/axiom-discovery")`. No se documenta soporte para vLLM, llama.cpp, Ollama, TGI ni cuantizacion alternativa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Axiom Discovery (`maxpagels/axiom-base`) | Neural, una pasada sobre tabla, 5 clases de relacion, soporte de intervenciones | 9,1 M | No disponible (subconjuntos de 2048 filas, 2-50 variables recomendadas) | Sin benchmarks publicados | Apache 2.0 | Hugging Face, libreria `axiom` |
| No disponible | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion proporcionada no incluye modelos comparables evaluados en las mismas condiciones, por lo que no se presenta una comparativa numerica frente a metodos clasicos como PC, GES o NOTEARS.

## Limitaciones y advertencias

- La model card advierte explicitamente de que las aristas y, sobre todo, las direcciones deben tratarse como hipotesis ordenadas por confianza, no como un veredicto causal.
- Filas procedentes de experimentos mal etiquetadas actuan como causas ocultas y pueden producir aristas erroneas o invertidas: todas las filas experimentales deben etiquetarse.
- Solo se detectan enlaces directos; el resultado depende del conjunto de variables incluido (eliminar una variable intermedia convierte en directo un enlace que antes era `none`).
- Con menos de aproximadamente 100 filas los resultados dejan de ser fiables; el rendimiento optimo se situa a partir de 256 filas.
- Entrenado con 2 a 50 variables; mas alla de 50 variables en datos reales no esta probado, y el uso de memoria crece rapidamente con el numero de variables.
- La direccion de la causa no es identificable en ciertos regimenes de datos (por ejemplo, lineal-gaussiano): en esos casos el modelo devuelve `undirected` en lugar de forzar una orientacion.
- Para tablas de mas de 2048 filas se promedian subconjuntos aleatorios; un numero mayor de subconjuntos supone mas uso de la tabla pero mas coste.
- Advertencia de versionado: hasta la 1.0.0 el paquete se llamaba `axiom-causal` y ambos comparten la carpeta `axiom`, por lo que actualizar sin desinstalar puede romper la instalacion. Desde la 0.3.0 los pesos se cargan de la release del paquete; instalaciones anteriores a la 0.3.0 cargan los pesos actuales sin error pero producen resultados incorrectos.
- No hay datos sobre sesgos, idiomas (la entrada no es textual) ni sobre rendimiento en dominios especificos.
- Licencia Apache 2.0: uso comercial permitido con las obligaciones estandar de atribucion y avisos; no se documentan restricciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maxpagels/axiom-base
- Paquete de la libreria en Hugging Face: https://huggingface.co/liminalplanes/axiom-discovery
- Pagina del proyecto: https://liminalplanes.com/axiom
- Articulo asociado (tag del Hub): arxiv:2609.11897
