# Aishaaaaaahdiei3u/thawq-model

## Resumen

Thawq (ذوق) es un clasificador binario de sentimiento para evaluaciones de restaurantes en arabe, desarrollado por el usuario Aishaaaaaahdiei3u y publicado en Hugging Face bajo licencia MIT. No es un modelo de lenguaje generativo ni una red neuronal profunda de gran tamano: es un pipeline ligero que combina TF-IDF (hasta 8000 palabras y pares de palabras) con una red neuronal de una unica capa oculta de 32 neuronas. Su proposito es estimar la proporcion de opiniones positivas en un conjunto de resenas arabes, asignando a cada linea un juicio binario (satisfecho = 1, insatisfecho = 0) y agregando los resultados.

El modelo resuelve un problema acotado y frecuente en analitica de reputacion: procesar resenas cortas de restaurantes y entregas a domicilio en arabe con un coste computacional minimo. Su relevancia radica en que el artefacto completo ocupa 2,4 MB, se ejecuta con NumPy y logra una precision de 0,897 sobre 7049 resenas de prueba, muy por encima de la linea base de 0,634, y con un rendimiento cercano a un BERT mini arabe de 11,8 MB segun la comparativa incluida en la model card.

Es un proyecto reciente (creado el 25 de diciembre de 2026), con 0 descargas y 0 likes en el momento de la consulta, y su autoria declara colaboracion de ChatGPT en la revision de la model card. La informacion disponible no indica parametros totales ni longitud de contexto, por lo que estos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TF-IDF (hasta 8000 palabras y pares de palabras) + red neuronal de una capa oculta de 32 neuronas |
| Parametros totales | No disponible (pesos almacenados en `model.json`, 2,4 MB con el vocabulario) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (clasificacion linea a linea, no modelo autoregresivo) |
| Tipos de cuantizacion | No disponible (los pesos se almacenan en JSON, sin cuantizacion formal) |
| Idiomas soportados | Arabe (`ar`) |
| Licencia | MIT |
| Formato de pesos | `model.json` (vocabulario y pesos de la red), acompanado de `predict.py` y `Thawq.ipynb` |

## Arquitectura y entrenamiento

El pipeline consta de cuatro etapas: limpieza del texto, tratamiento especifico de la negacion (por ejemplo, «مو حلو» se transforma en «لا_حلو»), vectorizacion TF-IDF con un maximo de 8000 palabras y pares de palabras, y una red neuronal de una sola capa oculta con 32 neuronas que produce la clasificacion binaria. Segun la model card, se anadieron 320 frases cortas de negacion generadas por codigo exclusivamente al conjunto de entrenamiento, sin incluirlas en el conjunto de prueba.

El entrenamiento se realizo con dos fuentes de datos: el conjunto Talabat (Dheya Mustafa, 2025, licencia CC BY 4.0) y RES.csv, de ElSahar y El-Beltagy (2015), que se empleo en el entrenamiento pero no se redistribuye porque su licencia no esta definida. El conjunto de evaluacion consta de 7049 resenas. Ademas, se entreno un BERT mini arabe en Kaggle con GPU T4 y los mismos datos para una comparativa sobre 3525 resenas no vistas durante el entrenamiento; en ese experimento el modelo sencillo se reentreno con una division 80/10/10, motivo por el cual sus cifras difieren ligeramente de las de la tabla principal. La autoria justifica la eleccion del modelo sencillo por ser mas pequeno y rapido, con un resultado similar en resenas de restaurantes. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Clasificacion binaria de sentimiento (positivo o negativo) en resenas arabes de restaurantes y de reparto a domicilio.
- Tratamiento especifico de la negacion mediante la fusion de tokens negativos, con 320 frases sinteticas de negacion anadidas al entrenamiento.
- Agregacion de juicios por linea para estimar la proporcion de resenas positivas de un conjunto.
- Ejecucion ligera en Python con NumPy y `predict.py`, o en el navegador mediante el Space oficial.
- Analisis de rendimiento por origen de datos (restaurantes frente a Talabat) y por presencia de negacion.
- No dispone de generacion de texto, razonamiento libre, codigo, matematicas, vision, tool calling ni capacidad de agentes. Tampoco tiene modo de pensamiento ni soporte multimodal; la informacion disponible no menciona capacidades de ese tipo.

## Casos de uso

- Analisis de reputacion en plataformas de reparto: el modelo clasifica cada linea de una exportacion de opiniones de Talabat y agrega el porcentaje de satisfaccion para generar un indicador diario por restaurante, dado su bajo peso de 2,4 MB y su alta precision en resenas de reparto (0,902).
- Monitorizacion de resenas en la web de un restaurante: permite procesar lotes de opiniones de RES con precision de 0,884 y presentar un porcentaje de sentimiento positivo sin dependencias pesadas.
- Prototipado rapido en entornos sin GPU: al ejecutarse solo con `model.json` y `predict.py` sobre NumPy, puede integrarse en un script de cron o en una funcion serverless con coste minimo.
- Cuadros de mando de cadenas de restauracion: el modelo puede clasificar resenas por localidad y origen y alimentar un panel interno de indicadores, con el aviso de revisar las resenas con negacion y sarcasmo.
- Demos educativas de procesamiento de lenguaje natural arabe: el cuaderno `Thawq.ipynb` y el Space permiten ensenar el flujo completo de limpieza, TF-IDF y red neuronal sobre datos reales en arabe.
- Triaje previo de opiniones para atencion al cliente: como primer filtro, se pueden priorizar las resenas clasificadas como negativas para su revision humana, prestando atencion a los casos de sentimiento mixto («la comida es deliciosa pero la entrega se retraso»), que el modelo no resuelve por separado.
- Investigacion sobre viabilidad de clasificadores hipoligeros frente a BERT en dominio arabe: la comparativa con `bert-mini-arabic` (6,5 MB de diferencia y 0,009 en precision general) sirve para justificar elecciones de arquitectura en entornos con restricciones de memoria.

