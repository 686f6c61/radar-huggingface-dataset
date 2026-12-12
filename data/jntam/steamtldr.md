# jntam/steamtldr

## Resumen

SteamTLDR sentiment model es un clasificador de sentimiento binario para resenas de videojuegos de Steam en ingles, desarrollado por jntam. No es un modelo de lenguaje neuronal, sino un pipeline clasico de scikit-learn que combina un vectorizador TF-IDF (unigramas y bigramas de palabras) con una regresion logistica. Su funcion es predecir la probabilidad de que una resena sea positiva (pulgar arriba) o negativa (pulgar abajo), y constituye el motor detras del sitio SteamTLDR, que resume que alaba y que critica la comunidad en cada juego.

El interes del modelo reside en su enfoque pragmatico: con unos 80 MB de tamano y un entrenamiento sobre 2.011.364 resenas limpias procedentes de 500 juegos, consigue una precision global del 92,4% en un conjunto de test con juegos completamente no vistos. Supera a un DistilBERT generico de sentimiento (F1 de 0,83 en resenas negativas frente a 0,916), lo que ilustra que para dominios muy especificos un modelo simple bien entrenado puede batir a un transformer de proposito general.

Es relevante ahora como referencia de que la especializacion de dominio y la calidad del etiquetado supervisado debil (los propios votos de los usuarios) pueden compensar la falta de sofisticacion arquitectonica. No obstante, su alcance es estrecho: solo ingles, solo resenas de Steam y sin comprension estructural del lenguaje, por lo que el sarcasmo y la negacion le plantean dificultades conocidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline scikit-learn: TfidfVectorizer (palabras 1-grama y 2-grama, min_df=5) + LogisticRegression (class_weight="balanced", max_iter=1000, random_state=42) |
| Parametros totales | no disponible (modelo lineal; el tamano del vocabulario y los pesos dependen del corpus de entrenamiento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto; procesa una resena como cadena de texto) |
| Tipos de cuantizacion | no disponible (no aplica a modelos lineales de scikit-learn) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | joblib (fichero `sentiment.joblib`) |
| Tamano | Aproximadamente 80 MB (repo de 0,1 GB) |
| Libreria y versiones | scikit-learn 1.9.1, joblib 1.6.0, Python 3.14 |
| Salida | Probabilidad de que la resena sea positiva |

## Arquitectura y entrenamiento

La arquitectura es un pipeline clasico de procesamiento de lenguaje natural: un `TfidfVectorizer` que extrae unigramas y bigramas de palabras con un umbral de frecuencia documental minima de 5, seguido de una `LogisticRegression` con ponderacion de clases balanceada y 1000 iteraciones maximas. El modelo no aprende representaciones densas ni atencion; se limita a contar y ponderar la presencia de terminos y pares de terminos.

Los datos de entrenamiento proceden de la API publica de resenas de Steam para 500 juegos de generos diversos (shooters, RPG, estrategia, simulacion, deportes, carreras, lucha, juegos de cartas, MMO, VR, gacha, free-to-play e indie). Cada juego aporta hasta unas 6000 resenas, seleccionadas entre las mas utiles, las mas recientes y el historial mes a mes, de modo que el modelo ve tanto resenas antiguas como nuevas. Las etiquetas son los propios votos de pulgar arriba o abajo (`voted_up`), sin anotacion manual. Se descartaron resenas con menos de 5 palabras o en las que menos de la mitad de los caracteres fueran letras. El modelo final se entreno con las 2.011.364 resenas limpias resultantes. No se utilizan identidades de usuarios y el fichero solo almacena vocabulario y pesos, no texto de resenas.

## Capacidades

- Clasificacion binaria de sentimiento (positiva o negativa) sobre texto en ingles.
- Salida de probabilidad calibrada mediante `predict_proba`, lo que permite umbralizar la decision segun la aplicacion.
- Procesamiento de resenas individuales o de clausulas cortas extraidas de ellas.
- Extraccion implicita de vocabulario y pesos que pueden inspeccionarse para entender que terminos empujan la prediccion hacia cada clase.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No soporta vision, audio ni modo de razonamiento extendido.
- Cobertura multilingue limitada al ingles; el campo "English" de Steam corresponde al idioma seleccionado por el resenador, por lo que puede aparecer texto de otros idiomas en los datos.

## Casos de uso

- Moderacion y triaje de resenas en plataformas de videojuegos: el modelo puede puntuar rapidamente miles de resenas y priorizar las negativas para revision humana, gracias a su alta recall en negativos (0,944) y a su bajo coste computacional.
- Analisis agregado de recepcion de un juego: integrado en un pipeline que agrupa resenas por juego, permite calcular la proporcion de sentimiento y detectar cambios tras actualizaciones o parches.
- Resumen de quejas y alabanzas: combinado con extraccion de terminos, el modelo sirve para identificar que aspectos concretos empujan las resenas negativas de un titulo, tal como hace el sitio SteamTLDR.
- Filtrado previo en sistemas de recomendacion: como clasificador ligero, puede descartar o etiquetar resenas antes de pasarlas a modelos mas costosos, reduciendo el gasto de inferencia.
- Investigacion y docencia sobre clasificacion de texto: su simplicidad y su pipeline reproducible (repositorio publico) lo hacen util para ensenar TF-IDF y regresion logistica con un caso real y datos abundantes.
- Monitorizacion de lanzamientos: al entrenarse con resenas antiguas y recientes, puede aplicarse a resenas de juegos nuevos para estimar la recepcion inicial con un coste minimo de infraestructura.
- Clasificacion de fragmentos cortos en analisis de opiniones: util para etiquetar clausulas extraidas de resenas largas, siempre que se tenga en cuenta su tendencia a predecir positivo en textos muy breves.

