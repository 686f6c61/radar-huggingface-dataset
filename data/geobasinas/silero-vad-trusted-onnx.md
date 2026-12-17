# geobasinas/silero-vad-trusted-onnx

## Resumen

`silero-vad-trusted-onnx` es un repositorio de Hugging Face que redistribuye sin modificaciones los pesos oficiales de Silero VAD v6.3 en formato ONNX (`silero_vad_16k_sequence.onnx`), un detector de actividad de voz (VAD) desarrollado por el equipo de Silero (snakers4). El modelo resuelve el problema de segmentar audio en tramos con voz y tramos de silencio o ruido, una pieza critica en pipelines de reconocimiento automatico del habla, telefonía y asistentes de voz. El autor del repositorio, `geobasinas`, lo publica como copia verificada del artefacto oficial, sin conversiones ni cuantizacion.

La relevancia de esta ficha radica en que el repositorio documenta explicitamente el contrato de entrada/salida del modelo y advierte de un problema practico: de los tres ficheros ONNX que distribuye el repositorio oficial, solo la variante de tipo secuencia detecta voz real cuando se alimenta correctamente. En pruebas con voz en griego, el 83 % de las tramas superaron una probabilidad de 0,5 y el maximo fue 1,0, mientras que las variantes de 512 muestras sin estado dieron valores cercanos a cero sobre el mismo audio.

El modelo es un detector binario por trama, no un generador de texto, por lo que no aplican parametros de LLM, contexto de tokens ni benchmarks de razonamiento. Su interes es de integracion: define con precision el estado LSTM (`h`, `c`) y el contexto de 64 muestras que hay que arrastrar entre tramas de 512 muestras a 16 kHz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal con capa recurrente LSTM (estado `h`/`c` de `[1, 1, 128]`) y ventana de entrada de 576 muestras; variante "sequence" del VAD de Silero v6.3 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 576 muestras de entrada por fila (64 de contexto izquierdo + 512 de trama actual); estado recurrente persistente entre tramas |
| Tipos de cuantizacion | no disponible (el autor indica explicitamente que no se ha aplicado cuantizacion) |
| Idiomas soportados | no disponible (el modelo es independiente del idioma; el autor solo reporta pruebas con voz en griego) |
| Licencia | MIT |
| Formato de pesos | ONNX (`silero_vad_16k_sequence.onnx`), ejecutable con onnxruntime |

## Arquitectura y entrenamiento

El modelo es un detector de actividad de voz de Silero en su version v6.3, exportado a ONNX en la variante de secuencia. La entrada es un tensor `float32` de forma `[N, 576]`, donde cada fila combina 64 muestras de contexto izquierdo arrastradas de la trama anterior con las 512 muestras de la trama actual. El modelo mantiene un estado LSTM explicito (`h` y `c`, ambos `float32` de forma `[1, 1, 128]`) que debe inicializarse a ceros al comienzo del flujo y realimentarse con `hn` y `cn` en cada paso; el autor advierte de que no debe reiniciarse a mitad de una secuencia. La salida es `speech_probs`, un vector `float32` de forma `[N]` con una probabilidad de voz entre 0 y 1 por fila.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens o muestras de audio, ni sobre si se aplicaron tecnicas de ajuste fino o refuerzo. El autor indica que los pesos son identicos a los oficiales de `snakers4/silero-vad`, sin conversion, sin cuantizacion y sin codigo de terceros. La unica innovacion documentada en esta ficha es de caracter operativo: la variante de secuencia con estado recurrente y contexto de 64 muestras es la unica de las tres exportaciones ONNX del repositorio oficial que detecta voz real cuando se alimenta segun el contrato descrito.

## Capacidades

- Deteccion de actividad de voz por trama a 16 kHz en mono, con una probabilidad de voz por cada 512 muestras.
- Mantenimiento de estado LSTM entre tramas, lo que permite procesar audio en streaming sin reiniciar el detector.
- Funcionamiento independiente del idioma, segun el diseno del VAD de Silero; el autor solo documenta pruebas con voz en griego.
- Umbralizacion configurable por el integrador: el autor recomienda iniciar un turno por encima de ~0,6 y cerrarlo tras ~300 ms por debajo de ~0,4.
- Ejecucion en CPU mediante `CPUExecutionProvider` de onnxruntime, sin requisito de GPU.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio generativo, tool calling ni agentes; es un clasificador de tramas.

## Casos de uso

