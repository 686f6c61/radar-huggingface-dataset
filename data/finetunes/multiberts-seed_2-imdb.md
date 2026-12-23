# finetunes/multiberts-seed_2-imdb

## Resumen

multiberts-seed_2-imdb es un modelo de clasificación de texto binaria obtenido al afinar (fine-tuning) el checkpoint google/multiberts-seed_2 sobre el conjunto de datos stanfordnlp/imdb, orientado a clasificar resenas de peliculas en positivo o negativo. Lo publica el usuario finetunes dentro de una serie de cinco ejecuciones disenadas para estudiar la variabilidad entre semillas (seed-to-seed variation), donde la ejecucion k emplea la semilla k tanto en el preentrenamiento como en el ajuste fino.

El modelo es un BERT de 109.483.778 parametros (unos 109,5 millones) con una longitud maxima de secuencia de 512 tokens, entrenado en dos epocas sobre el split de entrenamiento de IMDB y evaluado en el split de test. Su interes practico y metodologico radica en la reproducibilidad: la model card documenta commits exactos, versiones de librerias, hardware y semillas, lo que permite auditar la variacion atribuible al azar en tareas de clasificacion.

Es relevante ahora porque sirve como punto de referencia controlado para medir la dispersion de resultados entre semillas en modelos BERT, y porque su licencia Apache 2.0 y su formato safetensors lo hacen directamente desplegable en pipelines de transformers o en infraestructura de text-embeddings-inference. No obstante, su alcance es acotado: solo ingles y solo dos clases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder, base) |
| Parametros totales | 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max_length de entrenamiento, truncado) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/multiberts-seed_2, un checkpoint BERT base preentrenado con la semilla 2 dentro del proyecto MultiBERTs, que replica el preentrenamiento de BERT con distintas semillas para estudiar la variabilidad. Sobre esa base se anade una cabeza de clasificacion de dos clases y se ajusta sobre el split de entrenamiento de stanfordnlp/imdb.

El ajuste fino emplea max_length 512 con truncado, 2 epocas, batch efectivo de 16 (8 x 2 de acumulacion), optimizador AdamW con learning rate 2e-05, weight decay 0.01, planificador lineal con 6% de warmup y precision bf16. No se realiza seleccion de modelo: se publica el checkpoint de la ultima epoca. El entrenamiento completo duro 3,6 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, con Python 3.13.18 sobre Linux.

Un detalle tecnico relevante para la reproducibilidad: transformers 5 sustituye la activacion GELU del modelo por el kernel del Hub kernels-community/activation, que se carga por defecto si el paquete kernels esta instalado. En float32 el forward coincide bit a bit con torch.nn.functional.gelu, pero el gradiente difiere hasta aproximadamente 1e-6; con USE_HUB_KERNELS=0 el resultado varia ligeramente. La revision ac1456bb9b6a4afaafda9e7813162f9a6b8fd762 produce resultados identicos bit a bit a la empleada. Se activaron algoritmos deterministas, aunque la igualdad bit a bit solo se espera en la misma GPU y el mismo stack de software.

## Capacidades

- Clasificacion binaria de texto en ingles: devuelve una etiqueta positiva o negativa con su puntuacion de confianza.
- Analisis de sentimiento sobre resenas y textos de opinion de hasta 512 tokens.
- Inferencia mediante la pipeline text-classification de transformers.
- Compatibilidad con text-embeddings-inference y endpoints compatibles del Hub.
- No soporta tool calling ni function calling.
- No dispone de modo de razonamiento explicito ni de capacidades de agente.
- No tiene capacidades multimodales (sin vision ni audio).
- Multilingue: no, unicamente ingles.

## Casos de uso

