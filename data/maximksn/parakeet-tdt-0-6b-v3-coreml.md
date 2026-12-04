# maximksn/parakeet-tdt-0.6b-v3-coreml

## Resumen

Parakeet TDT 0.6B v3 Core ML es una conversión del encoder del modelo de reconocimiento automático del habla (ASR) `nvidia/parakeet-tdt-0.6b-v3` a formato Core ML, publicada por el usuario maximksn. El objetivo es ejecutar el encoder sobre GPU de Apple Silicon (macOS 14 o superior) con una latencia muy reducida, manteniendo la fidelidad numérica respecto al modelo original de NVIDIA. La conversión parte de la exportación ONNX de terceros `istupakov/parakeet-tdt-0.6b-v3-onnx`.

El modelo resuelve el problema de desplegar un ASR de ~0,6 mil millones de parámetros en hardware de consumo Apple sin depender de ONNX Runtime en CPU. Para ello fija la entrada a 15 segundos (1501 tramas log-mel) y compila el encoder como ML Program en fp16, lo que permite alcanzar aproximadamente 0,03 s por fragmento en GPU de la serie M, frente a 0,05-0,17 s en CPU.

La relevancia actual radica en la combinación de tres decisiones: enmascarado del padding tras cada convolución de subsampling (que corrige una fuga de hasta el 35% en las salidas del export ONNX), entrada de tamaño fijo y precisión fp16. El resultado es un encoder que, según el autor, produce transcripciones idénticas a las del modelo ONNX sin padding en los ficheros de prueba, con una diferencia relativa media inferior al 0,5% en voz. El repositorio ocupa 1,2 GB y se distribuye bajo licencia CC-BY-4.0, la misma del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de Parakeet TDT (transformer con subsampling convolucional), compilado como ML Program de Core ML |
| Parametros totales | no disponible (el modelo base se denomina 0.6B; el repo solo contiene el encoder) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de audio de 15 s (1501 tramas log-mel) |
| Tipos de cuantizacion | fp16 (unico formato publicado) |
| Idiomas soportados | no disponible (la model card no los detalla; depende del modelo base) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `parakeet_encoder.mlmodelc` (ML Program compilado, fp16) |
| Entrada `features` | float32 [1, 128, 1501], tramas log-mel con ceros tras la longitud |
| Entrada `length` | int32 [1], tramas en uso (maximo 1501) |
| Salida `encoded` | float32 [1, 1024, 188] |
| Salida `encoded_len` | int32 [1] |
| Modelo base | nvidia/parakeet-tdt-0.6b-v3 |
| Export ONNX de origen | istupakov/parakeet-tdt-0.6b-v3-onnx |
| Tamano del repo | 1,2 GB |
| Requisito de plataforma | macOS 14 o superior, GPU de Apple Silicon |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: es una conversion de formato del encoder de Parakeet TDT 0.6B v3 de NVIDIA. La arquitectura subyacente es la del encoder de Parakeet, un transformer con tres etapas de subsampling convolucional que transforma tramas log-mel de 128 canales en representaciones de 1024 dimensiones y 188 posiciones temporales para una ventana de 15 segundos. El decodificador TDT (Token-and-Duration Transducer) y el front-end mel (`nemo128.onnx`) no forman parte de este repositorio Core ML, pero se indican como piezas complementarias del export ONNX de origen.

La innovacion tecnica principal es el enmascarado del padding. En el export ONNX original, el padding se filtra a traves de las tres convoluciones de subsampling, de modo que la salida para las tramas dentro de la longitud depende de cuanto padding haya detras (hasta un 35% de desviacion). El autor aplica una mascara de ceros despues de cada etapa (`parakeet_mask.py`), de forma que la salida dentro de la longitud es la misma independientemente del padding posterior. A esto se suma la fijacion de la entrada en 1501 tramas y el uso de fp16, que reduce el tamano a la mitad y permite ejecucion rapida en GPU. No se documentan datos de entrenamiento, tokens, composicion del dataset ni fases de RLHF/DPO, ya que no se ha reentrenado el modelo.

## Capacidades

- Reconocimiento automatico del habla (ASR) por lotes: transcripcion de audio en ventanas de hasta 15 segundos mediante el encoder convertido, combinado con el decodificador TDT y el front-end mel del export ONNX.
- Ejecucion en GPU de Apple Silicon: inferencia acelerada por Core ML en macOS 14 o superior.
- Fidelidad numerica al modelo original: diferencia relativa media inferior al 0,5% en voz y transcripciones identicas en los ficheros de prueba, segun el autor.
- Independencia del padding: la salida dentro de la longitud es estable frente a la cantidad de padding posterior, gracias al enmascarado tras cada convolucion.
- No incluye tool calling, function calling, capacidades de agente, vision, audio generativo ni modo de razonamiento.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No es un modelo de generacion de texto libre: su unica funcion es producir representaciones del audio para el decodificador ASR.

## Casos de uso

