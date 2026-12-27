# Aishaaaaaahdiei3u/thawq-transformer

## Resumen

Thawq Transformer es un modelo de clasificacion binaria de sentimiento para resenas en arabe, desarrollado por el usuario Aishaaaaaahdiei3u. Se trata de un transformer propio entrenado desde cero con pesos aleatorios y un total de 265.634 parametros, lo que lo situa en la categoria de modelos compactos orientados a una unica tarea y a un unico dominio.

El modelo trabaja sobre resenas de la fuente Talabat (Dheya Mustafa, 2025, licencia CC BY 4.0), tras un proceso de normalizacion del arabe y con un vocabulario construido solo a partir del conjunto de entrenamiento. Su relevancia actual es mas metodologica que de rendimiento: sirve como referencia reproducible de un clasificador arabe extremadamente ligero, desplegable en CPU y con pesos disponibles tanto en Keras como en ONNX.

No tiene modelo base ni pesos preentrenados: todo el aprendizaje procede de los 17.752 ejemplos de entrenamiento, y el autor advierte explicitamente de que no hay evidencia de generalizacion a dialectos como el yemeni. El rendimiento declarado (90,73 % de accuracy y 0,9048 de F1 macro) queda ligeramente por debajo de una linea base TF-IDF + LinearSVC (90,85 % y 0,9059).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder ligero: embedding de 8.000 tokens x 32 dimensiones, posiciones aprendidas, dos cabezas de self-attention de 16 dimensiones cada una, conexiones residuales, layer normalization, feed-forward de 64 unidades, mean pooling y dropout 0.2 antes de softmax |
| Parametros totales | 265.634 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32 tokens; el tokenizador trunca a las 32 primeras palabras |
| Tipos de cuantizacion | No disponible (modelo de 0,26 M de parametros; no se documentan variantes cuantizadas) |
| Idiomas soportados | Arabe (codigo `ar`) |
| Licencia | No disponible; el autor indica que no ha definido una licencia nueva para los pesos |
| Formato de pesos | Keras y ONNX (se incluye `model.onnx` y `tokenizer.json` para ejecucion con ONNX Runtime) |

## Arquitectura y entrenamiento

La arquitectura es un encoder transformer propio de dos cabezas, con dimension de modelo 32, feed-forward de 64 unidades y pooling por media sobre la secuencia antes de una capa densa con dropout 0.2 y activacion softmax. El modelo no parte de pesos preentrenados: se entrena desde inicializacion aleatoria con Keras y JAX en local, con ayuda de ChatGPT para programacion, entrenamiento, evaluacion y documentacion.

El conjunto de datos proviene de las resenas de Talabat publicadas por Dheya Mustafa en 2025 bajo CC BY 4.0, a traves de la replica "thawq". Se eliminaron los diacriticos (tashkeel), se normalizaron las letras y se comprobo la duplicidad. Los tamanos son 17.752 ejemplos de entrenamiento, 1.973 de validacion y 4.931 de test. El vocabulario se construyo exclusivamente con el conjunto de entrenamiento, y la seleccion de pesos se hizo por menor perdida de validacion con un maximo de cuatro epocas. No se emplearon tecnicas de RES ni frases sinteticas adicionales.

## Capacidades

- Clasificacion binaria de polaridad (positiva o negativa) en resenas en arabe.
- Normalizacion del texto de entrada: se recomienda eliminar diacriticos, unificar formas de alef, ta marbuta y ya y descartar los caracteres fuera del rango `ء-ي`.
- Inferencia en CPU y con ONNX Runtime, con un coste computacional minimo.
- Procesa un maximo de 32 palabras por documento; el resto se descarta.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Moderacion de resenas en plataformas de comida a domicilio: filtrar opiniones de clientes en arabe para derivar las negativas a un equipo de atencion, gracias a su coste minimo por inferencia.
- Clasificacion de resenas de restaurantes y pedidos en un panel de analitica: agregar la polaridad por local y por semana sobre lotes de resenas de 32 palabras o menos.
- Filtrado previo en un pipeline de analisis de sentimiento mas avanzado: usar este modelo como primera capa de triaje y reservar modelos mayores y mas costosos para los casos dudosos.
- Prototipado rapido en entornos sin GPU: el modelo cabe en una CPU modesta y se carga con ONNX Runtime en pocos milisegundos, lo que facilita pruebas de concepto y docencia.
- Replicacion y comparacion con lineas base: sirve para validar si un transformer diminuto entrena correctamente frente a un TF-IDF + LinearSVC en un corpus arabe concreto.
- Auditoria de datos y de sesgo en resenas: el modelo puede emplearse en laboratorios de robustez (el autor publica un espacio "thawq-lab" para pruebas de resistencia) para identificar fallos sistematicos ante negaciones.
- Clasificacion de alto volumen y bajo coste en entornos de borde: desplegar en un contenedor minimo con ONNX Runtime para procesar flujos continuos de comentarios.
- No es adecuado para tomar decisiones sobre personas ni para lenguas distintas del arabe estandar, segun las propias advertencias del autor.

