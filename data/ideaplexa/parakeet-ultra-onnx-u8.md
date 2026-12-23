# ideaplexa/parakeet-ultra-onnx-u8

## Resumen

Parakeet Ultra ONNX u8 es una conversión a ONNX con cuantización selectiva INT8 del modelo de reconocimiento automático del habla (ASR) Moondream Parakeet Ultra, a su vez derivado de NVIDIA Parakeet TDT 0.6B V3. Lo publica el usuario ideaplexa (Voicetypr) como un paquete de tres ficheros ONNX de 948.100.405 bytes en total, pensado para inferencia en CPU mediante el cargador TDT de parakeet-rs sin modificaciones. No se realizó entrenamiento ni ajuste fino adicional: el trabajo consiste en el mapeo de 723 tensores ASR a la arquitectura NeMo V3, la exportación a ONNX y la cuantización dinámica de un subconjunto de matrices de pesos a 8 bits, manteniendo el resto en float32.

El modelo resuelve transcripción de voz a texto con marcas de tiempo a nivel de palabra, manteniendo el frontend y el chunking de Parakeet TDT V3 y el vocabulario original de 8.192 tokens no vacíos. Es relevante porque permite ejecutar un ASR de la familia Parakeet en CPU sin GPU, con un rendimiento medido en cuatro idiomas (inglés, alemán, español y polaco) sobre 100 clips públicos de Google FLEURS, donde el candidato obtiene un WER bruto del 5,29 % frente al 8,94 % de un export INT8 público de control en Linux.

