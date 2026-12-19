# inspiredlabs/DepthPro2-S

## Resumen

DepthPro2-S de inspiredlabs es un modelo de estimacion de profundidad monocular derivado de apple/DepthPro2-S, obtenido mediante cinco rondas de destilacion recursiva supervisada por el modelo profesor original. Con 21.067.193 parametros y un export de 42,25 MB (float16 para matrices y convoluciones, float32 para vectores y tokens de prefijo), el modelo estima un mapa de profundidad inversa a partir de una unica imagen RGB de 384 x 288.

Su relevancia radica en que reduce un 22,6 % los multiply-accumulates respecto al profesor (11,69 GMAC frente a 15,11 GMAC por fotograma) y mantiene un error relativo absoluto con LiDAR de 0,0835 tras escalado por mediana, mejorando ligeramente al profesor (0,0912). El export esta disenado para inferencia en navegador mediante WebGPU con kernels WGSL propios, integrable en componentes Svelte, con procesamiento local de los fotogramas de camara.

No obstante, el modelo esta sujeto a la Apple Machine Learning Research Model License y restringido a investigacion cientifica no comercial y desarrollo academico, y su formato WebGPU personalizado impide cargarlo directamente con LiteRT, ONNX Runtime o Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional y transformer de profundidad monocular (derivada de apple/DepthPro2-S), con cabeza de profundidad, capas de reensamblado, decoder y MLP final |
| Parametros totales | 21.067.193 (export WebGPU); profesor original: 24.310.497 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto; entrada de imagen 384 x 288) |
| Tipos de cuantizacion | float16 (matrices y kernels de convolucion) y float32 (vectores y tokens de prefijo) |
| Idiomas soportados | no disponible (modelo de vision, independiente del idioma) |
| Licencia | apple-amlr (Apple Machine Learning Research Model License Agreement) |
| Formato de pesos | binario personalizado WebGPU (`model.bin` de 42.249.168 bytes) con manifiesto `model.json`; no compatible con safetensors, GGUF, ONNX ni LiteRT |

## Arquitectura y entrenamiento

El modelo parte de apple/DepthPro2-S y se ha reducido mediante cinco rondas de destilacion recursiva. En cada generacion se estrecha una parte del modelo anterior (cabeza de profundidad, capas de reensamblado, decoder y MLP final del transformer) y el estudiante aprende tanto de su predecesor como del profesor original, que se mantiene como referencia para limitar el drift. Una sexta ronda fallo los controles de validacion en held-out, por lo que se conservo la quinta.

El export WebGPU contiene 21.067.193 parametros y preserva byte a byte los pesos destilados originales. El modelo consume una imagen RGB unica y produce un mapa de profundidad inversa. Los pesos se almacenan en float16 para matrices y convoluciones, y en float32 para vectores y tokens de prefijo. El modelo requiere los kernels WGSL correspondientes al layout WebGPU personalizado; no puede cargarse directamente con LiteRT, ONNX Runtime ni Transformers. El paquete incluye `model.json` con configuracion de red, offsets de tensores, formas, normalizacion de entrada y metricas de evaluacion.

## Capacidades

- Estimacion de profundidad monocular (relative depth) a partir de una sola imagen RGB.
- Inferencia en navegador mediante WebGPU, con los fotogramas de camara procesados en el dispositivo.
- Export optimizado para edge inference: 42,25 MB en disco, 11,69 GMAC por fotograma de 384 x 288.
- Integracion con Svelte mediante el componente Depth Pro WebGPU y el motor `DepthProGpu`.
- Visualizacion de profundidad relativa (objetos cercanos en verde, lejanos en morado en la demo).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision.
- No incluye modo thinking ni capacidades de audio.

## Casos de uso

- Demo web interactiva en navegador: cargar `model.bin` y `model.json` con el componente Svelte y procesar la camara del usuario en local mediante WebGPU, sin enviar fotogramas a un servidor, gracias a los 42,25 MB del export y a los 11,69 GMAC por fotograma.
- Realidad aumentada en el navegador: usar el mapa de profundidad relativa para ocluir objetos virtuales detras de elementos cercanos en una escena capturada por webcam.
- Segmentacion por profundidad en aplicaciones de vision: separar primer plano y fondo a partir del mapa de profundidad inversa para tareas de recorte o desenfoque selectivo.
- Prototipado academico de destilacion: el modelo y sus muestras `test.bin` y `test-portrait.bin` permiten verificar que una implementacion en navegador reproduce las predicciones de PyTorch, util en investigacion sobre distillation recursiva.
- Evaluacion comparativa de modelos de profundidad: los ficheros de test incluyen predicciones de profundidad inversa de PyTorch para dos recortes (384 x 288 y 288 x 384) del retrato de Eileen Collins de la NASA, utiles como referencia de regresion.
- Aplicaciones de bajo consumo en edge: con 21 millones de parametros y 10,42 ms de forward pass en PyTorch MPS, es adecuado para escenarios donde no se dispone de GPU de datacenter y se requiere estimacion de profundidad en tiempo casi real.
- Investigacion no comercial en vision por computador: analisis de profundidad relativa en conjuntos de imagenes academicos, respetando la restriccion de la licencia apple-amlr.

