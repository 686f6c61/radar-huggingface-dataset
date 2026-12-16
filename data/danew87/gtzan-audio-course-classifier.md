# danew87/gtzan-audio-course-classifier

## Resumen

`danew87/gtzan-audio-course-classifier` es un clasificador de generos musicales basado en aprendizaje automatico clasico, no en una red neuronal profunda. Lo publica el usuario danew87 como material de un curso de audio y combina un SVM con kernel RBF calibrado y un modelo Extra Trees entrenados sobre la base de datos GTZAN (1000 fragmentos de 30 segundos, 10 generos). La inferencia se realiza sobre cinco segmentos por pista y la decision final promedia log-probabilidades entre segmentos (agregacion geometrica).

El artefacto se distribuye como ficheros joblib para la libreria scikit-learn, con un script `classify.py` para inferencia sobre un WAV. La evaluacion declarada alcanza un 87 % de accuracy sobre 100 pistas, pero el propio autor advierte que ese split se consulto durante la seleccion de modelo, por lo que es un resultado de desarrollo y no una estimacion independiente. Es relevante como ejemplo practico de pipeline de clasificacion de audio con modelos ligeros y como referencia docente, no como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble clasico: SVM con kernel RBF calibrado + Extra Trees, agregacion geometrica de log-probabilidades sobre 5 segmentos |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de 5 segmentos por pista) |
| Tipos de cuantizacion | no disponible (artefactos joblib de scikit-learn) |
| Idiomas soportados | no disponible (modelo de audio, sin componente textual) |
| Licencia | no disponible |
| Formato de pesos | joblib (scikit-learn) |

## Arquitectura y entrenamiento

El clasificador combina dos estimadores de scikit-learn: un SVM con kernel RBF calibrado y un Extra Trees. Sobre cada pista se extraen caracteristicas de cinco segmentos y se promedian las log-probabilidades de ambos modelos para obtener la prediccion final (agregacion geometrica). El autor indica que con agregacion aritmetica se obtenian 86 aciertos y con la geometrica 87 sobre el mismo conjunto de evaluacion.

El entrenamiento usa el archivo GTZAN de `marsyas/gtzan`: 899 pistas para entrenamiento y 100 para evaluacion, excluyendo el fichero ilegible `jazz.00054.wav`. Se realizo un split estratificado con semilla 42 antes del ajuste. El pipeline se reproduce ejecutando `calibrated.py` con el archivo `genres.tar.gz` y despues `music_vote.py`. No se documenta extraccion de caracteristicas concreta (MFCC, espectrogramas, etc.) ni hiperparametros del SVM o del Extra Trees.

## Capacidades

- Clasificacion de audio en generos musicales (10 clases de GTZAN).
- Inferencia sobre ficheros WAV mediante el script `classify.py`.
- Agregacion de predicciones a nivel de segmento para robustecer la decision sobre pistas completas.
- Sin soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- Sin modo thinking, vision ni audio generativo: solo etiquetado de audio.

## Casos de uso

- Docencia y practicas de clasificacion de audio: sirve como ejemplo reproducible de pipeline completo con scikit-learn sobre GTZAN, util en asignaturas de procesado de senal o machine learning aplicado.
- Prototipado rapido de etiquetado de genero en pequenos catalogos musicales: al ser un modelo ligero basado en joblib, se puede desplegar en un script local sin GPU para clasificar pistas WAV de 30 segundos.
- Clasificacion por lotes en entornos sin GPU: el ensemble SVM + Extra Trees se ejecuta en CPU con requisitos minimos, adecuado para procesar archivos en un portatil o en un contenedor pequeno.
- Linea base de comparacion en experimentos de audio: permite contrastar modelos mas complejos (redes convolucionales, transformers de audio) frente a un baseline clasico con accuracy reportada del 87 % en desarrollo.
- Integracion en pipelines de analisis musical exploratorio: el script `classify.py` acepta un WAV y devuelve la prediccion, lo que facilita encadenarlo en scripts de analisis de colecciones.
- Ejemplo de evaluacion critica de metricas: la model card documenta el sesgo del split consultado durante la seleccion de modelo, lo que lo convierte en un caso practico para discutir validacion y fuga de datos.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Modelo | Tarea | Dataset | Metrica | Valor |
|---|---|---|---|---|
| GTZAN genre classifier | audio-classification | GTZAN (`marsyas/gtzan`) | Accuracy | 0.87 |

El propio autor advierte que el split de evaluacion se consulto durante la seleccion de modelo, por lo que 0.87 es un resultado de desarrollo, no una estimacion independiente. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo usa scikit-learn y se ejecuta en CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente.
- Caben en consumer GPU: si, pero no es necesario; el consumo de memoria es bajo (artefactos joblib de tamano reducido, repo de 0.0 GB reportado).
- Opciones de despliegue: ejecucion directa con `python classify.py audio.wav`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI al no ser un modelo de lenguaje.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otros clasificadores de genero musical comparables en la informacion disponible.

## Limitaciones y advertencias

- El resultado de 0.87 de accuracy es de desarrollo: el split de evaluacion se consulto durante la seleccion de modelo, por lo que no es una estimacion independiente.
- Posible solapamiento de artistas entre entrenamiento y evaluacion, segun advierte el autor.
- Entrenado sobre GTZAN, un dataset pequeno (899 pistas de entrenamiento) y con clases fijas de 10 generos; la generalizacion a otros generos o dominios no esta documentada.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Los ficheros joblib pueden ejecutar codigo arbitrario al cargarse; el propio autor advierte de cargarlos solo desde fuentes de confianza.
- No se documenta el metodo de extraccion de caracteristicas ni los hiperparametros, lo que dificulta reproducir o auditar el pipeline.
- Sin soporte multilingue ni de texto: solo procesa audio.

## Enlaces

- Hugging Face: https://huggingface.co/danew87/gtzan-audio-course-classifier
- Dataset GTZAN (marsyas/gtzan): https://huggingface.co/datasets/marsyas/gtzan
