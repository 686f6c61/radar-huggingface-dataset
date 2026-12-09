# manateelazycat/lzc-camera-crying-detect-assets

## Resumen

LZC Camera crying detection assets es un repositorio de artefactos inmutables para un flujo de deteccion de llanto en camaras domesticas que operan a 8 kHz. No se trata de un modelo de lenguaje, sino de un paquete de activos de inferencia que incluye un clasificador de audio basado en BEATs convertido a OpenVINO, un modelo YAMNet heredado en formato TFLite y un archivo con wheels de Python para el runtime. Lo desarrolla el autor manateelazycat y esta pensado para integrarse en un plugin de camara (version 0.2.0) que analiza ventanas de audio de 2 segundos cada 0,48 segundos.

El componente principal es un clasificador BEATs fine-tuneado sobre AudioSet (variante iter3+ AS2M cpt2 de Microsoft), trazado desde la salida de fbank y convertido a un modelo IR de OpenVINO 2026.0.0 para CPU, con cuantizacion post-entrenamiento INT8 mixta mediante NNCF 2.19.0. El modelo devuelve la puntuacion maxima de AudioSet para tres clases relacionadas con el llanto: Whimper (81), Baby cry (395) y Crying,sobbing (498). El plugin acepta audio A-law de 8 kHz procedente de la camara y lo remuestrea a 16 kHz antes de extraer el fbank, aunque esto no recupera frecuencias por encima de 4 kHz.

La relevancia de este repositorio es acotada: sirve como ejemplo de despliegue de un clasificador de audio en produccion embebida (CPU, OpenVINO, INT8) y como referencia de empaquetado reproducible con hashes SHA-256 verificables. No es un modelo generalista ni un LLM, y el propio autor advierte que los artefactos por si solos no garantizan fiabilidad de deteccion en el hogar ni la entrega de notificaciones al telefono.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BEATs (iter3+ AS2M fine-tuned cpt2) trazado y convertido a OpenVINO IR; YAMNet TFLite heredado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de audio de 2 s mono a 16 kHz, fbank `[1,198,128]` |
| Tipos de cuantizacion | INT8 post-entrenamiento mixta (NNCF 2.19.0) |
| Idiomas soportados | no disponible (clasificacion de audio, sin idioma) |
| Licencia | other (BEATs bajo licencia MIT de Microsoft incluida en `BEATS-LICENSE.txt`; YAMNet bajo Apache 2.0) |
| Formato de pesos | OpenVINO IR (`.xml` + `.bin`) y TFLite (`.tflite`) |

## Arquitectura y entrenamiento

El clasificador principal parte del checkpoint BEATs iter3+ AS2M fine-tuneado cpt2 de Microsoft (SHA-256 `e5815275a04b6885e7b8af63d120b29bffae2cd2225cf4915e1ec6d819d3022c`). El transformer y el clasificador se trazaron desde la salida de fbank del checkpoint y se convirtieron con `openvino.convert_model`. La cuantizacion INT8 mixta se realizo con NNCF 2.19.0 usando 96 ventanas de 2 segundos extraidas de 24 clips publicos, balanceadas entre llanto infantil, llanto adulto, sonidos ambientales y otros sonidos humanos. La implementacion de fbank de la aplicacion se comparo numericamente con el preprocesado TorchAudio del checkpoint; el trazado original sobre la forma de onda completa daba puntuaciones distintas y no se utiliza.

El plugin analiza ventanas de 2 segundos cada 0,48 segundos y, por defecto, confirma un evento cuando 2 de las 3 ventanas mas recientes superan el umbral estandar de 0,24 para su clase. El autor advierte explicitamente que ese umbral se selecciono sobre los mismos datos exploratorios usados para la evaluacion y que no constituye una calibracion para el hogar. El repositorio tambien incluye `1.tflite`, la version classification-tflite/1 de YAMNet de Google, redistribuida sin modificaciones bajo Apache 2.0; el plugin nuevo no carga este archivo.

## Capacidades

- Clasificacion de audio: detecta llanto infantil, llanto adulto y sollozos mediante las clases de AudioSet Whimper (81), Baby cry (395) y Crying,sobbing (498).
- Inferencia en CPU: el modelo IR de OpenVINO 2026.0.0 esta optimizado para ejecucion en CPU sin GPU.
- Procesamiento de audio de camara: acepta audio A-law de 8 kHz y lo remuestrea a 16 kHz antes de la extraccion de fbank.
- Ventaneo con solapamiento: analiza ventanas de 2 s cada 0,48 s y aplica una regla de confirmacion de 2 de 3 ventanas.
- Cuantizacion INT8: reduce el peso del modelo a un binario de 91.187.634 bytes.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio generativo ni capacidades multilingues; es un clasificador de audio cerrado.

## Casos de uso