- Transcripcion local en Mac: integrar el encoder en una aplicacion de escritorio para macOS que transcriba notas de voz o reuniones en fragmentos de 15 segundos, aprovechando la GPU de Apple Silicon y la baja latencia (~0,03 s por fragmento).
- Subtitulado en tiempo casi real: procesar audio en ventanas de 15 s y encadenar las salidas del encoder con el decodificador TDT para generar subtitulos en directo en un Mac, sin depender de servicios en la nube.
- Herramientas de accesibilidad: dictado por voz en aplicaciones nativas de macOS para usuarios con movilidad reducida, con inferencia local que evita enviar audio a servidores externos.
- Procesamiento por lotes de archivos de audio: transcripcion de grandes volumenes de grabaciones (podcasts, entrevistas, clases) en un pipeline offline que ejecute el encoder Core ML sobre GPU y el decodificador en el mismo equipo.
- Investigacion en ASR: banco de pruebas para comparar la fidelidad entre la exportacion ONNX y la conversion Core ML, o para estudiar el efecto del enmascarado de padding en arquitecturas con subsampling convolucional.
- Prototipado de asistentes de voz en el ecosistema Apple: base para un asistente que capture audio del microfono, lo trocee en ventanas de 15 s y lo transcriba localmente antes de pasarlo a un modelo de lenguaje.
- Integracion en aplicaciones Swift: al ser un ML Program compilado, puede cargarse desde Core ML en apps de macOS escritas en Swift sin necesidad de Python en tiempo de ejecucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (WER, MMLU, etc.) en la informacion disponible. El autor unicamente reporta mediciones de latencia y fidelidad de la conversion:

| Metrica | Valor reportado |
|---|---|
| Latencia por fragmento en GPU de la serie M | ~0,03 s |
| Latencia por fragmento en CPU | 0,05-0,17 s |
| Diferencia relativa media frente a ONNX Runtime fp32 en CPU (sin padding) | inferior al 0,5% en voz |
| Transcripciones en los ficheros de prueba | identicas a las del modelo ONNX sin padding |
| Desviacion del export ONNX por fuga de padding | hasta el 35% |

## Requisitos de hardware

- Plataforma: macOS 14 o superior con GPU de Apple Silicon (serie M); no se soporta en equipos Intel ni en otras plataformas.
- VRAM/unified memory estimada: no disponible de forma explicita; el repositorio pesa 1,2 GB y el encoder opera en fp16, por lo que el consumo de memoria unificada sera del orden de unos pocos GB incluyendo buffers intermedios.
- GPU recomendadas: cualquier chip de Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra); el autor mide ~0,03 s por fragmento en GPU de la serie M.
- Cabe en hardware de consumo: si, en cualquier Mac con Apple Silicon; no aplica a GPU NVIDIA o AMD.
- Opciones de despliegue: Core ML de forma nativa (carga de `parakeet_encoder.mlmodelc`), junto con el front-end mel `nemo128.onnx` y el decodificador `decoder_joint-model.onnx` del repo `istupakov/parakeet-tdt-0.6b-v3-onnx`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Throughput y latencia: ~0,03 s por fragmento de 15 s en GPU, lo que equivale a un factor de tiempo real de aproximadamente 500x en el encoder (sin contar el decodificador).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| maximksn/parakeet-tdt-0.6b-v3-coreml | encoder de un modelo de 0,6B | 15 s fijos (1501 tramas) | Core ML (fp16) | CC-BY-4.0 | Hugging Face, 0 descargas |
| nvidia/parakeet-tdt-0.6b-v3 | 0,6B | no disponible en esta ficha | pesos NeMo originales | CC-BY-4.0 | Hugging Face (NVIDIA) |
| istupakov/parakeet-tdt-0.6b-v3-onnx | 0,6B | variable (sin padding fijo) | ONNX (fp32) | CC-BY-4.0 (heredada) | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base, ya que la informacion proporcionada no incluye otros modelos ASR comparables con datos verificables. La diferencia clave entre las tres versiones es el formato y la plataforma objetivo: NeMo para entrenamiento e inferencia en Python, ONNX para portabilidad multiplataforma y Core ML para GPU de Apple Silicon.

## Limitaciones y advertencias

- Ventana fija de 15 segundos: el encoder solo acepta entradas de 1501 tramas log-mel; audios mas largos deben trocearse y audios mas cortos rellenarse con ceros e indicar la longitud real en `length`.
- Solo contiene el encoder: no incluye el front-end mel ni el decodificador TDT, que deben obtenerse del repo ONNX de origen para completar la transcripcion.
- Dependencia de plataforma: requiere macOS 14 o superior y GPU de Apple Silicon; no es portable a Linux, Windows ni GPU NVIDIA.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero el decodificador TDT asociado puede producir transcripciones erroneas en audio ruidoso o con acentos no representados en el entrenamiento original.
- Sesgos: no documentados en la informacion proporcionada; dependen del dataset de entrenamiento de NVIDIA, no descrito en esta ficha.
- Idiomas: no disponibles; la cobertura linguistica depende del modelo base y no se detalla.
- Licencia: CC-BY-4.0 permite uso comercial con atribucion; es obligatorio citar a NVIDIA como autor original y al autor de la conversion, e indicar los cambios (formato, mascara de padding, fp16).
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de uso en produccion.
- La fidelidad reportada se basa en los ficheros de prueba del autor; no se han publicado evaluaciones independientes de WER.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/maximksn/parakeet-tdt-0.6b-v3-coreml
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Export ONNX de origen: https://huggingface.co/istupakov/parakeet-tdt-0.6b-v3-onnx
- Scripts de conversion mencionados en la model card: `parakeet_mask.py`, `parakeet_encoder.py` (incluidos en el repositorio)
- Paper, blog o demo oficial: no disponible en la informacion proporcionada