- Segmentacion previa a ASR: el detector se ejecuta trama a trama sobre el flujo de audio de 16 kHz y se usa la probabilidad de voz para recortar los tramos con habla antes de enviarlos a un modelo de reconocimiento, reduciendo el coste de transcripcion de silencios y ruido.
- Telefonia y VoIP en tiempo real: al mantener el estado LSTM entre tramas de 20 ms (512 muestras a 16 kHz), el modelo puede decidir cuando abrir y cerrar un turno de voz con una latencia de una trama, lo que encaja en la gestion de llamadas y en la deteccion de fin de habla.
- Asistentes de voz con deteccion de fin de turno: la regla de cierre de ~300 ms por debajo de 0,4 permite implementar deteccion de fin de frase sin un modelo adicional de puntuacion.
- Filtrado de audio para pipelines de datos: en la construccion de corpus de habla, el VAD descarta ficheros o segmentos sin voz antes de etiquetarlos o transcribirlos, ahorrando computo en etapas posteriores.
- Control de grabacion y ahorro de ancho de banda: en aplicaciones de notas de voz o videollamada, el detector activa la transmision solo cuando hay voz y la suspende en silencios prolongados.
- Sistemas de vigilancia de audio y activacion por voz: el modelo sirve como primera etapa de un pipeline de wake-word o de monitorizacion de eventos sonoros, descartando el silencio antes de invocar modelos mas costosos.
- Integracion en servicios sin GPU: al ejecutarse con onnxruntime en CPU, es adecuado para contenedores ligeros, dispositivos embebidos o funciones serverless donde no hay acelerador disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado por el autor es cualitativo y sobre voz en griego: con la variante de secuencia, el 83 % de las tramas superaron una probabilidad de 0,5 y el maximo fue 1,0; las variantes de 512 muestras sin estado dieron valores cercanos a cero sobre el mismo audio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta pensado para ejecutarse en CPU con onnxruntime.
- GPU recomendadas: no disponible; no se documenta uso de GPU ni proveedores CUDA/TensorRT.
- Compatibilidad con GPU de consumo: no disponible; el autor solo muestra el ejemplo con `CPUExecutionProvider`.
- Opciones de despliegue: onnxruntime (Python, con `CPUExecutionProvider` segun el ejemplo de la model card); no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible; la unica referencia temporal es la ventana de 512 muestras a 16 kHz, equivalente a 20 ms de audio por trama.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Estado recurrente | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `geobasinas/silero-vad-trusted-onnx` (Silero VAD v6.3, variante secuencia) | VAD ONNX | 576 muestras (64 de contexto + 512 de trama) a 16 kHz | Si, LSTM `h`/`c` de `[1, 1, 128]` | MIT | Hugging Face y repositorio oficial `snakers4/silero-vad` |
| Silero VAD v6.3, variante ONNX de 512 muestras | VAD ONNX | 512 muestras a 16 kHz | No documentado en esta ficha | MIT | Repositorio oficial `snakers4/silero-vad` |
| Otros detectores VAD (WebRTC VAD, por ejemplo) | VAD basado en reglas/energia | Tramas de audio | No | Disponible bajo licencias de sus proyectos | No evaluado en la informacion disponible |

La comparativa se limita a las variantes del propio Silero VAD descritas en la model card; no se dispone de datos de benchmarks frente a otros detectores.

## Limitaciones y advertencias

- El repositorio es una copia de pesos oficiales; la responsabilidad de mantenimiento y de posibles cambios en el modelo subyacente recae en el proyecto `snakers4/silero-vad`.
- La model card advierte de que solo la variante de secuencia detecta voz real cuando se alimenta correctamente; usar las variantes de 512 muestras sin el contrato adecuado produce probabilidades cercanas a cero.
- El estado LSTM (`h`, `c`) no debe reiniciarse a mitad de una secuencia; hacerlo degrada la deteccion.
- El contexto de 64 muestras debe arrastrarse entre tramas; la primera fila se rellena con ceros.
- El umbral de decision no viene fijado por el modelo: el autor recomienda iniciar turno por encima de ~0,6 y cerrarlo tras ~300 ms por debajo de ~0,4, valores que pueden requerir ajuste segun el dominio.
- La evidencia empirica publicada se limita a voz en griego; no hay datos de evaluacion en otros idiomas ni en condiciones de ruido especificas.
- Riesgo de alucinacion: no aplica, al ser un clasificador binario por trama y no un modelo generativo.
- Restricciones de licencia: MIT, con las mismas condiciones que el proyecto upstream de Silero Team; se permite uso comercial siempre que se conserve el aviso de copyright y la licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/geobasinas/silero-vad-trusted-onnx
- Repositorio oficial de Silero VAD: https://github.com/snakers4/silero-vad
