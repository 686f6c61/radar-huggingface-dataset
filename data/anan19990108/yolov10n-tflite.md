# anan19990108/yolov10n-tflite

## Resumen

Repositorio de exportaciones TFLite cuantizadas del detector de objetos YOLOv10n, subido por el usuario anan19990108. Incluye tres variantes de 640×640 con distintos grados de cuantizacion INT8: una con entrada y salida enteras, otra con nucleo cuantizado pero fronteras FP32 y una tercera parcialmente cuantizada. El objetivo es ofrecer un punto de partida para integracion en entornos LiteRT/TFLite con modelos de muy bajo peso (en torno a 2,95 MiB por archivo).

El propio autor advierte de que se trata de una referencia de investigacion sobre la interfaz de tensores: la deteccion extremo a extremo no esta validada, la precision etiquetada y la latencia en dispositivo no se han publicado, y los terminos de redistribucion no estan resueltos. No es, por tanto, un paquete listo para produccion, sino un material para probar el contrato de entrada/salida de los tensores.

La arquitectura subyacente es YOLOv10n (familia YOLOv10 de THU-MIG/Ultralytics), un detector end-to-end sin NMS con salida fija de 300 detecciones de 6 valores cada una. El repositorio no incluye pesos en formato PyTorch ni safetensors, solo los tres grafos `.tflite`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv10n (detector de objetos end-to-end sin NMS), exportado a TFLite/LiteRT |
| Parametros totales | no disponible (no se indica el recuento; el archivo pesa 2,95-2,98 MiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija 1×640×640×3) |
| Tipos de cuantizacion | INT8 (full integer), nucleo cuantizado con fronteras FP32, cuantizacion parcial (77 tensores) |
| Idiomas soportados | no aplica (deteccion de objetos, sin componente de texto) |
| Licencia | no disponible en el repo; los grafos embeben marcador AGPL-3.0 de Ultralytics y la model card original de YOLOv10n se etiqueta AGPL-3.0; terminos de redistribucion sin verificar |
| Formato de pesos | TFLite (`.tflite`), tres variantes |

## Arquitectura y entrenamiento

YOLOv10n es la variante nano de la familia YOLOv10, un detector de una etapa con prediccion end-to-end que elimina la necesidad de supresion de no maximos (NMS) mediante un entrenamiento consistente con asignacion dual. La salida es un tensor fijo `[1, 300, 6]` que codifica 300 detecciones candidatas, cada una con coordenadas y puntuacion/clase.

Este repositorio no entrena ningun modelo: solo redistribuye exportaciones TFLite. El autor indica que los archivos coinciden, dentro de la tolerancia de cuantizacion, con 65 tensores de pesos convolucionales de los checkpoints `yolov10n.pt` v8.3.0 de Ultralytics y `yolov10n.pt` v1.1 de THU-MIG. Los dos archivos originales tienen hashes SHA-256 distintos y el archivo de entrada historico no esta registrado, por lo que la procedencia exacta del checkpoint exportado queda parcialmente sin resolver. Los grafos embeben Ultralytics 8.3.248.

## Capacidades

- Deteccion de objetos en imagenes RGB de 640×640 con salida fija de 300 candidatos de 6 valores.
- Tres modos de cuantizacion para adaptarse a distintos requisitos de runtime (entrada/salida INT8, nucleo INT8 con fronteras FP32, cuantizacion parcial).
- Ejecucion en LiteRT/TFLite en CPU (se ha verificado una comprobacion de tensores en CPU con LiteRT).
- Interfaz de tensor documentada con escalas y puntos cero concretos (entrada: escala 1/255, zero point −128; salida de la variante full-int8: escala ≈0,310396, zero point −128).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual de deteccion.
- No se documenta modo thinking, vision multimodal, audio ni generacion de texto.

## Casos de uso

- Prototipado de pipelines de deteccion en dispositivos con LiteRT: usar la variante full-int8 para validar el contrato de entrada/salida (escala y zero point) antes de integrar el modelo en una aplicacion movil o embebida.
- Pruebas de cuantizacion y comparacion de precision entre variantes: ejecutar las tres exportaciones sobre el mismo conjunto de imagenes y medir la diferencia en coordenadas y puntuaciones para decidir que grado de cuantizacion conviene.
- Integracion en aplicaciones Android o Linux embebido con ai-edge-litert: el tamano de 2,95 MiB y la entrada INT8 encajan en dispositivos con poca memoria, siempre que se valide la precision en el dominio objetivo.
- Investigacion sobre interfaces de tensor: el repositorio documenta escalas, zero points y convenciones de salida, lo que sirve como referencia para quien necesite entender el layout `[1, 300, 6]` de YOLOv10 exportado a TFLite.
- Benchmarking de runtimes LiteRT/TFLite: medir latencia y throughput en CPU o aceleradores compatibles con TFLite para comparar configuraciones de cuantizacion (el autor no publica latencias, por lo que la medicion corre a cargo del usuario).
- Base para validar convenciones de coordenadas y class-ID: el autor senala que las convenciones de fila y de identificador de clase deben confirmarse contra la exportacion original, por lo que el repo es util como punto de partida para esa verificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que la precision etiquetada y la latencia en dispositivo no se han reportado; solo consta que las tres exportaciones pasaron una comprobacion de tensores en CPU con LiteRT.

