# finetunes/multiberts-seed_3-ag_news

## Resumen

multiberts-seed_3-ag_news es un modelo de clasificacion de texto en ingles obtenido al afinar el checkpoint `google/multiberts-seed_3` sobre el conjunto de datos `fancyzhx/ag_news`, que contiene noticias etiquetadas en cuatro categorias (World, Sports, Business y Sci/Tech). Lo publica el usuario `finetunes` y forma parte de una serie de cinco ejecuciones disenadas para estudiar la variabilidad entre semillas: la ejecucion `k` emplea la semilla de preentrenamiento `k` de MultiBERTs y tambien la semilla `k` en el ajuste fino, de modo que las diferencias entre modelos reflejan ambas fuentes de aleatoriedad.

El modelo es un encoder BERT de 109,5 millones de parametros con una cabeza de clasificacion de cuatro clases, entrenado en dos epocas con longitud maxima de 128 tokens. Su interes no es tanto el rendimiento absoluto (0,9466 de accuracy y de F1 macro en el split de test) como su valor metodologico: el repositorio incluye el codigo de entrenamiento completo, el fichero de configuracion y el `uv.lock`, con algoritmos deterministas activados, lo que permite reproducir el resultado bit a bit sobre el mismo hardware y pila de software.

Es relevante ahora porque la reproducibilidad y la cuantificacion de la varianza entre semillas son problemas abiertos en la evaluacion de modelos pequenos, y esta serie proporciona un punto de referencia limpio y barato de ejecutar (3,6 minutos de entrenamiento en una unica GPU de consumo) para ese tipo de estudios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer) con cabeza de clasificacion de 4 clases |
| Parametros totales | 109.485.316 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128 tokens (max_length usado en entrenamiento, con truncado) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Se trata de un BERT estandar de la familia MultiBERTs, es decir, un transformer bidireccional solo-encoder preentrenado con el objetivo de modelado de lenguaje enmascarado sobre texto en ingles. Sobre el checkpoint `google/multiberts-seed_3` (commit `e7349d42b02a2c42b87f6a01046f3f4278361e37`) se anade una cabeza de clasificacion lineal para cuatro clases y se ajusta sobre `fancyzhx/ag_news` (commit `eb185aade064a813bc0b7f42de02595523103ca4`), usando el split `train` para entrenar y `test` para evaluar.

La configuracion de ajuste fino es: longitud maxima de 128 tokens con truncado, 2 epocas, tamano de lote 32 sin acumulacion, optimizador AdamW con tasa de aprendizaje 2e-5, weight decay 0.01, planificador lineal con 6 % de warmup y precision bf16. No se realiza seleccion de modelo por validacion: se publica el modelo resultante de la ultima epoca. El entrenamiento completo tarda 3,6 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, bajo Python 3.13.18. Las semillas son 3 tanto para el preentrenamiento de MultiBERTs como para el ajuste fino (inicializacion de la cabeza, dropout y orden de los datos), y se activaron algoritmos deterministas; la igualdad bit a bit solo se garantiza en el mismo modelo de GPU y la misma pila de software. El commit del repositorio de entrenamiento es `a7533786e6d7128db66f1996710a268653e24c07`, y el codigo, la configuracion y el `uv.lock` estan en el directorio `training/`.

## Capacidades

- Clasificacion de texto en ingles en cuatro categorias de noticias: World, Sports, Business y Sci/Tech.
- Inferencia via la libreria `transformers` con la tarea `text-classification` y el pipeline correspondiente.
- Compatibilidad declarada con text-embeddings-inference y con endpoints compatibles del Hub.
- Entrada de hasta 128 tokens por documento; los textos mas largos se truncan.
- No soporta generacion de texto, tool calling, function calling, razonamiento multi-paso ni modo de pensamiento.
- No dispone de capacidades de vision, audio ni multimodalidad.
- Capacidad multilingue: no; solo ingles.

## Casos de uso

