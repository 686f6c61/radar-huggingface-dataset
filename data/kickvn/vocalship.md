# kickvn/vocalship

## Resumen

VocalShip es un paquete de dos modelos ONNX derivados de Inworld Voice Isolator Realtime v1 (`inworld/voice-isolator`), publicados por el usuario kickvn para alimentar el plugin VocalShip de KICK. Su funcion es la supresion de ruido de fondo en grabaciones de voz, es decir, aislar la voz humana limpia a partir de una senal de audio contaminada. El repositorio ocupa 0,2 GB e incluye dos variantes: una orientada a GPU con pesos en fp16 (134 MB) y otra orientada a CPU con la mayoria de pesos en int8 (93 MB).

La relevancia de este modelo radica en su empaquetado: no es un modelo de lenguaje, sino un modelo de audio convolucional y de espacio de estados exportado a ONNX para inferencia local en tiempo real. La variante GPU esta pensada para DirectML y la variante CPU para ejecucion nativa sin acelerador dedicado, lo que permite integrarlo en plugins de edicion de audio o en aplicaciones de escritorio sin necesidad de una GPU dedicada.

La adaptacion respecto al modelo original consiste en procesar bloques de 32 frames con una cache de atencion temporal de 256 frames, lo que facilita el streaming y reduce la latencia de inferencia. Se distribuye bajo licencia Apache 2.0, con los derechos heredados de Inworld AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para supresion de ruido de voz con modulo de espacio de estados (state-space scan) y atencion temporal, exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; ventana de proceso de 32 frames por bloque con cache de atencion temporal de 256 frames |
| Tipos de cuantizacion | fp16 (variante `voice-gpu.onnx`), int8 mayoritario (variante `voice-cpu.onnx`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`voice-gpu.onnx`, `voice-cpu.onnx`) |

## Arquitectura y entrenamiento

El modelo base es Inworld Voice Isolator Realtime v1, un modelo de supresion de ruido de voz para audio en tiempo real. La variante exportada a ONNX mantiene la red neuronal del modelo original y la adapta al procesamiento por bloques: en lugar de procesar la senal completa, opera sobre bloques de 32 frames y mantiene una cache de atencion temporal de 256 frames para conservar informacion del contexto previo durante la inferencia en streaming.

En la version `voice-gpu.onnx` los pesos se almacenan en fp16 y esta pensada para ejecutarse mediante DirectML. En `voice-cpu.onnx` la mayoria de pesos se cuantizan a int8 y se elimina del grafo el escaneo del espacio de estados (state-space scan), que pasa a ejecutarse en el codigo del propio plugin; por ello este archivo no funciona de manera autonoma. Ambas variantes fueron probadas con ONNX Runtime 1.17.3. No se dispone de informacion sobre el numero de tokens o horas de audio empleados en el entrenamiento ni sobre si se aplicaron tecnicas de ajuste adicionales; los datos de entrenamiento y la licencia completa se encontrarian en el archivo `NOTICE.txt` del repositorio.

## Capacidades

- Supresion de ruido de fondo en grabaciones de voz, aislando la senal vocal.
- Inferencia en streaming por bloques de 32 frames con cache de atencion temporal de 256 frames.
- Ejecucion en GPU mediante DirectML (variante fp16).
- Ejecucion en CPU con pesos cuantizados a int8 (variante int8, requiere el soporte del codigo del plugin para el escaneo del espacio de estados).
- Integracion como plugin de audio (VocalShip de KICK) mediante ONNX Runtime 1.17.3.
- No es un modelo generativo: no produce texto, codigo ni razonamiento, y no soporta tool calling ni capacidades de agente.

## Casos de uso

- Edicion de voz en tiempo real en aplicaciones de escritorio: la variante `voice-gpu.onnx` en fp16 y DirectML puede procesar bloques de 32 frames con baja latencia, adecuandose a pipelines de grabacion y monitorizacion en directo.
- Limpieza de grabaciones de podcast o entrevistas: la variante `voice-cpu.onnx` cuantizada a int8 permite eliminar ruido de fondo en equipos sin GPU, procesando el audio por bloques tras la captura.
- Integracion en plugins de DAW o herramientas de postproduccion: el formato ONNX y el empaquetado como parte del plugin VocalShip facilitan la carga directa con ONNX Runtime 1.17.3 sin dependencias adicionales de framework.
- Preprocesado de audio para sistemas de reconocimiento de voz: al eliminar ruido ambiental antes de la transcripcion, se reduce la tasa de error de los motores ASR en entornos con contaminacion acustica.
- Videollamadas y comunicaciones en tiempo real: el modelo puede aplicarse a la pista de audio entrante o saliente para mejorar la inteligibilidad en oficinas o espacios compartidos.
- Demos y prototipos de investigacion en procesamiento de audio: el tamano reducido (93 MB en CPU y 134 MB en GPU) y la licencia Apache 2.0 facilitan la experimentacion local y el despliegue en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para la variante fp16 (`voice-gpu.onnx`, 134 MB): no disponible con precision; el peso del modelo es reducido y deberia caber en practicamente cualquier GPU con soporte DirectML.
- Variante CPU (`voice-cpu.onnx`, 93 MB): pensada para ejecutarse en CPU con pesos en int8, sin requisitos de GPU.
- GPU recomendadas: no se especifican; la variante GPU requiere soporte DirectML (GPUs compatibles con DirectX 12 en Windows).
- Cabe en GPU de consumo: si, siempre que el sistema disponga de DirectML; no se detallan modelos concretos.
- Opciones de despliegue: ONNX Runtime 1.17.3 (version probada por el autor), integrado en el plugin VocalShip de KICK; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de audio.
- Latencia y throughput: no disponibles; el diseno por bloques de 32 frames con cache de 256 frames sugiere procesamiento en streaming, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VocalShip (`kickvn/vocalship`) | Supresion de ruido de voz | ONNX | 93 MB (CPU) / 134 MB (GPU) | Apache 2.0 | Hugging Face |
| Inworld Voice Isolator Realtime v1 (`inworld/voice-isolator`) | Supresion de ruido de voz | no disponible en la informacion | no disponible | no disponible | Hugging Face (modelo base) |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- `voice-cpu.onnx` no funciona de manera autonoma: el escaneo del espacio de estados se ejecuta en el codigo del plugin, por lo que requiere el plugin VocalShip para funcionar.
- La variante GPU depende de DirectML, lo que limita su uso a plataformas con soporte DirectX 12 (principalmente Windows).
- Version de runtime probada: ONNX Runtime 1.17.3; no se garantiza compatibilidad con otras versiones.
- No se dispone de informacion sobre sesgos, idiomas soportados ni comportamiento en audio multilingue.
- No se dispone de datos de entrenamiento ni de evaluaciones de calidad de la supresion de ruido; el rendimiento real puede variar segun el tipo de ruido y la calidad de la grabacion.
- Al ser un modelo de audio, no debe utilizarse como modelo de lenguaje ni para tareas generativas de texto.
- La licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento y la licencia completa se encuentran en `NOTICE.txt` y no estan disponibles en la informacion proporcionada; conviene revisarlos antes de un despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kickvn/vocalship
- Modelo base: https://huggingface.co/inworld/voice-isolator
