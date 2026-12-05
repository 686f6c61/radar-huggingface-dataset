# Intel/light-level-anomaly-detection

## Resumen

Light-Level Anomaly Detection es un caso de uso de analitica de calidad de imagen publicado por Intel bajo el identificador `Intel/light-level-anomaly-detection`. No es un modelo neuronal: se trata de un detector clasico de computer vision implementado con OpenCV que mide la luminancia media de cada fotograma de un flujo de camara y senala condiciones de iluminacion anormales (escena oscura, escena sobreexpuesta o cambio brusco de nivel de luz). Resuelve un problema concreto en despliegues de videovigilancia urbana y entornos tipo metro: detectar fallos de iluminacion, camaras tapadas o exposiciones inutiles para el analisis posterior.

La implementacion calcula la media del canal V del espacio HSV de cada fotograma y la compara contra umbrales fijos (40.0 para oscuro, 215.0 para brillante) y contra una linea base movil, de modo que un salto de 35 unidades o mas entre fotogramas consecutivos se clasifica como cambio subito. El resultado es una etiqueta por fotograma (`normal`, `dark`, `bright`, `sudden-change`) y un video anotado de salida.

Su relevancia actual es la de componente de alerta en tiempo real dentro de pipelines de analitica de video en el borde: al no requerir red neuronal, no necesita OpenVINO ni DLStreamer, se ejecuta en CPU con Python 3.11+ y OpenCV, y sirve como bloque de preprocesado y control de calidad para modelos mas costosos que se ejecuten aguas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplicable; procesamiento clasico de imagen con estadisticas de luminancia (media del canal V de HSV) |
| Parametros totales | No aplicable (no es un modelo neuronal) |
| Parametros activos | No aplicable |
| Longitud de contexto | No aplicable |
| Tipos de cuantizacion | No aplicable; la model card indica explicitamente que no se exporta ni cuantiza ningun modelo |
| Idiomas soportados | Ingles (documentacion y etiquetas) |
| Licencia | MIT |
| Formato de pesos | No aplicable; el repositorio contiene scripts de ejemplo (`opencv_sample.py`, `export_and_quantize.sh`) y un video de prueba |

## Arquitectura y entrenamiento

No hay arquitectura de red ni entrenamiento. El metodo es un algoritmo determinista de vision clasica: conversion de cada fotograma de BGR a HSV, extraccion del canal V (valor o brillo), calculo de la media con `numpy.mean` y comparacion contra tres umbrales configurables. La clasificacion se resuelve con una cascada de condiciones: si la media cae por debajo de `DARK_BOUND` (40.0) se etiqueta como `dark`; si supera `BRIGHT_BOUND` (215.0) se etiqueta como `bright`; si la diferencia absoluta respecto al fotograma anterior iguala o supera `JUMP_BOUND` (35.0) se etiqueta como `sudden-change`; en caso contrario, `normal`.

La model card justifica explicitamente la ausencia de red neuronal: una senal de luminancia global se mide mejor directamente sobre los pixeles, por lo que un modelo neuronal aportaria coste sin ventaja. No existe dataset de entrenamiento, ni fases de RLHF/DPO, ni innovaciones como decodificacion especulativa o atencion lineal. El unico artefacto auxiliar es un script que descarga `test_video.mp4` para ejecutar el ejemplo.

## Capacidades

- Deteccion de subexposicion: marca fotogramas cuya luminancia media cae por debajo de 40.0, cubriendo luces apagadas, lente tapada o escena nocturna.
- Deteccion de sobreexposicion: marca fotogramas por encima de 215.0, cubriendo deslumbramientos, faros de vehiculos o camaras quemadas.
- Deteccion de cambio subito de luz: compara con el fotograma anterior y senala saltos de 35.0 o mas.
- Etiquetado por fotograma con cuatro estados (`normal`, `dark`, `bright`, `sudden-change`) y anotacion sobre el video de salida en `output_opencv.mp4`.
- Conteo agregado de anomalias al final del procesamiento.
- Ejecucion en CPU sin dependencias de aceleradores: no requiere OpenVINO ni DLStreamer, solo OpenCV y NumPy.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision semantica, audio ni modo de pensamiento; sus capacidades se limitan al analisis estadistico de brillo.

