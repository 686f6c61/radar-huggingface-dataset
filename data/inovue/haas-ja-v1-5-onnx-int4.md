# inovue/Haas-ja-v1.5-ONNX-int4

## Resumen

Haas-ja-v1.5-ONNX-int4 es una conversion no oficial del encoder del modelo de reconocimiento automatico del habla en japones Haas-ja-v1.5 de Third Intelligence, cuantizado a 4 bits para su ejecucion en dispositivo (on-device) mediante ONNX Runtime. El modelo original es un sistema ASR en japones publicado bajo licencia Apache 2.0; esta version reduce el peso del encoder de 655 MB (INT8 oficial) a 347 MB, manteniendo las mismas entradas y salidas que el encoder offline oficial.

El repositorio contiene unicamente los ficheros modificados: el encoder cuantizado (`encoder.onnx` de 0,6 MB y `encoder_weights.bin` de 347 MB) y el script de cuantizacion. El decoder, la red de hablante, el tokenizador y el resto de componentes se reutilizan sin cambios del repositorio oficial. Es una conversion independiente, no revisada ni respaldada por Third Intelligence, orientada a despliegues con recursos limitados donde el modelo INT8 oficial resulta demasiado pesado.

La relevancia de esta ficha radica en que permite ejecutar ASR japones de calidad cercana al modelo oficial en CPU ARM64 y entornos sin GPU, con una perdida de precision marginal (4,41 % CER frente a 4,34 % del INT8 oficial en el conjunto de prueba FLEURS).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de red neuronal para ASR (convoluciones pointwise reescritas como MatMul; arquitectura base no detallada en la informacion disponible) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio; pruebas con clips de 1,5 a 20 s) |
| Tipos de cuantizacion | 4 bits (MatMulNBits, simetrica, block size 128, accuracy level 4); codificacion posicional en FP16, resto de pesos en FP32 |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`encoder.onnx` + `encoder_weights.bin`) |

## Arquitectura y entrenamiento

El modelo es una conversion cuantizada del encoder de Haas-ja-v1.5-ONNX, que a su vez es la version ONNX del modelo ASR japones Haas-ja-v1.5 de Third Intelligence. La conversion parte del encoder en FP16 (`Haas-ja-v1.5-fp16/encoder.onnx` y `encoder_weights.bin`, revision `c456bae7792f550169e40c6141ce311f112795c7`) y aplica tres transformaciones: reescritura de convoluciones pointwise como operaciones `MatMul`, cuantizacion de los pesos de `MatMul` a 4 bits mediante `MatMulNBits` (simetrica, block size 128, accuracy level 4), y mantencion de la codificacion posicional en FP16 con el resto de pesos en FP32. No se utilizaron datos de entrenamiento ni de calibracion durante el proceso.

El modelo original Haas-ja-v1.5 incorpora una red de hablante ReDimNet2 (MIT) para la funcionalidad de "focus mode" (registro de voz), que no se redistribuye en este repositorio sino que se obtiene del descarga oficial. Los encoders en streaming no estan incluidos, por lo que la opcion `--stream` no funciona con esta carpeta. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO del modelo base.

## Capacidades

- Reconocimiento automatico del habla en japones en modo offline (verbatim).
- Focus mode: registro de una voz concreta y filtrado de hablantes, siempre que se use junto con los ficheros oficiales no modificados.
- Vocabulario personalizado (custom vocabulary), heredado del encoder oficial.
- Mismas entradas y salidas que el encoder offline oficial, lo que facilita el intercambio directo.
- Ejecucion en dispositivo (on-device) mediante ONNX Runtime, sin GPU.
- No incluye soporte de streaming (los encoders de streaming no estan en el repositorio).
- No dispone de capacidades de generacion de texto, codigo, matematicas ni vision.

## Casos de uso

- Transcripcion de audio en dispositivos embebidos: el encoder de 347 MB cabe en dispositivos con memoria limitada y se ejecuta en CPU ARM64, lo que permite transcribir audio en japones sin conexion en dispositivos IoT o edge.
- Aplicaciones de accesibilidad en tiempo real: integracion en apps de subtitulado para audio pregrabado o clips cortos (1,5 a 20 s) en japones, aprovechando la ventana de audio validada en las pruebas del autor.
- Asistentes de voz locales: uso como componente ASR en asistentes de voz en japones que requieren privacidad y funcionamiento offline, combinado con el decoder y tokenizador oficiales.
- Transcripcion de reuniones con identificacion de hablante: gracias al focus mode (registro de voz) se puede filtrar la voz de un participante concreto en grabaciones con solapamiento de voces, siempre que se complete el conjunto con los ficheros oficiales.
- Procesamiento por lotes en servidores sin GPU: despliegue en servidores CPU para transcribir grandes volumenes de audio japones con un coste de memoria reducido frente al modelo INT8 oficial.
- Integracion en pipelines de audio para investigacion: uso como baseline ligero en experimentos de ASR japones donde el rendimiento del modelo INT8 oficial es excesivo para el hardware disponible.

