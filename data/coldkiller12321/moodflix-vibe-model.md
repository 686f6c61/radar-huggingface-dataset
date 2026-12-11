# coldkiller12321/moodflix-vibe-model

## Resumen

MoodFlix vibe model es un modelo de regresion para recomendacion de peliculas desarrollado por el usuario coldkiller12321 en el contexto academico del curso IERG4320/IEMS5726A (Group 77). No es un modelo generativo: se trata de un fine-tune de sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 al que se le ha anadido una cabeza de regresion de dos capas que predice 17 puntuaciones percentiles de "vibra" (twist, heartwarming, feel-good, tearjerker, mind-bending, funny, romantic, action-packed, suspenseful, scary, dark, inspiring, nostalgic, quirky, philosophical, visually stunning, violent) a partir de los generos y la sinopsis de una pelicula.

El modelo resuelve un problema concreto: mapear texto libre en ingles o chino (generos mas overview) a un vector de atributos emocionales y estilisticos alineado con MovieLens Tag Genome, lo que permite construir sistemas de recomendacion basados en afinidad emocional en lugar de solo genero o popularidad. El entrenamiento se realizo contra las etiquetas del Tag Genome, un corpus de referencia con anotaciones humanas continuas sobre peliculas.

Es relevante como ejemplo de reutilizacion de un encoder multilingue pequeno (MiniLM-L12) para una tarea de regresion multietiqueta, con un coste de inferencia muy bajo y un rendimiento razonable (MAE 0,194 y Spearman medio 0,567 en un test de 1.032 peliculas). El repositorio ocupa 0,3 GB e incluye el state dict en float16, los ficheros del tokenizer y un config.json.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (MiniLM-L12) con cabeza de regresion de 2 capas |
| Parametros totales | no disponible (base MiniLM-L12, ~118 M en el encoder; total no confirmado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del encoder base, no especificada en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en float16) |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | state dict de PyTorch (`vibe_regressor.pt`, float16), tokenizer y `config.json` |

## Arquitectura y entrenamiento

El modelo parte del encoder sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2, un transformer de 12 capas orientado a generar embeddings de frases multilingues. Sobre la representacion pooled del encoder se anade una cabeza de regresion de dos capas que produce 17 salidas continuas, una por cada atributo de vibra. La entrada se construye concatenando los generos y la sinopsis con el formato `"Genres: <genres>. <plot overview>"`.

El entrenamiento se realizo contra MovieLens Tag Genome, un conjunto de etiquetas humanas continuas para un catalogo amplio de peliculas, lo que convierte la tarea en una regresion multietiqueta supervisada. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO (no procede en una tarea de regresion). El conjunto de test empleado para reportar metricas consta de 1.032 peliculas. El codigo de definicion del modelo (`VibeRegressor`) y del entrenamiento se encuentra en `source_code/03_train_vibe_model.py`, dentro del repositorio.

## Capacidades

- Prediccion de 17 puntuaciones percentiles de vibra a partir de generos y sinopsis de una pelicula.
- Entrada en ingles y chino (multilingue heredado del encoder base).
- Regresion multietiqueta continua, apta para ranking y similitud entre peliculas.
- Generacion de embeddings de texto reutilizables para busqueda semantica o clustering.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Recomendacion por afinidad emocional: dado el perfil de vibras preferido por un usuario, se puntuan las peliculas candidatas y se ordenan por similitud coseno o distancia en el espacio de 17 dimensiones.
- Filtrado de catalogos: procesar en lote las sinopsis de un catalogo para enriquecer cada titulo con atributos emocionales y mejorar busquedas facetadas.
- Cold start de usuarios: cuando no hay historial, usar las vibras declaradas por el usuario en un cuestionario para generar recomendaciones iniciales.
- Construccion de similitud entre peliculas: calcular distancias entre vectores de vibra para funcionalidades de "peliculas parecidas" en una plataforma de streaming.
- Etiquetado automatico de contenido: generar metadatos de tono (oscuro, inspirador, violento) para moderacion o curaduria editorial.
- Prototipos academicos y demos: el modelo es lo bastante pequeno (0,3 GB) para ejecutarse en CPU o en una GPU consumer, lo que facilita su integracion en notebooks y aplicaciones web (la demo publica MoodFlix en Spaces lo demuestra).
- Analisis de sesgo en catalogos: medir la distribucion de vibras por genero, decada o region para detectar desequilibrios editoriales.

## Benchmarks y rendimiento

| Metrica | Conjunto | Valor |
|---|---|---|
| MAE | Test (1.032 peliculas) | 0,194 |
| Spearman medio | Test (1.032 peliculas) | 0,567 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que la tarea no es generativa.

## Requisitos de hardware

- VRAM estimada: menos de 1 GB en float16 para el encoder y la cabeza de regresion; en CPU la inferencia es viable para lotes pequenos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4090, A100, H100); el modelo no aprovecha GPUs de gama alta por su tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU dedicada y en muchas integradas.
- Opciones de despliegue: PyTorch nativo (cargando `vibe_regressor.pt` con la clase `VibeRegressor`), ONNX Runtime tras exportacion, o como endpoint en Hugging Face Spaces; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de regresion).
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del encoder, se espera del orden de milisegundos por muestra en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoodFlix vibe model | Regresion sobre encoder MiniLM-L12 | no disponible (~118 M en el encoder) | no disponible | MIT | Hugging Face |
| sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 | Encoder de embeddings | ~118 M | 128 tokens (por defecto en sentence-transformers) | Apache-2.0 | Hugging Face |
| Modelos de Tag Genome (p. ej. regresores sobre features de contenido) | Regresion | variable | no disponible | variable | no disponible |

No se dispone de comparativas publicadas con otros modelos de prediccion de vibras en la informacion proporcionada; la comparacion con el modelo base es la mas directa, ya que MoodFlix anade una cabeza supervisada sobre sus embeddings.

## Limitaciones y advertencias

- Solo acepta entradas con generos y sinopsis; sin estos campos la prediccion pierde sentido.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta validado.
- Entrenado contra MovieLens Tag Genome, por lo que hereda los sesgos de anotacion de ese corpus (posible sobrerrepresentacion de cine occidental y de ciertos generos).
- Riesgo de sobreajuste a patrones de sinopsis: peliculas con descripciones atipicas o muy cortas pueden recibir puntuaciones poco fiables.
- MAE de 0,194 y Spearman medio de 0,567 indican correlacion moderada; no es adecuado como unica senal en un sistema de recomendacion en produccion.
- Licencia MIT permite uso comercial, pero el modelo base tiene su propia licencia (Apache-2.0) que conviene revisar.
- Repositorio con 0 descargas y 0 likes: no hay validacion de la comunidad ni mantenimiento conocido.
- El state dict se publica en float16; la carga requiere conversion a float32 segun el ejemplo de la model card.
- No es un modelo generativo: no debe usarse para chat, resumen ni generacion de codigo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/coldkiller12321/moodflix-vibe-model
- Demo MoodFlix en Spaces: https://huggingface.co/spaces/coldkiller12321/MoodFlix
- Modelo base: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
- MovieLens Tag Genome: https://grouplens.org/datasets/movielens/tag-genome/
