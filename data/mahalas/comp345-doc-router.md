# Mahalas/comp345-doc-router

## Resumen

El COMP 345 document router es un clasificador tabular muy ligero desarrollado por Demetris Chrysostomou y Shanzita Siddiqua como proyecto de fin de asignatura (COMP 345). No es un modelo de lenguaje: es una regresion logistica L2 que lee 18 caracteristicas de maquetacion de una pagina (numero de palabras, proporcion de tokens numericos, area de tablas e imagenes, numero de columnas, fuentes, tasa de error de OCR, densidad de bordes, etc.) y predice si esa pagina necesita un indice visual tipo ColPali para ser recuperada correctamente. Resuelve un problema de coste: la busqueda por imagen de pagina (ColQwen2.5 y similares) encuentra la pagina correcta mucho mas a menudo que la busqueda de texto en documentos con tablas, pero cuesta entre 12 y 17 veces mas almacenamiento por pagina.

El modelo se distribuye como un `router.json` con 25 regresiones logisticas (5 semillas x 5 particiones agrupadas) y un `score.py` que solo depende de numpy. Se entrena sobre el conjunto de test TAT-DQA en su copia ViDoRe: 271 PDFs de una sola pagina de informes financieros, 1.663 preguntas y 126 informes anuales. La etiqueta es que la pagina tenga al menos una pregunta que ColQwen2.5 acierte en su top 5 y que la busqueda de texto hibrida (RRF de BM25 y bge-m3) falle.

Es relevante ahora porque cuantifica con honestidad un resultado negativo: el enrutador por pagina no supera al enrutamiento aleatorio (AUC de 0,554, intervalo [0,495; 0,607]) y, en cambio, la cascada por pregunta del mismo proyecto si funciona en conjuntos donde la busqueda visual supera claramente a la textual. Es un caso practico de evaluacion rigurosa de una idea de optimizacion de costes en RAG documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica L2 sobre 18 caracteristicas de maquetacion; ensemble de 25 modelos (5 semillas x 5 particiones agrupadas) con escalador propio por particion |
| Parametros totales | 18 coeficientes por modelo mas intercepto (no disponible el recuento exacto en la informacion proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificacion tabular por pagina, sin contexto de texto) |
| Tipos de cuantizacion | No aplica; los coeficientes se almacenan como JSON en coma flotante |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | JSON (`router.json`) con coeficientes, definiciones de caracteristicas, umbral de decision y resultados de validacion cruzada; codigo de puntuacion en Python con numpy |

## Arquitectura y entrenamiento

La arquitectura es un clasificador lineal binario: regresion logistica con regularizacion L2 sobre 18 caracteristicas de maquetacion extraidas de cada pagina. El repositorio guarda 25 modelos resultantes de combinar 5 semillas con 5 particiones de validacion cruzada agrupadas por informe de origen; cada modelo lleva su propio escalador ajustado solo con sus paginas de entrenamiento. El hiperparametro lambda se selecciona mediante validacion cruzada agrupada de 5 particiones interna, exclusivamente sobre las paginas de entrenamiento. La inferencia es una unica multiplicacion matriz-vector seguida de una sigmoide, implementada en `score.py` sin dependencias mas alla de numpy.

Los datos de entrenamiento son el conjunto de test TAT-DQA (copia ViDoRe): 271 PDFs de una pagina de informes financieros, 1.663 preguntas y 126 informes anuales. La etiqueta de cada pagina se construye comparando dos recuperadores: se marca positiva si ColQwen2.5 encuentra en su top 5 una pregunta que la busqueda de texto hibrida (RRF de BM25 y bge-m3) no acierta. El proyecto incluye ademas, dentro del repositorio de codigo, una cascada texto-primero por pregunta (`experiments/cascade.py`) entrenada por conjunto de datos, que ejecuta primero la busqueda textual y solo escala a busqueda visual las preguntas dudosas. La extraccion de las 18 caracteristicas desde un PDF o imagen requiere PyMuPDF, numpy, rapidfuzz, Pillow y tesseract (`predict.py`).

## Capacidades

- Clasificacion binaria por pagina: predice si una pagina necesita indice visual para ser recuperada, devolviendo una probabilidad calibrada y una decision con umbral configurable (`budget`).
- Lectura de 18 caracteristicas de maquetacion: numero de palabras, proporcion de tokens numericos, bloques de texto, columnas, fuentes, area de tabla, area de imagen, tasa de error de OCR, densidad de bordes y otras.
- Tolerancia a caracteristicas ausentes: las que faltan se imputan con la media de entrenamiento, lo que permite puntuar paginas de imagen sin las caracteristicas exclusivas de PDF.
- Enrutamiento con presupuesto: el parametro `budget` permite fijar la fraccion de paginas que se envian a indice visual, util para ajustar coste de almacenamiento.
- Ensemble con incertidumbre: los 25 modelos permiten estimar variabilidad entre particiones y semillas.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Optimizacion de costes de almacenamiento en RAG documental: usar el enrutador para decidir que paginas de un corpus de informes financieros reciben indice visual ColPali y cuales se quedan solo con indice textual, reduciendo el coste de almacenamiento por pagina que el proyecto cifra en 12 a 17 veces. Segun los resultados publicados, el ahorro no es fiable con esta senal de maquetacion, por lo que se usaria como referencia negativa o linea base.
- Linea base reproducible en experimentos de enrutamiento: el `router.json` y `score.py` sirven como punto de partida barato (solo numpy) contra el que comparar heuristicas mas complejas de enrutamiento por pagina.
- Analisis de que caracteristicas de maquetacion predicen la necesidad de busqueda visual: los coeficientes del modelo permiten estudiar la contribucion del numero de palabras, la proporcion de numeros o el area de tabla, que segun la model card son las mas informativas en DocVQA e InfographicVQA.
- Filtro previo en pipelines de ingestion de PDF: ejecutar la extraccion de caracteristicas con `predict.py` durante la ingestion para etiquetar paginas y priorizar la revision manual de aquellas con alta probabilidad de necesitar indice visual.
- Investigacion docente o de asignatura: el repositorio es un ejemplo completo de validacion cruzada agrupada, seleccion de hiperparametros y evaluacion con intervalos de confianza aplicado a recuperacion documental.
- Evaluacion de la cascada por pregunta: aunque la cascada no esta en este repositorio, el enrutador por pagina documenta el contraste con la cascada por pregunta del mismo proyecto, util para decidir entre enrutar por pagina (ahorro de almacenamiento) o por pregunta (ahorro de tiempo de consulta).