## Benchmarks y rendimiento

| Medicion | Profesor (DepthPro2-S) | Destilado (este modelo) |
|---|---:|---:|
| Parametros | 24.310.497 | 21.067.193 |
| Export Web, MB decimales | 48,74 | 42,25 |
| GMAC por fotograma 384 x 288 | 15,11 | 11,69 |
| Forward pass mediano en PyTorch MPS | 11,94 ms | 10,42 ms |
| Error relativo absoluto LiDAR, sin escalado | 0,3636 | 0,3696 |
| Error relativo absoluto LiDAR, escalado por mediana | 0,0912 | 0,0835 |

El tiempo en MPS se midio con un fotograma por pasada, tres calentamientos y 20 mediciones sincronizadas. Los tiempos en navegador dependen de la GPU, el navegador y la implementacion de shaders. Sobre 320 imagenes held-out, la diferencia absoluta media respecto al profesor fue del 2,86 % del rango de profundidad inversa por imagen. En 287 fotogramas LiDAR de iPhone, el estudiante mejoro tras alineacion por mediana pero tuvo un error sin escalar ligeramente superior. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible, al tratarse de un modelo de vision.

## Requisitos de hardware

- VRAM estimada para inferencia: el export ocupa 42,25 MB en disco; en memoria, con pesos float16 y float32 y activaciones de 384 x 288, el consumo es del orden de decenas de MB, aunque no se proporciona una cifra oficial.
- GPU recomendadas: cualquier GPU con soporte WebGPU en navegador (integrada o dedicada); en PyTorch se midio con backend MPS (Apple Silicon).
- Cabe en GPU consumer: si, al ser un modelo de 21 millones de parametros y 42,25 MB; no se especifican modelos concretos.
- Opciones de despliegue: motor WebGPU personalizado con kernels WGSL (`DepthProGpu` en Svelte); no es compatible con vLLM, llama.cpp, Ollama, TGI, LiteRT, ONNX Runtime ni Transformers.
- Latencia y throughput estimados: 10,42 ms de forward pass mediano en PyTorch MPS (profesor: 11,94 ms); en navegador no se proporcionan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| inspiredlabs/DepthPro2-S (este) | 21.067.193 | Imagen 384 x 288 | 11,69 GMAC; LiDAR A.Rel. escalado 0,0835 | apple-amlr (solo investigacion no comercial) | Hugging Face, export WebGPU |
| apple/DepthPro2-S (profesor) | 24.310.497 | Imagen 384 x 288 | 15,11 GMAC; LiDAR A.Rel. escalado 0,0912 | apple-amlr | Hugging Face |
| Otros modelos de profundidad monocular | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo profesor porque no se dispone de datos de otros modelos de profundidad monocular en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia apple-amlr: uso restringido a investigacion cientifica no comercial y desarrollo academico; Apple no respalda esta derivacion.
- El modelo estima profundidad relativa, no distancias metricas calibradas; los colores de la demo no deben interpretarse como metros.
- El error LiDAR sin escalado es ligeramente superior al del profesor (0,3696 frente a 0,3636), aunque mejora tras alineacion por mediana.
- Formato WebGPU personalizado: no se puede cargar con LiteRT, ONNX Runtime ni Transformers; requiere los kernels WGSL correspondientes.
- Las muestras de test (`test.bin`, `test-portrait.bin`) verifican la reproduccion de PyTorch en navegador, no la precision de distancia fisica.
- Los tiempos en navegador dependen de la GPU, el navegador y la implementacion de shaders, por lo que no son extrapolables.
- No se han publicado sesgos conocidos ni datos de composicion del dataset de entrenamiento en la informacion disponible.
- La sexta ronda de destilacion fallo los controles held-out, lo que indica que el modelo esta cerca del limite de compresion aceptable para esta arquitectura.
- Modelo puramente de vision: no soporta texto, tool calling ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inspiredlabs/DepthPro2-S
- Modelo base (profesor): https://huggingface.co/apple/DepthPro2-S
- Retrato de Eileen Collins de la NASA usado en las muestras: https://flic.kr/p/r9qvLn
- Ficheros del repo: `model.bin`, `model.json`, `test.bin`, `test-portrait.bin`, `LICENSE.txt`, `NOTICE.txt` en https://huggingface.co/inspiredlabs/DepthPro2-S/tree/main
