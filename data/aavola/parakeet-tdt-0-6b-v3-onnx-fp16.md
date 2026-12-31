# Aavola/parakeet-tdt-0.6b-v3-onnx-fp16

## Resumen

Aavola/parakeet-tdt-0.6b-v3-onnx-fp16 es una copia en precisión fp16 del export ONNX de NVIDIA Parakeet-TDT-0.6b-v3, un modelo de reconocimiento automático del habla (ASR) de aproximadamente 600 millones de parámetros. Lo publica el usuario Aavola con fines de inferencia offline en sus propias aplicaciones, distribuyendo todos los ficheros dentro de un único archivo `parakeet-v3.zip` con sumas SHA-256 y un mecanismo de instalación manual.

El modelo emplea la arquitectura FastConformer con decodificación TDT (Token-and-Duration Transducer), que combina un encoder convolucional con atención completa y un decoder-joint que predice simultáneamente tokens y duraciones. Cubre 25 idiomas europeos, incluido el español, y resuelve la transcripción de voz a texto con timestamps a nivel de token, lo que lo hace útil para subtitulado y diarización aproximada.

Su relevancia actual reside en que ofrece una alternativa de despliegue portátil (ONNX Runtime, CPU o GPU) sin dependencias del stack NeMo, con licencia CC BY 4.0 y una verificación de integridad reproducible que facilita el uso en entornos sin acceso a Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificacion TDT (Token-and-Duration Transducer) |
| Parametros totales | ~600 millones (0.6b, segun el identificador del modelo) |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible (ventana de audio; el encoder usa atencion completa sobre el segmento de entrada) |
| Tipos de cuantizacion | fp16 (conversor float16 de ONNX Runtime, `keep_io_types=True`); fp32 en el export original |
| Idiomas soportados | 25: bg, cs, da, de, el, en, es, et, fi, fr, hr, hu, it, lt, lv, mt, nl, pl, pt, ro, ru, sk, sl, sv, uk |
| Licencia | CC BY 4.0 (modelo base NVIDIA); el export ONNX subyacente es MIT (onnx-asr) |
| Formato de pesos | ONNX (encoder-model.onnx + encoder-model.onnx.data, decoder_joint-model.onnx) y front-end mel `nemo128.onnx` |

## Arquitectura y entrenamiento

El modelo deriva de NVIDIA Parakeet-TDT-0.6b-v3, un sistema ASR de tipo transducer. El encoder es un FastConformer: una red de bloques conformer con submuestreo convolucional en la entrada y atencion completa, optimizada para procesar secuencias de espectrogramas mel de forma eficiente. El decoder-joint es una red TDT que, en cada paso de decodificacion, predice tanto el siguiente token como una duracion (en frames), lo que permite saltar posiciones y reducir el coste computacional frente a un transducer convencional. Esta combinacion es la que aporta la alineacion temporal token a token.

Los detalles concretos de entrenamiento (número de horas de audio, composición del dataset, uso de RLHF o DPO, técnicas de aumento de datos) no están disponibles en la información proporcionada. La model card del export indica únicamente que el modelo base es de NVIDIA y que los cambios introducidos por Aavola consisten en la conversión de fp32 a fp16 de los grafos ONNX del encoder y del decoder-joint, sin modificar los pesos. Se conservan sin cambios el front-end `nemo128.onnx` y el vocabulario `vocab.txt`, y se añaden un fichero de autocomprobación `selfcheck.txt` y un `weights.provenance` con la procedencia de cada fichero.

## Capacidades

- Reconocimiento automático del habla multilingüe en 25 idiomas europeos, incluido el español.
- Salida con marcas de tiempo a nivel de token gracias al decodificador TDT, adecuada para subtitulado y alineación.
- Transcripción de audio en streaming o por segmentos, según el uso que haga la aplicación del encoder y del estado del decoder-joint.
- Inferencia mediante ONNX Runtime, con soporte de CPU y GPU, sin dependencia del framework NeMo.
- Verificación de integridad de pesos mediante SHA-256 y fichero `selfcheck.txt` para comprobar si una GPU calcula correctamente los pesos fp16.
- No incluye capacidades de generación de texto, razonamiento, tool calling, agentes ni visión: es exclusivamente un modelo ASR.
- No dispone de modo "thinking" ni de etiquetas think.

