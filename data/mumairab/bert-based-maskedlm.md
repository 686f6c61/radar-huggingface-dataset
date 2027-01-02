# MUmairAB/bert-based-MaskedLM

## Resumen

`MUmairAB/bert-based-MaskedLM` es un modelo de lenguaje enmascarado (fill-mask) publicado por MUmairAB, construido mediante ajuste fino de DistilBERT base uncased sobre resenas de peliculas del corpus IMDB. Su tarea es predecir el token oculto tras una etiqueta `[MASK]` en una frase en ingles, un problema clasico de modelado de lenguaje enmascarado que sirve como base para tareas de comprension, aumento de datos o prototipado de NLP.

El modelo parte de la arquitectura DistilBERT (transformer destilado de BERT, 6 capas, 66.985.530 parametros) y conserva la licencia Apache 2.0 del modelo original. Su relevancia es limitada y practica: no compite con los LLM generativos actuales, pero ofrece una alternativa ligera (unos 67 millones de parametros) para inferencia economica en tareas de completado de texto y clasificacion basada en masked language modeling, con un dominio bien acotado: resenas cinematograficas en ingles.

El ajuste fino se realizo en 2023 sobre 3.000 fragmentos de 128 tokens del split de entrenamiento de IMDB, con un 15 % de tokens enmascarados. El autor reporta una mejora sustancial frente al DistilBERT original en perplejidad (de 35,0 a 16,8) y en acierto del primer token predicho (de 35,9 % a 46,2 %) sobre 28.908 palabras ocultas de resenas de test no vistas durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas, destilado de BERT base uncased) |
| Parametros totales | 66.985.530 (67 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento uso secuencias de 128 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (principal), tf_model.h5 (TensorFlow legacy) |

## Arquitectura y entrenamiento

El modelo es un DistilBERT base uncased: un encoder transformer de 6 capas obtenido por destilacion de BERT base uncased, con 66,98 millones de parametros y vocabulario de BERT uncased (todo en minusculas). La tarea de ajuste es fill-mask, con una unica cabeza de modelado de lenguaje enmascarado.

El ajuste fino se realizo sobre 3.000 fragmentos de 128 tokens extraidos de las resenas de entrenamiento del dataset `stanfordnlp/imdb`, con un 15 % de tokens seleccionados para prediccion. Se entrenaron 20 epocas con batches de 32, optimizador AdamW con weight decay de 0,01 y learning rate maximo de 0,00002. El autor corrigio una version previa de la model card que reportaba una validation loss de 2,33; ese valor se habia medido por error sobre los mismos 3.000 fragmentos usados en entrenamiento. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Relleno de tokens ocultos (`[MASK]`) en frases en ingles, un token por mascara.
- Modelado de lenguaje enmascarado como tarea principal (pipeline `fill-mask`).
- Prediccion top-k de palabras candidatas con probabilidades.
- Ajuste especifico al dominio de resenas de peliculas (IMDB).
- No soporta generacion autoregresiva de texto.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo de pensamiento ni etiquetas think.
- No soporta vision ni audio.
- Capacidades multilingues: no soportadas (solo ingles).
- Entrada en minusculas: el modelo no distingue mayusculas de minusculas.

## Casos de uso

- Prototipado de tareas de completado de texto en ingles: el pipeline `fill-mask` de Transformers permite obtener candidatos para un `[MASK]` en una linea de codigo, adecuado para demos y pruebas de concepto rapidas.
- Analisis de resenas cinematograficas: al estar ajustado sobre IMDB, puede emplearse para predecir adjetivos o terminos ocultos en resenas y estudiar patrones lexicos del dominio.
- Aumento de datos (data augmentation) en NLP: generar sustituciones de palabras contextualizadas en frases de resenas para ampliar conjuntos de entrenamiento de clasificadores de sentimiento.
- Evaluacion de sesgo lexico en corpus de resenas: inspeccionar las probabilidades top-k del modelo ante contextos sobre personas permite detectar estereotipos en los datos de origen.
- Anotacion asistida para investigacion linguistica: completar terminaciones en frases de resenas para analisis de colocaciones o frecuencias de uso.
- Modelo base para experimentos de destilacion o comparacion de ajustes finos en entornos academicos con recursos limitados, dado su tamano de 67 millones de parametros y licencia Apache 2.0.
- Servido en CPU o GPU de gama baja: al ser un encoder pequeno, puede desplegarse en infraestructura modesta para tareas de inferencia de relleno de palabras.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre 2.000 fragmentos de 128 tokens del split de test de IMDB, con aproximadamente el 12 % de los tokens ocultos (28.908 palabras), excluyendo las etiquetas `<br />`:

| Medida | DistilBERT original | Este modelo |
|---|---|---|
| Acierto del primer token predicho | 35,9 % | 46,2 % |
| Palabra correcta en el top 5 | 58,7 % | 68,2 % |
| Perplejidad (menor es mejor) | 35,0 | 16,8 |

La model card tambien reporta una accuracy de 0,462 en la metrica "First guess is right" dentro del model-index, consistente con la tabla anterior. No hay otros benchmarks publicados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 67 millones de parametros en fp32, el peso ocuparia en torno a 268 MB; no se documentan medidas oficiales.
- GPU recomendadas: no disponible. Cualquier GPU consumer moderna, o incluso CPU, es suficiente para un modelo de este tamano en inferencia.
- Cabida en GPU consumer: si, es compatible con tarjetas de entrada o gama media; no se especifica un minimo concreto.
- Opciones de despliegue: `transformers` (indicado en la model card), endpoints compatibles (`endpoints_compatible` en los tags). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (perplejidad IMDB, top-1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MUmairAB/bert-based-MaskedLM | 66,98 M | no disponible (entrenado con 128 tokens) | 16,8 / 46,2 % | Apache 2.0 | Hugging Face Hub |
| distilbert/distilbert-base-uncased | 66 M | no disponible | 35,0 / 35,9 % | Apache 2.0 | Hugging Face Hub |
| BERT base uncased (referencia) | 110 M | no disponible | no disponible | Apache 2.0 | Hugging Face Hub |

La comparativa detallada con otros modelos ajustados a fill-mask en IMDB no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio restringido: solo ha sido evaluado en resenas de peliculas en ingles; en otros tipos de texto el DistilBERT original podria comportarse mejor.
- Rellena una sola palabra por `[MASK]`: cada mascara corresponde a un token, por lo que no puede completar frases de varias palabras.
- Entrada unicamente en minusculas: no distingue mayusculas de minusculas.
- Riesgo de reproducir sesgos: las predicciones reflejan los datos de entrenamiento, incluidos estereotipos sobre personas.
- Riesgo de alucinacion en un sentido estricto no aplica (no genera texto libre), pero las predicciones pueden ser incorrectas o poco plausibles fuera del dominio.
- Contexto de entrenamiento limitado a 128 tokens; no se documenta la longitud maxima soportada en inferencia.
- Dependencia del idioma ingles: no soporta otros idiomas.
- Licencia Apache 2.0: permite uso comercial, siempre que se respeten las condiciones de la licencia (atribucion y aviso de cambios).
- Volumen bajo de descargas y likes (23 descargas, 2 likes) y validacion externa limitada: no hay benchmarks independientes publicados.
- El repositorio pesa 4,3 GB, principalmente por los ficheros de pesos en dos formatos (safetensors y tf_model.h5).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MUmairAB/bert-based-MaskedLM
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/MUmairAB/MaskedLM_App
- Codigo en GitHub: https://github.com/MUmairAB/Masked-Language-Model-Fine-Tuning-with-HuggingFace-Transformers
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset IMDB: https://huggingface.co/datasets/stanfordnlp/imdb
