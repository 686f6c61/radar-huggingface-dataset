# finisher-editor/finisher-yamnet-onnx

## Resumen

Finisher YAMNet ONNX es una conversión no oficial del clasificador de eventos sonoros YAMNet de Google (521 clases), empaquetada como grafo ONNX (opset 17) por el proyecto Finisher. El modelo recibe un parche log-mel de 96 tramas de 10 ms por 64 bandas Mel (`ln(mel + 0.001)` sobre espectro de magnitud de audio mono a 16 kHz) que cubre 0,96 segundos, y devuelve 521 puntuaciones de clase que suman 256 en cada caso. La conversión recorta el modelo TensorFlow Lite original a partir del parche log-mel, de modo que el preprocesado debe hacerse fuera del grafo.

Es relevante porque permite ejecutar YAMNet (uno de los clasificadores de audio más extendidos, usado para etiquetar sonidos en entornos con recursos limitados) en stack ONNX Runtime, con paridad numérica exacta frente al runtime por defecto de TensorFlow Lite. Finisher lo emplea en su plugin `@finisher/audio` para estimar por mitades de segundo cuánto se parece una grabación a voz, música u otros sonidos. Los pesos no se han retrainado; el modelo hereda la licencia Apache-2.0 del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional (YAMNet de Google, original en TensorFlow Lite; convertido a ONNX por recorte del grafo desde el parche log-mel en adelante) |
| Parametros totales | no disponible (no se publica en la model card; el archivo `yamnet.tflite` original pesa 4.126.810 bytes en 8 bits) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada fija de 0,96 s (96 tramas × 64 bandas Mel a 16 kHz mono) |
| Tipos de cuantizacion | Original en 8 bits (int8); el ONNX opera en fp32 replicando las sumas enteras y redondeos de XNNPACK |
| Idiomas soportados | no disponible (clasificación acústica, no modelo lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17); archivo `model.onnx` de 3.830.142 bytes |

## Arquitectura y entrenamiento

YAMNet es una red convolucional para clasificación multietiqueta de eventos sonoros entrenada por Google sobre AudioSet (pistas de audio de vídeos de YouTube etiquetadas con licencia CC BY 4.0). El modelo original se distribuye como `yamnet.tflite`, cuantizado a 8 bits. La conversión de Finisher recorta el grafo en la entrada del parche log-mel y lo traduce a ONNX; no modifica los pesos ni el entrenamiento. La capa de preprocesado (extracción del espectro de magnitud y de las 64 bandas Mel) queda fuera del modelo y debe replicarse con exactitud, porque cualquier variación en la extracción altera las puntuaciones.

El ONNX reproduce las sumas enteras del original mantenidas en fp32 y los redondeos por capa equivalentes a los de XNNPACK (runtime por defecto de TensorFlow Lite). En una comprobación con ocho sonidos sintéticos procesados dos veces, las 8.336 puntuaciones de salida coincidieron (`maxAbsDiff` 0) entre TensorFlow Lite y ONNX Runtime; los kernels planos antiguos de TFLite difieren en hasta 43 puntuaciones por sonido, con un máximo de 0,082. La salida tiene 521 clases ordenadas según `yamnet_label_list.txt`.

## Capacidades

- Clasificación multietiqueta de eventos sonoros en 521 categorías (voz, música, objetos, animales, ambientes).
- Ventana de análisis fija de 0,96 s sobre audio mono a 16 kHz; agregación por mitades de segundo cuando se usa en el plugin de Finisher.
- Salida de 521 puntuaciones independientes en fracciones de 1/256 (`[1, 521]`, fp32).
- No es un sistema de reconocimiento de voz ni identifica hablante; trabaja con señales acústicas.
- No soporta tool calling, agentes, generación de texto ni razonamiento.
- Capacidad especial: conversión con paridad numérica exacta frente al runtime de referencia (XNNPACK) y entrada que separa explícitamente la extracción de características.

## Casos de uso

- Detección de voz/música/otros en flujos de audio: el plugin `@finisher/audio` usa las puntuaciones para clasificar mitades de segundo; en el corpus MUSAN alcanzó 98,9 % en voz y 99,7 % en música, aunque solo 87,0 % en sonidos "otros".
- Segmentación de podcast o radio: etiquetar tramos de locución frente a música de cabecera antes de transcribir con ASR, evitando enviar música a modelos de voz.
- Filtrado de datasets de audio: descartar música o ruido ambiental en corpus de voz antes de entrenar modelos de reconocimiento.
- Monitorización acústica de bajo coste: al ser un modelo de ~4 MB en TFLite y ejecutable en ONNX Runtime, cabe en dispositivos embebidos para detectar eventos ambientales (cristal roto, sirena, ladridos) con umbral sobre las 521 clases.
- Pipelines de moderación o análisis de contenidos: marcar audio que contenga música protegida o categorías prohibidas en plataformas de vídeo.
- Investigación en audio y benchmarking: referencia reproducible de AudioSet en formato ONNX para comparar preprocesados o cuantizaciones sin salir del ecosistema ONNX.
- Prototipado rápido de clasificadores: preentrenado con 521 etiquetas, útil como extractor de características congeladas en modelos downstream.

## Benchmarks y rendimiento

No se han publicado benchmarks del modelo (no hay MMLU, HumanEval, GSM8K: es un modelo de audio). Los únicos datos disponibles son las medidas del autor con el plugin `@finisher/audio` sobre el corpus MUSAN (OpenSLR 17, archivos de dominio público, CC0 o CC BY, hasta 10 s del centro de cada grabación, etiqueta única por grabación y sin verificación auditiva):

