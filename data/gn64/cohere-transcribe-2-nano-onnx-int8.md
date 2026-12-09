# gn64/cohere-transcribe-2-nano-onnx-int8

## Resumen

Cohere Transcribe 2 Nano ONNX INT8 es una conversión comunitaria del modelo de reconocimiento automático del habla (ASR) CohereLabs/cohere-transcribe-2.0-nano, publicada por el usuario gn64. El objetivo es ejecutar transcripción de voz offline en CPU mediante ONNX Runtime, sin dependencia de GPU ni de frameworks de deep learning pesados. El paquete incluye los pesos y los tokenizadores en un único fichero ONNX de aproximadamente 0,6 GB, lo que facilita su integración en entornos con recursos limitados.

La conversión aplica cuantización INT8 por canal de salida a las proyecciones lineales y pointwise, con cuantización dinámica de activaciones, mientras que las cabezas de timestamps se mantienen en FP32 para preservar la precisión temporal. El encoder y el decoder greedy con caché se exportaron con PyTorch (opset 18), se optimizaron con onnxslim y se combinaron en un solo grafo mediante un bucle ONNX. El modelo cubre 14 idiomas y admite marcas de tiempo a nivel de palabra.

Es relevante para desarrolladores que necesitan transcripción local, por lotes de uno y en hardware modesto, con licencia Apache 2.0 y un formato que se ejecuta directamente sobre el proveedor de ejecución CPU de ONNX Runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer para ASR (exportado a ONNX con bucle para decodificación greedy con caché) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | audio de 20 ms a 35 segundos por inferencia (chunks máximos de 35 s) |
| Tipos de cuantizacion | INT8 (pesos por canal de salida) con cuantización dinámica de activaciones; cabezas de timestamps en FP32 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (fichero único `cohere-transcribe-2-nano.int8.onnx`, ~0,6 GB) |

## Arquitectura y entrenamiento

El modelo base es un sistema ASR de tipo encoder-decoder transformer. La conversión mantiene el encoder y un decoder greedy con caché, ambos exportados con PyTorch en opset 18 y fusionados en un único grafo ONNX que emplea un bucle (ONNX Loop) para la decodificación autoregresiva. Las proyecciones lineales y pointwise se cuantizaron a INT8 con escala por canal de salida y cuantización dinámica de activaciones; las dos cabezas de timestamps (CTC a 80 ms y límites de palabra a 10 ms) se conservan en FP32. El frontend log-mel es determinista y sin dither.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. La model card de la conversión no detalla estos aspectos y la información proporcionada no los incluye.

## Capacidades

- Transcripción de voz a texto en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Marcas de tiempo a nivel de palabra mediante dos salidas: logits CTC a 80 ms y logits de límite de palabra a 10 ms.
- Control de estilo de transcripción: el token `<|clean|>` omite muletillas y repeticiones; `<|pnc|>` y `<|verbatim|>` ajustan puntuación y literalidad.
- Selección explícita de idioma mediante tokens como `<|ja|>`; con `<|unklang|>` transcribe sin etiqueta de idioma.
- Ejecución offline en CPU con ONNX Runtime, sin GPU.
- Procesamiento por lotes de uno (batch-one), orientado a inferencia secuencial.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Transcripción local en portátiles y estaciones de trabajo sin GPU: al ejecutarse sobre el proveedor CPU de ONNX Runtime con un grafo INT8 de ~0,6 GB, permite dictado y subtitulado en máquinas de gama media.
- Subtitulado de vídeo y audio con marcas de tiempo: las salidas CTC a 80 ms y de límites a 10 ms, combinadas con el postprocesador `align_word_timestamps`, generan intervalos temporales por palabra para ficheros SRT o VTT.
- Procesamiento por lotes de grabaciones cortas: dividiendo el audio en fragmentos de hasta 35 segundos, se pueden transcribir archivos de reuniones o llamadas en pipelines offline.
- Aplicaciones de escritorio y herramientas CLI: al incluir pesos y tokenizadores en un único ONNX, se integra en utilidades locales sin dependencias de servidores ni de PyTorch.
- Transcripción multilingüe en atención al cliente: con soporte para 14 idiomas y selección explícita de idioma, sirve para normalizar notas de voz de usuarios en distintos mercados.
- Investigación y evaluación de ASR en entornos restringidos: la licencia Apache 2.0 y el formato ONNX facilitan reproducir experimentos y comparar variantes cuantizadas.
- Indexado de audio para búsqueda: la transcripción con timestamps permite alinear fragmentos de audio con texto para motores de búsqueda internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; la inferencia está pensada para CPU. El fichero ONNX ocupa ~0,6 GB y el consumo de memoria en ejecución será del orden de ese tamaño más las activaciones, aunque no se proporcionan cifras exactas.
- GPU recomendadas: no disponibles; el grafo usa un operador de matmul cuantizado del dominio Microsoft que la model card asocia al proveedor CPU de ONNX Runtime.
- GPU de consumo: no se documenta compatibilidad con GPU; el ejemplo oficial usa `CPUExecutionProvider`.
- Despliegue: ONNX Runtime con `onnxruntime`, `numpy`, `soundfile` y `tokenizers`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato ASR.
- Latencia y throughput: no disponibles. La model card sugiere `intra_op_num_threads = 4` como configuración de ejemplo, sin cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| gn64/cohere-transcribe-2-nano-onnx-int8 | no disponible | hasta 35 s por chunk | 14 | apache-2.0 | ONNX INT8 |
| CohereLabs/cohere-transcribe-2.0-nano (base) | no disponible | hasta 35 s por chunk | 14 | apache-2.0 (según modelo base) | safetensors / PyTorch |
| Whisper (variantes pequeñas) | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada; la comparación con Whisper u otros ASR queda como no disponible.

## Limitaciones y advertencias

- Es una conversión comunitaria no oficial; el autor no es Cohere Labs y no hay garantía de paridad exacta con el modelo base.
- Solo procesa audio de 20 ms a 35 segundos por inferencia; grabaciones más largas deben dividirse en fragmentos, lo que puede cortar palabras en los límites.
- Diseñado para lotes de uno; no está optimizado para throughput en batch.
- El ejemplo oficial requiere el proveedor CPU de ONNX Runtime por el operador de matmul cuantizado; otros proveedores pueden no soportar el grafo.
- La cuantización INT8 puede introducir degradación de precisión frente al modelo en FP32, especialmente en idiomas o acentos poco representados.
- Riesgo de alucinación y errores en audio con ruido, solapamiento de hablantes o vocabulario técnico.
- No se documentan sesgos específicos ni evaluación de robustez en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento originales.
- Fecha de creación del repositorio indicada como 2026-12-08, lo que puede reflejar un error de metadatos; conviene comprobar la vigencia del paquete.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gn64/cohere-transcribe-2-nano-onnx-int8
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Revisión concreta del modelo base citada: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano/tree/5c711e69110b7a9759876fe2e1ad4d831ab7bdc8
- ONNX Runtime: https://onnxruntime.ai/
- onnxslim: https://github.com/inisis/onnx-slim
- Tokenizers: https://github.com/huggingface/tokenizers
