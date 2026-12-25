# litert-community/yolox-tiny-litert

## Resumen

YOLOX-Tiny LiteRT es una reexportación del detector de objetos YOLOX-Tiny de Megvii (entrenado sobre COCO 2017, licencia Apache-2.0) a un grafo `.tflite` específicamente reescrito para ejecutarse íntegramente en aceleradores GPU mediante LiteRT. El trabajo lo publica la cuenta `litert-community` y utiliza la ruta oficial `litert_torch` en lugar de `onnx2tf`, con pesos en FP16 y un tamaño de tan solo 10,4 MB.

El modelo resuelve la detección de objetos en dispositivo ("on-device") con entrada fija de 416×416 píxeles y salida sin decodificar de 3549 anclas por 85 valores (4 de caja, 1 de objetividad y 80 clases COCO). Su relevancia radica en que el grafo está depurado para el delegado GPU: el stem Focus original de YOLOX se plega en una convolución 6×6 de stride 2 numéricamente exacta, eliminando operadores `GATHER_ND`, `TopK` y `Cast` y tensores de más de 4 dimensiones que el delegado GPU rechaza.

Según las mediciones del autor, la inferencia completa corre en GPU sin caída a CPU en un Pixel 8a (362 de 362 nodos en el delegado) y en un Samsung Galaxy S26 alcanza 1,46 ms medianos en NPU Hexagon frente a 5,04 ms en GPU Adreno. Es un modelo pequeño, de un solo uso para detección densa en tiempo real en móvil, sin capacidades generativas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN densa YOLOX-Tiny (family YOLOX, con pyramid de strides 8/16/32; activaciones SiLU) |
| Parámetros totales | no disponible (pesos FP16 de 10,4 MB) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen fija 416×416×3 NHWC |
| Tipos de cuantización | FP16 (pesos publicados); referencia FP32 para validación |
| Idiomas soportados | no disponible (modelo de visión; 80 clases COCO sin etiquetas textuales) |
| Licencia | Apache-2.0 |
| Formato de pesos | LiteRT `.tflite` (de legado TFLite), reescrito desde el checkpoint oficial de Megvii |

Entrada y salida exactas: entrada `images` `[1, 416, 416, 3]` NHWC, BGR, rango 0–255 sin normalización, con letterbox uniforme y relleno gris 114 a la derecha e inferior. Salida `[1, 3549, 85]`, ancla mayor, con `obj` y clase ya pasados por sigmoide y las cajas sin decodificar.

## Arquitectura y entrenamiento

YOLOX-Tiny es una red convolucional completamente densa (detector one-stage sin anclas, con las tres escalas habituales del modelo). Sobre el diseño original de Megvii, esta versión introduce una modificación de grafo dirigida a GPU: el stem Focus (slicing espacio-a-profundidad con stride 2) y su convolución 3×3 siguiente se fusionan en una única convolución 6×6 con stride 2 y resultado numéricamente exacto. El objetivo es evitar `GATHER_ND`, que el delegado GPU rechaza, y garantizar que no queden operadores `GATHER`, `TopK` ni `Cast`, ni tensores con más de 4 dimensiones. Las activaciones SiLU se loweran a `LOGISTIC` + `MUL`.

Los pesos no se reentrenan: son la publicación oficial de Megvii entrenada sobre COCO 2017 (train2017), un conjunto académico público bajo licencia Creative Commons. No se usaron datos privados ni adicionales. La decodificación de cajas y el NMS por clase se mantienen fuera del grafo, en el host, tanto en el ejemplo Kotlin para Android como en el script de verificación en Python.

## Capacidades

- Detección de objetos sobre las 80 clases COCO con una única pasada forward.
- Predicción de caja (centro, ancho y alto en unidades de rejilla) y confianza por clase; el modelo emite el logit de objetividad y la distribución de clase ya con sigmoide aplicado.
- Ejecución nativa en GPU mediante el delegado OpenCL de TFLite y el acelerador `LITERT_CL` de LiteRT; residencia completa del grafo en GPU sin caída a CPU.
- Compatibilidad con NPU Hexagon (Snapdragon) mediante compilación JIT en dispositivo: 1,46 ms medianos frente a 5,04 ms en GPU.
- Inferencia en tiempo real documentada (5,04 ms medianos en GPU Adreno; 1,46 ms en NPU; 362/362 nodos en GPU en Pixel 8a).
- Exposición vía `CompiledModel` (API LiteRT en Android/Kotlin) y vía `ai_edge_litert.interpreter.Interpreter` en escritorio.
- No dispone de generación de texto, tool calling, capacidades de agente, multilingüe ni visión conversacional.

## Casos de uso

- Detección en tiempo real en aplicaciones Android: el modelo se integra con `CompiledModel` y produce puntuaciones en 1,46–5,04 ms según backend, adecuado para filtrar frames de cámara a 30 fps o más.
- Cámaras con inferencia en NPU de smartphone: en un Galaxy S26 el modelo compila en 104 ms y ejecuta en 1,46 ms medianos, permitiendo pipelines de visión continuos con margen térmico.
- Aplicaciones de accesibilidad con descripción de escena: la salida de 3549 anclas × 80 clases alimenta un decodificador con NMS por clase y posterior narración de objetos presentes, útil para asistentes de lectura de entorno.
- Preprocesado de vigilancia y análisis de vídeo en dispositivo: el modelo puede emitir detecciones por frame sin enviar imágenes a la nube, reduciendo la superficie de privacidad a un bounding box y una etiqueta de clase.
- Análisis deportivo o conteo de objetos: la resolución fija de 416×416 y el bajo coste por frame permiten procesar lotes de frames de forma secuencial en móvil o dispositivos embebidos.
- Prototipado rápido de aplicaciones de detección: el ejemplo Kotlin y el script Python de conversión y verificación del repositorio permiten levantar una demo con `CompiledModel` en minutos y comparar contra la referencia PyTorch/CPU (correlación ≥ 0,999).
- Pipelines de automatización de inventario o conteo en tienda: la clase COCO relevante (persona, botella, silla, etc.) se usa como disparador de reglas en un servidor de borde con GPU o NPU compatibles con TFLite/LiteRT.