## Benchmarks y rendimiento

Los resultados publicados en la model card son los siguientes.

| TAT-DQA, busqueda de texto fija | Valor |
|---|---|
| AUC del enrutador por pagina (sin intercepto) | 0,554 [0,495; 0,607] |
| AUC techo del oraculo por pagina | 0,755 |
| Recall@5 con el 50% de paginas indexadas visualmente (fusion por slots): enrutador / aleatorio | 81,1 / 80,7 (p = 0,29) |

| Conjunto de datos | AUC de la cascada | Escalado para conservar el 95% del Recall@5 visual (orden aleatorio) |
|---|---|---|
| TAT-DQA | 0,810 | 32,7% (71,6%) |
| DocVQA | 0,726 | 60% (85%) |
| InfographicVQA | 0,822 | 36% (75%) |
| Biomedical lectures | 0,633 | 60% (85%) |
| ViDoRe V3 pharmaceuticals | 0,543 | 53% (64%) |
| ViDoRe V3 HR | 0,436 | 75% (13%) |
| ViDoRe V3 industrial | 0,431 | 84% (63%) |

En 7 conjuntos de datos y 2 busquedas de texto, el enrutamiento por pagina no supera al aleatorio en ninguno. La maquetacion ayuda mas en DocVQA e InfographicVQA (AUC de 0,65 y 0,74), sobre todo a traves del numero de palabras, pero enrutar con ella sigue empatando con el azar. La cascada por pregunta funciona donde la busqueda visual esta muy por delante de la textual, y queda en el azar en ViDoRe V3 HR e industrial, donde la busqueda de texto esta a solo 2,5 a 4,4 puntos de la visual.

## Requisitos de hardware

- VRAM: practicamente nula; la inferencia es una multiplicacion matriz-vector de 18 dimensiones en CPU.
- GPU: no requiere GPU; funciona en cualquier CPU con Python y numpy.
- GPU de consumo: no aplica, cabe en cualquier maquina.
- Despliegue: ejecucion directa con `python score.py` o importando `load`, `score` y `decide` desde el propio repositorio; no hay soporte para vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; por la naturaleza del calculo se espera un coste despreciable frente a la extraccion de caracteristicas, que si requiere PyMuPDF y tesseract.
- Almacenamiento del modelo: un unico fichero JSON con 25 conjuntos de coeficientes y metadatos.

## Comparativa con modelos similares

No disponible. En la informacion proporcionada no se identifican otros enrutadores de pagina comparables; el proyecto se compara internamente con el enrutamiento aleatorio y con su propia cascada por pregunta, no con modelos alternativos de terceros.

## Limitaciones y advertencias

- El enrutador por pagina no supera al enrutamiento aleatorio en ningun conjunto evaluado; no debe usarse como mecanismo de ahorro de almacenamiento en produccion sin validacion propia.
- Entrenado sobre un unico conjunto de datos de informes financieros de una sola pagina; la senal de maquetacion es debil tanto en ese dominio como fuera de el.
- Las entradas de imagen carecen de las caracteristicas exclusivas de PDF (fuentes, tablas, reglas, tasa de error de OCR), que se imputan con la media de entrenamiento y degradan la prediccion.
- Los resultados dependen de ColQwen2.5 como recuperador visual; cambiar de recuperador cambia la etiqueta y, por tanto, la validez del modelo.
- Solo soporta ingles y solo clasificacion tabular; no genera texto ni responde preguntas.
- Riesgo de alucinacion no aplica por no ser un modelo generativo, pero la probabilidad devuelta puede estar mal calibrada fuera de la distribucion de entrenamiento.
- Licencia MIT: permite uso comercial y modificacion con atribucion, sin garantias.
- La cascada por pregunta descrita en la model card no forma parte de este repositorio de pesos, sino del repositorio de codigo, y ahorra tiempo de consulta, no almacenamiento: cada pagina sigue necesitando indice visual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mahalas/comp345-doc-router
- Codigo del proyecto: https://github.com/Shanzita/comp345
- Demo en vivo: https://comp345-router-demo.vercel.app/
- Conjunto de datos de evaluacion: https://huggingface.co/datasets/vidore/tatdqa_test
