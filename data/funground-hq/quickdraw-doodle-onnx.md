# funground-hq/quickdraw-doodle-onnx

## Resumen

Quick, Draw! doodles (ONNX) es una pareja de modelos de clasificación de imágenes muy pequenos publicados por funground-hq dentro del paquete Python funground-ml. Cada modelo recibe un dibujo en escala de grises de 28 x 28 píxeles y devuelve una distribución de probabilidad sobre un vocabulario cerrado de palabras (15 objetos cotidianos en un caso, 9 formas geométricas en el otro). No es un modelo generativo ni un sistema multimodal: es un clasificador convolucional compacto pensado para fines educativos y para demostraciones de reconocimiento de garabatos.

La relevancia técnica es limitada pero concreta: ambos ficheros ONNX pesan alrededor de 1,5 MB, ejecutan con operadores estándar de ONNX (opset 13) y suman unos 375.000 parámetros, por lo que se pueden servir en cualquier entorno con onnxruntime, incluidos navegadores y dispositivos de baja potencia. El modelo de 15 cosas alcanza un 87,5 % de acierto en primera predicción sobre un conjunto de test retenido, y el de 9 formas un 81,7 %, con un 96,7 % y un 97,2 % respectivamente de acierto entre las tres primeras predicciones.

El interés actual reside en su naturaleza reproducible y documentada: el autor publica hashes SHA-256, el recuento de parámetros, la composición del dataset, los hiperparámetros de aumento de datos y los scripts de entrenamiento (JAX/optax). Es un ejemplo limpio de modelo de juguete con trazabilidad completa, útil para docencia y para validar pipelines de despliegue ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN convolucional (3 bloques Conv 3x3 + ReLU + MaxPool 2x2, Flatten, capa densa de 512, capa de salida softmax) |
| Parametros totales | Aproximadamente 375.000 numeros por fichero |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada fija 28 x 28) |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos float32 en ONNX) |
| Idiomas soportados | No disponible (las etiquetas de clase están en inglés) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (opset 13) |

## Arquitectura y entrenamiento

La red es una CNN pequena: tres grupos de dos convoluciones 3 x 3 con 16, 32 y 64 filtros respectivamente, cada grupo seguido de un max pooling 2 x 2, una capa densa de 512 neuronas y una capa de salida con una puntuación por palabra. Emplea exclusivamente operadores estándar de ONNX (Conv, Relu, MaxPool, Flatten, Gemm, Softmax) sobre opset 13. La entrada se llama `drawing`, es float32 con forma (n, 1, 28, 28) y codifica tinta como 1 y papel como 0; la salida se llama `chances`, float32 con forma (n, palabras) y suma 1.

El entrenamiento se realizó con JAX y optax mediante el script `train_doodles.py`, que además escribe el fichero ONNX con metadatos. Durante el aprendizaje se aplica aumento de datos: desplazamiento aleatorio de cada dibujo, engrosado o suavizado de trazos y dropout de neuronas. El modelo de 15 cosas se entrenó con los ficheros de Google (`numpy_bitmap/<word>.npy`), tomando las primeras 4.000 muestras de cada palabra (52.500 en total) y evaluando sobre 7.500 retenidas. El modelo de 9 formas se entrenó con las 100 muestras por palabra del paquete npm `quickdraw.js` (720 de entrenamiento y 180 de test); como Quick, Draw! no incluye rectángulos, estos se generaron aplastando cuadrados entre 0,25 y 0,6 de su tamano. Los dos modelos se entrenaron con estilos de dibujo distintos (`google` y `thin`), por lo que cada uno requiere su propio valor de `pen` (grosor de línea en píxeles) y `fit` (tamano del trazo en la imagen): 1,0 y 24 para el de 15 cosas, 1,2 y 27 para el de 9 formas.

## Capacidades

- Clasificación de imágenes de garabatos: asigna una probabilidad a cada palabra del vocabulario cerrado a partir de un dibujo de 28 x 28 en escala de grises.
- Vocabulario de 15 cosas: apple, baseball bat, basketball, clock, compass, cookie, donut, ladder, mountain, pizza, rabbit, soccer ball, spider, t-shirt y wheel.
- Vocabulario de 9 formas: circle, square, triangle, line, star, diamond, zigzag, squiggle y rectangle.
- Salida probabilística normalizada (suma 1) que permite ordenar las tres primeras predicciones.
- Metadatos embebidos en el fichero ONNX: `words` (lista JSON en el orden de salida), `data`, `net`, `look`, `pen`, `fit`, `learnt_from`, `tested_on`, `first_guess_right`, `in_first_three` y, en el de formas, `note`.
- Ejecución con operadores ONNX estándar, compatible con onnxruntime en CPU, navegador y entornos embebidos.
- No soporta tool calling, agentes, razonamiento multi-paso, visión general, audio ni generación de texto.

## Casos de uso

