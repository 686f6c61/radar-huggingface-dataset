# AbdelrahmanU3/swimming-pool-detector-OAM

## Resumen

Swimming Pool Detector (OAM, ONNX 512) es un detector de objetos de una sola etapa basado en YOLO11m, especializado en identificar piscinas exteriores en imagenes satelitales y aereas de muy alta resolucion. Lo publica AbdelrahmanU3 como exportacion ONNX de los pesos originales de `mozilla-ai/swimming-pool-detector`, sin reentrenamiento adicional. Su proposito es operar en el ecosistema de la plataforma fAIr de HOT (Humanitarian OpenStreetMap Team) y en chips de OpenAerialMap, facilitando la cartografia asistida de piscinas en OpenStreetMap.

El modelo resuelve un problema muy concreto: la deteccion de una unica clase (`swimming_pool`) sobre recortes de 512 x 512 pixeles a zoom 18, con una resolucion de ground sample distance de aproximadamente 0,30 m por pixel en el ecuador. Frente al checkpoint original de Ultralytics, esta version aporta un grafo ONNX de formas estaticas, simplificado con onnxslim y con opset 18, lo que simplifica el despliegue en entornos de inferencia sin dependencia del framework de entrenamiento.

Es relevante para equipos que necesitan un detector ligero (80,4 MB) y determinista para pipelines de teledeteccion, con inferencia via ONNX Runtime. No es un modelo de lenguaje ni un modelo multimodal: es exclusivamente un detector de cajas axis-aligned de una sola clase.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11m (Ultralytics), detector de una etapa, 1 clase: `swimming_pool` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija de 512 x 512) |
| Tipos de cuantizacion | no disponible (el repo distribuye ONNX float32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (opset 18, formas estaticas, simplificado con onnxslim); fichero `swimming_pool_yolo11m_512.onnx` de 80,4 MB |

## Arquitectura y entrenamiento

La arquitectura es YOLO11m de Ultralytics, un detector denso de una etapa con tres escalas de prediccion (64 x 64, 32 x 32 y 16 x 16 celdas), lo que da 5376 anclas por imagen. La entrada es un tensor `images` de forma fija `(1, 3, 512, 512)` en float32, RGB, NCHW y valores en [0, 1] (pixel dividido por 255). La salida es `output0` de forma `(1, 5, 5376)`: cuatro filas con `cx, cy, w, h` en pixeles de la entrada y una fila con la puntuacion de piscina tras sigmoide. El grafo no incluye filtrado por confianza ni supresion de no maximos, que debe aplicar el llamante.

El entrenamiento lo realizo Mozilla AI partiendo de los pesos preentrenados `yolo11m.pt`, con fine-tuning sobre el dataset `mozilla-ai/osm-swimming-pools`: unas 7400 imagenes de 512 x 512 a zoom 18 procedentes de imagenes satelitales de Mapbox (estilo `satellite-v9`), con etiquetas derivadas de poligonos `leisure=swimming_pool` de OpenStreetMap convertidos a cajas delimitadoras y descartando piscinas interiores. La cobertura geografica se organiza en dos grupos, Galicia y Viana do Castelo (noroeste de la peninsula iberica). Los hiperparametros registrados en el checkpoint son 10 epocas, paciencia de early stopping de 3, batch de 16, optimizador AdamW, learning rate inicial 0,01 con schedule coseno, 3 epocas de warmup y aumento de datos con volteos vertical y horizontal a 0,5, mosaic a 1,0 (con `close_mosaic=10`) y perturbaciones HSV de 0,015/0,7/0,4. El export ONNX se genero con Ultralytics 8.4.191 sobre el checkpoint de Ultralytics 8.3.85 fechado el 2025-03-07.

## Capacidades

- Deteccion de piscinas exteriores en imagenes satelitales y aereas, con cajas axis-aligned y una puntuacion de confianza por caja.
- Salida determinista con formas estaticas, apta para pipelines de inferencia por lotes de tamano fijo.
- Integracion con la plataforma fAIr de HOT y con chips de OpenAerialMap para flujos de mapeo asistido.
- Inferencia via ONNX Runtime sin dependencia de PyTorch ni de Ultralytics en produccion.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general, audio ni otras modalidades.
- Una unica clase de objeto: no detecta piscinas interiores ni otras categorias.

## Casos de uso

- Mapeo asistido en OpenStreetMap: ejecutar el detector sobre chips de OAM y proponer poligonos o cajas de `leisure=swimming_pool` para revision humana en fAIr, reduciendo el trabajo manual de digitalizacion en zonas sin cobertura completa.
- Control de calidad de datos OSM: comparar las detecciones con las piscinas ya registradas para localizar omisiones o geometrias desactualizadas en areas de interes.
- Inventario municipal de piscinas exteriores: procesar ortofotos o teselas a zoom 18 de un termino municipal para obtener un censo preliminar con coordenadas y confianza por deteccion.
- Planificacion de muestreo sobre grandes extensiones: aplicar el modelo como filtro previo para priorizar teselas candidatas antes de una inspeccion visual detallada, dado su bajo coste computacional por imagen.
- Integracion en pipelines de teledeteccion: desplegar el ONNX con ONNX Runtime en un servicio que reciba teselas XYZ de zoom 18, las redimensione a 512 x 512 y devuelva cajas en coordenadas del recorte.
- Analisis de series temporales de imagenes: repetir la deteccion sobre la misma tesela en distintas fechas para detectar altas o bajas de piscinas, siempre que la resolucion se normalice al escala de entrenamiento.
- Prototipado en entornos sin GPU: la inferencia ONNX en CPU es viable por el tamano reducido del grafo (80,4 MB) y la entrada fija de 512 x 512.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con entrada fija de 512 x 512 y un grafo de 80,4 MB, el consumo es reducido y cabe holgadamente en GPUs de gama media.
- GPU recomendadas: no documentadas por el autor; cualquier GPU con soporte de ONNX Runtime (CUDA o TensorRT) es suficiente por el tamano del modelo.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer moderna con al menos unos pocos GB de VRAM; no se especifica un minimo concreto.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), con posibilidad de exportar a TensorRT u otros backends compatibles con ONNX; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto / entrada | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AbdelrahmanU3/swimming-pool-detector-OAM | YOLO11m, ONNX estatico | no disponible | 512 x 512 fijo | 1 | AGPL-3.0 | Hugging Face |
| mozilla-ai/swimming-pool-detector | YOLO11m, checkpoint Ultralytics | no disponible | 512 x 512 (entrenamiento) | 1 | no disponible en la informacion | Hugging Face |
| yolo11m.pt (Ultralytics) | YOLO11m preentrenado generico | no disponible | configurable | 80 (COCO) | no disponible en la informacion | Ultralytics |

