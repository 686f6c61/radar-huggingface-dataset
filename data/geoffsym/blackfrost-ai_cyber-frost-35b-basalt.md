# geoffsym/Blackfrost-AI_Cyber-Frost-35B-basalt

## Resumen

Cyber Frost 35B en formato Basalt es una conversión cuantizada del modelo Blackfrost-AI/Cyber-Frost-35B, un fine-tune de Qwen/Qwen4-35B-A3B. Lo publica el usuario geoffsym y está empaquetado con la librería Basalt, un motor de inferencia orientado a GPUs NVIDIA Blackwell (sm_120). El modelo es de tipo MoE (mixture of experts) con capacidades multimodales image-text-to-text, es decir, acepta imágenes y texto como entrada y genera texto.

El paquete no distribuye los pesos en el formato original del modelo base, sino en dos variantes de precisión reducida pensadas para el motor Basalt: NVFP4 (32,02 GiB) y MXFP8 (57,62 GiB). Ambas incluyen el drafter DFlash 2 y la capa MTP del checkpoint para decodificación especulativa, y permiten servir el modelo con una ventana de contexto de hasta 1.048.576 tokens. La relevancia de esta publicación es práctica: ofrece una vía para ejecutar un modelo de 35B con activación dispersa en GPUs de consumo con 16 GB de VRAM, a costa de depender de un runtime muy específico.