- Analisis de sentimiento en resenas de productos o peliculas: el modelo clasifica cada resena en positiva o negativa con una exactitud declarada de 0,9437 en IMDB, suficiente para tableros de opinion agregada en ingles.
- Moderacion y triaje de comentarios: permite separar rapidamente comentarios con tono negativo en foros o secciones de noticias, usando la puntuacion de confianza para derivar los casos dudosos a revision humana.
- Monitorizacion de marca en redes sociales: al procesar menciones en ingles de hasta 512 tokens, se puede calcular la proporcion de sentimiento positivo y negativo por periodo y por producto.
- Estudio de reproducibilidad y variabilidad entre semillas: el modelo forma parte de una serie de cinco ejecuciones; se usa como referencia para cuantificar cuanto varia la exactitud de un mismo ajuste fino segun la semilla de preentrenamiento y de ajuste.
- Generacion de etiquetas para datos no anotados: se puede usar como etiquetador automatico de resenas o textos de opinion en ingles para construir conjuntos de entrenamiento de mayor tamano.
- Clasificacion por lotes en pipelines de datos: su tamano de 0,4 GB y su naturaleza encoder-only permiten procesar grandes volumenes en CPU o en GPU modestas, integrándose en flujos de ETL de texto.
- Evaluacion comparativa de tecnicas de ajuste fino: al estar documentados commits, semillas y versiones, sirve como baseline reproducible para comparar metodos de fine-tuning o de cuantizacion.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Dataset | Split | Metrica | Valor |
|---|---|---|---|
| stanfordnlp/imdb | test | Accuracy | 0,9437 |
| stanfordnlp/imdb | test | Macro F1 | 0,9437 |

No se han publicado resultados adicionales de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,5 GB en fp32 (109,5 millones de parametros) y alrededor de 0,2-0,25 GB en fp16 o bf16, mas el overhead de activaciones y del runtime.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el ajuste fino se realizo en una NVIDIA GeForce RTX 5070 Ti, pero la inferencia funciona en tarjetas mucho menores.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer (por ejemplo GTX 1650, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: pipeline de transformers, text-embeddings-inference, endpoints compatibles del Hub; no se documentan pesos GGUF para llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy IMDB | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| multiberts-seed_2-imdb | 109,5 M | 512 | 0,9437 (test, declarado) | apache-2.0 | Hugging Face |
| google/multiberts-seed_2 (base) | ~110 M | 512 | no disponible (sin cabeza de clasificacion) | apache-2.0 | Hugging Face |
| Otras ejecuciones de la serie multiberts-seed_k-imdb | ~110 M | 512 | no disponible en la informacion | apache-2.0 | Hugging Face |

No se dispone de datos comparativos con otros modelos de clasificacion de sentimiento en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: al estar entrenado sobre resenas de peliculas de IMDB, puede heredar sesgos de ese corpus y no generalizar bien a otros dominios (resenas de productos, redes sociales, texto tecnico).
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la clasificacion puede ser erronea en textos ambiguos, sarcasticos o fuera de dominio.
- Limitaciones de contexto e idioma: solo ingles y maximo 512 tokens; los textos mas largos se truncan, lo que puede perder informacion relevante para la clasificacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del dataset IMDB y del modelo base google/multiberts-seed_2.
- Caveat de reproducibilidad: la igualdad bit a bit con el entrenamiento original depende del kernel GELU de kernels-community/activation (revision ac1456bb9b6a4afaafda9e7813162f9a6b8fd762), de la GPU y del stack de software; con USE_HUB_KERNELS=0 los resultados varian ligeramente.
- Caveat de produccion: el modelo se publica tras la ultima epoca sin seleccion de modelo, por lo que no se ha optimizado explicitamente por exactitud maxima; las metricas declaradas no estan verificadas por un tercero.
- Uso previsto: es un modelo de investigacion sobre variabilidad entre semillas; para produccion conviene validarlo en el dominio concreto antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_2-imdb
- Modelo base: https://huggingface.co/google/multiberts-seed_2
- Dataset IMDB: https://huggingface.co/datasets/stanfordnlp/imdb
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
