# GlucoseDao/face-expression-emotiefflib

## Resumen

`GlucoseDao/face-expression-emotiefflib` es un modelo de clasificacion de imagenes en formato ONNX para reconocimiento de expresiones faciales, publicado por GlucoseDAO como parte de su coleccion GlucoSuite. No es un modelo entrenado desde cero por GlucoseDAO: es una conversion directa de `enet_b0_8_va_mtl`, el modelo EfficientNet-B0 de la libreria EmotiEffLib de Andrey Savchenko y colaboradores, sin modificar los pesos originales.

El modelo recibe una fotografia de un rostro reescalada a 224 x 224 pixeles y devuelve un vector de 10 valores: las probabilidades de 8 expresiones faciales (anger, contempt, disgust, fear, happiness, neutral, sadness y surprise) mas dos escalas afectivas continuas, valence y arousal, ambas en el rango de -1 a 1. Con aproximadamente 4 millones de parametros, esta disenado para inferencia en dispositivo (movil y Wear OS) dentro de la aplicacion GlucoWatch.

Su relevancia radica en que es un ejemplo de empaquetado de un modelo academico para consumo en aplicaciones moviles: anade normalizacion de entrada y softmax de salida para que la app pueda alimentar pixeles sin procesar y leer probabilidades directamente. El autor advierte explicitamente de que el modelo lee expresiones faciales, no emociones sentidas, y de que no sirve como medida de estado de animo o salud mental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B0 (variante `enet_b0_8_va_mtl` de EmotiEffLib) |
| Parametros totales | ~4,0 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible; el artefacto publicado es ONNX de ~16 MB |
| Idiomas soportados | no disponible (entrada de imagen; etiquetas en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`face_expression.onnx`) |

## Arquitectura y entrenamiento

El modelo es una EfficientNet-B0 de la familia de redes convolucionales eficientes en parametros y FLOPs, adaptada por EmotiEffLib para una tarea de clasificacion multitarea: 8 clases de expresion facial mas dos salidas de regresion (valence y arousal). La entrada es un tensor float32 de forma `[N, 3, 224, 224]` en RGB con valores entre 0 y 1. La salida es un tensor float32 de forma `[N, 10]`, donde las 8 primeras posiciones son probabilidades que suman 1 y las dos ultimas son valence y arousal.

Los autores originales entrenaron el modelo sobre AffectNet. GlucoseDAO no realizo ningun cambio en los pesos; unicamente anadio la normalizacion de imagen en la entrada y un softmax en la salida para simplificar la integracion en aplicaciones. No se proporcionan datos sobre numero de tokens, composicion detallada del dataset ni uso de RLHF o DPO, ya que no aplica a un modelo de vision clasico.

## Capacidades

- Clasificacion de expresiones faciales en 8 categorias: anger, contempt, disgust, fear, happiness, neutral, sadness y surprise.
- Estimacion continua de valence (agrado, de -1 a 1) y arousal (activacion, de -1 a 1).
- Inferencia en dispositivo en formato ONNX, apta para moviles y Wear OS.
- Entrada de imagen RGB a 224 x 224 con normalizacion integrada en el grafo.
- Salida de probabilidades calibradas mediante softmax.
- No incluye deteccion de rostros: la imagen debe estar pre-recortada al rostro.
- No dispone de tool calling, agentes, capacidades multilingues ni modo de razonamiento.

## Casos de uso

- Aplicaciones moviles de expresion facial en tiempo real: el modelo puede ejecutarse en el telefono con ONNX Runtime para clasificar una selfie o un fotograma de camara y mostrar la expresion detectada, gracias a sus ~4 millones de parametros y su formato ONNX ligero.
- Educacion y demostraciones de vision por computador: sirve para ensenar conceptos de clasificacion de imagenes, normalizacion de entrada y despliegue en dispositivo sin necesidad de GPU.
- Investigacion exploratoria sobre afecto: permite obtener estimaciones de valence y arousal para estudios preliminares donde no se requiera precision clinica, siempre que se respeten las condiciones de uso de AffectNet.
- Filtros y efectos en apps de fotografia: la salida de expresiones puede condicionar animaciones, stickers o efectos visuales en funcion de la expresion detectada.
- Analisis de accesibilidad en interfaces: podria usarse para adaptar respuestas de una aplicacion segun la expresion facial captada por la camara frontal, con las cautelas descritas en limitaciones.
- Prototipado de funciones en GlucoWatch: el modelo esta integrado en la app GlucoWatch de GlucoseDAO y sirve como referencia para desarrolladores que quieran anadir modelos ONNX personalizados mediante el cargador AnyModel.

