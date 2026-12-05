# Dremix10/comp345-doc-router

## Resumen

COMP 345 document router es un clasificador tabular ligero, no un modelo generativo. Lo firman Demetris Chrysostomou y Shanzita Siddiqua como proyecto de fin de asignatura (COMP 345) y se publica bajo licencia MIT. Su funcion es decidir, pagina a pagina, si un documento necesita indexacion visual tipo ColPali (embeddings de imagen de pagina, como ColQwen2.5) o si basta con busqueda textual. El problema que aborda es real: la busqueda por imagen de pagina recupera mejor en documentos con muchas tablas, pero cuesta entre 12 y 17 veces mas almacenamiento por pagina que la busqueda de texto.

El modelo es una regresion logistica L2 que consume 18 caracteristicas de maquetacion de la pagina (numero de palabras, proporcion de tokens numericos, bloques de texto, columnas, fuentes, area de tabla e imagen, tasa de error de OCR, densidad de bordes, entre otras) y devuelve una probabilidad de que la pagina requiera indice visual. Se distribuye como `router.json`, que contiene 25 modelos logisticos (5 semillas x 5 folds agrupados), cada uno con su escalador ajustado sobre sus propias paginas de entrenamiento, ademas de las definiciones de caracteristicas, el umbral de decision y los resultados de validacion cruzada. El scorer `score.py` solo depende de numpy.

Es relevante ahora porque cuantifica con honestidad un resultado negativo: el enrutador por pagina no supera al enrutamiento aleatorio (AUC 0.554 frente a un techo oracle de 0.755). El valor practico esta en la cascada por pregunta que se describe en el repositorio de codigo, no en el modelo publicado. Contexto, parametros y cuantizacion no aplican en el sentido habitual: no es un transformer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica L2 sobre 18 caracteristicas de maquetacion (ensemble de 25 modelos: 5 semillas x 5 folds agrupados) |
| Parametros totales | no disponible (25 modelos lineales de 18 caracteristicas; el fichero `router.json` incluye coeficientes, escaladores y metadatos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de 18 caracteristicas por pagina) |
| Tipos de cuantizacion | no aplica (coeficientes en coma flotante dentro de JSON) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | JSON (`router.json`); scorer en Python con numpy (`score.py`) |

## Arquitectura y entrenamiento

No hay red neuronal ni transformer. El modelo es un clasificador lineal (regresion logistica con regularizacion L2) que opera sobre un vector de 18 caracteristicas extraidas de la maquetacion de cada pagina: numero de palabras, proporcion de tokens numericos, area ocupada por tablas, area ocupada por imagenes, numero de bloques de texto, columnas, fuentes, tasa de error de OCR, densidad de bordes y otras. La extraccion completa de caracteristicas desde un PDF o imagen se realiza con `predict.py` del repositorio de codigo, que requiere PyMuPDF, numpy, rapidfuzz, Pillow y tesseract.

El entrenamiento usa el conjunto de test TAT-DQA en su copia ViDoRe: 271 PDFs de una sola pagina de informes financieros, 1.663 preguntas, procedentes de 126 informes anuales. La etiqueta es positiva si la pagina contiene al menos una pregunta que ColQwen2.5 recupera en su top 5 y que la busqueda textual hibrida (RRF de BM25 y bge-m3) falla. Los folds se agrupan por informe de origen para evitar fuga de informacion, y el hiperparametro lambda se elige mediante validacion cruzada agrupada de 5 folds solo sobre las paginas de entrenamiento. No hay RLHF, DPO ni ajuste por preferencias: es aprendizaje supervisado clasico sobre caracteristicas tabulares.

## Capacidades

- Clasificacion binaria por pagina: predice la probabilidad de que una pagina necesite indice visual (busqueda por imagen) frente a busqueda textual.
- Puntuacion con caracteristicas parciales: las caracteristicas ausentes se imputan con la media de entrenamiento, lo que permite usar el modelo con entradas incompletas.
- Decision con presupuesto: la funcion `decide` aplica un umbral configurable (`budget`) para controlar la fraccion de paginas enviadas a indice visual.
- Extraccion de caracteristicas desde PDF o imagen mediante `predict.py` (con dependencias externas: PyMuPDF, rapidfuzz, Pillow, tesseract).
- Inferencia solo con numpy, sin GPU ni frameworks de deep learning.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision directa, tool calling ni agentes.
- Multilingue: solo ingles (`en`).

## Casos de uso

- Filtrado previo en pipelines de recuperacion documental: dado un corpus de informes financieros, usar la probabilidad del router para decidir que paginas se indexan con embeddings visuales y cuales solo con texto, reduciendo el coste de almacenamiento del indice visual (que es 12 a 17 veces mayor por pagina).
- Analisis de coste-beneficio de infraestructura de busqueda: estimar, sobre una muestra de paginas, que fraccion requeriria indice visual y dimensionar en consecuencia el almacenamiento y la GPU de indexacion.
- Investigacion sobre enrutamiento de recuperacion: el repositorio sirve como linea base reproducible (25 modelos, folds agrupados, resultados de validacion) para comparar heuristicas de enrutamiento por maquetacion.
- Prototipado rapido en entornos sin GPU: al depender solo de numpy, el scorer se ejecuta en cualquier maquina y permite validar una idea de enrutamiento antes de invertir en modelos mayores.
- Clasificacion de paginas en flujos de digitalizacion: etiquetar paginas de informes anuales segun su densidad de tablas y numeros para priorizar revision manual o procesamiento OCR especializado.
- Docencia y experimentacion: ejemplo completo y documentado de extraccion de caracteristicas, validacion agrupada y evaluacion honesta de un resultado negativo, reutilizable en cursos de recuperacion de informacion.
- Nota: para el caso de uso real de produccion (decidir por pregunta si escalar a busqueda visual) debe usarse la cascada por pregunta del repositorio de codigo (`experiments/cascade.py`), no este router por pagina.

