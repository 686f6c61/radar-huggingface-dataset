# DannMitton/ilya-omr-models

## Resumen

`ilya-omr-models` es un conjunto de cinco ficheros ONNX publicados por DannMitton que implementan un pipeline de reconocimiento óptico de partituras (optical music recognition, OMR) para su herramienta Ilya, un transcriptor de ruso a IPA orientado a cantantes de música clásica. Los pesos no son originales: son copias sin modificar de los modelos de homr (Homer's Optical Music Recognition) de Christian Liebhardt, release 0.7.0, modelo 465, que a su vez se apoya en los modelos de segmentación de oemer (MIT) y en el transformer de Polyphonic-TrOMR (Apache 2.0).

El paquete cubre las dos etapas del pipeline: segmentación de símbolos musicales (SegNet) y transcodificación secuencia-a-secuencia mediante un transformer encoder-decoder. Cada componente se distribuye en dos precisiones (fp16 para WebGPU y fp32 para WebAssembly), de modo que el sistema completo puede ejecutarse en el navegador sin backend de servidor. El repositorio ocupa 0,2 GB en total y no incluye pesos en safetensors ni GGUF.

Su relevancia es acotada pero clara: demuestra un caso real de OMR desplegable íntegramente en cliente, con verificación de integridad por SHA-256 de cada fichero antes de la inferencia, y con licencia AGPL-3.0 que condiciona su reutilización en productos derivados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline híbrido: CNN de segmentación (SegNet) + transformer encoder-decoder (derivado de Polyphonic-TrOMR) |
| Parámetros totales | no disponible (el repositorio solo publica tamaños en bytes de los ficheros ONNX) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp16 y fp32 (dos variantes por componente, salvo el decoder, que solo se distribuye en una) |
| Idiomas soportados | no disponibles (la tarea es de visión sobre notación musical, no de texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX |

Desglose de ficheros publicados:

| Fichero | Bytes | Función |
|---|---|---|
| `segnet_308-…_fp16.onnx` | 28.667.207 | Segmentación, fp16, para WebGPU |
| `segnet_308-….onnx` | 57.311.361 | Segmentación, fp32, para WebAssembly |
| `encoder_pytorch_model_465-…_fp16.onnx` | 26.466.256 | Encoder del transformer, fp16, para WebGPU |
| `encoder_pytorch_model_465-….onnx` | 52.861.122 | Encoder del transformer, fp32, para WebAssembly |
| `decoder_pytorch_model_465-….onnx` | 47.309.835 | Decoder del transformer, común a ambos backends |

## Arquitectura y entrenamiento

El pipeline tiene dos etapas. La primera es una red convolucional de segmentación (SegNet, procedente de oemer) que localiza y clasifica los símbolos de la partitura sobre la imagen de entrada. La segunda es un transformer encoder-decoder (procedente de Polyphonic-TrOMR, de NetEase) que convierte la secuencia de símbolos segmentados en una representación estructurada de la partitura, incluyendo notación polifónica.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas específicas más allá de la propia arquitectura. Los pesos se exportan a ONNX en dos precisiones para cubrir dos rutas de ejecución en navegador: WebGPU (fp16) y WebAssembly (fp32). El decoder se sirve en un único fichero compartido por ambos backends.

## Capacidades

- Reconocimiento óptico de partituras a partir de escaneos o fotografías de partituras vocales.
- Segmentación de símbolos musicales (notas, claves, compases y demás elementos de notación).
- Transcripción de notación polifónica mediante el transformer encoder-decoder.
- Ejecución íntegra en el navegador: WebGPU para fp16 y WebAssembly para fp32.
- Verificación de integridad de cada fichero por tamaño y SHA-256 antes de la inferencia.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, capacidades de agente ni soporte multilingüe de texto.

## Casos de uso

- Transcripción de partituras vocales para cantantes: el pipeline convierte una fotografía o escaneo de una partitura en notación estructurada, que Ilya usa después para generar la transcripción a IPA; encaja porque el modelo está entrenado específicamente sobre notación vocal y se ejecuta en cliente sin subir la imagen a un servidor.
- Aplicación web sin backend: al distribuirse en ONNX con variantes fp16 (WebGPU) y fp32 (WebAssembly), el modelo puede integrarse en una página estática y ejecutarse en el dispositivo del usuario, eliminando costes de inferencia en servidor.
- Digitalización de archivos coralísticos: digitalizar fondos de partituras vocales escaneadas para obtener representaciones legibles por máquina, aprovechando la etapa de segmentación para separar símbolos y la de transformer para reconstruir la estructura polifónica.
- Herramientas de estudio para coros: extraer la línea de cada voz a partir de una partitura fotografiada para practicar entradas y afinación, usando la salida estructurada del decoder.
- Verificación de integridad en despliegues distribuidos: el manifiesto con SHA-256 y tamaño permite auditar que los pesos servidos a los clientes son exactamente los esperados, algo útil en aplicaciones que distribuyen modelos por CDN.
- Investigación en OMR: el paquete sirve como referencia reproducible del pipeline homr 0.7.0 (modelo 465) en formato ONNX, útil para comparar exportaciones y precisiones frente a los pesos originales en PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia, el conjunto completo en fp16 suma aproximadamente 102,4 MB (28,7 + 26,5 + 47,3 MB) y en fp32 aproximadamente 157,5 MB (57,3 + 52,9 + 47,3 MB), por lo que el modelo cabe holgadamente en cualquier GPU integrada o dedicada moderna.
- GPU recomendadas: cualquier GPU con soporte WebGPU para la ruta fp16; la ruta fp32 en WebAssembly funciona en CPU sin GPU dedicada.
- GPU de consumo: sí, cabe en GPUs de consumo e incluso en GPU integradas, dado el reducido tamaño de los ficheros.
- Opciones de despliegue: ONNX Runtime Web (WebGPU y WebAssembly) a través de homr-web; también es posible ejecutar los ONNX con ONNX Runtime en servidor, aunque el autor no lo documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| ilya-omr-models (este) | OMR vocal en navegador, pipeline SegNet + transformer | ONNX (fp16/fp32) | AGPL-3.0 | Hugging Face |
| homr (Liebhardt, 0.7.0) | OMR completo, origen de estos pesos | PyTorch | AGPL-3.0 | GitHub |
| oemer (BreezeWhite) | Segmentación OMR | PyTorch | MIT | GitHub |
| Polyphonic-TrOMR (NetEase) | Transformer para OMR polifónico | PyTorch | Apache 2.0 | GitHub |

No se dispone de datos comparativos de rendimiento entre estos sistemas en la información proporcionada.

## Limitaciones y advertencias

- Los pesos son copias sin modificar de homr 0.7.0 (modelo 465); cualquier limitación de homr se hereda aquí.
- La licencia AGPL-3.0 es copyleft fuerte: el uso en productos o servicios en red obliga a liberar el código fuente derivado, lo que restringe su adopción comercial cerrada.
- El modelo está orientado a partituras vocales; no hay evidencia en la documentación de que funcione bien con otro tipo de notación (instrumental, percusión, tablaturas).
- No se publican métricas de precisión ni benchmarks, por lo que no es posible estimar la tasa de error de transcripción.
- El decoder se distribuye en un único fichero sin variante fp16 declarada, lo que puede afectar al rendimiento en la ruta WebGPU.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de mantenimiento ni comunidad.
- No se especifican idiomas ni datos de entrenamiento, lo que dificulta evaluar sesgos o cobertura.
- La verificación por SHA-256 es una salvaguarda de integridad, no de calidad: no detecta errores de transcripción.

## Enlaces

- Hugging Face: https://huggingface.co/DannMitton/ilya-omr-models
- Repositorio Ilya: https://github.com/DannMitton/Ilya
- homr (Christian Liebhardt): https://github.com/liebharc/homr
- oemer (BreezeWhite): https://github.com/BreezeWhite/oemer
- Polyphonic-TrOMR (NetEase): https://github.com/NetEase/Polyphonic-TrOMR
