# baker76/evenreel-models

## Resumen

evenreel-models es un repositorio de modelos ONNX publicado por baker76 que contiene una unica conversion del modelo RIFE v4.6 para interpolacion de fotogramas (frame interpolation). No se trata de un modelo de lenguaje ni de un modelo generativo de texto: es una red neuronal convolucional especializada en sintetizar fotogramas intermedios entre dos imagenes consecutivas, lo que permite aumentar la tasa de refresco de un video o generar camara lenta fluida a partir de metraje existente.

El modelo original RIFE (Real-time Intermediate Flow Estimation) fue desarrollado por Huang et al. dentro del proyecto Practical-RIFE. La version aqui publicada corresponde a la implementacion rife-ncnn-vulkan de nihui (release 20221029), reconstruida capa por capa como grafo ONNX mediante el script `convert_rife.py` del proyecto evenreel, manteniendo los pesos sin modificar. El resultado es un fichero de 21.239.264 bytes (aproximadamente 20,3 MiB) con opset 17.

Su relevancia es practica: permite ejecutar interpolacion de fotogramas RIFE en entornos que solo disponen de runtime ONNX (ONNX Runtime, DirectML, TensorRT, etc.), sin depender de Vulkan ni de binarios ncnn. Al ser un modelo pequeno y con licencia MIT, es adecuado para integrarse en pipelines de postproduccion de video, herramientas de escritorio o servicios de transcodificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RIFE v4.6 (red convolucional con estimacion de flujo intermedio y warping mediante GridSample) |
| Parametros totales | no disponible (pesos en fichero de 21.239.264 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en float32 |
| Idiomas soportados | no aplica (modelo de imagen/video) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17), fichero `rife-v4.6.onnx` |

## Arquitectura y entrenamiento

RIFE v4.6 es una red neuronal convolucional disenada para estimar el flujo optico intermedio entre dos fotogramas y sintetizar el fotograma correspondiente a un instante `timestep` entre ambos. La arquitectura emplea estimacion de flujo iterativa (IFNet) y warping mediante muestreo bilineal. En esta conversion ONNX, el warping se implementa con la operacion `GridSample` (modo bilineal, padding border, align_corners), que segun la model card reproduce exactamente el comportamiento de `rife.Warp` en rife-ncnn-vulkan.

La interfaz del grafo es la siguiente: entradas `img0` e `img1` como tensores float32 de forma `[1, 3, H, W]` en RGB con rango 0..1, donde H y W deben ser multiplos de 32 (se rellena con ceros si es necesario); y `timestep` como float32 de forma `[1]` con rango 0..1. La salida `out` es un tensor float32 `[1, 3, H, W]` en RGB 0..1 sin recortar (unclamped).

No se dispone de informacion sobre el dataset de entrenamiento, el numero de pasos ni el proceso de optimizacion en la informacion proporcionada; los pesos son identicos a los de rife-ncnn-vulkan 20221029. Segun la model card, los resultados en 8 bits coinciden con rife-ncnn-vulkan dentro de un nivel de diferencia sobre los mismos fotogramas.

## Capacidades

- Interpolacion de fotogramas: genera un fotograma sintetico en cualquier instante `timestep` entre dos imagenes de entrada.
- Aumento de tasa de refresco: permite pasar de 24/30 fps a 60/120 fps insertando fotogramas intermedios.
- Generacion de camara lenta: al interpolar multiples subpasos se obtiene movimiento fluido a partir de metraje grabado a menor cadencia.
- Ejecucion via ONNX Runtime: compatible con cualquier runtime que soporte opset 17 y la operacion GridSample.
- Resolucion flexible: acepta entradas de cualquier tamano multiplo de 32 en ambos ejes.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Postproduccion de video: insertar fotogramas intermedios para convertir material rodado a 24 fps en una salida a 60 fps, usando el modelo dentro de un pipeline FFmpeg + ONNX Runtime.
- Camara lenta en edicion: generar subpasos (timestep 0,25, 0,5, 0,75) entre fotogramas consecutivos para reproducir a velocidad reducida sin artefactos de duplicacion.
- Restauracion de metraje antiguo: elevar la cadencia de grabaciones historicas de baja tasa de fotogramas antes de la masterizacion.
- Herramientas de escritorio: integrar el modelo en aplicaciones de edicion que ya usan ONNX Runtime en Windows, macOS o Linux, evitando la dependencia de Vulkan.
- Servicios de transcodificacion en servidor: desplegar el grafo en un servicio que reciba pares de fotogramas y devuelva el intermedio, aprovechando el reducido tamano del fichero.
- Videojuegos y render en tiempo real: interpolar fotogramas de una secuencia renderizada a baja cadencia para suavizar la reproduccion en visores o demos.
- Investigacion en vision por computador: usar el modelo como referencia o componente de comparacion en estudios sobre interpolacion de fotogramas, al estar disponible en un formato estandar y con licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente indica que, frente a rife-ncnn-vulkan sobre los mismos fotogramas, los resultados en 8 bits coinciden dentro de un nivel de diferencia.

## Requisitos de hardware

- VRAM estimada: el fichero de pesos ocupa aproximadamente 20,3 MiB en float32; la memoria necesaria en inferencia depende de la resolucion de entrada y de los buffers intermedios, pero es reducida para resoluciones habituales (1080p o 4K).
- GPU recomendadas: cualquier GPU con soporte de ONNX Runtime (CUDA, DirectML, TensorRT) o incluso CPU; no requiere GPU de gama alta.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con soporte ONNX Runtime, incluidas integradas.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, DirectML, TensorRT), y cualquier runtime compatible con opset 17 y GridSample.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| evenreel-models (RIFE v4.6 ONNX) | no disponible (fichero 20,3 MiB) | ONNX opset 17 | MIT | Hugging Face |
| rife-ncnn-vulkan 20221029 (nihui) | mismos pesos | ncnn | MIT | GitHub |
| Practical-RIFE (Huang et al.) | mismos pesos de referencia | PyTorch | MIT | GitHub |

La comparativa se limita a la misma familia de modelos, ya que no se dispone de datos de otras alternativas de interpolacion de fotogramas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni mantiene conversaciones; cualquier uso en ese sentido es inadecuado.
- Dependencia de la operacion GridSample: el grafo requiere un runtime que la soporte correctamente con los parametros indicados (bilineal, border, align_corners); runtimes incompletos pueden producir resultados distintos.
- Restriccion de dimensiones: H y W deben ser multiplos de 32; en caso contrario es necesario rellenar con ceros, lo que puede introducir artefactos en los bordes si no se recorta la salida.
- Salida sin recortar: el modelo devuelve valores RGB 0..1 sin clamp, por lo que el consumidor debe recortar el rango antes de guardar la imagen.
- Riesgo de artefactos en movimientos complejos: como toda interpolacion de fotogramas, puede fallar en oclusiones, movimientos rapidos o cambios de iluminacion bruscos.
- Licencia MIT: permite uso comercial y modificacion, pero se recomienda conservar el aviso de copyright y verificar las licencias de los proyectos de origen (Practical-RIFE y rife-ncnn-vulkan), tambien MIT.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/baker76/evenreel-models
- Proyecto evenreel: https://github.com/benbaker76/evenreel
- rife-ncnn-vulkan 20221029 (nihui): https://github.com/nihui/rife-ncnn-vulkan/releases/tag/20221029
- Practical-RIFE (Huang et al.): https://github.com/hzwer/Practical-RIFE
