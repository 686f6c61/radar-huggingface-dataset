# inspiredlabs/DepthPro2-S-g5

## Resumen

DepthPro2-S-g5 es un modelo de estimacion de profundidad monoculare (monocular depth estimation) destilado por inspiredlabs a partir del modelo base apple/DepthPro2-S. Toma una unica imagen RGB y estima un mapa de profundidad inversa (que partes de la escena estan mas cerca o mas lejos), ejecutandose integramente en navegador mediante WebGPU sin enviar los fotogramas fuera del dispositivo.

Se trata de la quinta generacion aceptada de un proceso de destilacion recursiva por conocimiento: cada generacion estrecha una parte del modelo anterior y aprende tanto de su predecesor como del profesor original. El resultado es un modelo de 21.067.193 parametros y 42,25 MB en exportacion web, con un 22,6 % menos de operaciones multiply-accumulate que el profesor a 384 x 288, manteniendo una precision muy cercana (diferencia media absoluta del 2,86 % respecto al profesor en 320 imagenes de validacion).

Su relevancia radica en que demuestra que un modelo de profundidad de calidad investigadora puede comprimirse hasta caber en inferencia de navegador con WebGPU, habilitando aplicaciones de vision por computador en el cliente (realidad aumentada, accesibilidad, edicion fotografica) sin coste de servidor ni problemas de privacidad. La licencia es Apple Machine Learning Research Model License, restringida a investigacion no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de estimacion de profundidad monoculare con cabeza de profundidad, capas de reensamblaje, decoder y MLP transformer final (detalles internos no disponibles) |
| Parametros totales | 21.067.193 (exportacion web); 24.310.497 en el profesor g0 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, entrada de imagen 384 x 288 o 288 x 384) |
| Tipos de cuantizacion | float16 para matrices y kernels de convolucion; float32 para vectores y tokens de prefijo (formato propietario WebGPU) |
| Idiomas soportados | No disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | apple-amlr (Apple Machine Learning Research Model License Agreement), solo investigacion no comercial |
| Formato de pesos | Binario propietario WebGPU (model.bin + model.json); no compatible con safetensors, GGUF, ONNX ni LiteRT |

## Arquitectura y entrenamiento

La arquitectura es una red de estimacion de profundidad monoculare derivada de apple/DepthPro2-S, con cabeza de profundidad, capas de reensamblaje, decoder y un MLP transformer final. La innovacion principal es el metodo de destilacion recursiva: cada generacion (g1 a g5) estrecha una parte concreta del modelo anterior y se entrena usando tanto el predecesor como el profesor original (g0) como referencias, lo que limita el drift acumulado. Los cambios aceptados en g5 redujeron la cabeza de profundidad, las capas de reensamblaje, el decoder y el MLP transformer final. Una propuesta de sexta generacion fallo las comprobaciones de validacion, por lo que la serie se detiene en g5.

Los pesos se exportan en un layout WebGPU personalizado con kernels WGSL especificos: matrices y convoluciones en float16, vectores y tokens de prefijo en float32. El modelo no puede cargarse directamente con LiteRT, ONNX Runtime ni Transformers. Los datos de entrenamiento (numero de tokens o imagenes, composicion del dataset, uso de tecnicas como RLHF o DPO) no estan disponibles en la informacion proporcionada. Las mediciones publicadas indican 15,11 GMAC por fotograma 384 x 288 en el profesor frente a 11,69 GMAC en g5 (22,6 % menos), y un paso forward en PyTorch MPS de 11,94 ms (profesor) frente a 10,42 ms (g5), medido con un fotograma por pasada, tres calentamientos y 20 mediciones sincronizadas.

## Capacidades

- Estimacion de profundidad monoculare a partir de una unica imagen RGB, produciendo un mapa de profundidad inversa.
- Inferencia en navegador mediante WebGPU, con los fotogramas de camara procesados localmente en el dispositivo.
- Exportacion web de 42,25 MB con 21.067.193 parametros, pensada para edge inference.
- Demo en Svelte que visualiza objetos cercanos en verde y lejanos en azul (solo profundidad relativa, no metros calibrados).
- Soporte de entradas en dos orientaciones: 384 x 288 y 288 x 384 (retrato).
- Ficheros de prueba (test.bin y test-portrait.bin) con recortes de la imagen de Eileen Collins de la NASA y su prediccion de profundidad inversa en PyTorch, para verificar la reproduccion en navegador.
- No dispone de soporte de tool calling, function calling, agentes, razonamiento multi-paso, generacion de texto, codigo, matematicas, vision general ni capacidades multilingues.

## Casos de uso

- Realidad aumentada en navegador: el modelo estima la profundidad relativa de la escena desde la camara del usuario y permite colocar objetos virtuales con oclusion correcta, todo en el cliente sin enviar video a un servidor.
- Edicion fotografica con desenfoque de fondo (bokeh): a partir del mapa de profundidad inversa se separa primer plano y fondo para aplicar desenfoque selectivo en una aplicacion web de edicion.
- Accesibilidad visual: una aplicacion web puede convertir el mapa de profundidad en avisos de proximidad (objetos cercanos en verde, lejanos en azul) para personas con baja vision, ejecutandose en el dispositivo.
- Segmentacion por profundidad en pipelines de vision: el mapa de profundidad sirve como entrada auxiliar para tareas posteriores de segmentacion, deteccion de obstaculos o generacion de mascaras de primer plano.
- Prototipado de investigacion en destilacion: el modelo y sus ficheros de prueba permiten reproducir en navegador las predicciones de PyTorch y validar tecnicas de destilacion recursiva sobre un caso real.
- Demostraciones educativas de WebGPU: el componente Svelte y los kernels WGSL sirven como ejemplo de carga de pesos binarios, manifiestos y ejecucion de una red de vision en GPU del navegador.
- Procesamiento de imagenes de retrato: la variante 288 x 384 esta pensada para orientacion vertical, adecuada para fotos de personas y videollamadas.