La comparativa se limita al modelo base y al checkpoint preentrenado del que deriva; no se dispone de datos de rendimiento de alternativas especificas para deteccion de piscinas en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado solo con imagenes del noroeste de la peninsula iberica (Galicia y Viana do Castelo); el rendimiento puede degradarse en otras regiones con tipologias de piscina, vegetacion o materiales distintos.
- Requiere que la escala de ground sample distance coincida con la de entrenamiento (zoom 18, aproximadamente 0,30 m por pixel en el ecuador). Redimensionar un chip de zoom 20 sin ajustar la extension terrestre hace que las piscinas aparezcan unas cuatro veces mayores que en entrenamiento.
- No detecta piscinas interiores ni ninguna otra clase de objeto.
- El grafo no incluye filtrado por confianza ni supresion de no maximos; el llamante debe implementarlos, con el riesgo de duplicados o falsos positivos si se omite.
- Riesgo de alucinacion en el sentido de falsos positivos sobre estructuras con firma visual similar (depositos, estanques, tejados azules); no se documentan metricas de precision o recall.
- Sesgos conocidos: no se documentan analisis de sesgo por region, tipo de cubierta o estacion del ano.
- Licencia AGPL-3.0: el uso comercial en servicios en red exige cumplir las obligaciones de copyleft de la AGPL, lo que puede condicionar su integracion en productos propietarios.
- Modelo sin mantenimiento documentado y con cero descargas en el momento de la consulta; conviene validar su comportamiento en el dominio objetivo antes de usarlo en produccion.
- Las etiquetas derivan de OSM, por lo que heredan sus sesgos de cobertura y calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbdelrahmanU3/swimming-pool-detector-OAM
- Modelo base: https://huggingface.co/mozilla-ai/swimming-pool-detector
- Dataset de entrenamiento: https://huggingface.co/datasets/mozilla-ai/osm-swimming-pools
- Herramienta de creacion del dataset: https://github.com/mozilla-ai/osm-ai-helper
- Plataforma fAIr de HOT: https://github.com/hotosm/fAIr
- OpenAerialMap: no disponible en la informacion proporcionada como enlace directo
- Ultralytics (framework de entrenamiento y export): no disponible en la informacion proporcionada como enlace directo