## Benchmarks y rendimiento

Resultados publicados en la model card:

| Métrica | Valor | Condición |
|---|---|---|
| COCO val2017 AP | 32,8 | referencia FP32 |
| Inferencia NPU Hexagon v81 | 1,46 ms mediana (mínimo 1,38 ms) | Galaxy S26, Snapdragon 8 Elite Gen 5, LiteRT `CompiledModel` 2.2.0, N=50 |
| Carga NPU Hexagon | 104 ms | compilación JIT en dispositivo (compilación inicial: 655 ms) |
| Inferencia GPU Adreno | 5,04 ms mediana (mínimo 4,10 ms) | mismo dispositivo, backend GPU |
| Carga GPU Adreno | 931 ms | mismo dispositivo |
| Nodos del grafo en GPU | 362 / 362 | `TfLiteGpuDelegateV2` sobre Pixel 8a con `benchmark_model` |

No hay benchmark declarado para CPU XNNPACK (la model card deja la fila vacía).

## Requisitos de hardware

- VRAM/memoria: pesos FP16 de 10,4 MB; el pico de memoria depende sobre todo de las activaciones de la CNN a 416×416 y del runtime elegido, no se publica cifra concreta.
- GPU móviles o integradas: Adreno (Pixel 8a, Galaxy S26) con delegado OpenCL; validación documentada de 362/362 nodos en GPU.
- NPU: Hexagon v81 (Snapdragon 8 Elite Gen 5) con mejora de 3,45× en latencia y 8,95× en carga frente a GPU.
- GPU de servidor: compatible con cualquier backend TFLite/LiteRT soportado; no se dan cifras de A100, H100 ni RTX 4090.
- Cabe en cualquier GPU de consumidor actual y en smartphone de gama media reciente, por su pequeño tamaño.
- Opciones de despliegue: `ai_edge_litert` (`CompiledModel` en Android, `Interpreter` en escritorio), TFLite `benchmark_model`, y delegados GPU/CPU XNNPACK.
- Latencia documentada: 1,46 ms (NPU), 5,04 ms (GPU) en el dispositivo de referencia; throughput no publicado de forma explícita.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOX-Tiny LiteRT (este) | no disponible, 10,4 MB FP16 | imagen 416×416 | COCO AP 32,8; 1,46 ms NPU / 5,04 ms GPU | Apache-2.0 | Hugging Face (litert-community) |
| YOLOX-Tiny (Megvii, PyTorch) | equivalente al original | imagen 416×416 | COCO AP 32,8 (referencia) | Apache-2.0 | releases oficiales Megvii |
| YOLOv5s / YOLOv8n (Ultralytics) | no disponible | imagen 640×640 típica | no disponible en esta ficha | AGPL-3.0 (Ultralytics) | Hugging Face / Ultralytics |
| Otros detectores TFLite on-device | no disponible | variable | no disponible en esta ficha | variable | catálogo litert-community |

No se dispone de comparativas cuantitativas directas con otros detectores empaquetados para LiteRT en la información proporcionada; no se inventan cifras.

## Limitaciones y advertencias

- Riesgo de sesgo: los datos de entrenamiento son COCO 2017, con una distribución de clases y escenas sesgada hacia contextos occidentales y urbanos; las clases "persona" incluyen personas reales en las imágenes, aunque el modelo solo emite id de clase y caja.
- Privacidad: el modelo detecta la clase "persona"; en usos en producción conviene revisar las obligaciones normativas del contexto (por ejemplo, protección de datos en vídeo) aunque no almacene nombres ni atributos personales.
- Frontera de responsabilidad: la decodificación de cajas y el NMS no están en el grafo; si se omiten o se implementan mal, el resultado es incorrecto. El ejemplo de Python usa umbral 0,35 y NMS por clase, pero la selección de umbrales y de IoU queda al despliegue.
- Preprocesado obligatorio: entrada BGR, 0–255 sin normalización, letterbox uniforme con relleno 114; usar RGB o normalización produce salidas incorrectas.
- Resolución fija: 416×416; no acepta entradas variables sin reexportación.
- Salida sin shape de imagen original: hay que deshacer el factor de letterbox al proyectar las cajas.
- Sin soporte de idioma: no es un modelo de lenguaje, no procesa texto ni etiquetas textuales.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de aviso; el código de ejemplo de LiteRT y del propio modelo se distribuye también bajo esa licencia.
- Runtime de referencia: los número de 362/362 nodos en GPU corresponden al clásico delegado OpenCL `TfLiteGpuDelegateV2`, distinto del `CompiledModel`/`LITERT_CL` que usan las apps Kotlin; conviene medir en el dispositivo destino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/yolox-tiny-litert
- Repositorio de muestras LiteRT (compiled_model_api/object_detection): https://github.com/google-ai-edge/litert-samples
- Documentación de medición de rendimiento LiteRT: https://ai.google.dev/edge/litert/models/measurement
- YOLOX original (Megvii): no disponible en esta ficha
- COCO 2017: no disponible en esta ficha