La ficha se basa únicamente en la información de la model card y de los metadatos de Hugging Face; los datos no publicados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet TDT (Token-and-Duration Transducer) de la familia NeMo V3, exportada a ONNX |
| Parametros totales | No disponible de forma explícita; el modelo base se denomina Parakeet TDT 0.6B V3 (aproximadamente 0,6 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; el chunking del frontend V3 se conserva |
| Tipos de cuantizacion | INT8 dinámico selectivo en un subconjunto de matrices de pesos; resto en float32 |
| Idiomas soportados | No disponibles en metadatos; evaluado en inglés, alemán, español y polaco |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (tres ficheros, 948.100.405 bytes en total) más SHA256SUMS |

## Arquitectura y entrenamiento

El modelo es una exportación ONNX de los pesos ASR de Moondream Parakeet Ultra, basado en NVIDIA Parakeet TDT 0.6B V3. La arquitectura es un transducer TDT de NeMo V3: se mapearon 723 tensores ASR con comprobación de formas, expandiendo los tensores F16/F32 de origen a F32 para la exportación. Los 8.192 identificadores de tokenizer no vacíos coinciden con los de V3 y se omitieron seis tensores separados de la cabeza VAD. Se conservan el frontend y el chunking de V3, incluyendo dos buffers de frontend tomados de la revisión `541d1f99c6b0c3cd0b11a95167540bb8edefd82b` del checkpoint de NVIDIA.

La conversión se realizó mediante NeMo a ONNX y después se cuantizó dinámicamente a 8 bits un conjunto seleccionado de matrices de pesos, dejando el resto en float32. No se usó entrenamiento adicional ni audio de calibración; el tokenizer y el vocabulario no cambian. La model card advierte explícitamente de que no se afirma equivalencia numérica con Photon ni equivalencia de formato largo entre Photon y VAD. El checkpoint de origen es `model.safetensors` con SHA-256 `c9608f36d0ab956c14bfcc525479b0746b3b42a56f6949ec85c14eb7466717dc`, tomado de la revisión `73175eb7aeb0d82f1e2a6b53b3aabc10a90bcd0b` de Moondream Parakeet Ultra.

## Capacidades

- Reconocimiento automático del habla (voz a texto) con pipeline `automatic-speech-recognition`.
- Marcas de tiempo a nivel de palabra (word timestamps), activadas en las pruebas realizadas.
- Decodificación TDT (Token-and-Duration Transducer), con la cabeza VAD omitida en esta exportación.
- Procesamiento por chunks según el frontend V3, apto para audio de formato largo mediante el cargador TDT de parakeet-rs.
- Inferencia en CPU mediante Microsoft ONNX Runtime (CPU execution provider), con control de hilos intra-op e inter-op.
- Multilingüe en la práctica para los idiomas evaluados (inglés, alemán, español, polaco); el conjunto completo de idiomas soportados no está publicado.
- No se mencionan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripción de reuniones y notas de voz en CPU: el paquete ONNX de menos de 1 GB se carga con el cargador TDT de parakeet-rs y produce texto con marcas de tiempo por palabra, útil para actas y subtítulos sin depender de GPU.
- Subtitulado y accesibilidad en servidores sin acelerador: la inferencia con ONNX Runtime en CPU permite generar subtítulos sincronizados a partir de las marcas de tiempo, con un coste de procesamiento medido de aproximadamente 0,076-0,083 veces la duración del audio.
- Procesamiento por lotes de archivos de audio en pipelines de datos: al ser un export ONNX portable y de tamaño reducido, encaja en contenedores y funciones serverless con CPU, donde el coste por hora de GPU no está justificado.
- Transcripción multilingüe en atención al cliente: cubre inglés, alemán, español y polaco con WER bruto medido del 5,24-5,29 % en FLEURS, adecuado para clasificar y enrutar llamadas o chats de voz.
- Integración en aplicaciones de escritorio o locales: el formato ONNX y la ejecución en CPU con un solo hilo inter-op permiten empaquetar transcripción offline en clientes Windows o Linux (probado en Ryzen 7 5825U y AMD EPYC).
- Evaluación comparativa de exportaciones ASR: sirve como referencia reproducible para medir el efecto de la cuantización selectiva INT8 frente a otros exports INT8 públicos sobre un conjunto fijo de 100 clips de FLEURS.
- Búsqueda y análisis de grabaciones: las marcas de tiempo por palabra facilitan indexar audio y localizar fragmentos concretos en archivos largos procesados por chunks.

## Benchmarks y rendimiento

Evaluación sobre 100 clips públicos de Google FLEURS (25 por idioma: inglés, alemán, español y polaco), sin grabaciones sintéticas ni privadas. Control: un export INT8 público ampliamente usado del mismo modelo.

| Ejecución | WER bruto candidato | WER bruto control | WER normalizado por números candidato | WER normalizado por números control | Tiempo de procesamiento |
|---|---:|---:|---:|---:|---|
| Linux AMD EPYC cloud, 2 hilos intra-op | 5,29 % | 8,94 % | 5,32 % | 8,61 % | Candidato 0,08332 vs control anterior 0,08025 (ratio 1,038; no es una medición emparejada nueva) |
| Windows Ryzen 7 5825U, 8 hilos intra-op | 5,24 % | 8,77 % | 5,37 % | 8,48 % | Emparejado 0,0759 vs 0,0844 (ratio 0,899) |

Notas metodológicas de la model card: el WER bruto aplica NFKC, minúsculas, eliminación de puntuación y símbolos, y distancia de edición a nivel de palabra (2.270 palabras de referencia); el WER normalizado por números expande dígitos enteros a palabras cardinales por idioma en ambos lados (2.310 palabras) y no es una normalización contextual completa. Los tiempos son de procesamiento, no de extremo a extremo de la aplicación. En Windows, control y candidato se intercalaron dentro del mismo proceso sobre los mismos clips. En la nube, la salida empaquetada con un hilo coincide con la conversión original de dos hilos en 100 de 100 clips. Entorno: parakeet-rs 0.3.8, ort 2.0.0-rc.13, Microsoft ONNX Runtime 1.28.0 / API 28, CPU execution provider, un hilo inter-op y marcas de tiempo activadas. Los resultados describen este conjunto pequeño de cuatro idiomas y no constituyen una garantía universal de precisión o velocidad.

## Requisitos de hardware

- Tamaño del paquete: 948.100.405 bytes en tres ficheros ONNX (menos de 1 GB), con pesos mayoritariamente en float32 y un subconjunto en INT8; la memoria residente estimada es del orden de 1 GB o algo superior, aunque no se publica una cifra oficial de VRAM o RAM.
- Inferencia en CPU: probada con Microsoft ONNX Runtime 1.28.0 (CPU execution provider) en Linux AMD EPYC (2 hilos intra-op) y Windows Ryzen 7 5825U (8 hilos intra-op).
- GPU: no se documenta uso de GPU; el export está orientado a CPU.
- Cabe en hardware consumer: sí, en CPU de portátil como el Ryzen 7 5825U; no se publican requisitos de GPU.
- Opciones de despliegue: parakeet-rs 0.3.8 con el cargador TDT sin cambios y ONNX Runtime; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ratio de tiempo de procesamiento frente a duración de audio de 0,0759 en Windows (emparejado) y 0,08332 en la nube (no emparejado); no se publican valores absolutos de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ideaplexa/parakeet-ultra-onnx-u8 (este) | ~0,6 B (base Parakeet TDT 0.6B V3) | Chunking V3; longitud no disponible | WER bruto 5,24-5,29 % en 100 clips FLEURS (4 idiomas) | CC-BY-4.0 | ONNX, 0,9 GB |
| Export INT8 público de control del mismo modelo | ~0,6 B | No disponible | WER bruto 8,77-8,94 % en el mismo conjunto | No disponible | ONNX |
| moondream/parakeet-ultra (modelo base) | ~0,6 B | No disponible | No disponible en la información proporcionada | No disponible en la información proporcionada | safetensors |
| NVIDIA Parakeet TDT 0.6B V3 (origen) | ~0,6 B | Chunking V3 | No disponible en la información proporcionada | No disponible en la información proporcionada | Checkpoint NVIDIA / NeMo |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de otros modelos ASR de la misma categoría.

## Limitaciones y advertencias

- La model card declara explícitamente que no se afirma equivalencia numérica con Photon ni equivalencia de formato largo entre Photon y VAD.
- La cabeza VAD no está incluida: se omitieron seis tensores separados de la cabeza VAD, por lo que la detección de actividad de voz debe resolverse fuera del modelo.
- El conjunto de evaluación es pequeño (100 clips, cuatro idiomas) y los resultados no garantizan precisión ni velocidad universales.
- El WER normalizado por números no es una normalización contextual completa de texto inverso.
- Los tiempos publicados son de procesamiento, no de extremo a extremo, y la medición en la nube no es un emparejamiento nuevo con el control.
- La cuantización selectiva INT8 se aplicó sin audio de calibración, lo que puede afectar la precisión en dominios alejados de los datos de evaluación.
- Licencia CC-BY-4.0: permite uso comercial, pero exige atribución a Moondream / M87 Labs y NVIDIA, enlace a la licencia y aviso de las modificaciones al redistribuir; no implica respaldo de los autores originales.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, por lo que carece de validación comunitaria.
- No se publican sesgos conocidos ni limitaciones específicas de idioma más allá de los cuatro idiomas evaluados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ideaplexa/parakeet-ultra-onnx-u8
- Modelo base (revisión citada): https://huggingface.co/moondream/parakeet-ultra/tree/73175eb7aeb0d82f1e2a6b53b3aabc10a90bcd0b
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- Repositorio parakeet-rs: no disponible en la información proporcionada (se cita la versión 0.3.8)
- Checkpoint NVIDIA Parakeet TDT V3 (revisión citada `541d1f99c6b0c3cd0b11a95167540bb8edefd82b`): no disponible enlace directo en la información proporcionada
- Conjunto de evaluación Google FLEURS: no disponible enlace directo en la información proporcionada