## Benchmarks y rendimiento

Tasa de error de caracteres (CER) sobre 217 clips (cada tercer clip, 47 minutos) del conjunto de prueba japones de FLEURS, modo `verbatim`, ONNX Runtime 1.32.0 en CPU ARM64, ignorando espacios y puntuacion:

| Condicion | INT8 oficial | Este 4-bit |
|---|---:|---:|
| Tal como se grabo | 4,34 % | 4,41 % |
| Ruido rosa a 10 dB SNR | 4,68 % | 4,81 % |

Focus mode (comprobado solo en 14 clips de 2 hablantes, con otra voz solapada y el hablante registrado): 7,1 % (INT8) y 7,4 % (4-bit).

Estas pruebas son del autor de la conversion, no del benchmark oficial (asr-ja-bench), y no son comparables con las cifras de las model cards oficiales. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el encoder cuantizado ocupa 347 MB en disco (frente a 655 MB del INT8 oficial); el consumo en memoria durante la inferencia no esta detallado en la informacion disponible.
- GPU recomendadas: no se especifican; el modelo esta orientado a CPU (pruebas realizadas en ARM64 Linux, Neoverse N1, 4 hilos).
- Cabe en GPU consumer: no disponible (no se documenta despliegue en GPU).
- Opciones de despliegue: ONNX Runtime (version reciente; con 1.32.0 el rendimiento es 10-20 % mas lento que el INT8 oficial en audio de 5-20 s e igual en 1,5 s; con 1.23.2 era mas de 2 veces mas lento). Se ejecuta con `python -m ondevice.onnx.run` del repositorio Haas-ASR.
- Latencia y throughput: no se proporcionan cifras absolutas, solo la comparativa relativa frente al INT8 oficial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (CER FLEURS ja) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Haas-ja-v1.5-ONNX-int4 (este) | No disponible (encoder 347 MB) | No disponible | 4,41 % (prueba del autor) | Apache 2.0 | Hugging Face (no oficial) |
| Haas-ja-v1.5-ONNX INT8 oficial | No disponible (encoder 655 MB) | No disponible | 4,34 % (prueba del autor) | Apache 2.0 | Hugging Face (oficial) |
| Haas-ja-v1.5 (modelo base) | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face (oficial) |

No se dispone de datos de otros modelos ASR japoneses comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Conversion no oficial: no esta revisada ni respaldada por Third Intelligence; el uso en produccion debe validarse por cuenta propia.
- Sin datos de calibracion: la cuantizacion a 4 bits se realizo sin datos de entrenamiento ni calibracion, lo que puede afectar a la precision en dominios distintos a los probados.
- Streaming no soportado: los encoders de streaming no estan incluidos y `--stream` no funciona.
- Dependencia de ficheros oficiales: el decoder, la red de hablante, el tokenizador y el resto de componentes deben descargarse del repositorio oficial; el repositorio solo contiene los ficheros modificados.
- Pruebas de precision limitadas: las evaluaciones son del autor de la conversion (217 clips, 47 minutos) y no son comparables con el benchmark oficial asr-ja-bench.
- Solo japones: no se documenta soporte multilingue.
- Version de ONNX Runtime critica: con versiones antiguas (1.23.2) el rendimiento se degrada mas de 2 veces respecto al INT8.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la red ReDimNet2 (MIT) no se redistribuye y debe obtenerse del descarga oficial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/inovue/Haas-ja-v1.5-ONNX-int4
- Modelo base: https://huggingface.co/third-intelligence/Haas-ja-v1.5
- Version ONNX oficial: https://huggingface.co/third-intelligence/Haas-ja-v1.5-ONNX
- Repositorio de codigo Haas-ASR: https://github.com/third-intelligence/Haas-ASR
- Red de hablante ReDimNet2: https://github.com/PalabraAI/redimnet2
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Benchmark oficial asr-ja-bench: https://huggingface.co/datasets/third-intelligence/asr-ja-bench
