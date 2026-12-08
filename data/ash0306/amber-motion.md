# ash0306/amber-motion

## Resumen

Amber motion es un modelo de clasificación de actividad humana (HAR, por sus siglas en inglés) diseñado para ejecutarse en microcontroladores. Desarrollado por el usuario ash0306 como parte de su proyecto personal Amber, un brazalete basado en el ESP32-S3, el modelo procesa tres segundos de datos de movimiento de muñeca (aceleración y rotación) y clasifica la actividad en seis categorías: descanso, tecleo, uso del teléfono, beber, caminar u otra actividad manual. Ocupa apenas 101 KB en su versión cuantizada a 8 bits.

El modelo no es un LLM ni un transformer generativo: se trata de un clasificador de series temporales convertido a TensorFlow Lite y ejecutado mediante tflite-micro sobre el microcontrolador. Su relevancia radica en demostrar que la inferencia de modelos de actividad en el propio dispositivo es viable en hardware de muy bajo consumo, reduciendo la predicción de unos 460 ms a unos 30 ms tras la cuantización a int8.

El proyecto es de código abierto bajo licencia MIT, con pesos disponibles en formato TFLite (int8 y float32) y safetensors (PyTorch). El rendimiento medido sobre 11 sujetos no vistos es de 0,64 de macro F1 (0,67 en la versión de precisión completa), con debilidades claras en la detección del uso del teléfono.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para clasificacion de series temporales (detalle no disponible) |
| Parametros totales | no disponible (tamano del artefacto: 101 KB en int8) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada fija: 150 filas = 3 s a 50 Hz, 6 canales) |
| Tipos de cuantizacion | int8 (TFLite), float32 (TFLite) |
| Idiomas soportados | no aplica (modelo de sensores, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | TFLite (`.tflite`), safetensors, codigo PyTorch (`model.py`) |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura interna del clasificador; solo indica que existe una implementación en PyTorch (`model.py` y `amber_motion.safetensors`) y dos artefactos TFLite: una versión int8 para el ESP32-S3 y una versión float32 de referencia. La entrada es una ventana fija de 150 filas a 50 Hz (3 segundos) con seis columnas: aceleración en x, y, z (m/s²) y rotación en x, y, z (rad/s).

El entrenamiento combina dos conjuntos públicos, watchHAR (Zenodo) y WISDM (UCI), ambos bajo licencia CC BY 4.0, junto con grabaciones propias del autor sobre escritorio que no se publican. La model card reconoce que no se ha medido la contribución de esos datos propios al rendimiento final. No se documentan detalles sobre número de épocas, función de pérdida, aumentado de datos ni procedimiento de conversión a TFLite más allá de la cuantización a 8 bits.

## Capacidades

- Clasificación de actividad humana en seis clases: descanso, tecleo, uso del teléfono, beber, caminar y otra actividad manual.
- Procesamiento de señales inerciales de muñeca: acelerómetro de tres ejes y giroscopio de tres ejes.
- Inferencia en el dispositivo sobre ESP32-S3 mediante tflite-micro, sin conexión a red.
- Ejecución en CPU de propósito general mediante ai-edge-litert para validación en escritorio.
- Ventana de entrada fija de 3 segundos a 50 Hz.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües.

## Casos de uso

- Monitorización de actividad en wearables de bajo consumo: el modelo cabe en 101 KB y se ejecuta en un ESP32-S3, lo que permite clasificar el movimiento de la muñeca directamente en el brazalete sin enviar datos a la nube y con una latencia de unos 30 ms por predicción en int8.
- Detección de uso del teléfono en contextos de atención: integrado en una pulsera, puede registrar cuánto tiempo se dedica a manipular el teléfono, aunque con la cautela de que esta clase es la más débil (F1 de 0,42).
- Seguimiento de actividad física básico: distingue caminar del resto de actividades con un F1 de 0,87, suficiente para un podómetro o un registro de movimiento de bajo coste.
- Investigación en TinyML: sirve como ejemplo reproducible de conversión de un clasificador PyTorch a TFLite int8 y despliegue en microcontrolador, con pesos y código publicados.
- Prototipado de interfaces gestuales: la detección de tecleo y de otras actividades manuales puede alimentar heurísticas de contexto en dispositivos vestibles.
- Validación de pipelines de sensores: el script `predict.py` permite comprobar el comportamiento del modelo sobre un CSV de 150 filas antes de desplegarlo en hardware, útil para pruebas de integración.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 11 sujetos no vistos (macro F1, 1 = perfecto):

| Actividad | F1 |
|---|---:|
| Caminar | 0,87 |
| Otra actividad manual | 0,68 |
| Descanso | 0,67 |
| Tecleo | 0,66 |
| Beber | 0,56 |
| Uso del teléfono | 0,42 |
| Macro F1 global (int8) | 0,64 |
| Macro F1 global (float32) | 0,67 |

Latencia medida en el reloj: aproximadamente 460 ms antes de la cuantización y aproximadamente 30 ms con el modelo int8.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en microcontroladores y CPU, no requiere GPU.
- Hardware objetivo: ESP32-S3 con tflite-micro; el artefacto int8 ocupa 101 KB.
- Cualquier GPU o CPU moderna puede ejecutar la versión TFLite o PyTorch para validación en escritorio; no se publican requisitos específicos.
- Cabe en cualquier microcontrolador con memoria suficiente para 101 KB de pesos más el runtime de tflite-micro.
- Opciones de despliegue: tflite-micro (ESP32-S3), ai-edge-litert (escritorio, vía `pip install ai-edge-litert`), PyTorch para los pesos en safetensors.
- Latencia: aproximadamente 30 ms por predicción en el ESP32-S3 con int8; aproximadamente 460 ms en precisión completa según la medición del autor.
- Throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no cita alternativas de HAR en TinyML ni ofrece comparaciones con otros clasificadores de actividad. Como referencia de categoría, existen clasificadores HAR ligeros desplegados con tflite-micro en microcontroladores, pero no se dispone de datos verificables para establecer una comparación numérica.

## Limitaciones y advertencias

- Confusión entre caminar y uso del teléfono: la clase de teléfono obtiene el F1 más bajo (0,42) y el autor señala que a menudo confunde caminar con usar el teléfono.
- Los datos propios del autor no forman parte del conjunto de test, por lo que el rendimiento en su dispositivo real no está medido de forma independiente.
- El rendimiento global es moderado (0,64 de macro F1), adecuado para prototipos pero no para aplicaciones críticas.
- La ventana de entrada es fija (150 filas, 3 s, 6 columnas); no admite secuencias de otra longitud ni otros formatos de sensor.
- No hay información publicada sobre sesgos demográficos, aunque el conjunto de evaluación de 11 sujetos es reducido.
- Licencia MIT: permite uso comercial y modificación, pero el modelo se distribuye sin garantías.
- Es un clasificador de sensores, no un modelo de lenguaje: no procesa texto, no razona y no soporta instrucciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ash0306/amber-motion
- Repositorio del proyecto Amber: https://github.com/Reaper2403/amber-tinyml-portfolio
- Dataset watchHAR: https://zenodo.org/records/7092553
- Dataset WISDM: https://archive.ics.uci.edu/dataset/507/wisdm+smartphone+and+smartwatch+activity+and+biometrics+dataset
