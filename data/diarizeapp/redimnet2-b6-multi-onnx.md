# diarizeapp/redimnet2-b6-multi-onnx

## Resumen

ReDimNet2-B6 Multilingual Speaker Embedding ONNX es un modelo de extraccion de embeddings de locutor (speaker embedding) derivado de PalabraAI/redimnet2, publicado por el ecosistema diarizeapp en formato ONNX cuantizado. Su funcion es convertir una representacion tiempo-frecuencia de audio en un vector de 192 dimensiones L2-normalizado que identifica la identidad vocal de una persona, pieza fundamental en tareas de verificacion de locutor y diarizacion (segmentacion de quien habla y cuando).

El modelo parte de la variante b6 del upstream, entrenada con el esquema `train_type=lm` sobre la combinacion de datasets vb2, vox2 y cnc2_v0. La publicacion anade artefactos ONNX optimizados para distintos execution providers: una version fp16 pensada para GPU (CUDA, DirectML, TensorRT) y una version int8 para CPU, ambas con metricas de fidelidad respecto al modelo fp32 original (similitud coseno y SNR).

Es relevante para desarrolladores que necesitan desplegar diarizacion o verificacion de locutor en produccion sin dependencias de frameworks de deep learning pesados, ya que onnxruntime permite ejecutar el modelo en CPU, GPU y NPUs (existe un companion QNN para NPU). El repositorio ocupa aproximadamente 0,1 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ReDimNet2 (variante b6), red de embeddings de locutor; entrada TF-Mel sin STFT ni funciones Erf |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada por frames: `[batch, 1, 72, frames]`) |
| Tipos de cuantizacion | fp16, int8 (artefactos ONNX); pesos fp32 legacy eliminados |
| Idiomas soportados | multilingue (segun nombre del modelo); lista concreta no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX (ejecutable con onnxruntime) |

Detalle de artefactos:

| Artefacto | Rol | Precision | Execution providers | Requisito minimo | Tamano | Coseno vs fp32 | SNR (dB) |
|---|---|---|---|---|---|---|---|
| `redimnet2_b6_multi_lm_fbank.fp16.onnx` | monolitico | fp16 | CUDA, DirectML, TensorRT | SM >= 7.5 | 24,6 MiB | 0,999997 | 52,66 |
| `redimnet2_b6_multi_lm_fbank.int8.onnx` | monolitico | int8 | CPU, CUDA | cualquiera | 44,5 MiB | 0,999515 | 30,14 |

## Arquitectura y entrenamiento

El modelo se basa en ReDimNet2, una familia de redes disenadas para extraer embeddings de locutor. La entrada es un espectrograma TF-Mel de 72 bandas calculado a 16 kHz, generado sin STFT explicita y sin funciones Erf, lo que simplifica el grafo y facilita la exportacion a ONNX y su ejecucion en aceleradores. La salida es un embedding de 192 dimensiones normalizado en norma L2, apto para comparacion mediante similitud coseno.

El upstream fue entrenado con `train_type=lm` sobre los datasets vb2, vox2 y cnc2_v0, lo que le confiere caracter multilingue. La publicacion de diarizeapp no reentrena el modelo: exporta y cuantiza los pesos a fp16 e int8, elimina los pesos fp32 legacy y documenta la fidelidad numerica de cada artefacto mediante coseno y SNR frente al modelo de referencia. No se dispone de informacion sobre el numero de tokens de audio, composicion exacta del dataset ni uso de RLHF/DPO, ya que no es un modelo generativo.

## Capacidades

- Extraccion de embeddings de locutor de 192 dimensiones L2-normalizados a partir de audio.
- Verificacion de locutor (speaker verification): comparacion de embeddings para decidir si dos fragmentos pertenecen a la misma persona.
- Diarizacion de hablantes (speaker diarization): segmentacion e identidad de turnos de palabra en combinacion con un modulo de clustering.
- Procesamiento multilingue segun la denominacion del modelo (lista de idiomas no detallada).
- Inferencia via onnxruntime en CPU, GPU (CUDA, DirectML, TensorRT) y NPU mediante el companion QNN.
- No soporta generacion de texto, tool calling, agentes ni vision; es un modelo puramente de audio a embedding.