La licencia es Apache 2.0, heredada del modelo base y de Qwen4-35B-A3B. El repositorio tiene 96,3 GB de tamaño total y 57 descargas en el momento de la consulta. La información pública sobre el fine-tune original (composición del dataset, proceso de alineación, idiomas) no está disponible en la model card de esta conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con capas MTP y drafter DFlash 2; multimodal image-text-to-text |
| Parametros totales | 35B (según el nombre del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (según el sufijo A3B del modelo base) |
| Longitud de contexto | Hasta 1.048.576 tokens (configuración de servicio documentada) |
| Tipos de cuantizacion | NVFP4 (expertos en FP4, atención/GDN/shared-expert en Q8_0, head int8, hyper-connections int8+fp16); MXFP8 (expertos en MXFP8, dense Q8_0, head int8, n-gram table Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (packs propietarios del motor Basalt); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer con mezcla de expertos en el que se activan aproximadamente 3B parámetros por token sobre un total de 35B. La conversión añade la capa MTP (multi-token prediction) actualizada de Qwen, verificada byte a byte contra el pack de referencia jesdga/Qwen4-35B-A3B-Basalt, y un drafter DFlash 2 para decodificación especulativa. El pipeline es multimodal image-text-to-text, con soporte de visión configurable en el servidor (`--vision dynamic`).

El proceso de cuantización se documenta con detalle. En NVFP4, los expertos enrutados se redondean con escalas de mínimos cuadrados en lugar de la calibración oficial `--expert-stats`, porque esta última requiere ejecutar los pesos en BF16 en vLLM y el autor no dispone de hardware para ello; según la model card, esto añade aproximadamente 0,007 KLD (0,4% de top-1) frente al pack calibrado, aunque sigue superando la regla NVFP4 por defecto de NVIDIA Model Optimizer. En MXFP8, los expertos se redondean una sola vez desde BF16, las proyecciones densas usan bloques Q8_0 y las hyper-connections se codifican en int8 con escala fp16 cada 32 valores. No hay información sobre el dataset de entrenamiento del fine-tune original ni sobre si se aplicaron RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventanas de contexto de hasta 1.048.576 tokens.
- Procesamiento de imágenes junto a texto (pipeline image-text-to-text) con visión dinámica.
- Generación de código y matemáticas, heredadas del modelo base Qwen4-35B-A3B (no verificado en esta conversión).
- Decodificación especulativa mediante la capa MTP y el drafter DFlash 2, con tasas de aceptación de draft del 64-67% según los benchmarks del autor.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: la model card no menciona etiquetas think para esta conversión.

## Casos de uso

- Procesamiento de documentos largos con imágenes: gracias a la ventana de 1.048.576 tokens y al pipeline image-text-to-text, el modelo puede ingerir informes escaneados, contratos o manuales técnicos completos y responder preguntas sobre su contenido en una sola pasada.
- Asistentes de análisis visual en local: con el pack NVFP4 cabe en una GPU de 16 GB (13,99 GiB de VRAM medidas), lo que permite desplegar un asistente que describe y razona sobre capturas, diagramas o fotografías sin enviar datos a la nube.
- Generación de código asistida en estaciones de trabajo: el modelo base Qwen4-35B-A3B está orientado a código; con el pack NVFP4 y 166-174 t/s de decodificación en una RTX 5060 Ti, es viable un autocompletado interactivo en un IDE local.
- Investigación sobre cuantización extrema: el repositorio documenta el proceso de conversión NVFP4 y MXFP8 con comandos reproducibles, por lo que sirve como referencia para estudiar el impacto de la calibración de expertos en MoE (0,007 KLD adicional).
- Evaluación de motores de inferencia: al requerir Basalt 0.7.0+ (0.7.2+ para MXFP8) sobre NVIDIA Blackwell, es un banco de pruebas para comparar prefill y decode frente a vLLM o llama.cpp en el mismo hardware.
- Despliegue con streaming de expertos desde RAM: en tarjetas de 16 GB con 64 GB de RAM de sistema, el pack MXFP8 transmite los expertos desde memoria del host sin derrame a SSD, lo que permite servir un modelo de 35B en hardware de consumo.
- Experimentación multimodal con contexto extremo: la combinación de visión dinámica y KV en int8 a 1M de tokens permite prototipar aplicaciones de videovigilancia o análisis de series de imágenes con contexto acumulado.

## Benchmarks y rendimiento

Medidos por el autor en una RTX 5060 Ti de 16 GB con 64 GB de DDR4, Basalt 0.7.2.47 y 0.7.3.175:

| Pack | Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Aceptación de draft | VRAM (GiB) | RAM (GiB) |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| NVFP4 | 262.144 | fp16 | 2.048 | 1808,2 | 166,0 | 64,1% | 13,99 | 22,32 |
| NVFP4 | 1.048.576 | int8 | 2.048 | 1913,3 | 174,6 | 66,8% | 13,99 | 22,31 |
| MXFP8 | 262.144 | fp16 | 2.048 | 708,4 | 89,2 | 66,2% | 13,92 | 33,68 |
| MXFP8 | 1.048.576 | int8 | 2.048 | 746,4 | 91,9 | 65,9% | 13,92 | 35,13 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- GPU NVIDIA Blackwell (sm_120) obligatoria; el motor Basalt no arranca en arquitecturas anteriores.
- VRAM mínima medida: 13,92-13,99 GiB para ambos packs con `--vram-reserve-mib 1024`, lo que permite ejecutar en tarjetas de 16 GB como la RTX 5060 Ti.
- RAM del sistema: 22,3 GiB para NVFP4 y 33,7-35,1 GiB para MXFP8; en tarjetas de 16 GB los expertos se transmiten desde RAM del host, con 64 GB recomendados para evitar derrame a SSD.
- MXFP8 solo admite una GPU: los modos multi-GPU peer y layer-split se rechazan al arrancar.
- Motor de inferencia: exclusivamente Basalt 0.7.0+ (0.7.2+ para MXFP8). No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI con estos packs.
- Throughput medido: 166-174,6 t/s de decodificación con NVFP4 y 89,2-91,9 t/s con MXFP8 a profundidad de prompt 2.048.
- Comando de servicio de referencia: `basalt-inference serve <pack>.basalt --max-context 1048576 --kv int8 --vision dynamic --vram-reserve-mib 1024`.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|---|
| Cyber Frost 35B (NVFP4, este) | 35B | 3B | 1.048.576 | `.basalt` | Apache 2.0 | Blackwell, 16 GB VRAM |
| Qwen/Qwen4-35B-A3B (base) | 35B | 3B | no disponible | safetensors | Apache 2.0 | GPU con suficiente VRAM |
| jesdga/Qwen4-35B-A3B-Basalt | 35B | 3B | 1.048.576 | `.basalt` | Apache 2.0 | Blackwell, 16 GB VRAM |
| Blackfrost-AI/Cyber-Frost-35B (original) | 35B | 3B | no disponible | safetensors | Apache 2.0 | GPU con suficiente VRAM |

La comparación de rendimiento de calidad con alternativas no está disponible: no se publican métricas de MMLU, HumanEval ni GSM8K para esta conversión. Los benchmarks del autor solo cubren velocidad y consumo de memoria.

## Limitaciones y advertencias

- Dependencia total del motor Basalt y de GPUs NVIDIA Blackwell: no es portable a vLLM, llama.cpp u otros runtimes, lo que limita su uso en infraestructura convencional.
- La cuantización NVFP4 no usa la calibración oficial de expertos: introduce aproximadamente 0,007 KLD (0,4% de top-1) de degradación adicional frente al pack calibrado.
- MXFP8 no admite multi-GPU, lo que restringe el escalado horizontal.
- En tarjetas de 16 GB, el rendimiento depende del ancho de banda de la RAM del sistema (DDR4 en las pruebas), con decodificación de 89-175 t/s según el pack.
- No hay información sobre sesgos, tasas de alucinación ni comportamiento multilingüe del fine-tune original.
- El fine-tune Cyber-Frost-35B puede haber alterado el comportamiento del Qwen4-35B-A3B base; no se documentan sus datos de entrenamiento ni su proceso de alineación.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen4-35B-A3B antes de un despliegue comercial.
- El repositorio tiene 57 descargas y 0 likes: es una publicación de nicho sin validación comunitaria amplia.
- El tamaño del repo (96,3 GB) implica descargas largas y almacenamiento considerable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/geoffsym/Blackfrost-AI_Cyber-Frost-35B-basalt
- Modelo base del fine-tune: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash 2: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-DFlash2
- Pack de referencia Basalt: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- Documentación de Basalt para Qwen4 35B A3B: https://github.com/jesdga95/basalt/blob/main/docs/models/qwen4-35b-a3b.md
- Benchmarks de precisión de Basalt para Qwen4: https://github.com/jesdga95/basalt/blob/main/docs/precision/qwen4-35b-a3b.md