## Benchmarks y rendimiento

Resultados publicados en la model card para TAT-DQA con busqueda textual fija:

| Metrica | Valor |
|---|---|
| AUC del router por pagina (intercepto eliminado) | 0.554 [0.495, 0.607] |
| AUC techo oracle por pagina | 0.755 |
| Recall@5 con el 50% de paginas indexadas visualmente (slot merge): router / aleatorio | 81.1 / 80.7 (p = 0.29) |

El autor indica que, en 7 conjuntos de datos y 2 busquedas textuales, el enrutamiento por pagina no supera al aleatorio en ninguno. La maquetacion ayuda mas en DocVQA y InfographicVQA (AUC 0.65 y 0.74, principalmente por el numero de palabras), pero enrutar con ella sigue empatando con el azar. La cascada por pregunta descrita en el repositorio de codigo obtiene:

| Conjunto de datos | AUC de la cascada | Escalado para conservar el 95% del Recall@5 visual (orden aleatorio) |
|---|---|---|
| TAT-DQA | 0.810 | 32.7% (71.6%) |
| DocVQA | 0.726 | 60% (85%) |
| InfographicVQA | 0.822 | 36% (75%) |
| Biomedical lectures | 0.633 | 60% (85%) |
| ViDoRe V3 pharmaceuticals | 0.543 | 53% (64%) |
| ViDoRe V3 HR | 0.436 | 75% (13%) |
| ViDoRe V3 industrial | 0.431 | 84% (63%) |

En ViDoRe V3 HR e industrial la cascada esta al nivel del azar porque la busqueda textual ya esta a 2.5-4.4 puntos de la visual. La cascada ahorra tiempo de consulta, no almacenamiento: cada pagina sigue necesitando indice visual.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia es numpy puro sobre 18 caracteristicas y coeficientes lineales.
- GPU recomendadas: ninguna. Cualquier CPU es suficiente para puntuar paginas.
- GPU de consumo: no aplica al router. La extraccion de caracteristicas con `predict.py` necesita tesseract y PyMuPDF en CPU; el coste real esta en el modelo visual de referencia (ColQwen2.5), que si requiere GPU.
- Despliegue: ejecucion directa con Python y numpy (`python score.py`); no hay integracion con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo generativo.
- Latencia y throughput: no disponible en la informacion proporcionada; por la naturaleza del modelo (producto escalar de 18 dimensiones por pagina) el coste por pagina es despreciable frente a la extraccion de caracteristicas.

## Comparativa con modelos similares

No se han identificado en la informacion disponible modelos comparables de la misma categoria (enrutadores de recuperacion documental por maquetacion). La alternativa funcional que el propio autor evalua es el enrutamiento aleatorio, que empata con este router (Recall@5 de 80.7 frente a 81.1, p = 0.29). El modelo visual de referencia del estudio es ColQwen2.5, que no es comparable en tamano ni tarea: resuelve la recuperacion visual, no la decision de enrutamiento.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| COMP 345 document router | 25 modelos lineales de 18 caracteristicas | no aplica | AUC 0.554 en TAT-DQA | MIT | Hugging Face |
| Enrutamiento aleatorio (linea base) | no aplica | no aplica | Recall@5 80.7 al 50% indexado | no aplica | no aplica |
| ColQwen2.5 (referencia visual) | no disponible | no disponible | no disponible en la informacion | no disponible | no disponible |

## Limitaciones y advertencias

- El enrutador por pagina no supera al aleatorio: el autor lo declara explicitamente y los datos lo respaldan (AUC 0.554, p = 0.29 frente a random).
- Entrenado en un unico conjunto de datos de informes financieros de una sola pagina; la senal por pagina es debil tanto ahi como en otros dominios.
- Las entradas de imagen carecen de las caracteristicas exclusivas de PDF (fuentes, tablas, reglas, error de OCR); esas caracteristicas se imputan con la media de entrenamiento, degradando la prediccion.
- Los resultados usan ColQwen2.5 como busqueda visual; cambiar de retriever cambia la etiqueta y, por tanto, la validez del modelo.
- Solo soporta ingles.
- Riesgo de alucinacion no aplica (no genera texto), pero la probabilidad de salida no debe interpretarse como una garantia de recuperacion correcta.
- Licencia MIT: permite uso comercial, pero el modelo es un prototipo academico sin validacion en produccion.
- La cascada por pregunta, que es la parte con resultados utiles, vive en el repositorio de codigo y no se distribuye como artefacto en Hugging Face.
- El identificador temporal del repositorio (creado en 2026) y el caracter academico del proyecto aconsejan tratarlo como material de referencia, no como componente estable.

## Enlaces

- Hugging Face: https://huggingface.co/Dremix10/comp345-doc-router
- Codigo: https://github.com/Shanzita/comp345
- Demo: https://comp345-router-demo.vercel.app/
- Conjunto de datos: https://huggingface.co/datasets/vidore/tatdqa_test