## Casos de uso

- Diarizacion de reuniones y transcripciones: extraer embeddings por segmento y agruparlos con clustering para etiquetar quien habla en cada turno; el modelo int8 permite ejecutarlo en servidores sin GPU.
- Verificacion de identidad en call centers: comparar el embedding de una llamada entrante con la huella vocal registrada del cliente para autenticacion adicional.
- Analisis de podcasts y medios: separar interlocutores y generar estadisticas de tiempo de habla por persona en pipelines de postproduccion.
- Subtitulado con etiquetas de hablante: integrar el modelo en un pipeline ASR + diarizacion para producir subtitulos que indiquen quien habla.
- Moderacion y analisis forense de audio: agrupar fragmentos de una grabacion por locutor para facilitar la revision manual.
- Despliegue en dispositivos edge: la version fp16 (24,6 MiB) cabe en GPUs consumer y el companion QNN permite ejecucion en NPU de portatiles y dispositivos moviles.
- Investigacion en biometria vocal: generar embeddings estandarizados para experimentos de reconocimiento de locutor con una interfaz ONNX reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta metricas de fidelidad de la cuantizacion frente al modelo fp32 (coseno 0,999997 para fp16 y 0,999515 para int8; SNR de 52,66 dB y 30,14 dB respectivamente), no resultados de tareas como EER en verificacion de locutor.

## Requisitos de hardware

- VRAM estimada: muy baja; el artefacto fp16 ocupa 24,6 MiB y el int8 44,5 MiB, por lo que la memoria necesaria es minima independientemente del dispositivo.
- GPU recomendadas: cualquier GPU con compute capability SM >= 7,5 para el artefacto fp16 (por ejemplo, RTX 2060 en adelante, A100, H100); el artefacto int8 funciona en CPU y CUDA sin requisito de SM.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: onnxruntime (CPUExecutionProvider, CUDAExecutionProvider, DmlExecutionProvider, TensorrtExecutionProvider) y el companion QNN para NPU.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ReDimNet2-B6 multi ONNX (este) | no disponible | TF-Mel 72 bandas, frames variables | ONNX fp16/int8 | MIT | Cuantizado, con metricas de fidelidad y soporte NPU |
| PalabraAI/redimnet2 (upstream) | no disponible | TF-Mel 72 bandas | pesos originales | no disponible | Modelo base sin cuantizar |
| diarizeapp/redimnet2-b6-multi-onnx-qnn | no disponible | TF-Mel 72 bandas | ONNX para QNN | MIT | Companion para NPU del mismo autor |

No se dispone de datos de rendimiento comparativo con otros modelos de embeddings de locutor (por ejemplo, ECAPA-TDNN o WeSpeaker) en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks de tareas (EER, DER), solo metricas de fidelidad de cuantizacion; el rendimiento real en diarizacion debe validarse en el caso de uso concreto.
- La lista de idiomas soportados no esta detallada; el caracter multilingue se infiere del nombre del modelo y de los datasets de entrenamiento.
- El artefacto int8 presenta una SNR de 30,14 dB, inferior a la del fp16; en escenarios de alta exigencia conviene usar fp16 o validar el impacto del int8.
- Los pesos fp32 legacy han sido eliminados del repositorio, por lo que no es posible comparar contra el modelo de referencia sin acudir al upstream.
- Al ser un modelo de embeddings, no genera texto ni responde a instrucciones; cualquier alucinacion o error se manifiesta como confusion de locutores, no como texto inventado.
- Licencia MIT: permite uso comercial y modificacion con atribucion; conviene revisar las condiciones del modelo upstream PalabraAI/redimnet2, cuya licencia no se detalla en la informacion disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/diarizeapp/redimnet2-b6-multi-onnx
- Modelo upstream: https://huggingface.co/PalabraAI/redimnet2
- Companion NPU (QNN): https://huggingface.co/diarizeapp/redimnet2-b6-multi-onnx-qnn
