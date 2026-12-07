# Fetty0707/imdb-sentiment-nn

## Resumen

IMDb Sentiment Neural Network es un clasificador binario de sentimiento para resenas de peliculas en ingles, publicado por el usuario Fetty0707 en Hugging Face. No es un modelo de lenguaje generativo, sino un pipeline de clasificacion de texto que combina una representacion TF-IDF de unigramas y bigramas con una red neuronal de una sola capa oculta implementada en PyTorch. El modelo esta disenado para ejecutarse en CPU, lo que lo hace adecuado para entornos sin GPU y para tareas de inferencia de baja latencia sobre textos cortos.

El modelo resuelve un problema acotado y bien definido: determinar si una resena cinematografica en ingles tiene polaridad positiva o negativa. Se entreno sobre una version deduplicada del CSV `imdb_balanced_10k.csv`, con una particion estratificada 80/20 (7.986 resenas de entrenamiento y 1.997 de test) y semilla 42. El vocabulario TF-IDF se ajusto exclusivamente sobre el conjunto de entrenamiento para evitar fuga de datos.

Su relevancia es limitada pero concreta: sirve como referencia docente y como linea base ligera para tareas de analisis de sentimiento en dominios de resenas. No compite con modelos transformer de gran tamano ni ofrece generacion de texto, razonamiento o soporte multilingue. El repositorio ocupa 0,0 GB y acumula 63 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal feedforward de una capa oculta sobre caracteristicas TF-IDF (unigramas y bigramas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende de la vectorizacion TF-IDF, no de una ventana de atencion) |
| Tipos de cuantizacion | no disponible (no se publican pesos cuantizados; el modelo se sirve via codigo PyTorch) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio no expone safetensors ni GGUF; la inferencia se realiza con `predict.py` del repositorio fuente) |

## Arquitectura y entrenamiento

La arquitectura es un clasificador clasico de dos etapas. Primero, un vectorizador TF-IDF construye representaciones dispersas a partir de unigramas y bigramas de palabras. Despues, una red neuronal PyTorch con una capa oculta procesa esas caracteristicas y produce una salida softmax de dos clases (positivo/negativo). No hay mecanismo de atencion, ni embeddings contextuales, ni capa recurrente: la informacion de orden se captura unicamente mediante los bigramas del vectorizador.

El entrenamiento utilizo el CSV `imdb_balanced_10k.csv` del curso referenciado, deduplicado y dividido de forma estratificada con semilla 42. El conjunto de entrenamiento final contenia 7.986 resenas y el de test 1.997. El vocabulario TF-IDF se ajusto solo sobre el split de entrenamiento. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un clasificador de este tipo. Tampoco se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset mas alla del CSV citado, ni los hiperparametros de la red (dimension de la capa oculta, funcion de activacion, optimizador, numero de epocas). El autor indica que el SHA-256 de la entrada y la revision fijada del codigo fuente quedan registrados en `config.json`.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) en resenas de peliculas en ingles.
- Representacion de texto mediante TF-IDF con unigramas y bigramas de palabras.
- Inferencia en CPU, sin necesidad de GPU.
- Ejecucion reproducible mediante el script `predict.py` del repositorio fuente y un entrenamiento registrado en GitHub Actions.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No soporta otros idiomas distintos del ingles.
- No dispone de modo thinking, vision, audio ni generacion de texto.

## Casos de uso

- Clasificacion por lotes de resenas de peliculas en ingles: dado un fichero CSV con resenas, el modelo asigna una etiqueta de polaridad a cada una usando `predict.py`, lo que permite procesar volumenes moderados en CPU sin infraestructura GPU.
- Filtrado previo en pipelines de analisis de opinion: usar el clasificador como primera etapa para separar resenas positivas y negativas antes de un analisis mas fino con modelos generativos, reduciendo coste computacional.
- Linea base en experimentos academicos: util como referencia de rendimiento (accuracy 0,8953) frente a la cual comparar modelos transformer o clasificadores mas complejos en tareas de sentimiento sobre IMDb.
- Monitorizacion de resenas en plataformas de contenido: detectar rapidamente la polaridad dominante de resenas recientes de un catalogo y generar alertas cuando la proporcion de negativas supera un umbral.
- Etiquetado asistido para construccion de datasets: preetiquetar resenas de peliculas en ingles y revisar manualmente solo los casos de baja confianza, aunque el autor advierte que las puntuaciones softmax no estan calibradas.
- Demostracion docente de un pipeline NLP completo: ilustra el flujo TF-IDF mas red neuronal, la particion estratificada, el ajuste del vocabulario solo en entrenamiento y la evaluacion con metricas macro, con codigo y ejecucion de entrenamiento publicos.
- Prototipado rapido en entornos con recursos limitados: al ejecutarse en CPU y ocupar 0,0 GB en el repositorio, puede integrarse en contenedores ligeros o en entornos de desarrollo sin acelerador.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor corresponden al conjunto de test retenido (1.997 resenas):

| Metrica | Valor |
|---|---:|
| Accuracy | 0,8953 |
| Macro F1 | 0,8953 |
| Macro precision | 0,8954 |
| Macro recall | 0,8953 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni otros) en la informacion disponible, ni comparaciones con modelos de referencia sobre IMDb completos.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo esta disenado para inferencia en CPU.
- GPU recomendadas: no disponibles ni necesarias; el autor no documenta requisitos de GPU.
- Cabe en cualquier equipo consumer: al ser una red de una capa oculta sobre TF-IDF, el coste de memoria es bajo y no requiere GPU dedicada.
- Opciones de despliegue: el autor indica usar `predict.py` del repositorio fuente; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fetty0707/imdb-sentiment-nn | no disponible | no disponible | Accuracy 0,8953 en test propio (1.997 resenas) | no disponible | Hugging Face, 63 descargas |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparables de otros modelos en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- El autor advierte que la precision puede ser menor ante sarcasmo, opiniones mixtas, otros idiomas y texto fuera del dominio de resenas de peliculas.
- Las puntuaciones softmax no estan calibradas, por lo que no deben interpretarse como probabilidades fiables sin un paso de calibracion.
- El modelo solo soporta ingles; cualquier texto en otro idioma queda fuera de su alcance.
- El vocabulario TF-IDF se ajusto sobre un dataset de 7.986 resenas, lo que limita la cobertura lexica frente a vocabularios construidos sobre corpus mayores.
- No se especifica la licencia, por lo que el uso comercial queda sin autorizacion explicita y requiere contactar con el autor.
- El repositorio no expone pesos en formatos estandar (safetensors, GGUF); la reproducibilidad depende del codigo de `predict.py` y de la revision fijada en `config.json`.
- No se documentan sesgos conocidos, pero al entrenarse sobre resenas de peliculas en ingles puede heredar sesgos de dominio y de estilo de escritura del corpus original.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si existe riesgo de clasificaciones erroneas en textos ambiguos o fuera de distribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Fetty0707/imdb-sentiment-nn
- Codigo fuente e instrucciones de inferencia: https://github.com/YumemoeNova/imdb-sentiment-nn/tree/83bc53d665bdb00c82e1a0872c66a87ba44dc646
- Ejecucion de entrenamiento en GitHub Actions: https://github.com/YumemoeNova/imdb-sentiment-nn/actions/runs/45925883766
- Dataset CSV de entrenamiento: https://gitee.com/lundechen/data_engineering_master_2026_fall/blob/cf10d7b5c0ba417c76723e34de49d3512766748e/session-400/datasets/imdb_balanced_10k.csv
