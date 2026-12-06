# Bindu1111/what-makes-title-interesting-model

## Resumen

El modelo "what-makes-title-interesting-model" es un clasificador de texto basado en TF-IDF y regresión Ridge, desarrollado por el usuario Bindu1111 en el contexto de un proyecto academico del curso ARI 510. Su objetivo es predecir la puntuacion de interes que un titulo de contenido genera en los lectores, en una escala de 1 a 6, a partir unicamente del texto del titulo y de la plataforma de origen (YouTube, Reddit, articulo o podcast).

No se trata de un modelo de lenguaje neuronal ni de un transformer: es un pipeline clasico de scikit-learn que combina un vectorizador TF-IDF con n-gramas de 1 y 2, seguido de una regresion Ridge con alpha 1.0. El modelo se entrena con solo 120 titulos puntuados por un unico anotador y se evalua sobre 30 titulos de test con la media de seis anotadores.

Su relevancia es limitada pero ilustrativa: sirve como baseline reproducible, ligero y ejecutable en CPU en milisegundos para estudiar senales de engagement en titulos. El autor lo presenta explicitamente como una herramienta exploratoria, no apta para decisiones editoriales en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TF-IDF (n-gramas 1-2) + regresion Ridge (alpha 1.0) |
| Parametros totales | no disponible (modelo lineal; el numero de coeficientes depende del vocabulario TF-IDF) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de titulo unico) |
| Tipos de cuantizacion | no disponible (no aplica; modelo scikit-learn en joblib) |
| Idiomas soportados | ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | joblib (`ridge_domain.joblib`, diccionario con `vec` y `model`) |

## Arquitectura y entrenamiento

El modelo no emplea una arquitectura neuronal. La entrada se construye concatenando el dominio y el titulo (`domain + " " + title`), que se vectoriza con `TfidfVectorizer(ngram_range=(1,2))`. Sobre esa representacion se ajusta una regresion Ridge con alpha 1.0, que predice una puntuacion continua posteriormente recortada al rango 1-6.

El entrenamiento utiliza 120 titulos unicos, cada uno puntuado por un solo anotador, extraidos de `train.csv` del dataset `Bindu1111/what-makes-title-interesting-dataset`. No se menciona uso de RLHF, DPO ni tecnicas de ajuste fino adicionales. La evaluacion se realiza sobre 30 titulos de test compartidos contra `solution.csv`, que contiene la media de seis anotadores. No se documenta el numero de tokens de entrenamiento ni la composicion detallada del dataset mas alla de los cuatro dominios soportados.

## Capacidades

- Prediccion de una puntuacion de interes en escala 1-6 para un titulo de contenido.
- Clasificacion binaria alto/bajo interes mediante un umbral de 3.5.
- Generacion de una puntuacion de confianza asociada a la prediccion.
- Diferenciacion por plataforma entre cuatro dominios: YouTube, Reddit, articulo y podcast.
- Ejecucion en CPU con latencia de milisegundos.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues: solo ingles.
- No dispone de modo de razonamiento (thinking mode), vision ni audio.

## Casos de uso

- Analisis exploratorio de engagement en titulos: un investigador puede pasar lotes de titulos de YouTube o Reddit por el modelo para obtener una puntuacion orientativa de interes y estudiar patrones lexicos asociados.
- Filtrado previo en experimentos academicos: util como baseline rapido y reproducible antes de probar modelos mas costosos, gracias a su ejecucion en CPU en milisegundos.
- Etiquetado auxiliar en anotacion: puede generar una prediccion inicial que los anotadores revisen, aunque la baja fiabilidad de las etiquetas limita su utilidad.
- Docencia y demostracion de pipelines de NLP clasicos: sirve para ilustrar el flujo TF-IDF + Ridge con un ejemplo real y un conjunto de datos pequeno.
- Prototipado de sistemas de recomendacion de titulares: puede integrarse como senal debil en un ranking heuristico de titulos dentro de un prototipo no productivo.
- Comparacion de plataformas: al incluir el dominio como feature, permite comparar como distintos tipos de titulo reciben puntuaciones diferentes en YouTube, Reddit, articulos y podcasts.
- Benchmark de referencia frente a LLM: el autor lo usa como contraste frente a ChatGPT zero-shot (MAE 0.944), lo que lo hace util en estudios comparativos de coste y precision.

## Benchmarks y rendimiento

Evaluacion sobre los 30 titulos de test compartidos contra `solution.csv` (media de seis anotadores):

| Metrica | Valor |
|---|---|
| MAE | 0.693 |
| RMSE | 0.786 |
| Spearman | 0.451 |

Referencias aportadas por el autor: la mejor submission de la competicion obtuvo MAE 0.538 y ChatGPT zero-shot obtuvo MAE 0.944.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo se ejecuta integramente en CPU.
- GPU recomendadas: no aplica.
- Cabe en cualquier GPU consumer o incluso en un equipo sin GPU dedicada.
- Opciones de despliegue: carga directa con `joblib` y `scikit-learn`; no es compatible con vLLM, llama.cpp, Ollama ni TGI por no ser un modelo de pesos neuronales.
- Latencia y throughput: latencia de milisegundos por prediccion segun el autor; no se aportan cifras exactas de throughput.
- Tamano del repositorio: 0.0 GB, lo que confirma su extrema ligereza.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | MAE (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| what-makes-title-interesting-model | TF-IDF + Ridge | no disponible (lineal) | no aplica | 0.693 | CC-BY-4.0 | Hugging Face |
| Mejor submission de la competicion | no disponible | no disponible | no disponible | 0.538 | no disponible | no disponible |
| ChatGPT zero-shot | LLM propietario | no disponible | no disponible | 0.944 | propietaria | API |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Las etiquetas son muy ruidosas: el acuerdo entre anotadores en los 30 titulos compartidos fue muy bajo (alfa de Krippendorff 0.150, acuerdo exacto 22.9%), por lo que un MAE de 0.69 esta cerca del techo de ruido.
- El modelo solo ve el titulo: no utiliza miniaturas, autores ni el contenido real, y carece de comprension semantica profunda.
- El dominio debe ser uno de los cuatro soportados; un dominio desconocido produce salidas poco fiables.
- Rendimiento deficiente en casos dificiles: titulos de trailers, titulos de directos con spam y posts muy cortos de Reddit.
- No mide calidad del contenido: una puntuacion alta significa "resulta llamativo para lectores similares", no que el contenido sea bueno.
- Solo admite ingles; los titulos en otros idiomas quedan fuera de alcance.
- El autor indica explicitamente que no debe usarse para decisiones editoriales en produccion.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero el modelo no esta pensado para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bindu1111/what-makes-title-interesting-model
- Dataset de entrenamiento: https://huggingface.co/datasets/Bindu1111/what-makes-title-interesting-dataset