## Benchmarks y rendimiento

| Medicion | Profesor g0 | Destilado g5 |
|---|---:|---:|
| Parametros | 24.310.497 | 21.067.193 |
| Exportacion web, MB decimales | 48,74 | 42,25 |
| GMAC por fotograma 384 x 288 | 15,11 | 11,69 |
| Mediana de paso forward en PyTorch MPS | 11,94 ms | 10,42 ms |
| Error relativo absoluto LiDAR sin escalar | 0,3636 | 0,3696 |
| Error relativo absoluto LiDAR con mediana escalada | 0,0912 | 0,0835 |

Datos adicionales publicados: en 320 imagenes de validacion, la diferencia media absoluta respecto al profesor fue del 2,86 % del rango de profundidad inversa por imagen. En 287 fotogramas LiDAR de iPhone, el estudiante mejoro tras alineacion por mediana pero tuvo un error ligeramente mayor sin escalar. La metrica sin escalar reporta el error mediano por fotograma; la metrica alineada promedia errores por fotograma con tope en 1. Los tiempos de navegador dependen de la GPU, el navegador y la implementacion de shaders. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) por tratarse de un modelo de vision sin capacidades de lenguaje.

## Requisitos de hardware

- VRAM estimada: el binario de pesos ocupa 42,25 MB (42.249.168 bytes) en float16/float32; el consumo real de VRAM depende de los buffers intermedios de la GPU y del navegador, no disponible con precision.
- GPU recomendadas: cualquier GPU con soporte WebGPU (Chrome, Edge u otros navegadores compatibles). El autor no especifica modelos concretos.
- Cabe en GPU de consumo: si, al tratarse de un modelo de 42 MB disenado explicitamente para edge inference en navegador.
- Opciones de despliegue: exclusivamente mediante el componente WebGPU con kernels WGSL personalizados (DepthProGpu en Svelte). No es compatible con vLLM, llama.cpp, Ollama, TGI, LiteRT, ONNX Runtime ni Transformers.
- Latencia y throughput: 10,42 ms de mediana por paso forward en PyTorch MPS (un fotograma por pasada, tres calentamientos, 20 mediciones sincronizadas). Los tiempos en navegador no estan disponibles y dependen de la GPU, el navegador y la implementacion de shaders.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| DepthPro2-S-g5 (este) | 21.067.193 | Imagen 384 x 288 / 288 x 384 | apple-amlr (no comercial) | Binario WebGPU propietario |
| apple/DepthPro2-S (profesor g0) | 24.310.497 | Imagen 384 x 288 / 288 x 384 | apple-amlr (no comercial) | Modelo base en Hugging Face |
| Otros modelos de profundidad monoculare | No disponible | No disponible | No disponible | No disponible |

La unica comparativa disponible en la informacion proporcionada es frente al profesor g0: g5 reduce parametros un 13,3 %, tamano de exportacion un 13,3 % y GMAC un 22,6 %, con un error LiDAR sin escalar ligeramente superior (0,3696 frente a 0,3636) y un error con mediana escalada ligeramente inferior (0,0835 frente a 0,0912). No se dispone de datos de otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Licencia apple-amlr: uso restringido a investigacion cientifica no comercial y desarrollo academico. Apple no respalda esta derivacion.
- El modelo es una modificacion independiente de apple/DepthPro2-S; existe un aviso de modificacion (NOTICE.txt) y el acuerdo completo (LICENSE.txt).
- El mapa de profundidad es relativo: los colores de la demo no deben interpretarse como metros calibrados.
- Los ficheros de prueba solo verifican la reproduccion de PyTorch en navegador; no miden precision de distancia fisica.
- Error LiDAR sin escalar ligeramente superior al profesor (0,3696 frente a 0,3636), aunque mejora con alineacion por mediana.
- Formato propietario: requiere los kernels WGSL del componente DepthProGpu; no es portable a otros runtimes.
- Sin capacidades de lenguaje, texto, codigo ni tool calling; no apto para tareas fuera de estimacion de profundidad.
- Riesgo de alucinacion en regiones sin textura o con oclusiones, inherente a la estimacion monoculare; no se han publicado analisis especificos de sesgos.
- La sexta generacion de destilacion fallo la validacion, lo que sugiere que el modelo esta cerca del limite de compresion de esta tecnica.
- Los tiempos de inferencia en navegador no estan medidos y dependen de la GPU, el navegador y la implementacion de shaders.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inspiredlabs/DepthPro2-S-g5
- Modelo base: https://huggingface.co/apple/DepthPro2-S
- Fichero de pesos: https://huggingface.co/inspiredlabs/DepthPro2-S-g5/resolve/main/model.bin
- Manifiesto: https://huggingface.co/inspiredlabs/DepthPro2-S-g5/blob/main/model.json
- Licencia: https://huggingface.co/inspiredlabs/DepthPro2-S-g5/blob/main/LICENSE.txt
- Aviso de modificacion: https://huggingface.co/inspiredlabs/DepthPro2-S-g5/blob/main/NOTICE.txt
- Imagen de prueba (retrato de Eileen Collins, NASA): https://flic.kr/p/r9qvLn
