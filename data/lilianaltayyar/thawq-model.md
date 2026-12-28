# lilianaltayyar/thawq-model

## Resumen

Thawq es un clasificador binario de sentimiento para resenas de restaurantes en arabe, desarrollado por la usuaria de Hugging Face lilianaltayyar. El modelo recibe una resena en arabe y la clasifica como satisfactoria (etiqueta 1) o insatisfactoria (etiqueta 0). Se publica como artefacto de scikit-learn con un pipeline muy ligero: limpieza de texto, tratamiento de la negacion en dialecto arabe, vectorizacion TF-IDF de hasta 8000 terminos y bigramas, y una red neuronal de una sola capa oculta con 32 neuronas.

El modelo es relevante por su enfoque de eficiencia: con un fichero de pesos de 2,4 MB obtiene una precision de 0,897 en un conjunto de test de 7049 resenas, muy cerca del 0,900 de un `bert-mini-arabic` de 11,8 MB entrenado sobre los mismos datos. Su dominio esta acotado a resenas de restaurantes y de reparto de comida (fuentes Talabat y RES), lo que lo hace util como pieza de bajo coste en pipelines de analisis de opinion en arabe.

No es un modelo generativo ni un transformer preentrenado: es un clasificador supervisado entrenado desde cero sobre datos tabulares de texto, distribuido mediante ficheros `model.json` y `predict.py` en lugar de pesos en formato estandar de la libreria de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal feed-forward (MLP) de una capa oculta con 32 neuronas sobre representacion TF-IDF (hasta 8000 palabras y bigramas) |
| Parametros totales | No disponible (no se publica el numero; el fichero de pesos ocupa 2,4 MB) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo autoregresivo; la entrada es el texto completo de la resena tokenizado con TF-IDF) |
| Tipos de cuantizacion | No disponible (no aplica: el modelo es un clasificador de tamano muy reducido) |
| Idiomas soportados | Arabe (`ar`) |
| Licencia | No disponible |
| Formato de pesos | `model.json` (vocabulario y pesos de la red), acompanado de `predict.py` y del cuaderno `Thawq.ipynb` |

## Arquitectura y entrenamiento

El pipeline consta de cuatro etapas: limpieza del texto, normalizacion de la negacion en dialecto arabe (por ejemplo, convertir «مو حلو» en «لا_حلو»), vectorizacion TF-IDF con un maximo de 8000 palabras y bigramas, y una red neuronal de una sola capa oculta de 32 neuronas que produce la clasificacion binaria. Se entrenaron los datos con 320 frases cortas de negacion generadas por codigo que se anadieron exclusivamente al conjunto de entrenamiento, sin aparecer en test.

Los datos proceden de dos fuentes: el conjunto Talabat (Dheya Mustafa, 2025, licencia CC BY 4.0) y `RES.csv` (ElSahar y El-Beltagy, 2015), este ultimo usado solo en entrenamiento y no redistribuido por tener licencia indefinida. El autor indica que el modelo simple se entreno con un split 80/10/10 y que se comparo contra `bert-mini-arabic` entrenado en Kaggle con GPU T4. Se eligio el modelo simple por su menor tamano (2,4 MB frente a 11,8 MB) y por mantener un rendimiento cercano en resenas de restaurantes.

## Capacidades

- Clasificacion binaria de sentimiento (satisfactorio / insatisfactorio) sobre resenas en arabe.
- Especializacion en dominio de restaurantes y reparto de comida (Talabat y RES).
- Manejo de expresiones de negacion tipicas del arabe mediante normalizacion textual previa.
- Inferencia sobre texto completo sin requisito de longitud fija.
- Ejecucion en CPU con dependencias minimas (numpy y scikit-learn).
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling ni agentes.
- Idioma unico: arabe. No hay soporte multilingue.

## Casos de uso

- Moderacion y triaje de resenas en plataformas de reparto: el modelo clasifica automaticamente cada resena como positiva o negativa para priorizar la atencion de las negativas antes de que un humano las revise, con un coste de inferencia minimo y sin GPU.
- Panel de opinion por restaurante: agregando las predicciones diarias sobre las resenas nuevas se obtiene una tasa de satisfaccion por local; el tamano de 2,4 MB permite ejecutarlo en el mismo servicio backend que atiende la aplicacion movil.
- Enrutado a soporte al cliente: las resenas clasificadas como insatisfactorias se envian automaticamente al equipo de calidad o al restaurante afectado, reduciendo el tiempo de deteccion de incidencias recurrentes.
- Analisis de calidad de un catalogo propio: si la empresa dispone de resenas en arabe almacenadas en base de datos, el pipeline `TF-IDF + MLP` se entrena o fine-tunea sobre datos propios con coste reducido en CPU, sin necesidad de infraestructura de GPU.
- Filtrado de opiniones en aplicaciones low-code o serverless: al depender solo de numpy y scikit-learn y ocupar pocos megas, el modelo cabe en funciones serverless con arranques en frio moderados.
- Investigacion comparativa de tecnicas para arabe dialectal: sirve como linea base ligera frente a modelos preentrenados como `bert-mini-arabic` para medir el impacto de normalizar la negacion en dialectos.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre un conjunto de test de 7049 resenas:

| Metrica | Valor |
|---|---|
| Precision (accuracy) | 0,897 |
| Precision en resenas de restaurantes (RES) | 0,884 |
| Precision en resenas de reparto (Talabat) | 0,902 |
| Macro F1 | 0,889 |
| Linea base (predecir siempre la clase mayoritaria) | 0,634 |

Comparativa con `bert-mini-arabic` entrenado en Kaggle (GPU T4) con los mismos datos, evaluada sobre 3525 resenas no vistas en entrenamiento. El modelo simple se reentreno para esta comparativa con un split 80/10/10, por lo que sus cifras difieren ligeramente de la tabla anterior:

| Prueba | Modelo simple | BERT ligero |
|---|---|---|
| Precision general | 0,891 | 0,900 |
| Resenas de restaurantes | 0,879 | 0,872 |
| Resenas de reparto | 0,897 | 0,912 |
| Resenas con negacion | 0,878 | 0,867 |
| Tamano del fichero | 2,4 MB | 11,8 MB |

## Requisitos de hardware

- Inferencia en CPU: el modelo (2,4 MB) y el vectorizador TF-IDF caben en memoria RAM sin requisitos significativos; no se necesita GPU.
- GPU: no aplica ni se recomienda GPU para la inferencia; los GPU T4 (Kaggle) se usaron solo para entrenar el modelo BERT comparativo.
- Compatibilidad con GPU de consumo: irrelevante, dado que la inferencia se ejecuta en CPU.
- Despliegue: la libreria es scikit-learn; el autor publica `model.json` y `predict.py` como codigo de ejemplo. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. Se puede esperar latencia de milisegundos por prediccion dada la simplicidad del clasificador, pero no es un dato publicado.
- Existe una interfaz web de demostracion en Hugging Face Spaces.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|
| Thawq (este modelo) | 2,4 MB (MLP sobre TF-IDF) | No aplica (texto completo) | 0,897 accuracy en 7049 resenas | No disponible |
| `bert-mini-arabic` (comparativo del autor) | 11,8 MB | No disponible en la informacion | 0,900 accuracy en 3525 resenas | No disponible |
| Otros modelos de analisis de sentimiento en arabe | No disponible | No disponible | No disponible | No disponible |

La comparativa con `bert-mini-arabic` es la unica disponible en la informacion proporcionada. El autor destaca que Thawq mantiene un rendimiento competitivo con una huella cinco veces menor.

## Limitaciones y advertencias

- Puede fallar ante ironia, resenas mixtas (opiniones positivas y negativas en el mismo texto), y negaciones con palabras poco representadas en los datos de entrenamiento, como «المشاوي مو طرية».
- Menor rendimiento en dialectos arabes poco representados en el conjunto de entrenamiento.
- El modelo esta especializado en resenas de restaurantes y reparto de comida; su comportamiento fuera de ese dominio no esta documentado ni validado.
- Licencia no disponible en la informacion publicada: no se puede asumir uso comercial permitido sin contactar con el autor.
- Los datos de entrenamiento incluyen `RES.csv`, cuya licencia no esta definida y no se ha redistribuido; cualquier reentrenamiento debe tener en cuenta este hecho.
- Riesgo de alucinacion no aplica como tal, pero si hay riesgo de clasificacion erronea en resenas ambiguas o muy cortas.
- Solo soporta arabe; no hay cobertura multilingue.
- No se proporciona informacion sobre sesgos sociales, demograficos o de dialecto mas alla de la mencion a dialectos escasamente representados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lilianaltayyar/thawq-model
- Demo en Spaces: https://huggingface.co/spaces/lilianaltayyar/thawq
- Dataset de resenas: https://huggingface.co/datasets/lilianaltayyar/thawq-reviews
- Dataset Talabat (Mendeley, CC BY 4.0): https://data.mendeley.com/datasets/gpg5s6g8s7/2
- Dataset RES (repositorio de recursos de analisis de sentimiento en arabe): https://github.com/hadyelsahar/large-arabic-sentiment-analysis-resouces