## Casos de uso

- Subtitulado automático offline: la aplicación descarga `parakeet-v3.zip`, lo descomprime y transcribe audio local sin conexión; los timestamps TDT permiten generar ficheros SRT o VTT alineados por token.
- Transcripción de reuniones y entrevistas: el modelo procesa audio grabado en cualquiera de los 25 idiomas soportados y devuelve texto con marcas temporales, útil para actas o búsqueda posterior.
- Procesamiento por lotes en servidores sin GPU: el paquete ONNX fp16 se ejecuta en CPU con ONNX Runtime, lo que permite integrar la transcripción en pipelines de datos sin depender de CUDA.
- Aplicaciones de escritorio con distribución restringida: al ofrecer descarga manual de un único archivo y verificación por SHA-256, encaja en productos que no pueden acceder a Hugging Face en tiempo de ejecución.
- Transcripción de contenido multilingüe europeo: al cubrir 25 idiomas, sirve para plataformas que reciben audio en varios países sin cambiar de modelo.
- Validación de calidad en pipelines de ASR: el fichero `selfcheck.txt` permite comprobar que una GPU concreta produce los resultados esperados antes de pasar el modelo a producción.
- Investigación comparativa de transducers: al ser un export ONNX estándar, facilita reproducir experimentos de decodificación TDT sin montar el stack NeMo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el peso en disco del encoder fp16 es de ~1,22 GB y el del decoder-joint de ~36 MB, por lo que un buen punto de partida es entre 2 y 4 GB de memoria durante la inferencia.
- GPU recomendadas: no disponible en la información proporcionada; el modelo está pensado para ejecutarse con ONNX Runtime, tanto en CPU como en GPU.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 4-8 GB de VRAM; no se detalla una lista concreta en la información disponible.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), con `nemo128.onnx` como front-end mel; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aavola/parakeet-tdt-0.6b-v3-onnx-fp16 | ~600M | no disponible | no disponible | CC BY 4.0 (base) / MIT (export) | Hugging Face, ONNX |
| nvidia/parakeet-tdt-0.6b-v3 | ~600M | no disponible | no disponible | no disponible en la informacion | Hugging Face (NeMo) |
| istupakov/parakeet-tdt-0.6b-v3-onnx | ~600M | no disponible | no disponible | MIT (export) | Hugging Face, ONNX fp32 |

## Limitaciones y advertencias

- Es un modelo exclusivamente ASR: no genera texto libre ni admite instrucciones, tool calling ni razonamiento.
- La conversión a fp16 puede introducir pequeñas diferencias numéricas frente al export fp32; por eso se incluye `selfcheck.txt` para detectar GPUs que no calculen correctamente.
- La cobertura de idiomas se limita a 25 lenguas europeas; otros idiomas o variedades dialectales no están soportados.
- El fichero `weights.provenance` está en ruso y no se detalla el dataset de entrenamiento original, lo que dificulta auditorías de sesgos.
- La licencia CC BY 4.0 exige atribución a NVIDIA y a los autores del export; el export ONNX de onnx-asr está bajo MIT.
- El uso comercial es posible con CC BY 4.0, pero conviene revisar las condiciones de atribución antes de redistribuir.
- No hay datos de benchmarks ni de latencia en la información disponible, por lo que el rendimiento debe medirse en el entorno de destino.
- El paquete se distribuye como ZIP sin compresión; el tamaño de descarga es de ~1,27 GB.

## Enlaces

- Hugging Face: https://huggingface.co/Aavola/parakeet-tdt-0.6b-v3-onnx-fp16
- Modelo base NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Export ONNX de referencia: https://huggingface.co/istupakov/parakeet-tdt-0.6b-v3-onnx/tree/8f23f0c03c8761650bdb5b40aaf3e40d2c15f1ce
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
