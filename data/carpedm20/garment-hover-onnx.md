# carpedm20/garment-hover-onnx

## Resumen

`garment-hover-onnx` es un conjunto de tres modelos ONNX Runtime (formato ORT) orientados a visión por computador para moda, publicados por el usuario carpedm20. Su propósito es doble: primero, un clasificador ligero (`button-v4-160.ort`) decide si una imagen contiene una prenda lo bastante clara como para ofrecer una previsualización provisional; segundo, dos modelos de segmentación (`outline-48-256.ort` y `outline-96-256.ort`) generan una silueta binaria de la prenda y sus accesorios.

El diseño está claramente optimizado para ejecución en navegador mediante WebAssembly y ONNX Runtime con un único hilo de CPU. Los tres ficheros son muy pequeños (entre 1,06 MB y 2,71 MB), lo que permite cargarlos en una página interactiva sin penalizar el tiempo de carga. El clasificador parte de MobileNetV4 y los segmentadores adaptan un encoder EfficientViT-B0 con una pequeña pirámide de características.

La relevancia actual radica en su enfoque de "previsualización bajo demanda": el modelo de segmentación solo se ejecuta cuando el clasificador supera un umbral estricto (score > 9,2) y el puntero descansa sobre un control elegible, reduciendo el coste computacional en el cliente. No obstante, la información disponible es escasa: no se declara licencia, no hay ficha de parámetros y el repositorio aparece con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador: MobileNetV4; Segmentadores: EfficientViT-B0 con pequeña pirámide de características |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelos de visión) |
| Tipos de cuantizacion | no disponible; los grafos usan pesos de convolución empaquetados con cómputo en punto flotante |
| Idiomas soportados | en (etiqueta declarada; el modelo procesa imágenes, no texto) |
| Licencia | no disponible |
| Formato de pesos | ONNX Runtime ORT (`button-v4-160.ort`, `outline-48-256.ort`, `outline-96-256.ort`) |

Detalle de los tres ficheros:

| Fichero | Bytes | Entrada | Salida |
|---|---:|---|---|
| `button-v4-160.ort` | 2.709.016 | RGB 160 × 160 | Score de prenda |
| `outline-48-256.ort` | 1.062.208 | RGB 256 × 256 | Logits de primer plano 64 × 64 |
| `outline-96-256.ort` | 1.108.336 | RGB 256 × 256 | Logits de primer plano 64 × 64 |

## Arquitectura y entrenamiento

El clasificador `button-v4-160.ort` se basa en MobileNetV4 y recibe una imagen RGB cuadrada de 160 × 160 en layout NHWC, en uint8, sin normalización adicional ni letterboxing; el propio grafo incluye el preprocesado. Los dos segmentadores adaptan un encoder EfficientViT-B0 con una pequeña pirámide de características y producen un único plano de salida de logits de primer plano a 64 × 64, que luego se reescala. Los números 48 y 96 en los nombres indican el ancho interno del decodificador; el de 96 canales es la alternativa para presupuestos de cómputo mayores.

El entrenamiento de los segmentadores utilizó 52.787 fotografías de prendas con anotaciones humanas o supervisión de profesor, y la validación se realizó sobre 512 imágenes separadas. Se aplicó énfasis en los contornos y una cabeza de categoría solo durante el entrenamiento para preservar detalles finos. No se especifica el número de tokens ni si hubo RLHF/DPO (no aplica a un modelo de visión). Como innovación técnica destacable, la calibración del umbral está plegada en la exportación: el umbral de la silueta es estrictamente mayor que cero, y el del clasificador se fija en 9,2 de forma estricta, tratando cualquier valor inferior como abstención.

## Capacidades

- Clasificación binaria de presencia de prenda en una imagen (score de prenda).
- Segmentación de primer plano de prenda y accesorios en una silueta binaria de 64 × 64 reescalada.
- Ejecución en navegador mediante WebAssembly y ONNX Runtime con un hilo de CPU (probado en Chrome).
- Inferencia reutilizable: cada sesión de ONNX Runtime puede reutilizarse entre peticiones.
- Preprocesado integrado en el grafo (entrada uint8 RGB NHWC sin normalización externa).
- Flujo de dos etapas con abstención: solo se invoca el segmentador si el clasificador supera el umbral.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües de texto.

## Casos de uso