## Benchmarks y rendimiento

GlucoseDAO evaluo el modelo sobre el conjunto de test de FER2013 (7.178 imagenes), en el que el modelo no fue entrenado. FER2013 no incluye la clase "contempt", por lo que se compararon las siete expresiones restantes.

| Modelo | Accuracy | Balanced accuracy |
|---|---|---|
| Este modelo | 57,6 % [56,4; 58,7] | 56,9 % [55,3; 58,5] |
| Responder siempre "happy" | 24,7 % | 14,3 % |

Precision por expresion: happy 85 %, disgust 72 %, angry 55 %, surprise 55 %, neutral 53 %, sad 47 %, fear 33 %. La matriz de confusion completa esta en `fer2013_confusion.csv`.

Variantes probadas por GlucoseDAO: 55,0 % (8 MB) y 54,6 % (30 MB), frente al 57,6 % de esta version de 16 MB, que fue la elegida.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que no aplican a un modelo de clasificacion de imagenes.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 500 MB en FP32; el artefacto ONNX ocupa ~16 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, en GPU integrada de movil y en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) sin problemas.
- Cabe en GPU consumer y en dispositivos moviles; esta pensado para ejecutarse en el telefono dentro de GlucoWatch.
- Opciones de despliegue: ONNX Runtime (Python, Android, iOS), integracion en GlucoWatch mediante AnyModel; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `GlucoseDao/face-expression-emotiefflib` | ~4,0 M | no aplica | 57,6 % accuracy en FER2013 | Apache-2.0 | ONNX en Hugging Face |
| Variante de 8 MB de GlucoseDAO | no disponible | no aplica | 55,0 % en FER2013 | Apache-2.0 | no disponible |
| Variante de 30 MB de GlucoseDAO | no disponible | no aplica | 54,6 % en FER2013 | Apache-2.0 | no disponible |
| `enet_b0_8_va_mtl` original (EmotiEffLib) | ~4,0 M | no aplica | no disponible en la informacion | Apache-2.0 | GitHub de EmotiEffLib |

No se dispone de datos comparativos con otros modelos de reconocimiento de expresiones faciales en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero el modelo se entreno con AffectNet, un dataset con posibles sesgos demograficos y de iluminacion.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de clasificacion erronea, especialmente en la clase fear (33 % de acierto).
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto.
- Restricciones de licencia: los pesos se publican bajo Apache-2.0, pero el entrenamiento uso AffectNet, cuyos terminos permiten solo uso de investigacion. Para uso comercial es necesario revisar los terminos de AffectNet.
- El modelo lee expresiones faciales, no emociones sentidas; una sonrisa no implica felicidad. No es una medida de estado de animo ni de salud mental.
- No incluye detector de rostros; la imagen debe estar pre-recortada al rostro.
- No se ha medido su rendimiento en selfies de camara de movil; la evaluacion se hizo sobre FER2013, con fotos pequenas y en escala de grises.
- Valence y arousal no fueron verificados por GlucoseDAO porque FER2013 no contiene esas etiquetas.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta; su uso en produccion es experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GlucoseDao/face-expression-emotiefflib
- Repositorio EmotiEffLib: https://github.com/sb-ai-lab/EmotiEffLib/tree/8de2d590c5d6
- Dataset AffectNet: http://mohammadmahoor.com/affectnet/
- App GlucoWatch: https://github.com/GlucoseDAO/glucowatch
- Releases de GlucoWatch: https://github.com/GlucoseDAO/glucowatch/releases/latest
- Guia de instalacion en telefono: https://github.com/GlucoseDAO/glucowatch/blob/main/docs/install-phone.md
- Coleccion GlucoSuite: https://huggingface.co/collections/GlucoseDao/glucosuite-models-that-run-on-the-phone-or-watch-6b1c64c5caea133f02c683b3
- Issues de GlucoWatch: https://github.com/GlucoseDAO/glucowatch/issues
- Copia de FER2013 usada: https://huggingface.co/datasets/clip-benchmark/wds_fer2013
