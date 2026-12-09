# gn64/cohere-transcribe-2-2b-onnx-int8

## Resumen

Cohere Transcribe 2 (2B) es un modelo de reconocimiento automático del habla (ASR) desarrollado por Cohere Labs, publicado originalmente en Hugging Face como `CohereLabs/cohere-transcribe-2.0`. Esta ficha describe la conversión comunitaria a ONNX en cuantización INT8 realizada por el usuario `gn64`, pensada para inferencia offline en CPU con procesamiento de un único lote (batch one). El modelo base resuelve la transcripción de audio a texto con marcas de tiempo a nivel de palabra, lo que lo hace útil para subtitulado, alineación y análisis de audio.

La conversión preserva el encoder y un decoder greedy con caché, exportados con PyTorch (opset 18), optimizados con onnxslim y fusionados en un único grafo mediante un bucle ONNX. Las proyecciones lineales y pointwise emplean pesos INT8 con cuantización dinámica de activaciones, mientras que las cabezas de marcas de tiempo se mantienen en FP32. El resultado es un paquete de 2,3 GB que se ejecuta con ONNX Runtime sobre CPU, sin necesidad de GPU.

Es relevante ahora porque permite desplegar un sistema ASR multilingüe de 2B parámetros en hardware modesto, con soporte para 14 idiomas y marcas de tiempo de palabra, algo poco habitual en conversiones INT8 para CPU. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (ASR), exportado a ONNX con decoder greedy cacheado |
| Parametros totales | ~2B (según nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Audio de 20 ms a 35 segundos por chunk (560.000 muestras a 16 kHz) |
| Tipos de cuantizacion | INT8 (pesos por canal de salida, activaciones dinámicas); cabezas de timestamps en FP32 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`.onnx` + `.data` externo), opset 18 |

## Arquitectura y entrenamiento

El modelo base es un sistema ASR encoder-decoder de tipo transformer. La conversión a ONNX mantiene el encoder y un decoder greedy con caché, unificados en un único grafo mediante un bucle ONNX. Las proyecciones lineales y pointwise usan cuantización INT8 por canal de salida con activaciones dinámicas, mientras que las dos cabezas de marcas de tiempo (CTC a 80 ms y boundaries a 10 ms) se conservan en FP32 para no degradar la precisión temporal. El frontend log-mel es determinista y sin dither.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La model card de esta conversión no detalla el proceso de entrenamiento original, solo el de exportación y cuantización (PyTorch opset 18, onnxslim, fusión en bucle ONNX). Los tokenizers están embebidos en los metadatos del grafo ONNX.

## Capacidades

- Transcripción de voz a texto en 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino).
- Marcas de tiempo a nivel de palabra mediante dos salidas: CTC a 80 ms y boundaries a 10 ms; en japonés y chino la temporización es por token.
- Modo de puntuación y mayúsculas (`<|pnc|>`) y modo verbatim (`<|verbatim|>`) para conservar o eliminar muletillas y repeticiones (`<|clean|>`).
- Selección explícita de idioma mediante token (por ejemplo `<|ja|>`) o transcripción sin etiqueta de idioma con `<|unklang|>`.
- Procesamiento de audio de 20 ms a 35 segundos por chunk, en modo batch one.
- No soporta tool calling, function calling ni razonamiento multi-paso; es un modelo puramente ASR.
- No incluye capacidades de visión, audio generativo ni thinking mode.

## Casos de uso

- Subtitulado automático: el modelo genera transcripción con marcas de tiempo de palabra (80 ms CTC y 10 ms boundaries), lo que permite construir subtítulos sincronizados usando el postprocesador `align_word_timestamps` del procesador original.
- Transcripción offline en CPU: al ejecutarse con ONNX Runtime sobre CPU sin GPU, es adecuado para entornos air-gapped, servidores sin acelerador o dispositivos de borde donde no se puede desplegar un modelo en FP16.
- Procesamiento por lotes de archivos de audio: con chunks de hasta 35 segundos y batch one, se puede encolar la transcripción de grandes volúmenes de grabaciones (reuniones, entrevistas, podcasts) en un pipeline secuencial.
- Análisis de audio multilingüe: con 14 idiomas y selección explícita de lengua, sirve para transcribir contenido en centros de atención al cliente o medios internacionales.
- Indexación y búsqueda de contenido hablado: las marcas de tiempo permiten alinear la transcripción con el audio para búsqueda por fragmentos o generación de capítulos.
- Limpieza de transcripciones para actas: el modo `<|clean|>` elimina muletillas y repeticiones, útil para generar actas de reuniones legibles.
- Prototipado rápido en investigación: al ser un único grafo ONNX con tokenizers embebidos, facilita reproducir experimentos ASR sin dependencias de frameworks de deep learning pesados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; la conversión está pensada para CPU (INT8, batch one). El repo ocupa 2,3 GB, por lo que se necesita al menos esa cantidad de RAM para cargar los pesos.
- GPU recomendadas: no aplica para esta conversión; usa el execution provider `CPUExecutionProvider`, que soporta el operador de matmul cuantizado del dominio Microsoft.
- Cabe en consumer GPU: no es el objetivo de esta conversión; para GPU habría que usar el modelo base en otro formato.
- Opciones de despliegue: ONNX Runtime con `CPUExecutionProvider`; requiere `onnxruntime`, `numpy`, `soundfile` y `tokenizers`. Se recomienda fijar `intra_op_num_threads` (el ejemplo usa 4).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2 (2B) ONNX INT8 (esta ficha) | ~2B | 20 ms–35 s por chunk | 14 | Apache 2.0 | ONNX INT8 |
| CohereLabs/cohere-transcribe-2.0 (base) | ~2B | No disponible | 14 | Apache 2.0 | Pesos originales (no especificado) |
| Whisper large-v3 | No disponible en la información | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo procesa audio de 20 ms a 35 segundos por chunk; grabaciones más largas deben dividirse manualmente, lo que puede cortar palabras en las fronteras.
- Inferencia batch one: no soporta procesamiento por lotes, lo que limita el throughput en servidores.
- Requiere el execution provider de CPU; el operador de matmul cuantizado del dominio Microsoft puede no estar disponible en otros providers.
- Las cabezas de timestamps se mantienen en FP32, pero la cuantización INT8 del resto puede introducir degradación en la calidad de transcripción respecto al modelo base; no se han publicado métricas de esa degradación.
- En japonés y chino la temporización es por token, no por palabra, lo que afecta al postprocesado de subtítulos.
- No se dispone de información sobre sesgos del modelo base ni sobre tasas de alucinación.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `CohereLabs/cohere-transcribe-2.0`.
- Repo con 0 descargas y 0 likes: es una conversión comunitaria sin validación externa; conviene verificar los SHA-256 publicados antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gn64/cohere-transcribe-2-2b-onnx-int8
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Revisión concreta del modelo base citada: https://huggingface.co/CohereLabs/cohere-transcribe-2.0/tree/48365bd792a8542f8a833ee468c261106a9dc80d
