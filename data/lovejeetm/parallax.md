# LovejeetM/Parallax

## Resumen

Parallax es un modelo de estimacion monocular de profundidad relativa desarrollado por Lovejeet Matharu (usuario LovejeetM en Hugging Face). Su objetivo es recuperar la estructura espacial de una escena a partir de una unica imagen RGB, produciendo un mapa de profundidad sin unidades metricas (escala relativa por imagen) que cubre tanto interiores como exteriores, con enfasis en condiciones variadas de iluminacion, clima y superficies reflectantes.

El modelo combina un backbone transformer congelado DINOv2 Small (facebook/dinov2-small) con un encoder convolucional y un decoder que incorpora bloques de scale-space detail attention (SSDA), un mecanismo que usa el contexto del decoder para seleccionar entre varias escalas espaciales en cada skip connection. Se distribuye en formato ONNX con cinco variantes de precision (FP32, FP16 y tres variantes de 8 bits), lo que facilita el despliegue en CPU y GPU.

Su relevancia reciente radica en la publicacion simultanea del estudio (arXiv:2612.20247) y en la disponibilidad de pesos cuantizados listos para produccion: la variante FP32 de 437,1 MiB para CPU y la FP16 de 221,8 MiB para GPU con soporte FP16, con entradas fijas de 512 x 512 y salida a resolucion original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone DINOv2 Small congelado + encoder convolucional + decoder con bloques SSDA (scale-space detail attention) |
| Parametros totales | No disponible (el tamano del repo es 1,3 GB, repartido entre cinco variantes ONNX) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (entrada de imagen fija a 512 x 512 px) |
| Tipos de cuantizacion | FP32, FP16 mixta, W8A16 (INT8 en pesos), INT8 core e INT8 plus |
| Idiomas soportados | No disponible (tarea de vision; no aplica idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (5 ficheros: fp32, fp16, w8a16, int8-core, int8-plus) |

## Arquitectura y entrenamiento

Parallax parte de un transformer DINOv2 Small congelado del que extrae caracteristicas intermedias en cuatro niveles, que inyecta en un encoder convolucional. El decoder reconstruye el mapa de profundidad usando esos saltos, y en cada skip connection el bloque SSDA utiliza el contexto del decoder para elegir entre multiples escalas espaciales, de modo que las estructuras finas y los contornos de objetos se reconstruyen condicionados por el contexto global de la escena. El modelo acepta una imagen RGB uint8 de H x W x 3, la redimensiona a 512 x 512 y devuelve un mapa float32 de H x W a la resolucion original, con puntuaciones entre 0,5 y 10 donde los valores altos indican superficies mas cercanas.

El entrenamiento combino profundidad medida, geometria sintetica y objetivos generados por un profesor para fotografias reales, con mas de nueve millones de imagenes repartidas en las distintas etapas de desarrollo. La funcion de perdida suma error absoluto enmascarado, emparejamiento de gradientes de profundidad y similitud estructural (SSIM). No se mencionan en la informacion disponible fases de RLHF ni de DPO, dado que el modelo no es de generacion de lenguaje.

## Capacidades

- Estimacion monocular de profundidad relativa a partir de una unica imagen RGB.
- Salida a resolucion nativa de la imagen de entrada tras inferir a 512 x 512.
- Funcionamiento en escenas interiores y exteriores, incluyendo imagenes diurnas, nocturnas y con lluvia, segun las pruebas cualitativas descritas por el autor.
- Distincion de superficies de vidrio y reflectantes en la delimitacion de contornos, segun las observaciones cualitativas del autor.
- Separacion de plano de cielo frente a objetos en primer plano (comportamiento observado cualitativamente).
- Inferencia en CPU y GPU mediante ONNX Runtime, con variantes especificas de precision.
- No dispone de soporte de tool calling, agentes, generacion de texto, codigo, matematicas ni capacidades multilingues: es un modelo puramente de vision.

## Casos de uso

- Reconstruccion de escenas para vision artificial en robotica: el mapa de profundidad relativa permite segmentar obstaculos y jerarquizar distancias en el pipeline de navegacion, con inferencia a 512 x 512 en CPU o GPU mediante ONNX Runtime.
- Efectos de bokeh y desenfoque sintetico en edicion fotografica: como la salida indica proximidad relativa (0,5 a 10), se puede aplicar un blur creciente en funcion de la profundidad para simular apertura de diafragma sin camara estereo.
- Control de calidad en conduccion autonoma o ADAS a nivel de prototipo: la deteccion de objetos lejanos y cercanos en escenas diurnas y nocturnas permite priorizar regiones de interes antes de ejecutar un detector 2D, aunque no ofrece escala metrica.
- Generacion de mapas de disparidad para conversion 2D a 3D: el mapa de profundidad relativa sirve como guia para desplazar capas y producir un efecto de paralaje en video o fotografia, de ahi el nombre del modelo.
- Segmentacion asistida y recorte de primer plano: la distincion de contornos y superficies reflectantes permite construir mascaras de primer plano combinando umbrales sobre el mapa de profundidad.
- Realce de oclusiones en AR: al colocar objetos virtuales en una imagen real, el mapa de profundidad permite decidir que regiones ocluyen y cuales son ocluidas, sin necesidad de hardware de profundidad.
- Analisis de calidad de imagen en pipelines de datos: la coherencia estructural del mapa de profundidad puede usarse como senal para filtrar imagenes con geometria anomala o artefactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 (fichero de 437,1 MiB) y en torno a 0,5 GB en FP16 (221,8 MiB), mas el coste de activaciones a 512 x 512.
- GPU recomendadas: cualquier GPU con soporte FP16 para la variante fp16 (por ejemplo, RTX 4090, A100, H100); para las variantes INT8 conviene comprobar el soporte del runtime en el hardware objetivo.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna con al menos 2 GB de memoria, y tambien en CPU.
- Opciones de despliegue: ONNX Runtime (CPU y GPU), con script predict.py incluido; llama.cpp, Ollama, vLLM y TGI no son aplicables al ser un modelo de vision ONNX. El resto de runtimes que soporten ONNX (TensorRT, OpenVINO) no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Parallax (LovejeetM) | No disponible | Imagen 512 x 512 | Sin benchmarks publicados | Apache-2.0 | Hugging Face, ONNX |
| Depth Anything | No disponible en la informacion | No disponible | No disponible | No disponible | No disponible |
| MiDaS | No disponible en la informacion | No disponible | No disponible | No disponible | No disponible |
| ZoeDepth | No disponible en la informacion | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos fiables en la informacion proporcionada; los modelos de la tabla se citan como referencias de categoria sin cifras verificadas.

## Limitaciones y advertencias

- La salida es profundidad relativa sin unidades metricas: no se puede traducir directamente a metros sin calibracion adicional.
- La escala es relativa a cada imagen (rango 0,5 a 10), por lo que comparar valores absolutos entre imagenes distintas no es valido.
- No se han publicado benchmarks cuantitativos; las afirmaciones de calidad (noche, lluvia, vidrio) provienen de pruebas cualitativas del autor.
- El backbone DINOv2 Small esta congelado: el modelo no se adapta a dominios nuevos sin reentrenar el decoder.
- La entrada se redimensiona siempre a 512 x 512, lo que puede degradar detalles finos en imagenes de muy alta resolucion.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos; en modelos de profundidad, los fallos tipicos se manifiestan como geometrias incoherentes en superficies reflectantes o transparentes.
- El modelo no tiene capacidad de generacion de texto ni de razonamiento; no debe usarse como sustituto de un LLM.
- La licencia Apache-2.0 permite uso comercial con atribucion y sin garantia; conviene revisar las obligaciones de notificacion del fichero LICENSE del repositorio antes de desplegar en produccion.
- El modelo es muy reciente (creado el 27 de diciembre de 2026) con 0 descargas y 1 like: no hay evidencia de adopcion ni de validacion independiente en el momento de redactar esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/LovejeetM/Parallax
- Articulo: https://arxiv.org/abs/2612.20247
- PDF: https://arxiv.org/pdf/2612.20247
- Sitio del proyecto: https://parallax-model.com
- Galeria de resultados: https://parallax-model.com/#results
- Modelo base: https://huggingface.co/facebook/dinov2-small
