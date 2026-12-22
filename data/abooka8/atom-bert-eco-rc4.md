# abooka8/ATOM-BERT-Eco-RC4

## Resumen

ATOM-BERT-Eco RC4 es un clasificador de sentimiento binario (POSITIVE/NEGATIVE) para resenas de peliculas en ingles, derivado de `JustMon1kAa/bert-tiny-sst2-homework` (a su vez basado en Google BERT Tiny) y distribuido como grafo ONNX cuantizado en INT8. Lo desarrolla el usuario `abooka8` y su objetivo es ofrecer inferencia de baja latencia en CPU x86-64 sin GPU, con un artefacto de apenas 4,77 MB.

El modelo hereda la arquitectura de BERT Tiny: dos capas de encoder, dos cabezas de atencion por capa y anchura oculta de 128, con un vocabulario BERT estandar. ATOM no realizo entrenamiento adicional; su aportacion es la conversion a ONNX opset 17 con operadores `com.microsoft::QAttention`, cuantizacion INT8 precisa (escalas por vector de palabra y productos matriciales dinamicos INT8) y un envoltorio Python con verificacion de integridad y perfiles de ejecucion.

Es relevante porque demuestra un patron de despliegue extremo en eficiencia: clasificacion de texto en CPU con un modelo de menos de 5 MB, util para entornos embebidos, edge computing o pipelines de alto volumen donde el coste por inferencia en GPU no se justifica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (encoder), 2 capas, 2 cabezas de atencion, hidden size 128 |
| Parametros totales | no disponible (modelo base BERT Tiny: ~4,4 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 96 tokens por defecto; 256 tokens en perfil extendido (incluye CLS y SEP) |
| Tipos de cuantizacion | INT8 preciso (por defecto) y INT8 estandar (`--standard-int8`) |
| Idiomas soportados | Ingles (en) |
| Licencia | `atom-bert-eco-component-terms` (codigo ATOM y documentacion MIT; checkpoint fine-tuned MIT; pesos y vocabulario de Google BERT Apache 2.0) |
| Formato de pesos | ONNX (opset 17) con `com.microsoft::QAttention` |

## Arquitectura y entrenamiento

El modelo es un encoder BERT Tiny de dos capas con dos cabezas de atencion y dimension oculta de 128, procedente de `prajjwal1/bert-tiny`, que a su vez es una conversion de Google BERT Tiny (`bert_uncased_L-2_H-128_A-2`). El checkpoint base `JustMon1kAa/bert-tiny-sst2-homework` fue fine-tuned sobre 4.096 ejemplos de entrenamiento de Stanford SST-2. ATOM no realizo entrenamiento adicional: solo cuantizacion y empaquetado.

La innovacion tecnica esta en el grafo ONNX: cada vector de palabra tiene su propia escala INT8 y la busqueda reconstruye solo los vectores solicitados; las proyecciones query, key y value se empaquetan juntas y se ejecutan con dos operadores cuantizados de atencion; las proyecciones densas usan productos matriciales INT8 dinamicos, mientras que la normalizacion de embeddings, residuales, no linealidades y la cabeza clasificadora permanecen en punto flotante. Todos los tokens participan en ambas operaciones de atencion, pero la ultima proyeccion de salida y el bloque feed-forward operan solo sobre el token de clasificacion, ya que el pooler lee unicamente ese token. El envoltorio incluido usa exclusivamente ONNX Runtime CPU.

## Capacidades

- Clasificacion binaria de sentimiento (POSITIVE / NEGATIVE) sobre texto en ingles.
- Inferencia en CPU x86-64 con ONNX Runtime 1.30.0, sin dependencia de GPU.
- Soporte de lotes (batch) configurable; el autor reporta evaluaciones con batches de 16 y ocho hilos.
- API Python offline (`predict.py`, clase `Sentiment`) con control de hilos y limite de tokens.
- Longitud de entrada configurable: 96 tokens (por defecto) o 256 tokens (perfil extendido).
- Compatible con Text Embeddings Inference y endpoints compatibles segun los tags del repositorio.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Analisis de resenas de peliculas a gran escala: clasificar lotes de resenas IMDb o similares en CPU, con 256 tokens para capturar el sentimiento completo de resenas largas (el autor mide 73,584% de accuracy en IMDb test con ese limite).
- Moderacion o triaje de comentarios en foros y plataformas de contenido: prefiltrar opiniones negativas o positivas en tiempo real en servidores sin GPU, aprovechando el tamano de 4,77 MB y la baja huella de memoria.
- Clasificacion en edge computing o dispositivos embebidos x86-64: el modelo cabe en cache y se ejecuta con ONNX Runtime CPU, adecuado para entornos con restricciones de memoria y energia.
- Pipelines de analisis de opinion en productos o servicios: procesar miles de resenas por hora en una sola maquina con ocho hilos, usando el perfil quality-first documentado.
- Prototipado e investigacion de cuantizacion: el repositorio incluye scripts de reproduccion, hashes de entradas y perfiles de CPU que sirven como referencia para estudiar el impacto de INT8 en modelos BERT pequenos.
- Clasificacion de sentimiento en tiempo real dentro de aplicaciones de escritorio o CLI: la interfaz Python offline permite integrar el clasificador sin llamadas de red una vez instaladas las dependencias.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Limite de tokens | Correctas | Accuracy |
|---|---:|---:|---:|
| SST-2 validation | 96 | 669 / 872 | 76,720% |
| IMDb test | 96 | 17.702 / 25.000 | 70,808% |
| IMDb test | 256 | 18.396 / 25.000 | 73,584% |

En IMDb, ampliar la entrada de 96 a 256 tokens corrigio 2.207 decisiones e introdujo 1.513 errores, con una ganancia neta de 694 predicciones correctas (2,776 puntos porcentuales). Las ejecuciones usaron Linux x86-64, ONNX Runtime CPU 1.30.0, INT8 preciso, ocho hilos y batches de 16, con agrupacion estable por longitud limitada a 96 y padding derecho al maximo real del lote. El autor advierte que las puntuaciones pueden variar segun la composicion del batch. RC3 y RC4 producen logits identicos sobre las mismas entradas; RC4 expone la entrada de 256 tokens en su API publica.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta disenado para CPU x86-64 y no requiere GPU.
- Memoria: artefacto ONNX de 4,77 MB; el consumo total depende de ONNX Runtime y del tamano de lote.
- GPU recomendadas: no aplica. El autor solo probo la ruta ONNX Runtime CPU.
- Compatibilidad consumer: se ejecuta en cualquier CPU x86-64 con glibc 2.39 o superior y CPython 3.12; el perfil de ocho hilos requiere ocho CPUs logicas visibles.
- Opciones de despliegue: ONNX Runtime CPU 1.30.0 (ruta probada), Text Embeddings Inference y endpoints compatibles segun los tags del repositorio.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ATOM-BERT-Eco RC4 | ~4,4 M (BERT Tiny, INT8 ONNX) | 96 / 256 tokens | 76,720% (val) | component terms (MIT + Apache 2.0) | Hugging Face, ONNX CPU |
| JustMon1kAa/bert-tiny-sst2-homework | ~4,4 M | no disponible | no disponible | MIT (checkpoint) | Hugging Face |
| prajjwal1/bert-tiny | ~4,4 M | 512 tokens (BERT estandar) | no disponible | Apache 2.0 | Hugging Face |
| Google BERT Tiny (`bert_uncased_L-2_H-128_A-2`) | ~4,4 M | 512 tokens | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a la familia BERT Tiny porque el modelo es una cuantizacion de esa linea; no se han publicado en la informacion disponible comparaciones con otros clasificadores de sentimiento.

## Limitaciones y advertencias

- El modelo tiene solo dos etiquetas y siempre elige una; resenas neutras, sarcasmo, otros idiomas o dominios distintos pueden producir predicciones poco fiables.
- La puntuacion softmax no esta calibrada; no debe interpretarse como probabilidad fiable sin calibracion adicional.
- Solo se ha probado la ruta ONNX Runtime CPU en Linux x86-64 con CPython 3.12 y glibc 2.39 o superior; otros entornos no estan verificados.
- La cuantizacion INT8 estandar (`--standard-int8`) puede reducir la accuracy respecto al modo preciso.
- El limite de 96 tokens trunca entradas largas por la derecha; para resenas extensas conviene usar 256 tokens.
- Las puntuaciones pueden cambiar segun la composicion del batch.
- Restricciones de licencia: la redistribucion exige conservar los tres archivos de licencia (MIT, MIT del checkpoint y Apache 2.0 de los pesos y vocabulario de Google BERT); los terminos completos estan en `NOTICE.md`.
- Uso responsable: el autor recomienda no tomar decisiones sobre personas basadas en la salida del modelo.
- No se distribuyen resenas, etiquetas ni archivos de calibracion; los conjuntos de evaluacion tienen sus propios terminos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abooka8/ATOM-BERT-Eco-RC4
- Demo en navegador: https://huggingface.co/spaces/abooka8/ATOM-BERT-Eco-RC4-Demo
- Perfiles de CPU: https://huggingface.co/abooka8/ATOM-BERT-Eco-RC4/blob/main/docs/RC4-PROFILES.md
- Terminos de componentes: https://huggingface.co/abooka8/ATOM-BERT-Eco-RC4/blob/main/NOTICE.md
- Checkpoint base: https://huggingface.co/JustMon1kAa/bert-tiny-sst2-homework/commit/811252bebec91ba0cfe35f4aaaf5a74becef06b0
- BERT Tiny de prajjwal1: https://huggingface.co/prajjwal1/bert-tiny/blob/6f75de8b60a9f8a2fdf7b69cbd86d9e64bcb3837/README.md
- Google BERT Tiny: https://huggingface.co/google/bert_uncased_L-2_H-128_A-2
- Dataset SST-2: https://huggingface.co/datasets/stanfordnlp/sst2
- Dataset GLUE SST-2 validation: https://huggingface.co/datasets/nyu-mll/glue
- Dataset IMDb: https://huggingface.co/datasets/stanfordnlp/imdb