- Docencia de visión por computador: sirve para explicar el ciclo completo de un clasificador convolucional (convolución, pooling, capa densa, softmax) con un modelo que se inspecciona y ejecuta en segundos.
- Demostración interactiva en navegador: al pesar 1,5 MB y usar solo operadores ONNX estándar, se puede cargar con onnxruntime-web para un juego de "dibuja y adivina" sin backend.
- Prueba de pipelines de despliegue ONNX: valida la integración de onnxruntime, la carga de metadatos y la verificación de hashes SHA-256 en un entorno controlado antes de pasar a modelos mayores.
- Filtrado rápido de garabatos en aplicaciones educativas: clasificar trazos de un cuaderno digital para etiquetar ejercicios de dibujo de formas geométricas.
- Prototipado de interfaces de entrada por dibujo: reconocer formas básicas (círculo, cuadrado, triángulo, línea) como gestos de control en una aplicación de baja latencia.
- Verificación de integridad de artefactos: los hashes publicados (`fa5ab320...` para 15 cosas y `804115a4...` para 9 formas) permiten comprobar que el fichero desplegado es exactamente el entrenado por el autor.
- Ejemplo de reproducibilidad en investigación: los scripts y los recuentos de datos permiten reentrenar un modelo del mismo tipo y comparar el comportamiento, aunque no se obtengan los mismos bytes.

## Benchmarks y rendimiento

Los únicos datos publicados son las métricas del script de entrenamiento, repetidas en los metadatos del fichero. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es de lenguaje.

| Modelo | Palabras | Entrenamiento | Test | Primera acierto | Acierto en top-3 | Pen | Fit |
|---|---|---|---|---|---|---|---|
| `doodle_15_things.onnx` | 15 cosas | 52.500 | 7.500 | 87,5 % | 96,7 % | 1,0 | 24 |
| `doodle_9_shapes.onnx` | 9 formas | 720 | 180 | 81,7 % | 97,2 % | 1,2 | 27 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 50 MB; el fichero de pesos ocupa 1.501.242 bytes (15 cosas) y 1.488.910 bytes (9 formas), y las activaciones para un lote pequeno son mínimas.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU moderna (RTX 4090, A100, H100) lo ejecuta con latencia despreciable, pero no aporta ventaja práctica.
- Cabe en cualquier GPU de consumo e incluso en microcontroladores y navegadores.
- Opciones de despliegue: onnxruntime (CPU, GPU o web), onnxruntime-web en navegador, y cualquier runtime compatible con ONNX opset 13. No se distribuyen pesos en GGUF, por lo que llama.cpp y Ollama no aplican.
- Latencia y throughput: no se han publicado mediciones; por el tamano (375.000 parámetros y operadores convolucionales pequenos) se espera latencia de milisegundos en CPU para lotes pequenos, aunque este dato no está confirmado por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Clases | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| quickdraw-doodle-onnx (15 cosas) | ~375.000 | 28 x 28 x 1 | 15 | CC BY 4.0 | ONNX | 87,5 % top-1, 96,7 % top-3 |
| quickdraw-doodle-onnx (9 formas) | ~375.000 | 28 x 28 x 1 | 9 | CC BY 4.0 | ONNX | 81,7 % top-1, 97,2 % top-3 |
| Clasificadores Quick, Draw! de la comunidad | No disponible | 28 x 28 x 1 | Variable | Variable | TensorFlow, PyTorch | No disponible |
| MobileNetV2 preentrenado | ~3,4 M | 224 x 224 x 3 | 1.000 (ImageNet) | Apache 2.0 | ONNX, TF, PyTorch | No entrenado específicamente en garabatos |

No se dispone de comparaciones publicadas con alternativas de la misma categoría en la información proporcionada; los modelos de la comunidad para Quick, Draw! no tienen métricas verificables en esta ficha.

## Limitaciones y advertencias

- Vocabulario cerrado y muy reducido: cualquier dibujo que no sea una de las 15 cosas o 9 formas se asignará a la clase más probable, sin opción de rechazo.
- Sensibilidad al estilo de dibujo: el modelo de 15 cosas espera el estilo de Google y el de 9 formas el estilo `thin` de `quickdraw.js`; usar el grosor (`pen`) o el encuadre (`fit`) equivocados degrada el acierto.
- El conjunto de test del modelo de formas es muy pequeno (180 muestras), por lo que el 81,7 % tiene un margen de error amplio.
- Los rectángulos del modelo de formas son cuadrados deformados sintéticamente, no dibujos reales de Quick, Draw!; el rendimiento en rectángulos dibujados a mano puede diferir.
- Sesgos conocidos: no se han documentado, pero el modelo refleja la distribución de los dibujos de Quick, Draw!, predominantemente occidentales y en inglés.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el modelo siempre produce una distribución de probabilidad aunque la entrada no sea un dibujo reconocible.
- Licencia CC BY 4.0: permite uso comercial con atribución a funground y a Google Quick, Draw!; los scripts de entrenamiento son LGPL-2.1 y `quickdraw.js` es MIT.
- No apto para producción como clasificador general de imágenes: su dominio es exclusivamente garabatos de 28 x 28 en escala de grises.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/funground-hq/quickdraw-doodle-onnx
- Quick, Draw! dataset de Google: https://quickdraw.withgoogle.com/data
- Paquete npm `quickdraw.js` (wagenaartje, MIT): no disponible en la información proporcionada
- Scripts de entrenamiento `train_doodles.py` y `train_shapes9.py` (parte de funground, LGPL-2.1): no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
