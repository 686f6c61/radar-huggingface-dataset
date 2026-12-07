# anmolsehgal/gtzan-genre-cnn

## Resumen

El modelo `gtzan-genre-cnn` es una red neuronal convolucional (CNN) de pequeno tamano, con 1.179.690 parametros, desarrollada por el usuario anmolsehgal y publicada en Hugging Face. Su proposito es la clasificacion automatica de genero musical a partir de audio, distinguiendo entre diez generos: blues, classical, country, disco, hiphop, jazz, metal, pop, reggae y rock. Se trata de un modelo entrenado desde cero (sin pesos preentrenados) sobre espectrogramas log-mel del conjunto de datos GTZAN.

La relevancia de este modelo no reside en su escala, sino en su caracter didactico y reproducible: demuestra que una arquitectura convolucional ligera, combinada con un pipeline de preprocesado cuidadoso y un particionado a nivel de cancion (evitando fugas de datos), puede alcanzar un 91,0% de exactitud en el conjunto de test de GTZAN. Esto lo convierte en una referencia util para tareas de clasificacion de audio de bajo coste computacional y para la ensenanza de tecnicas de aumento de datos en audio (mixup, SpecAugment, jitter de ganancia).

El modelo se distribuye bajo licencia MIT, con pesos en formato safetensors y codigo auxiliar en PyTorch, y esta pensado para inferencia sobre fragmentos de audio de 3 segundos muestreados a 16 kHz. Su ambito de aplicacion es deliberadamente acotado: musica occidental de los anos 2000 y un dataset pequeno con ruido de etiquetas conocido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN convolucional (entrenada desde cero, sin pesos preentrenados) |
| Parametros totales | 1.179.690 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio; ventanas de 3 segundos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (clasificacion de audio, no texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (modelo PyTorch) + joblib (Random Forest auxiliar) |
| Entrada | espectrogramas log-mel de audio mono a 16 kHz |
| Frecuencia de muestreo | 16.000 Hz |
| Clases de salida | 10 generos musicales |
| Tamano del repositorio | ~0,0 GB |

## Arquitectura y entrenamiento

La arquitectura es una CNN convolucional compacta de aproximadamente 1,2 millones de parametros, inicializada de forma aleatoria y entrenada integramente sobre el dataset GTZAN. La entrada del modelo son espectrogramas log-mel extraidos de fragmentos de audio mono a 16 kHz. El modelo se entrena con recortes aleatorios de 3 segundos y, en inferencia, la prediccion de una cancion completa se obtiene promediando las probabilidades sobre todas las ventanas solapadas de 3 segundos.

La receta de entrenamiento incluye tecnicas de regularizacion y aumento de datos orientadas a audio: jitter de ganancia, mascaras SpecAugment, mixup con alpha 0,2 y probabilidad 0,5, AdamW con learning rate pico de 0,002 y weight decay de 0,05, schedule one-cycle, label smoothing de 0,1, y 80 epocas con 6 recortes por cancion. El particionado de datos se realiza a nivel de cancion (799 entrenamiento / 100 validacion / 100 test), lo que evita la fuga de informacion entre fragmentos de la misma pista, un problema habitual en GTZAN. La epoca seleccionada fue la 78, escogida por perdida de validacion.

El repositorio incluye ademas un clasificador Random Forest entrenado sobre caracteristicas hand-crafted (`classical/random_forest.joblib`), que se utiliza como linea base y como componente de un ensemble por voto suave.

## Capacidades

- Clasificacion de audio musical en 10 generos: blues, classical, country, disco, hiphop, jazz, metal, pop, reggae y rock.
- Prediccion a nivel de cancion mediante agregacion (promedio) de ventanas solapadas de 3 segundos.
- Extraccion de caracteristicas log-mel a 16 kHz a partir de ficheros de audio (via librosa).
- Inferencia ligera en CPU o GPU de gama baja gracias a su reducido numero de parametros.
- Soporte de ensemble con un clasificador Random Forest sobre caracteristicas hand-crafted (voto suave), incluido en el repositorio.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- No dispone de capacidades multilingues ni de modalidades distintas al audio.
- No dispone de modo thinking, vision ni audio generativo.

## Casos de uso

- Etiquetado automatico de bibliotecas musicales: el modelo permite clasificar pistas en los diez generos de GTZAN promediando predicciones sobre ventanas de 3 segundos, lo que resulta adecuado para organizar colecciones personales o catalogos pequenos con coste computacional minimo.
- Prototipado de sistemas de recomendacion musical: al ser un modelo de 1,2 M de parametros, puede ejecutarse en CPU y servir como extractor de genero en un pipeline de recomendacion basado en contenido, antes de invertir en modelos mayores.
- Educacion y docencia en aprendizaje profundo aplicado a audio: el repositorio incluye el codigo de preprocesado, la receta de entrenamiento y una linea base clasica, lo que lo convierte en un ejemplo completo para practicas de clasificacion de audio.
- Benchmark de referencia para particionados sin fuga de datos: sirve como punto de comparacion para validar que un nuevo pipeline de clasificacion de genero no incurre en fugas a nivel de fragmento, dado que reporta resultados con split a nivel de cancion.
- Filtrado previo en herramientas de DJ o produccion musical: puede utilizarse para etiquetar por genero fragmentos cortos durante la importacion de samples, aprovechando su baja latencia en ventanas de 3 segundos.
- Deteccion de genero en aplicaciones de streaming de bajo recursos: su reducido tamano permite desplegarlo en dispositivos con poca memoria o en entornos serverless donde no es viable un modelo grande.
- Ensemble con clasificadores clasicos: combinado con el Random Forest incluido, alcanza un 92,0% de exactitud en test, lo que puede emplearse en sistemas de etiquetado donde se prioriza la precision sobre la simplicidad del pipeline.

## Benchmarks y rendimiento

| Modelo | Exactitud en test |
|---|---|
| CNN (este modelo) | 91,0% |
| Random Forest sobre caracteristicas hand-crafted | 77,0% |
| Ensemble CNN + Random Forest (voto suave) | 92,0% |

Exactitud de validacion: 86,0% (epoca 78, seleccionada por perdida de validacion). El conjunto de test contiene solo 100 canciones, por lo que el autor advierte de una variabilidad esperable de varios puntos porcentuales. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo de clasificacion de audio.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo tiene 1,2 M de parametros y procesa espectrogramas de 3 segundos, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) es mas que suficiente. En entornos de servidor, A100 o H100 no aportan ventaja significativa por el reducido tamano del modelo.
- Cabe en GPU consumer: si, en practicamente cualquier modelo, e incluso en CPU y en dispositivos embebidos.
- Opciones de despliegue: PyTorch nativo (carga via `from_pretrained` incluido en `genre_cnn.py`), exportacion a TorchScript u ONNX no documentada pero viable por el tamano. No se proporcionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos por ventana de 3 segundos en CPU moderna, aunque no se aportan medidas oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Exactitud GTZAN | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gtzan-genre-cnn (este modelo) | 1,18 M | log-mel 16 kHz, ventanas de 3 s | 91,0% (test, split por cancion) | MIT | Hugging Face |
| Random Forest del mismo repo | no disponible | caracteristicas hand-crafted | 77,0% | MIT | Incluido en el repo |
| Ensemble CNN + Random Forest | 1,18 M + RF | combinacion | 92,0% | MIT | Incluido en el repo |