| Tipo | Grabaciones | Medios segundos | Acierto |
|---|---:|---:|---:|
| Voz | 426 | 8.824 | 98,9 % |
| Música | 327 | 6.870 | 99,7 % |
| Otros sonidos | 878 | 14.122 | 87,0 % |

En "otros sonidos", el 7,2 % de los medios segundos se clasificó como música y el 5,8 % como voz. El autor indica un objetivo del 90 % que "otros sonidos" no alcanza. Además, la paridad numérica frente a TensorFlow Lite (runtime por defecto) fue exacta: `maxAbsDiff` 0 en las 8.336 puntuaciones de 16 ejecuciones.

## Requisitos de hardware

- VRAM estimada: mínima; el grafo ONNX pesa 3,82 MB y opera en fp32, por lo que requiere del orden de decenas de MB de memoria, muy inferior a 1 GB.
- GPU recomendadas: no necesita GPU; cualquier CPU x86-64 o ARM sirve. Si se usa GPU, cualquier tarjeta con soporte de ONNX Runtime (incluida una RTX 3050 o integrada) es suficiente.
- Cabe en cualquier GPU de consumo actual y en dispositivos embebidos. El original `yamnet.tflite` está pensado para MediaPipe y uso móvil.
- Opciones de despliegue: ONNX Runtime (verificado por el autor con 1.31.1), TensorFlow Lite con el modelo original, MediaPipe; por compatibilidad ONNX también puede servir infraestructura que acepte ONNX (no se confirma soporte de servidores concretos como TGI o vLLM).
- Latencia y throughput estimados: no disponibles; la carga computacional es convucional sobre una entrada de 1,2 KB (96×64 floats) y el throughput queda dominado por la extracción log-mel del host, no por el modelo.
- Dependencias de conversión documentadas: flatbuffers 25.12.19, numpy 2.5.4, onnx 1.23.2, onnxruntime 1.31.1, pillow 13.0.0, protobuf 7.36.2, tensorflow-cpu 2.21.0, tf2onnx 1.17.0, Python 3.12.16.

## Comparativa con modelos similares

| Modelo | Entrada | Salida | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Finisher YAMNet ONNX (`finisher-editor/finisher-yamnet-onnx`) | Parche log-mel `[1, 96, 64]` fp32 | 521 puntuaciones en 1/256 | Apache-2.0 | Hugging Face, 0 descargas | Paridad exacta con TFLite; 87,0 % en "otros" en MUSAN |
| MediaPipe AudioClassifier YAMNet (`litert-community/MediaPipe-AudioClassifier-YAMNet`) | Audio 16 kHz mono | 521 clases | Apache-2.0 | Hugging Face | Modelo de referencia; incluye preprocesado |
| YAMNet original de Google (`yamnet.tflite`) | Audio 16 kHz mono | 521 clases | Apache-2.0 | Repositorio de TensorFlow/MediaPipe | Referencia cuantizada en 8 bits |
| Otras alternativas de clasificación de audio (PANNs, AST) | Espectrogramas o audio | 527+ clases (AudioSet) | Apache-2.0 / según modelo | Hugging Face | No disponibles en esta ficha; modelos de mayor tamaño |

El modelo Finisher se distingue de las demás opciones por exponer solo el grafo posterior al parche log-mel en ONNX, con salida en fp32 y redondeo equivalente a XNNPACK; el precio es que el llama requiere implementar la extracción de características por su cuenta.

## Limitaciones y advertencias

- Clasificador de eventos sonoros multietiqueta, no un reconocedor de voz ni un identificador de hablante.
- Sólo funciona con audio mono a 16 kHz; otras frecuencias o canales dan puntuaciones distintas.
- Las puntuaciones no son probabilidades calibradas; el texto del modelo original no cita ninguna evaluación de equidad de Google.
- El preprocesado log-mel debe replicarse exactamente igual que en el original; de lo contrario el resultado es incorrecto.
- La calidad en la categoría "otros sonidos" es limitada (87,0 % en MUSAN; 7,2 % confundidos con música y 5,8 % con voz); no alcanza el objetivo del 90 %.
- Es una conversión no oficial: Google no ha fabricado, revisado ni respaldado este paquete; el repositorio original no tiene LICENSE ni NOTICE propios, y la licencia Apache-2.0 se comprobó en la metadata del `.tflite` y de la model card.
- El repositorio no replica el preprocesado; integrarlo en producción exige implementar y validar la extracción log-mel.
- Uso comercial: permitido bajo Apache-2.0. El modelo está entrenado con AudioSet (CC BY 4.0); se deben mantener las atribuciones.
- No se incluye ningún dato de entrenamiento ni grabación en el repositorio, y ninguna grabación de MUSAN está en él.
- Repositorio de 0,0 GB en el momento de la consulta, con 0 descargas y 0 likes: es un artefacto muy reciente (creado el 24-12-2026) sin validación de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/finisher-editor/finisher-yamnet-onnx
- Modelo base: https://huggingface.co/litert-community/MediaPipe-AudioClassifier-YAMNet
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Corpus MUSAN (OpenSLR 17): https://www.openslr.org/17/
- Repositorio de modelos de TensorFlow (YAMNet, `yamnet_class_map.csv` y `yamnet_label_list.txt`): https://github.com/tensorflow/models
- Búsquedas web sobre "finisher": los resultados hallados (finishers.com, finisherpix.com, thefinisher.com, diccionario de Oxford) no guardan relación con el modelo; no se aportan enlaces relevantes adicionales.