## Benchmarks y rendimiento

Resultados sobre 7049 resenas de prueba segun la model card:

| Metrica | Valor |
|---|---|
| Precision (accuracy) | 0,897 |
| Precision en resenas de restaurantes (RES) | 0,884 |
| Precision en resenas de reparto (Talabat) | 0,902 |
| Macro F1 | 0,889 |
| Linea base (predecir siempre la clase mayoritaria) | 0,634 |

Comparativa frente a `bert-mini-arabic` entrenado con los mismos datos en una GPU T4 de Kaggle y evaluado sobre 3525 resenas no vistas (ambos modelos reentrenados con particion 80/10/10):

| Prueba | Modelo simple | BERT ligero |
|---|---|---|
| Precision general | 0,891 | 0,900 |
| Resenas de restaurantes | 0,879 | 0,872 |
| Resenas de reparto | 0,897 | 0,912 |
| Resenas con negacion | 0,878 | 0,867 |
| Tamano del archivo | 2,4 MB | 11,8 MB |

## Requisitos de hardware

- Inferencia en CPU: viable en cualquier maquina; los pesos ocupan 2,4 MB y la ejecucion solo depende de NumPy, sin requisito de GPU.
- VRAM estimada: no disponible de forma explicita; por el tamano del modelo y el limite de 8000 caracteristicas TF-IDF, inferior a 1 GB en cualquier configuracion, practicamente solo memoria principal.
- GPU recomendadas: no disponibles en la informacion proporcionada; el entrenamiento de la comparativa con BERT se realizo en una GPU T4 de Kaggle, pero no se detallan requisitos para el modelo simple.
- Cabe en cualquier GPU de consumo y tambien en entornos sin GPU, dada su naturaleza de clasificador de 2,4 MB.
- Opciones de despliegue: `predict.py` con NumPy en local o en servidor, y el Space `Aishaaaaaahdiei3u/thawq` en Hugging Face. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; la autoria solo indica que el modelo sencillo es mas rapido que BERT.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Precision general | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Aishaaaaaahdiei3u/thawq-model` | TF-IDF hasta 8000 + MLP de 32 neuronas; 2,4 MB | No disponible (clasificacion por linea) | 0,891 en la comparativa 80/10/10; 0,897 en el conjunto principal | MIT | Hugging Face y Space |
| `bert-mini-arabic` (comparativa de la model card) | BERT mini; 11,8 MB | No disponible | 0,900 en la comparativa 80/10/10 | No disponible en la informacion proporcionada | No disponible |
| Otros clasificadores arabes de sentimiento de RES | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones completas de alternativas de terceros fuera del `bert-mini-arabic` empleado en la comparativa interna.

## Limitaciones y advertencias

- Errores documentados en sarcasmo, resenas con sentimiento mixto y negaciones con palabras poco representadas en los datos, como el ejemplo «المشاوي مو طرية» (las parrillas no estan tiernas).
- Las variantes dialectales poco presentes en el entrenamiento pueden degradar la precision.
- Necesita separar aspectos que el modelo no distingue, como en «la comida es deliciosa pero la entrega se retraso», donde el juicio binario no refleja la mezcla de valoraciones.
- La generalizacion fuera de los dominios de entrenamiento (restaurantes y reparto) no esta validada; la propia autoria recomienda evaluar negacion, sarcasmo y diferencias dialectales antes de usarlo fuera de esos datos.
- La licencia MIT del modelo y del codigo no cubre los datos originales: Talabat es CC BY 4.0 y RES.csv no redistribuible por licencia indeterminada, lo que afecta a la reutilizacion de las bases de entrenamiento en produccion.
- Con 0 descargas y 0 likes, no existe evidencia comunitaria de uso ni validacion independiente en el momento de la consulta.
- Riesgo de alucinacion: no aplica como modelo generativo, pero si existe el riesgo de falsos positivos y falsos negativos en cada linea; al agregar juicios por linea, los errores individuales se acumulan en la proporcion final.
- No es un modelo conversacional ni soporta contexto largo, multi-turno ni seguimiento de instrucciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aishaaaaaahdiei3u/thawq-model
- Space de demostracion: https://huggingface.co/spaces/Aishaaaaaahdiei3u/thawq
- Conjunto de datos: https://huggingface.co/datasets/Aishaaaaaahdiei3u/thawq-reviews
- Cuaderno de entrenamiento: https://huggingface.co/Aishaaaaaahdiei3u/thawq-model/blob/main/Thawq.ipynb
- Pagina del equipo colaborador: https://huggingface.co/ChickenBroster
- Dataset Talabat (Mendeley Data, Dheya Mustafa, 2025): https://data.mendeley.com/datasets/gpg5s6g8s7/2
- RES.csv, ElSahar y El-Beltagy (2015): https://github.com/hadyelsahar/large-arabic-sentiment-analysis-resouces