No se dispone de datos verificables en la informacion proporcionada sobre otros modelos comparables de clasificacion de genero musical (por ejemplo, variantes basadas en transformers de audio como AST o MERT), por lo que la comparativa se limita a las lineas base incluidas en el propio repositorio.

## Limitaciones y advertencias

- El dataset GTZAN es pequeno (1.000 clips) y presenta ruido de etiquetas, duplicados y solapamiento de artistas entre particiones, lo que limita la generalizacion de los resultados.
- El modelo solo cubre diez generos occidentales; no reconoce generos regionales, subgeneros ni musicas no occidentales.
- Las metricas reportadas (91,0% en test) proceden de un conjunto de test de solo 100 canciones, con una variabilidad esperable de varios puntos porcentuales.
- El autor advierte explicitamente de que estos numeros no se transferiran a musica arbitraria del mundo real.
- Riesgo de sobreajuste al dominio de GTZAN: la distribucion de audio, la calidad de grabacion y la duracion de los clips de entrenamiento condicionan el rendimiento en produccion.
- No se documentan sesgos demograficos o culturales mas alla del sesgo de seleccion del propio dataset (musica occidental de un periodo concreto).
- Licencia MIT: permite uso comercial y modificacion, pero no se ofrece garantia alguna sobre el rendimiento en dominios distintos al de entrenamiento.
- No aplica a tareas de generacion, razonamiento o texto; su uso esta restringido a clasificacion de audio.
- La carga del modelo requiere ejecutar codigo Python del repositorio (`genre_cnn.py`), lo que implica confiar en el autor del modelo para su despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anmolsehgal/gtzan-genre-cnn
- Dataset GTZAN (referencia del autor, no enlazado en la model card): no disponible
- Paper o blog del autor: no disponible
- Repositorio de codigo adicional: no disponible (el codigo se distribuye dentro del propio repositorio de Hugging Face)
- Demo: no disponible