## Benchmarks y rendimiento

Evaluacion sobre juegos completamente no vistos (entrenado con 1.996.847 resenas de 497 juegos; test con 14.517 resenas de Helldivers 2, Cities: Skylines II y Hollow Knight: Silksong):

| Clase | Precision | Recall | F1 |
|---|---|---|---|
| Negativa | 0.889 | 0.944 | 0.916 |
| Positiva | 0.954 | 0.908 | 0.931 |

Precision global: 92,4% (umbral 0,5).

Evolucion segun el numero de juegos en entrenamiento:

| Juegos en entrenamiento | Precision negativa | Recall negativo | F1 negativo | Precision global |
|---|---|---|---|---|
| 20 | 0.88 | 0.87 | 0.88 | 89% |
| 100 | 0.889 | 0.915 | 0.902 | 91,3% |
| 150 | 0.889 | 0.927 | 0.907 | 91,7% |
| 200 | 0.893 | 0.929 | 0.911 | 92,0% |
| 400 | 0.879 | 0.947 | 0.911 | 91,9% |
| 500 | 0.889 | 0.944 | 0.916 | 92,4% |

Comparacion con un modelo DistilBERT de sentimiento generico en una prueba anterior sobre 20 juegos: F1 de 0,83 en resenas negativas (precision 0,76, recall 0,92). El modelo simple lo supero, principalmente porque DistilBERT fue entrenado con resenas de peliculas y malinterpreta la jerga de jugadores. No se probo el ajuste fino de DistilBERT con resenas de Steam.

## Requisitos de hardware

- VRAM: no aplica; es un modelo de CPU que no requiere GPU.
- Memoria RAM: suficiente con unos pocos cientos de MB para cargar el pipeline y el vectorizador.
- GPU recomendadas: ninguna; el modelo se ejecuta en CPU.
- Cabe en cualquier GPU consumer, aunque no la necesita.
- Opciones de despliegue: carga directa con `joblib.load` en Python, exposicion mediante un servicio web (Flask, FastAPI) o integracion en pipelines de procesamiento por lotes.
- Latencia y throughput: no se han publicado mediciones formales; por su naturaleza lineal y su tamano reducido, se espera un throughput alto en CPU para lotes de resenas, muy superior al de un transformer.
- Requisito critico de compatibilidad: cargar con scikit-learn 1.9.1, joblib 1.6.0 y Python 3.14 (o las mismas versiones mayores), ya que los modelos serializados con pickle de scikit-learn pueden romperse entre versiones.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | F1 negativo (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SteamTLDR sentiment model | TF-IDF + regresion logistica | no disponible (lineal) | no aplica | 0,916 | MIT | Hugging Face (joblib) |
| DistilBERT sentiment generico | Transformer destilado | no disponible en la informacion | no disponible en la informacion | 0,83 | no disponible en la informacion | Disponible en Hugging Face |
| DistilBERT ajustado con resenas de Steam | Transformer destilado | no disponible | no disponible | no probado | no disponible | No entrenado por el autor |

## Limitaciones y advertencias

- Sarcasmo y negacion: el modelo lee recuentos de palabras y bigramas, no la estructura de la frase, por lo que expresiones como "not bad at all" o un "love waiting 20 minutes for a match" sarcastico pueden enganarlo.
- Texto corto: tiende a predecir positivo en textos muy breves, y las resenas de 5 a 25 palabras puntuan peor que las largas.
- Etiquetas ruidosas: las etiquetas son pulgares arriba o abajo, que no siempre coinciden con el texto (clics erroneos, bromas, "recomendado pero...").
- Solo ingles: el campo "English" de Steam refleja el idioma seleccionado por el resenador, por lo que pueden aparecer textos de otros idiomas en el entrenamiento y en produccion.
- Dominio restringido: entrenado con resenas de Steam; se espera un rendimiento inferior en otros tipos de texto.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de clasificaciones erroneas confiadas en textos ambiguos.
- Sesgos: no se han documentado sesgos especificos, pero al derivarse de votos de usuarios puede heredar sesgos de la comunidad de Steam.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones de los datos de origen de Steam si se redistribuye el modelo.
- Seguridad al cargar: solo debe cargarse el fichero pickle desde fuentes de confianza; el autor indica que fue producido por el script de entrenamiento del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/jntam/steamtldr
- Sitio web: https://steamtldr.jntam.ca
- Codigo y pipeline de entrenamiento: https://github.com/jntm7/steam-tldr