## Casos de uso

- Deteccion de fallos de iluminacion en estaciones de metro: el script procesa el flujo de una camara de anden o tunel y emite alerta cuando la luminancia media cae por debajo de 40.0, lo que permite abrir una incidencia de mantenimiento antes de que afecte a la operacion.
- Control de calidad de exposicion de camaras: se ejecuta como paso previo a analiticas mas costosas y descarta o marca fotogramas `dark` o `bright` que degradarian la precision de detectores de personas o vehiculos.
- Indicador de manipulacion o lente tapada: un descenso subito de luminancia coherente con `sudden-change` o `dark` sirve como senal de posible sabotaje de la camara, sin necesidad de un modelo dedicado.
- Conmutacion automatica de perfiles dia/noche: el nivel de luz medido permite activar configuraciones distintas de analitica (por ejemplo, umbrales de deteccion o exposicion) segun si la escena esta en rango normal u oscuro.
- Alerta en tiempo real en el borde: al ejecutarse en CPU con OpenCV puro, puede desplegarse en gateways o equipos de campo sin GPU, procesando el video localmente y enviando solo eventos.
- Preprocesado en pipelines de videovigilancia urbana: integrado como etapa inicial que filtra fotogramas no analizables, reduciendo el volumen enviado a modelos de vision de mayor coste computacional.
- Monitorizacion de paneles y senalizacion luminosa: permite verificar que la iluminacion de un panel o cartel permanece estable y detectar apagones o parpadeos mediante la serie temporal de luminancia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision, recall ni latencia, y al no tratarse de un modelo neuronal no existen resultados comparables de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM: no aplicable; la inferencia se ejecuta en CPU.
- GPU: no se requiere ninguna GPU; el ejemplo esta disenado para CPU.
- Cabe en cualquier equipo consumer: basta un procesador que ejecute OpenCV y Python 3.11+.
- Aceleradores: la model card indica que el dispositivo `"NPU"` no es aplicable porque las estadisticas de luminancia no son una carga neuronal.
- Opciones de despliegue: script de Python con OpenCV y NumPy (`pip install opencv-python numpy`); no se contemplan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen de la resolucion del video, del coste de `cv2.cvtColor` a HSV y del calculo de la media por fotograma.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (analitica de calidad de imagen basada en estadisticas de luminancia), y las alternativas neuronales de deteccion de anomalias no son equivalentes en planteamiento ni en requisitos de hardware.

## Limitaciones y advertencias

- Los umbrales (40.0, 215.0 y 35.0) son valores fijos en el ejemplo; no se adaptan automaticamente a condiciones de escena, objetivos o ganancia de la camara, por lo que requieren calibracion por despliegue.
- La deteccion se basa en la media global de luminancia: no distingue entre una escena realmente oscura y una escena con una fuente de luz intensa que compense el promedio, ni localiza la region afectada.
- La etiqueta `sudden-change` depende del fotograma anterior, por lo que es sensible a ruido, parpadeos o cambios de ganancia automatica de la camara y puede generar falsos positivos.
- No realiza ninguna interpretacion semantica del contenido: no detecta personas, objetos ni eventos.
- El soporte de idioma es unicamente ingles en la documentacion y las etiquetas.
- La licencia MIT permite uso comercial y modificacion, pero el usuario es responsable de validar el comportamiento del detector en su dominio; no se ofrecen garantias ni metricas de rendimiento publicadas.
- El repositorio es de tamano practicamente nulo y contiene unicamente el ejemplo y el script de descarga del video de prueba; no hay pesos que desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/Intel/light-level-anomaly-detection
- Script de descarga del video de prueba: https://huggingface.co/Intel/light-level-anomaly-detection/resolve/main/export_and_quantize.sh
- OpenCV Color Space Conversions: https://docs.opencv.org/4.x/d8/d01/group__imgproc__color__conversions.html
- OpenCV Operations on Arrays (mean): https://docs.opencv.org/4.x/d2/de8/group__core__array.html
