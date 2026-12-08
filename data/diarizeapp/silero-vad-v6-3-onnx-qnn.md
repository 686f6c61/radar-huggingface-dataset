# diarizeapp/silero-vad-v6.3-onnx-qnn

## Resumen

Silero VAD v6.3 en formato ONNX precompilado para el Execution Provider QNN de Qualcomm, orientado a la NPU Hexagon HTP del SoC Snapdragon X Elite. El modelo base es `snakers4/silero-vad`, un detector de actividad de voz (VAD) ampliamente usado en pipelines de reconocimiento de voz, diarizacion y procesamiento de audio en tiempo real. Esta variante no reentrena ni modifica los pesos del modelo original: empaqueta los grafos ONNX con contextos EPContext precompilados para que la inferencia se ejecute en la NPU en lugar de la CPU.

El repositorio lo mantiene `diarizeapp` para la resolucion automatica de modelos segun el hardware disponible dentro de su herramienta `diarize`. Incluye cuatro buckets estaticos por tamano de lote (b1, b1_w8a16, b16, b64) con sus correspondientes ficheros de pesos binarios. La relevancia actual esta en la ejecucion de VAD en NPU de portatiles ARM (Snapdragon X Elite), lo que reduce el consumo energetico y libera CPU en aplicaciones de transcripcion continua.

