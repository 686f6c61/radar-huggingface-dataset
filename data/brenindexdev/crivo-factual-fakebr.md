# brenindexdev/crivo-factual-fakebr

## Resumen

Crivo Factual es una familia de tres clasificadores binarios que estiman la probabilidad de que un texto en portugues brasileno sea falso. No es un modelo neuronal ni un LLM: se trata de un pipeline clasico de scikit-learn que combina vectorizacion TF-IDF a nivel de palabra y de caracter con una regresion logistica, empaquetado con joblib. Lo desarrolla el autor independiente brenindexdev dentro del proyecto Crivo Factual, cuyo objetivo es priorizar una cola de verificacion periodistica, no emitir veredictos automaticos.

El repositorio incluye tres variantes con propositos diferenciados: v1, especializada en articulos periodisticos largos entrenada sobre Fake.Br Corpus (7.200 items, 3.600 falsos y 3.600 verdaderos emparejados); v2, generalista entrenada sobre FakenewsBR (36.594 items que incluyen noticias, tuits, WhatsApp y COVID-19); y unified, un unico modelo que cubre cualquier longitud y que segun el autor es el mejor artefacto individual del proyecto, con F1 de 0,9646 en articulos y 0,7924 en texto mixto.

El interes actual del modelo es doble: por un lado, ofrece una linea base lineal muy barata computacionalmente y con metricas publicadas y reproducibles; por otro, el autor publica tambien pesos de BERTimbau entrenados con los mismos splits, lo que permite comparar directamente el techo de un transformer frente a un clasificador TF-IDF. El repositorio ocupa 0,4 GB e incluye tanto los artefactos joblib como los pesos del modelo neuronal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TF-IDF (unigramas + bigramas, sublinear, 50k features, stopwords en portugues) + TF-IDF de n-gramas de caracter (3-5, 30k) + regresion logistica (C=4.0 en unified, C=1.0 en v1 y v2) |
| Parametros totales | No disponible (modelo lineal; el numero de coeficientes depende del vocabulario y las features, no se publica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; v1 solo puntua textos de 500 caracteres o mas, v2 y unified aceptan cualquier longitud |
| Tipos de cuantizacion | No disponible (los artefactos joblib no se cuantizan; el modelo BERTimbau incluido podria cuantizarse pero no se documenta) |
| Idiomas soportados | Portugues brasileno (la model card declara `language: en` pero el contenido y los tags indican portugues) |
| Licencia | MIT |
| Formato de pesos | joblib (pipeline completo: vectorizador + modelo); safetensors para los pesos de BERTimbau incluidos en `bertimbau/` |

## Arquitectura y entrenamiento

Cada variante es un `Pipeline` de scikit-learn que concatena dos extractores de features: TF-IDF de palabras (unigramas y bigramas, term frequency sublinear, 50.000 features, stopwords en portugues) y TF-IDF de n-gramas de caracter de longitud 3 a 5 (30.000 features). Sobre esa representacion se entrena una regresion logistica con C=4.0 en el modelo unified y C=1.0 en v1 y v2. El artefacto guardado con joblib contiene el pipeline completo, de modo que la inferencia se reduce a cargar el fichero y llamar a `predict_proba`.

Los datos de entrenamiento proceden de dos corpus publicos. Fake.Br Corpus (Monteiro et al., 2018) aporta 7.200 noticias en pares alineados sobre el mismo hecho (3.600 falsas y 3.600 verdaderas), con cobertura temporal 2016-2018. FakenewsBR (Silva et al., 2026) aporta 36.594 items canonicos que incluyen noticias, tuits, mensajes de WhatsApp y contenido sobre COVID-19, con datos hasta 2022. El modelo unified se entrena sobre la union (35.035 items tras el proceso de deduplicacion descrito). El autor indica que los conjuntos de test de v1 se excluyeron del entrenamiento de v2 mediante fingerprint, y que todos los modelos comparten splits con semilla 42, lo que hace comparables las metricas. No se documenta uso de RLHF, DPO ni ningun proceso de ajuste fino adicional; tampoco se aplica calibracion isotonica en el artefacto publicado, pese a que el autor reconoce que mejoraria el Brier score a costa de desplazar el punto de operacion hacia "falso".

## Capacidades

- Clasificacion binaria de veracidad (falso / verdadero) sobre texto en portugues brasileno, devolviendo una probabilidad mediante `predict_proba`.
- Tres modos de uso: v1 para articulos largos (500 caracteres o mas), v2 para texto corto y fuentes diversas (tuits, WhatsApp, COVID), y unified para cualquier longitud con un solo artefacto.
- Patron router documentado: enrutar por longitud del texto a v1 o v2 segun el umbral de 500 caracteres.
- Deteccion basada en estilo ademas de contenido: el modelo aprende marcadores estilisticos del sensacionalismo y el clickbait, lo que le permite separar texto corto aunque con sesgo de falsos positivos.
- Pesos de BERTimbau publicados en el mismo repositorio (`bertimbau/`: configuracion, pesos, tokenizer y metricas), utiles como alternativa neuronal y como referencia comparativa.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, vision ni audio: es un clasificador de texto puro.

## Casos de uso

- Triage en una cola de verificacion periodistica: el score se usa unicamente para ordenar que noticias revisar primero, y el veredicto final lo deciden reglas deterministas sobre fuentes primarias (Camara, Senado, Diario Oficial). Es el caso de uso disenado por el propio proyecto Crivo Factual.
- Moderacion de comentarios y publicaciones en plataformas brasilenas: v2 permite puntuar textos cortos (tuits, respuestas) y derivar a revision humana los que superen un umbral, con la advertencia de que la tasa de falsos positivos varia mucho por fuente.
- Filtrado previo en agregadores de noticias: v1 ofrece F1 de 0,9708 sobre articulos completos, por lo que es adecuado para marcar articulos candidatos a revision antes de publicacion o sindicacion.
- Analisis de campanas de desinformacion en WhatsApp: v2 cubre ese tipo de mensajes, aunque con un 22% de falsos positivos medidos, de modo que solo sirve como senal debil y nunca como decision automatica.
- Investigacion academica y lineas base: el pipeline TF-IDF + regresion logistica con splits publicos y semilla 42 sirve como baseline reproducible frente a modelos neuronales como BERTimbau, con el que el autor compara directamente.
- Prototipado rapido y entornos con pocos recursos: al ser un modelo lineal guardado en joblib, se ejecuta en CPU sin GPU y con latencia muy baja, lo que permite desplegarlo en funciones serverless o en un portatil para validar una idea antes de invertir en un transformer.
- Seguimiento de temas sanitarios: la variante v2 incluye contenido de COVID-19 en su entrenamiento, lo que la hace aplicable a la deteccion de bulos sanitarios en portugues, siempre con revision humana.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card. Las columnas "articles" se evaluan sobre 1.440 items del test de v1 y "mixed" sobre 7.319 items del test mixto.

| Metrica | v1 (articles) | v2 (mixed) | v2 sobre articulos de v1 | unified (articles) | unified (mixed) | BERTimbau (articles) | BERTimbau (mixed) |
|---|---|---|---|---|---|---|---|
| Accuracy | 0,9708 | 0,8086 | 0,8854 | 0,9646 | 0,8386 | 0,9854 | 0,8561 |
| F1-macro | 0,9708 | 0,7676 | 0,8841 | 0,9646 | 0,7924 | 0,9854 | 0,8243 |
| ROC-AUC | 0,9960 | 0,8575 | 0,9888 | no disponible | no disponible | no disponible | no disponible |
| Brier | 0,0418 | 0,1444 | 0,0926 | no disponible | no disponible | no disponible | no disponible |

El autor senala que BERTimbau es el mejor modelo en ambos tests, pero que en el conjunto mixto se queda por debajo de 0,95 de F1, y atribuye el limite a los datos y no al modelo. La comparacion v2 frente a v1 sobre articulos es limpia porque los 1.440 items del test de v1 se excluyeron del entrenamiento de v2 por fingerprint.

## Requisitos de hardware

- Inferencia en CPU: el pipeline TF-IDF + regresion logistica se ejecuta sin GPU; el repositorio completo ocupa 0,4 GB, de los cuales la mayor parte corresponde a los pesos de BERTimbau.
- VRAM estimada: no aplica para los modelos lineales; para la variante BERTimbau incluida, no se publican requisitos de VRAM.
- GPU recomendadas: no disponibles para los modelos lineales (no las necesitan); el autor entreno BERTimbau en una GPU T4 de Kaggle.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU: los artefactos joblib se cargan en memoria principal y la inferencia es de milisegundos por texto.
- Opciones de despliegue: carga directa con `joblib.load` en Python, exposicion mediante FastAPI o Flask, o integracion en un pipeline de scikit-learn. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no se publican cifras medidas; por la naturaleza del modelo (dos vectorizadores dispersos y una regresion logistica) el coste por inferencia es muy bajo en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | F1 articulos | F1 mixto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Crivo Factual unified | TF-IDF + regresion logistica | No disponible | No aplica (cualquier longitud) | 0,9646 | 0,7924 | MIT | Hugging Face |
| Crivo Factual v1 | TF-IDF + regresion logistica | No disponible | Minimo 500 caracteres | 0,9708 | no aplica | MIT | Hugging Face |
| Crivo Factual v2 | TF-IDF + regresion logistica | No disponible | No aplica | 0,8841 (sobre test de v1) | 0,7676 | MIT | Hugging Face |
| BERTimbau (incluido en el repo) | Transformer encoder | No disponible en la informacion | No disponible | 0,9854 | 0,8243 | MIT (segun el repositorio) | Hugging Face, carpeta `bertimbau/` |

La comparativa se limita a las variantes del propio proyecto y al BERTimbau entrenado por el autor, porque no se proporcionan datos de otros modelos de deteccion de fake news en portugues.

## Limitaciones y advertencias

- v2 no sustituye a v1: sobre articulos completos v1 sigue siendo mejor (F1 0,9708 frente a 0,8841). v2 solo aporta cobertura en texto corto y fuentes diversas.
- BERTimbau es el mejor modelo en ambos tests, pero en el conjunto mixto se queda en F1 0,8243, por debajo de 0,95; el autor atribuye el techo a los datos.
- Falsos positivos dependientes de la fuente en v2: 5% en noticias politicas, 9% en articulos de Fake.Br, 22% en WhatsApp, 36% en COVID, 53% en tuits de MuMiN y 58% en noticias verdaderas de Kaggle. El score debe leerse como senal debil, no como probabilidad calibrada.
- Texto corto en v2: el texto verdadero corto puntua 0,46 de media y el falso 0,72, de modo que una frase verdadera ordinaria puede llegar a 0,80. El umbral de 500 caracteres de v1 sigue siendo necesario para articulos.
- Calibracion no incluida: la calibracion isotonica mejora el Brier pero desplaza el punto de operacion hacia "falso" (los falsos positivos pasan de 590 a 1.011 en el test mixto), por lo que el artefacto publicado es el modelo sin calibrar.
- Es una senal de triage, no un veredicto: en el proyecto Crivo Factual el score solo prioriza la cola de verificacion y ningun numero del modelo declara una noticia como falsa.
- Sesgo de corpus: las noticias falsas tienen marcadores estilisticos fuertes (sensacionalismo, clickbait) y el modelo aprende estilo tanto como contenido. Fake.Br cubre 2016-2018 y FakenewsBR llega hasta 2022, por lo que el rendimiento puede degradarse con textos posteriores o con estilos no representados.
- Ambito linguistico limitado al portugues brasileno; la model card declara `language: en`, lo que es una inconsistencia a tener en cuenta al integrar el modelo.
- Uso comercial permitido por la licencia MIT, sin restricciones adicionales documentadas, pero sin garantias de exactitud.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brenindexdev/crivo-factual-fakebr
- Fake.Br Corpus (GitHub): https://github.com/roneysco/Fake.br-Corpus
- FakenewsBR (GitHub): https://github.com/AKCIT-FN/fakenews-data
- Referencia del corpus Fake.Br: Monteiro R.A., Santos R.L.S., Pardo T.A.S., de Almeida T.A., Ruiz E.E.S., Vale O.A. (2018), *Contributions to the Study of Fake News in Portuguese: New Corpus and Automatic Detection Results*, PROPOR 2018, LNCS vol. 11122, Springer.
- Referencia del corpus FakenewsBR: Silva et al. (2026), *FakenewsBR: A Unified Corpus for Fake News Detection in Portuguese*, DSW 2026.