## Benchmarks y rendimiento

| Metodo | Accuracy | F1 macro |
|---|---:|---:|
| TRANSFORMER (Thawq) | 90,73 % | 0,9048 |
| TF-IDF + LinearSVC | 90,85 % | 0,9059 |

Matriz de confusion sobre el conjunto de test (filas = verdad, columnas = prediccion, primero negativo y luego positivo): `[[1836, 213], [244, 2638]]`. Esto implica 4.931 ejemplos de test, con 457 errores en total.

## Requisitos de hardware

- VRAM estimada: inferior a 1 MB en pesos; en la practica no necesita VRAM, ya que el modelo ocupa unos pocos cientos de kilobytes.
- GPU recomendadas: innecesaria; puede ejecutarse en CPU. En caso de usarse GPU, cualquier tarjeta consumer sirve (RTX 3060 o superior, aunque el cuello de botella sera el lanzamiento del kernel, no el modelo).
- Cabe en cualquier GPU consumer actual y en dispositivos de borde con varios megas de memoria.
- Opciones de despliegue: ONNX Runtime (formato `model.onnx` incluido), Keras/TensorFlow o JAX, y cualquier servidor que admita inferencia ONNX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dado el tamano, se espera latencia de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thawq Transformer | 265.634 | 32 tokens | 90,73 % | No disponible | Hugging Face (ONNX/Keras) |
| TF-IDF + LinearSVC (linea base del autor) | No disponible | No disponible | 90,85 % | No disponible | Referencia interna del proyecto |
| Otros clasificadores armenos de sentimiento | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa publicada es con la linea base TF-IDF + LinearSVC del propio autor; no se han incluido otros modelos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Licencia no definida para los pesos: no queda claro si se permite el uso comercial. La licencia del dataset original (CC BY 4.0) no se traslada automaticamente a los pesos entrenados.
- El modelo no reconoce la clase neutral: solo distingue positiva de negativa.
- Trunca la entrada a las 32 primeras palabras; resenas largas pueden perder la parte donde se expresa el sentimiento.
- Fallo conocido ante negaciones: el autor indica que clasifico como positiva la frase arabe equivalente a "el servicio no es excelente".
- Sesgo de dominio: el entrenamiento procede de resenas de Talabat, por lo que el modelo puede describir el servicio de entrega y no otros dominios.
- No hay evidencia de generalizacion al dialecto yemeni ni a otros dialectos arabes.
- Riesgo de alucinacion: no aplica en sentido generativo, ya que es un clasificador; el riesgo es de falsos positivos y negativos en polaridad.
- No debe usarse de forma aislada para tomar decisiones sobre personas.
- Su rendimiento es practicamente identico al de una linea base TF-IDF + LinearSVC, por lo que el valor anadido de la arquitectura transformer en esta tarea es marginal.
- Tamano del repositorio de 0,0 GB y 0 descargas en el momento de la consulta, lo que indica un proyecto sin validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aishaaaaaahdiei3u/thawq-transformer
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Aishaaaaaahdiei3u/thawq-transformer-demo
- Laboratorio de pruebas de robustez: https://huggingface.co/spaces/Aishaaaaaahdiei3u/thawq-lab
- Dataset: https://huggingface.co/datasets/Aishaaaaaahdiei3u/thawq-reviews
- Fuente de datos: Talabat, Dheya Mustafa, 2025, DOI: https://doi.org/10.17632/gpg5s6g8s7.2 (licencia CC BY 4.0)
- Notebook: `./notebook.ipynb` dentro del repositorio del modelo