- Clasificacion de titulares y sumarios de noticias en un agregador: el modelo asigna una de las cuatro categorias de AG News con una accuracy de 0,9466 en test, suficiente para enrutar automaticamente contenidos en un flujo editorial o de recomendacion.
- Estudio de varianza entre semillas: al existir cinco ejecuciones con semillas emparejadas de preentrenamiento y ajuste fino, el modelo sirve como una de las cinco muestras para medir cuanto cambia la metrica por pura aleatoriedad, algo util para disenar protocolos de evaluacion de modelos pequenos.
- Referencia de reproducibilidad en benchmarks internos: el repositorio incluye codigo, configuracion y `uv.lock` con determinismo activado, por lo que puede reentrenarse en 3,6 minutos en una GPU de consumo y comparar bit a bit sobre la misma plataforma.
- Filtrado de contenidos en pipelines de datos: al ser un encoder de 109,5 millones de parametros y 0,4 GB de repositorio, cabe en cualquier GPU de consumo y permite etiquetar grandes volumenes de texto en ingles con coste bajo.
- Prototipado rapido de clasificadores de noticias: sirve como linea base solida antes de invertir en modelos mayores o en anotacion especifica de dominio, dado que el ajuste fino completo cuesta minutos y no requiere seleccion de hiperparametros compleja.
- Servicio de inferencia ligero con text-embeddings-inference o endpoints compatibles: el modelo esta etiquetado como compatible con estos despliegues, lo que facilita exponerlo como API de clasificacion con latencia baja y sin dependencias de GPU de gama alta.
- Docencia y experimentos de ajuste fino: su tamano y tiempo de entrenamiento lo hacen adecuado para ilustrar el efecto de la semilla, el truncado a 128 tokens y el uso de bf16 en un entorno controlado.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Metrica (split test) | Valor |
|---|---|
| Accuracy | 0,9466 |
| Macro F1 | 0,9466 |

No se han publicado en la informacion disponible resultados de benchmarks adicionales ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 109,5 millones de parametros en bf16 el peso ocupa aproximadamente 0,2 GB, por lo que la huella es minima y cabe con holgura en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el propio entrenamiento se realizo en una NVIDIA GeForce RTX 5070 Ti. No se documentan requisitos para A100 o H100, innecesarias por tamano.
- Cabe en GPU de consumo: si, practicamente en cualquier modelo con al menos 1-2 GB de VRAM libre.
- Opciones de despliegue: `transformers` con pipeline de `text-classification`; text-embeddings-inference y endpoints compatibles segun las etiquetas del Hub. No se documentan instrucciones para llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput estimados: no disponibles. Como referencia de coste, el ajuste fino completo de 2 epocas tardo 3,6 minutos en una RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy en AG News | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| multiberts-seed_3-ag_news | 109.485.316 | 128 tokens | 0,9466 (test, no verificado) | Apache 2.0 | Hub de Hugging Face |
| Otras ejecuciones de la serie multiberts-seed_k-ag_news | 109.485.316 (esperado) | 128 tokens | No disponible en la informacion proporcionada | Apache 2.0 (esperado) | Hub de Hugging Face |
| google/multiberts-seed_3 (base, sin ajustar) | 109.485.316 (base) | No disponible | No aplica (no clasificador) | No disponible en la informacion proporcionada | Hub de Hugging Face |

No se dispone en la informacion proporcionada de resultados de otros clasificadores BERT afinados sobre AG News para establecer una comparacion numerica.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al derivar de un BERT preentrenado en ingles, hereda los sesgos del corpus de preentrenamiento de MultiBERTs.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea en noticias ambiguas o de dominios alejados de AG News.
- Limitaciones de contexto e idioma: ventana de 128 tokens con truncado, de modo que los documentos largos pierden informacion; el modelo solo procesa ingles.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, con las obligaciones habituales de atribucion y aviso de licencia.
- Caveat de produccion: los resultados de 0,9466 son declarados por el autor y estan marcados como no verificados; no hubo seleccion de modelo por validacion (se publica el modelo de la ultima epoca), por lo que no hay garantia de que sea el mejor checkpoint de la ejecucion.
- El determinismo bit a bit solo se garantiza en el mismo modelo de GPU y la misma pila de software; en otras plataformas los resultados pueden variar ligeramente.
- El modelo esta pensado para estudiar variacion entre semillas, no como clasificador de noticias de proposito general; para dominios concretos conviene reentrenarlo o validarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_3-ag_news
- Modelo base: https://huggingface.co/google/multiberts-seed_3
- Dataset: https://huggingface.co/datasets/fancyzhx/ag_news
- Codigo de entrenamiento: directorio `training/` dentro del repositorio del modelo
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