No se dispone de informacion sobre arquitectura interna detallada, numero de parametros ni composicion del dataset en la documentacion proporcionada; los datos proceden del modelo base Silero VAD v6.3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Silero VAD v6.3, red neuronal para deteccion de voz) |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (procesa ventanas de audio de 16 kHz; el modelo base usa frames de 512 muestras) |
| Tipos de cuantizacion | FP32 (buckets b1, b16, b64) y W8A16 (bucket b1_w8a16) |
| Idiomas soportados | no disponible (el VAD es independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | ONNX con EPContext QNN (`*_qnn_ctx.onnx`) y binarios asociados (`*_qnn.bin`) |
| Frecuencia de muestreo | 16 kHz |
| Tamanos de lote | 1, 16, 64 (estaticos) y 1 cuantizado W8A16 |
| Acelerador objetivo | Qualcomm Hexagon HTP (QNNExecutionProvider) en Snapdragon X Elite |

## Arquitectura y entrenamiento

El modelo base Silero VAD v6.3 es un detector de actividad de voz ligero que opera sobre audio a 16 kHz y clasifica fragmentos como voz o no voz. La documentacion disponible no detalla la topologia interna (capas, dimensiones, numero de parametros) ni los datos de entrenamiento del modelo original. Esta variante no introduce cambios en el entrenamiento: se limita a la compilacion de los grafos ONNX para el backend QNN de Qualcomm.

La innovacion tecnica principal es el uso de EPContext, un mecanismo de ONNX Runtime que permite almacenar grafos ya compilados para un Execution Provider concreto. Esto evita el coste de compilacion en el primer arranque y permite que la inferencia se ejecute directamente en la NPU Hexagon HTP. Se ofrecen buckets por tamano de lote estatico para adaptar la forma del grafo a distintas cargas, y una variante W8A16 que cuantiza los pesos a 8 bits manteniendo activaciones en 16 bits para el caso de un solo frame.

## Capacidades

- Deteccion de actividad de voz sobre audio a 16 kHz, clasificando frames como voz o silencio.
- Ejecucion en NPU Hexagon HTP mediante QNNExecutionProvider, con contextos precompilados.
- Procesamiento por lotes estaticos: lotes de 1, 16 y 64 frames para distintos regimenes de carga.
- Variante cuantizada W8A16 para lote 1, orientada a minima latencia y menor huella de memoria.
- Integracion con ONNX Runtime y con la herramienta `diarize` para resolucion automatica segun hardware.
- No soporta tool calling, agentes, vision, audio generativo ni capacidades multilingues de texto: es exclusivamente un clasificador de voz.

## Casos de uso

- Diarizacion de reuniones: el modelo segmenta turnos de voz antes de enviar el audio a un sistema de speaker diarization, reduciendo el procesamiento de silencios y mejorando la precision de los cambios de hablante.
- Transcripcion en tiempo real en portatiles Snapdragon X Elite: al ejecutarse en la NPU, el VAD filtra silencios sin cargar la CPU, lo que permite mantener el reconocimiento de voz activo con menor consumo energetico.
- Deteccion de inicio y fin de locucion en asistentes de voz: los buckets b1 y b1_w8a16 permiten clasificar frames individuales con baja latencia para activar la captura solo cuando hay voz.
- Procesamiento por lotes de archivos de audio: el bucket b64 procesa 64 frames simultaneos, adecuado para indexar grandes volumenes de grabaciones en servidores con hardware Qualcomm.
- Filtrado previo en pipelines de subtitulado: elimina segmentos sin voz antes de la transcripcion, reduciendo costes de computo en modelos ASR de mayor tamano.
- Telefonia y centros de contacto: deteccion de voz en llamadas para medir tiempos de habla, silencios y actividad del agente en entornos con hardware ARM.
- Control de grabacion en dispositivos: activacion de microfono solo ante voz detectada, con la variante cuantizada para minimizar consumo en lote 1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Acelerador objetivo: NPU Hexagon HTP integrada en Qualcomm Snapdragon X Elite; no esta pensado para GPU convencionales ni para CPU generica.
- VRAM: no aplica en el sentido de GPU; el modelo reside en memoria compartida del sistema y en la NPU. El tamano del repositorio es de 0.0 GB, lo que sugiere pesos muy ligeros.
- GPU recomendadas: no aplica; requiere QNNExecutionProvider y hardware Qualcomm compatible.
- Cabe en consumer hardware: si, en equipos con Snapdragon X Elite; no es desplegable en GPUs de consumo como RTX 4090 sin recompilar a otro Execution Provider.
- Opciones de despliegue: ONNX Runtime con QNNExecutionProvider; los contextos EPContext estan precompilados y no requieren compilacion en el primer arranque. Para otros backends habria que usar el modelo base `snakers4/silero-vad`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| diarizeapp/silero-vad-v6.3-onnx-qnn | no disponible | audio 16 kHz, lotes 1/16/64 | MIT | Hugging Face | Precompilado para NPU Hexagon HTP |
| snakers4/silero-vad (base) | no disponible | audio 16 kHz | MIT | Hugging Face, PyTorch Hub | Version generica, ejecutable en CPU/GPU |
| WebRTC VAD | no disponible | frames de audio | BSD | Incluido en WebRTC | Algoritmo clasico, muy ligero, menor precision en ruido |
| Silero VAD ONNX generico | no disponible | audio 16 kHz | MIT | Multiples repositorios | Sin optimizacion para NPU Qualcomm |

## Limitaciones y advertencias

- Especifico de hardware: los contextos EPContext solo funcionan con QNNExecutionProvider y NPU Hexagon HTP de Qualcomm; no son portables a otros aceleradores.
- Buckets estaticos: los tamanos de lote estan fijados (1, 16, 64); entradas con otras formas requieren recompilacion o usar el modelo base.
- Sin datos de evaluacion propios: no se han publicado metricas de precision, latencia ni tasa de falsos positivos en esta variante.
- Dependencia del modelo base: hereda las limitaciones de Silero VAD v6.3 en cuanto a ruido de fondo, musica y voces superpuestas.
- Riesgo de falsos positivos y negativos en entornos ruidosos, comun en todos los VAD; conviene calibrar umbrales en produccion.
- Licencia MIT: permite uso comercial, pero se recomienda conservar el aviso de copyright y verificar la licencia del modelo base.
- Sin soporte multilingue de texto ni capacidades generativas: no debe emplearse fuera de la deteccion de voz.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/diarizeapp/silero-vad-v6.3-onnx-qnn
- Modelo base: https://huggingface.co/snakers4/silero-vad
- Perfil del autor: https://huggingface.co/diarizeapp
- Repositorio Silero VAD (GitHub): https://github.com/snakers4/silero-vad
- ONNX Runtime QNN Execution Provider: https://onnxruntime.ai/docs/execution-providers/QNN-ExecutionProvider.html