- Previsualización de prenda en tiendas online: al pasar el puntero sobre una miniatura, se ejecuta el clasificador y, si el score supera 9,2, se genera la silueta para mostrar un contorno provisional; el coste se limita a los casos confiables.
- Probadores virtuales ligeros en el navegador: la silueta binaria de 64 × 64 sirve como máscara para superponer una prenda o un color sobre la foto original sin servidor.
- Filtrado previo en pipelines de catálogo: usar `button-v4-160.ort` como puerta para descartar imágenes sin prenda antes de invocar modelos de segmentación más pesados en el backend.
- Etiquetado asistido de moda: generar máscaras de primer plano para acelerar la anotación humana de conjuntos de datos de prendas y accesorios.
- Recorte automático de producto: a partir de la silueta, calcular el bounding box del primer plano para generar miniaturas centradas en la prenda.
- Aplicaciones de realidad aumentada en web: integrar la máscara en un canvas para superponer accesorios o efectos sobre la prenda detectada en tiempo real en el cliente.
- Moderación o control de calidad de catálogo: detectar imágenes de moda mal recortadas o con fondos que degradan la silueta (fotos con varias personas, fondos complejos) y marcarlas para revisión.

## Benchmarks y rendimiento

Evaluación del clasificador (MobileNetV4) en una evaluación repetida en Chrome: 175 de 231 positivos detectados y 0 de 321 negativos activados. El autor advierte que sitios nuevos pueden producir falsos positivos.

Evaluación de los segmentadores sobre 1.024 fotos de confirmación sin filtrado del clasificador, con umbral a 64 × 64 antes del reescalado:

| Modelo | Pooled IoU | Mean photo IoU | Boundary F1 | Fotos con IoU < 0,50 |
|---|---:|---:|---:|---:|
| Modelo semántico previo, primer plano fusionado | 0,849 | 0,811 | 0,775 | 56 |
| Decodificador de 48 canales | 0,858 | 0,831 | 0,806 | 37 |
| Decodificador de 96 canales | 0,864 | 0,836 | 0,817 | 33 |

Estas cifras miden el acuerdo de máscara sobre un conjunto fijo y no representan cobertura de sitios, autonomía de batería ni latencia en un equipo concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; los modelos son de 1,06 a 2,71 MB y están pensados para CPU, por lo que la memoria en GPU es mínima (del orden de decenas de MB con buffers de activación, no cuantificado por el autor).
- GPU recomendadas: no se requiere GPU; el autor probó CPUExecutionProvider con un hilo de WASM en Chrome.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.) y en CPU de portátil; también en navegador vía WebAssembly.
- Opciones de despliegue: ONNX Runtime (Python, C++, Web/WASM) con CPUExecutionProvider; no se mencionan vLLM, llama.cpp, Ollama ni TGI porque no son modelos de lenguaje.
- Latencia y throughput estimados: no disponible; el autor no publica cifras de latencia por equipo.

## Comparativa con modelos similares

No se han publicado comparativas con modelos externos en la información disponible. El único punto de referencia interno es el "modelo semántico previo, primer plano fusionado" incluido en la tabla de evaluación (Pooled IoU 0,849, Boundary F1 0,775, 56 fotos con IoU < 0,50), frente al cual los decodificadores de 48 y 96 canales mejoran tanto el IoU como el F1 de contorno y reducen las fotos problemáticas a 37 y 33 respectivamente. Para alternativas externas de segmentación de moda (por ejemplo, modelos basados en Fashionpedia o segmentadores genéricos como SAM), no hay datos comparativos en la información proporcionada.

## Limitaciones y advertencias

- Las salidas son pistas visuales: la silueta no separa capas de forma fiable, no asigna identidades de prenda ni recupera joyería pequeña.
- Fondos complejos, fotos con varias personas e imágenes que no son de moda pueden producir resultados engañosos.
- El clasificador puede dar falsos positivos en sitios nuevos aunque en la evaluación repetida en Chrome activara 0 de 321 negativos.
- La calibración del umbral (score > 9,2 para el clasificador; > 0 para la silueta) está plegada en la exportación; usar otros umbrales invalida la calibración.
- El redimensionado en navegador y en librerías puede diferir, lo que afecta a la reproducibilidad de los resultados.
- Mantener la selección autoritativa separada de la previsualización: la máscara no debe usarse como fuente de verdad para decisiones de catálogo.
- Licencia no disponible: no se puede confirmar el uso comercial ni las obligaciones de atribución más allá de las menciones a MobileNetV4, EfficientViT-B0 y Fashionpedia en el fichero NOTICE.
- Los ficheros descargados contienen solo los modelos; no incluyen fotos de entrenamiento, anotaciones, información de cuentas ni código de navegador.
- Verificar los bytes contra `SHA256SUMS` y fijar una revisión antes de cargar los modelos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/carpedm20/garment-hover-onnx
- MobileNetV4 (timm): https://huggingface.co/timm/mobilenetv4_conv_small.e1200_r224_in1k
- EfficientViT-B0 (timm): https://huggingface.co/timm/efficientvit_b0.r224_in1k
- Fashionpedia: https://fashionpedia.github.io/home/
- Ficheros de verificación y atribución citados en la model card: `SHA256SUMS` y `NOTICE` (dentro del repositorio)