- Deteccion de llanto en camaras de vigilancia domestica: el plugin procesa el audio de la camara a 8 kHz, lo remuestrea a 16 kHz y evalua ventanas de 2 s para disparar alertas cuando se confirma llanto en 2 de 3 ventanas.
- Alertas de cuidado infantil en dispositivos embebidos: al ejecutarse en CPU con OpenVINO e INT8, puede desplegarse en mini-PC o NAS domesticos sin GPU dedicada.
- Monitorizacion de personas mayores o dependientes: la clase Crying,sobbing (498) permite detectar episodios de llanto o sollozo en entornos asistidos, con la cautela de que el umbral no esta calibrado por hogar.
- Filtrado previo en pipelines de audio: usar el clasificador como primera etapa para descartar segmentos sin llanto antes de enviarlos a un modelo de audio mas costoso.
- Evaluacion de tecnicas de compresion: sirve como caso de referencia para comparar el rendimiento de un checkpoint BEATs original frente a su version trazada y cuantizada a INT8 en OpenVINO.
- Reproducibilidad de despliegues: el repositorio incluye hashes SHA-256 de cada artefacto y wheels con sus hashes originales, lo que permite fijar versiones y verificar la integridad en pipelines de CI/CD.
- Integracion en plugins de terceros: el formato IR de OpenVINO y el runtime empaquetado para CPython 3.12 Linux x86_64 facilitan incorporar el clasificador en aplicaciones Python existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision, recall, F1 ni comparaciones cuantitativas con otros clasificadores; solo menciona que el umbral de 0,24 se selecciono sobre los mismos datos exploratorios usados para la evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo IR esta disenado para CPU y no requiere GPU.
- GPU recomendadas: no aplica; el artefacto es un IR de OpenVINO 2026.0.0 para CPU.
- Cabe en GPU consumer: no aplica, al ser un modelo de CPU.
- Opciones de despliegue: OpenVINO 2026.0.0 con el runtime empaquetado para CPython 3.12 Linux x86_64 (NumPy 2.2.6, OpenVINO 2026.0.0, openvino-telemetry 2025.2.0); el archivo `runtime-cp312-x86_64.tar.gz` incluye los wheels y `wheels.sha256`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Tamano en disco: XML de 1.453.311 bytes y BIN de 91.187.634 bytes; el runtime comprimido ocupa 69.256.922 bytes; el repositorio completo, 0,2 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| LZC Camera crying detection (BEATs OpenVINO) | no disponible | Audio 2 s, fbank `[1,198,128]` | INT8 mixta (NNCF) | other (BEATs MIT) | OpenVINO IR |
| YAMNet classification-tflite/1 (Google) | no disponible | Audio, clasificacion AudioSet completa | float TFLite | Apache 2.0 | TFLite |
| BEATs iter3+ AS2M cpt2 (Microsoft, original) | no disponible | Audio, fbank | sin cuantizar | MIT | checkpoint PyTorch |

La comparativa se limita a los artefactos citados en la propia model card; no se dispone de datos de rendimiento para establecer diferencias cuantitativas entre ellos.

## Limitaciones y advertencias

- El audio de entrada de la camara es de 8 kHz; el remuestreo a 16 kHz no recupera frecuencias por encima de 4 kHz, lo que puede degradar la deteccion de llanto con componentes de alta frecuencia.
- El umbral de 0,24 se selecciono sobre los mismos datos exploratorios usados para la evaluacion, por lo que no es una calibracion valida para un hogar concreto.
- El autor advierte que los artefactos por si solos no establecen la fiabilidad de deteccion en el hogar ni la entrega de notificaciones al telefono.
- La licencia es "other": el uso comercial del clasificador BEATs queda sujeto a los terminos de la licencia MIT de Microsoft incluida en `BEATS-LICENSE.txt`; conviene revisarla antes de produccion.
- El repositorio no incluye grabaciones de camaras, datos de usuario, grabaciones de ESC-50 ni de OpenSLR, lo que limita la reproducibilidad de la evaluacion.
- No hay datos publicados de sesgos, tasas de alucinacion (no aplica a un clasificador) ni cobertura multilingue.
- Los archivos ejecutables deben fijarse a un commit del repositorio y verificarse contra los hashes SHA-256 listados antes de cargarse.
- El modelo YAMNet incluido (`1.tflite`) no lo carga el plugin nuevo, por lo que su presencia es solo de compatibilidad heredada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/manateelazycat/lzc-camera-crying-detect-assets
- Checkpoint BEATs de Microsoft: https://github.com/microsoft/unilm/tree/31c5b904ca1bf2afb4c234a6675c683a4e5fc7cd/beats
- YAMNet classification-tflite/1 en Kaggle: https://www.kaggle.com/models/google/yamnet/tfLite/classification-tflite/1
- Implementacion de YAMNet en TensorFlow Models: https://github.com/tensorflow/models/tree/master/research/audioset/yamnet
- NumPy 2.2.6 en PyPI: https://pypi.org/project/numpy/2.2.6/
- OpenVINO 2026.0.0 en PyPI: https://pypi.org/project/openvino/2026.0.0/
- openvino-telemetry 2025.2.0 en PyPI: https://pypi.org/project/openvino-telemetry/2025.2.0/