## Requisitos de hardware

- VRAM: no aplica en el sentido habitual; el modelo pesa 2,95-2,98 MiB y esta pensado para ejecucion en CPU o aceleradores LiteRT.
- Memoria en dispositivo: muy baja, compatible con moviles y sistemas embebidos; no se publican cifras de pico de memoria.
- GPU recomendadas: no disponibles; el autor solo reporta verificacion en CPU con LiteRT.
- Cabe en GPU consumer: no se documenta soporte GPU; el formato TFLite/LiteRT apunta a CPU y aceleradores especificos de LiteRT.
- Opciones de despliegue: LiteRT (`ai-edge-litert`), TFLite Interpreter; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector TFLite).
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anan19990108/yolov10n-tflite | no disponible (archivo 2,95-2,98 MiB) | 640×640×3, salida 1×300×6 | INT8 full, nucleo INT8, parcial | AGPL-3.0 embebida; redistribucion sin verificar | Hugging Face, 247 descargas |
| jameslahm/yolov10n (original THU-MIG) | no disponible en esta ficha | 640×640, salida end-to-end sin NMS | pesos PyTorch | AGPL-3.0 | Hugging Face |
| Ultralytics yolov10n.pt v8.3.0 | no disponible en esta ficha | 640×640 | pesos PyTorch | AGPL-3.0 (marcador Ultralytics) | GitHub releases de Ultralytics |

La comparativa se limita a las fuentes citadas por el propio autor; no hay datos de rendimiento ni de parametros en la informacion proporcionada para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Deteccion extremo a extremo no validada: el autor lo advierte de forma explicita en la model card.
- Precision etiquetada y latencia en dispositivo no publicadas; no hay evidencia de calidad en un dataset concreto.
- Convenciones de coordenadas de fila y de class-ID sin confirmar contra la exportacion original.
- Procedencia del checkpoint parcialmente sin resolver: los dos archivos originales tienen SHA-256 distintos y el archivo de entrada historico no esta registrado.
- Licencia y redistribucion: los grafos embeben marcador AGPL-3.0 de Ultralytics y la model card original de YOLOv10n se etiqueta AGPL-3.0; los terminos de redistribucion de estos TFLite no estan verificados. Uso comercial sujeto a revision legal.
- Solo una variante expone fronteras INT8; las otras dos mantienen tensores FP32 en la cabeza de salida, incluido Top-K.
- No hay soporte documentado de GPU ni de aceleradores distintos de LiteRT.
- Modelo de vision sin capacidades de texto, razonamiento ni multilingues; no es adecuado para tareas fuera de deteccion de objetos.
- El repositorio figura con tamano 0.0 GB en los metadatos de Hugging Face, lo que puede indicar que los archivos se sirven por referencia externa o que el calculo de tamano no esta actualizado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anan19990108/yolov10n-tflite
- Variante INT8 entrada/salida: https://huggingface.co/anan19990108/yolov10n-tflite/resolve/main/yolov10n_full_integer_quant.tflite?download=true
- Variante nucleo cuantizado, FP32 entrada/salida: https://huggingface.co/anan19990108/yolov10n-tflite/resolve/main/yolov10n_integer_quant.tflite?download=true
- Variante parcialmente cuantizada: https://huggingface.co/anan19990108/yolov10n-tflite/resolve/main/yolov10n_int8.tflite?download=true
- Checkpoint Ultralytics yolov10n.pt v8.3.0: https://github.com/ultralytics/assets/releases/download/v8.3.0/yolov10n.pt
- Checkpoint THU-MIG yolov10n.pt v1.1: https://github.com/THU-MIG/yolov10/releases/download/v1.1/yolov10n.pt
- Model card original YOLOv10n: https://huggingface.co/jameslahm/yolov10n
- Ultralytics 8.3.248 en PyPI: https://pypi.org/project/ultralytics/8.3.248/
- Licencia Ultralytics: https://www.ultralytics.com/license
