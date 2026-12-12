# BitesBytesLab/PP-FormulaNet_plus-S-CoreML

## Resumen

PP-FormulaNet_plus-S-CoreML es una conversión al formato CoreML del modelo PaddlePaddle/PP-FormulaNet_plus-S, un sistema de reconocimiento de fórmulas matemáticas que transforma imágenes de expresiones matemáticas en código LaTeX. Lo desarrolla el usuario BitesBytesLab y está optimizado específicamente para inferencia local en dispositivos iOS (iOS 18+) y Apple Silicon (macOS 15+), eliminando la dependencia de servidores externos para esta tarea.

El modelo original de PaddlePaddle emplea una arquitectura encoder-decoder: un encoder visual PPHGNetV2_B4_Formula y un decoder MBart de 2 capas con decodificación paralela (parallel_step=3). La conversión comprime el checkpoint original de 263 MB hasta 65,6 MB (un 75,1% menos) manteniendo una paridad exacta de tokens del 100% (198/198) respecto a PyTorch FP32 en el benchmark oficial de PaddleOCR.

Su relevancia radica en que demuestra que es posible ejecutar reconocimiento de fórmulas LaTeX de calidad en el propio dispositivo con latencias de decodificación de 1,77 ms por paso en un iPhone 17 Pro, aprovechando el Apple Neural Engine. Es una pieza útil para aplicaciones de edición de apuntes científicos, digitalización de documentos técnicos o accesibilidad sin conexión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder: encoder visual PPHGNetV2_B4_Formula + decoder MBart de 2 capas con decodificacion paralela (parallel_step=3) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica en el sentido de LLM; MAX_SEQ del decoder = 513 tokens, posiciones aprendidas de 1029 |
| Tipos de cuantizacion | Encoder FP16 puro (Conv+BN plegados en FP64); decoder Transformer W8A16; lm_head INT4 con bloque de 32; embeddings INT8 por fila |
| Idiomas soportados | no disponible (la tarea es reconocimiento de formulas, no lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | CoreML (.mlmodelc compilado y .mlpackage sin compilar), mas embedding_q8.bin (formato FMEM v1) y vocab_pieces.json |

## Arquitectura y entrenamiento

La arquitectura sigue el diseno de PP-FormulaNet_plus-S: un encoder convolucional PPHGNetV2_B4_Formula que procesa la imagen de entrada (1x1x384x384 en escala de grises normalizada) y produce proyecciones de clave y valor para atencion cruzada, y un decoder tipo MBart de dos capas que genera tokens LaTeX de forma paralela en grupos de tres. La conversión a CoreML introduce varias optimizaciones: plegado FP64 de las capas Conv+BN del encoder mantenidas en FP16 puro para maximizar la residencia en el Neural Engine (161/161 operaciones), una cache KV estática y sin estado (past_kv/new_kv) para evitar fallos de compilación de MLState en ANE, y una lm_head fragmentada en cuatro ramas Conv2d 1x1 de 12.500 canales para respetar el límite de 16.384 canales del ANE.

No se dispone de información sobre el dataset de entrenamiento original, el número de tokens utilizados ni si hubo fases de RLHF o DPO; esos detalles pertenecen a la model card del modelo base PaddlePaddle/PP-FormulaNet_plus-S, no incluida en la información proporcionada. La innovación técnica destacable de esta conversión es la eliminación del drift de cuantización de -19 dB en el encoder (mejorando la SNR de Cross-KV en ANE de 15,9 dB a 32,1 dB frente a Paddle FP32) y la externalización de los embeddings a un fichero mapeable en memoria que reduce el uso de RAM del decoder en unos 75 MB.

## Capacidades

- Reconocimiento de fórmulas matemáticas en imágenes y conversión a código LaTeX.
- Procesamiento de imágenes en escala de grises con preprocesado específico (recorte, redimensionado a 384x384, normalización).
- Generación de tokens con decodificación paralela de tres tokens por paso.
- Inferencia 100% local en dispositivo, sin conexión a red.
- Ejecución en Apple Neural Engine, GPU o CPU según los compute units configurados.
- Paridad exacta de tokens con la implementación de referencia PyTorch FP32 en el benchmark oficial.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá de la entrada de imagen.

## Casos de uso

- Digitalización de apuntes científicos en apps de iOS: el usuario fotografía una fórmula manuscrita o impresa y la app la inserta como LaTeX en un editor de ecuaciones, con latencia total inferior a 100 ms en un iPhone 17 Pro.
- Accesibilidad para documentos técnicos: convertir fórmulas de PDFs o imágenes en texto LaTeX que pueda ser leído por sintetizadores de voz o lectores de pantalla.
- Herramientas de estudio offline: apps de matemáticas que permiten al estudiante escanear un problema y obtener su representación LaTeX sin enviar imágenes a servidores externos.
- Extracción de fórmulas en pipelines de digitalización de papers: procesar lotes de figuras o recortes de artículos científicos en macOS para reconstruir el contenido matemático en formato editable.
- Integración en editores Markdown/LaTeX para Apple Silicon: plugin que convierte capturas de pantalla en expresiones listas para pegar en Overleaf o en un editor local.
- Anotación de datasets científicos: uso en herramientas de etiquetado que requieren prellenar el campo LaTeX de cada fórmula detectada en una imagen, acelerando la revisión humana.
- Aplicaciones educativas interactivas: reconocimiento en tiempo real de expresiones escritas en pizarra digital o tableta para su evaluación simbólica posterior.

## Benchmarks y rendimiento

Los datos disponibles corresponden a la latencia de inferencia en un iPhone 17 Pro físico (29 pasos de decodificación Parallel-3, ~87 tokens), no a benchmarks de calidad tipo MMLU o HumanEval, que no aplican a esta tarea.

| Compute units | Encode en caliente | Decode en caliente | Total en caliente | Notas |
|---|---:|---:|---:|---|
| Hibrido (Enc `.cpuAndNeuralEngine` + Dec `.cpuOnly`) | 1,9 ms | 51,4 ms (1,77 ms/paso) | 53,2 ms | Recomendado, paridad exacta |
| `.cpuOnly` | 8,8 ms | 49,5 ms (1,71 ms/paso) | 58,3 ms | Carga en frio mas rapida (185 ms total) |
| `.cpuAndNeuralEngine` | 2,4 ms | 70,9 ms (2,44 ms/paso) | 73,2 ms | Mayor coste de compilacion en frio |
| `.all` | 1,9 ms | 94,4 ms (3,25 ms/paso) | 96,3 ms | +59,5 MB de RAM |
| `.cpuAndGPU` | 7,5 ms | 89,4 ms (3,08 ms/paso) | 96,9 ms | +113,4 MB de RAM |

En cuanto a calidad, la model card reporta paridad exacta de tokens (198/198) con PyTorch FP32 en el benchmark oficial `general_formula_rec_001.png` de PaddleOCR, y una SNR de Cross-KV en ANE de 32,1 dB (GPU 34,3 dB) frente a Paddle FP32.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio completo ocupa 0,1 GB; el decoder consume aproximadamente 15 MB de pesos y el encoder 30 MB, más 20,1 MB de embeddings mapeados en memoria (menos de 1 MB de RSS residente).
- GPU recomendadas: no aplica GPU de escritorio; el objetivo son el Apple Neural Engine y la GPU integrada de Apple Silicon.
- Cabe en cualquier iPhone o iPad compatible con iOS 18+ y en Macs con macOS 15+ (Apple Silicon). No está pensado para GPUs NVIDIA.
- Opciones de despliegue: CoreML directamente (`.mlmodelc`), con `coremltools` para evaluación o recompilación a partir de `.mlpackage`. No aplica vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: 53,2 ms totales en caliente en iPhone 17 Pro con la configuración híbrida recomendada; 1,77 ms por paso de decodificación. La carga en frío con `.cpuOnly` es de 185 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/seq | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PP-FormulaNet_plus-S-CoreML (este) | no disponible | MAX_SEQ 513 | CoreML | Apache-2.0 | Hugging Face |
| PaddlePaddle/PP-FormulaNet_plus-S | no disponible | no disponible | Paddle (PIR) | Apache-2.0 | Hugging Face |
| UniMERNet (referencia de preprocesado) | no disponible | no disponible | PyTorch | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otras alternativas de reconocimiento de fórmulas en la información proporcionada, por lo que no es posible establecer una comparación de rendimiento objetiva.

## Limitaciones y advertencias

- Solo reconoce fórmulas matemáticas; no es un modelo de lenguaje general ni admite otro tipo de entradas.
- Requiere iOS 18+ o macOS 15+; no funciona en versiones anteriores ni en plataformas no Apple.
- Depende de un preprocesado muy específico (escala de grises, recorte, padding negro, normalización con media 0,7931 y desviación 0,1738); desviarse de él degrada la calidad.
- El decoder está limitado a MAX_SEQ = 513 tokens; fórmulas muy largas pueden truncarse.
- Riesgo de errores en fórmulas manuscritas de baja calidad, imágenes ruidosas o notación poco habitual.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base y conviene revisar las condiciones del proyecto PaddlePaddle original.
- Los benchmarks de latencia se han medido en un único dispositivo (iPhone 17 Pro); el rendimiento en otros modelos puede variar notablemente.
- No se han publicado evaluaciones de sesgo ni de robustez frente a dominios distintos al benchmark oficial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BitesBytesLab/PP-FormulaNet_plus-S-CoreML
- Modelo base: https://huggingface.co/PaddlePaddle/PP-FormulaNet_plus-S
