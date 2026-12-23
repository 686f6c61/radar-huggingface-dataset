# moizasghar/sentiment-model

## Resumen

`sentiment-model` es un clasificador binario de sentimiento para resenas de peliculas publicado por el usuario moizasghar en Hugging Face. Se trata de un modelo clasico de procesamiento de lenguaje natural basado en TF-IDF combinado con regresion logistica, serializado con joblib, que predice si una resena es positiva o negativa. No es un modelo generativo ni una red neuronal profunda: es un pipeline de machine learning tradicional entrenado desde cero sobre un dataset propio.

El modelo se entrena sobre el dataset `moizasghar/rotten-tomatoes-course` en su version v4, con 8530 resenas. El autor reporta una precision de validacion de 0,7505 y una precision de test de 0,7824, con un hiperparametro de regularizacion C igual a 5,0. El repositorio ocupa 0,0 GB, lo que confirma que los artefactos son ligeros y aptos para despliegue en CPU.

Su relevancia es limitada y de caracter educativo o de prototipado: sirve como ejemplo de pipeline clasico de sentimiento, no como alternativa a modelos transformer. La ficha se redacta con la informacion disponible, que es escasa, y se marcan explicitamente los datos ausentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TF-IDF + regresion logistica (pipeline clasico de scikit-learn, serializado con joblib) |
| Parametros totales | no disponible (modelo lineal; el numero de coeficientes depende del vocabulario TF-IDF, no reportado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto; la representacion es bolsa de palabras TF-IDF) |
| Tipos de cuantizacion | no disponible (no aplica a modelos lineales joblib) |
| Idiomas soportados | no disponibles (el dataset de entrenamiento es en ingles, pero no se declara oficialmente) |
| Licencia | no disponible |
| Formato de pesos | joblib |

## Arquitectura y entrenamiento

El modelo sigue un pipeline clasico de dos etapas: vectorizacion TF-IDF del texto de entrada y clasificacion mediante regresion logistica. El hiperparametro de regularizacion inversa C es 5,0. No hay informacion sobre el tamano del vocabulario, el uso de n-gramas, el preprocesado aplicado (minuskulas, eliminacion de stopwords, stemming) ni la estrategia de division train/validation/test.

El entrenamiento se realizo sobre el dataset `moizasghar/rotten-tomatoes-course` en su version v4, compuesto por 8530 resenas de peliculas. El autor reporta precision de validacion de 0,7505 y precision de test de 0,7824. No se documenta el uso de tecnicas de aumento de datos, balanceo de clases, calibracion ni validacion cruzada. Tampoco se indica si el pipeline incluye un umbral de decision ajustado o si se usa el 0,5 por defecto.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) sobre texto de resenas de peliculas en ingles.
- Entrada de texto libre; salida de etiqueta de clase (y presumiblemente probabilidad, aunque no se documenta el formato exacto de salida).
- No soporta generacion de texto.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni uso como agente.
- No tiene capacidades multilingues declaradas.
- No dispone de modo de razonamiento (thinking), vision ni audio.
- No se documenta soporte de lotes (batching) ni API de inferencia estandar.

## Casos de uso

- Clasificacion de resenas de peliculas en un prototipo educativo: el modelo puede etiquetar resenas como positivas o negativas con una precision de test de aproximadamente 0,78, suficiente para demostrar un pipeline completo de TF-IDF mas regresion logistica en un curso o tutorial.
- Filtrado rapido de opiniones en un sistema de recomendacion de cine: al ser un modelo ligero en joblib, se puede cargar en memoria en cualquier servidor CPU y aplicar sobre lotes de resenas para separar opiniones positivas de negativas antes de un analisis mas profundo.
- Etiquetado previo de datos para entrenar modelos mayores: el clasificador puede usarse como etiquetador debil sobre un corpus no anotado de resenas, generando pseudoetiquetas que luego se revisan manualmente.
- Monitorizacion de sentimiento en un foro o seccion de comentarios de una web de cine: integrado en un script de procesamiento por lotes, permite agregar el tono de los comentarios nuevos y detectar cambios en la percepcion de un estreno.
- Baseline en experimentos de comparacion: sirve como referencia clasica frente a modelos transformer para medir la mejora que aporta el aprendizaje profundo en la misma tarea y dataset.
- Clasificacion en entornos con recursos muy limitados: al no requerir GPU y ocupar un espacio minimo en disco, es adecuado para dispositivos embebidos o funciones serverless con restricciones de memoria, siempre que el dominio de entrada se mantenga cercano a resenas de peliculas en ingles.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision de validacion | 0,7505 |
| Precision de test | 0,7824 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento son las precisiones de validacion y test reportadas por el autor sobre su propio dataset.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo es un pipeline joblib de scikit-learn que se ejecuta en CPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier GPU consumer y en cualquier CPU moderna; el repositorio ocupa 0,0 GB.
- Opciones de despliegue: carga directa con joblib en Python, integracion en scripts de scikit-learn, o exposicion mediante un microservicio propio (Flask, FastAPI). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; al ser un modelo lineal sobre TF-IDF, la inferencia por muestra es del orden de milisegundos en CPU, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| moizasghar/sentiment-model | TF-IDF + regresion logistica | no disponible | no aplica | no disponible | Hugging Face (joblib) |
| Modelos de analisis de sentimiento basados en transformers (p. ej. DistilBERT fine-tuned) | Transformer encoder | decenas de millones | 512 tokens tipicos | variable segun modelo | Hugging Face |
| VADER (analisis de sentimiento basado en lexico) | Lexico + reglas | no aplica | no aplica | MIT (segun version) | Libreria Python |

La comparativa es orientativa: no se dispone de datos de rendimiento de los modelos alternativos en el mismo dataset, por lo que no se puede establecer una comparacion cuantitativa directa. Frente a un transformer fine-tuned, este modelo es mucho mas ligero y rapido en CPU, pero previsiblemente menos preciso y con menor capacidad de captar negaciones y contexto. Frente a VADER, requiere entrenamiento y datos etiquetados, pero se ajusta al dominio concreto de resenas de peliculas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre un unico dataset de resenas de peliculas, puede heredar los sesgos de ese corpus.
- Riesgo de alucinacion: no aplica en sentido generativo, pero el modelo puede producir clasificaciones erroneas con alta confianza en textos fuera de dominio o con negaciones y sarcasmo.
- Limitaciones de contexto o idioma: no se declara soporte multilingue; el entrenamiento es en ingles y el rendimiento en otros idiomas sera previsiblemente pobre. Al ser TF-IDF, no modela el orden de las palabras ni dependencias de largo alcance.
- Restricciones de licencia para uso comercial: la licencia no esta disponible, por lo que no se puede asumir uso comercial sin consultar al autor.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes, y el modelo no declara pipeline de Hugging Face ni formatos estandar de inferencia; la integracion requiere cargar manualmente el artefacto joblib y conocer el pipeline exacto de preprocesado, que no esta documentado. La precision de test (0,7824) es moderada y puede no ser suficiente para aplicaciones sensibles sin validacion adicional en el dominio objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/moizasghar/sentiment-model
- Dataset de entrenamiento: https://huggingface.co/datasets/moizasghar/rotten-tomatoes-course/tree/v4
