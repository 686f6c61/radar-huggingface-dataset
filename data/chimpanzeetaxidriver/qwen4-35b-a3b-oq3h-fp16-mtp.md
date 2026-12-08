# chimpanzeetaxidriver/Qwen4-35B-A3B-oQ3h-fp16-mtp

## Resumen

Qwen4-35B-A3B-oQ3h-fp16-mtp es una cuantizacion mixta del modelo base Qwen/Qwen4-35B-A3B, un transformer MoE multimodal (image-text-to-text) desarrollado por el equipo Qwen de Alibaba. Esta version la publica el usuario independiente chimpanzeetaxidriver en Hugging Face y esta pensada para su uso con la libreria MLX de Apple, es decir, para inferencia en hardware Apple Silicon (chips M-series). El modelo conserva la arquitectura MoE del original, con un total de 28.149 millones de parametros reales almacenados en el checkpoint y un subconjunto activo por token (el sufijo A3B del nombre indica aproximadamente 3.000 millones de parametros activos).

La particularidad de esta publicacion es su esquema de cuantizacion de precision mixta generado con oQ (oMLX v0.8.5), que combina capas en 4, 5, 6 y 8 bits con capas en FP16, FP32 y U32, y ademas incorpora una cabeza MTP (multi-token prediction) y una tabla de embeddings N-gram cuantizada a 4 bits. El resultado es un checkpoint de 31,7 GB con un promedio efectivo de 9,022 bits por peso sobre el total, o 19,763 bits por peso si se excluye la tabla N-gram.

Es relevante ahora porque permite ejecutar un modelo multimodal tipo MoE de gran tamano en Macs con memoria unificada, algo que las cuantizaciones uniformes de 4 bits no logran sin degradar capas sensibles. La licencia Apache 2.0 facilita su uso comercial, aunque la necesidad de Trust Remote Code introduce una advertencia de seguridad importante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), con cabeza MTP y embeddings N-gram |
| Parametros totales | 28.149.086.867 (28,149B) |
| Parametros activos | aproximadamente 3B (segun el sufijo A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 4/5/6/8 bits (grupo 64 y 128), FP16, FP32, U32, I64; N-gram affine 4 bits grupo 32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con capacidad multimodal de entrada imagen-texto, orientado a tareas de comprension y generacion conjunta de imagenes y texto. Esta version cuantizada conserva la topologia MoE y anade dos componentes destacables: una cabeza MTP (multi-token prediction), que permite predecir varios tokens por paso y acelera la decodificacion, y una tabla de embeddings N-gram de 20.480 millones de pesos logicos, que ocupa el 72,757% de los pesos y se almacena a 4 bits (5,00 bits/peso efectivos).

La cuantizacion se realizo con oQ (oMLX v0.8.5) en precision mixta: las capas mas sensibles se mantienen en FP16, FP32 o U32 (esta ultima ocupa 13,06 GiB, el 41% del almacenamiento, y corresponde probablemente a metadatos de cuantizacion y escalas), mientras que las capas del modelo de lenguaje se reparten entre 4, 5, 6 y 8 bits. El desglose de almacenamiento es: modelo de lenguaje 6,363B pesos (16,673 GB), embeddings N-gram 20,480B (12,800 GB), vision 0,447B (1,786 GB) y cabeza MTP 0,859B (0,485 GB). No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en lenguaje natural, heredadas del modelo base Qwen4-35B-A3B.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text), incluyendo descripcion, respuesta a preguntas visuales y razonamiento sobre contenido grafico.
- Decodificacion multi-token mediante la cabeza MTP, que reduce el numero de pasos de generacion.
- Aprovechamiento de la tabla de embeddings N-gram para modelado de secuencias largas o recuperacion de patrones frecuentes.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el checkpoint de 31,7 GB cabe en equipos con 48-64 GB de memoria unificada, lo que permite ejecutar un MoE multimodal sin GPU dedicada. Es el escenario principal para el que se publico esta cuantizacion MLX.
- Asistente de analisis de imagenes en escritorio: el modelo puede recibir una captura o fotografia y generar descripciones, resumenes o respuestas contextualizadas, aprovechando la torre de vision de 0,447B parametros.
- Prototipado de aplicaciones multimodales en local: desarrolladores que quieran validar flujos image-text-to-text antes de desplegar en la nube pueden usar este checkpoint con MLX y evitar costes de API.
- Generacion asistida con decodificacion acelerada: la cabeza MTP permite reducir la latencia en tareas de generacion larga, util para resumenes o redaccion interactiva en local.
- Experimentacion con cuantizacion de precision mixta: investigadores que estudien el impacto de esquemas oQ en calidad y velocidad pueden usar este checkpoint como referencia frente a cuantizaciones uniformes de 4 bits.
- Procesamiento por lotes de documentos con imagenes en un Mac Studio: el modelo puede procesar lotes de PDFs escaneados o capturas con contexto largo, siempre que se valide el limite de contexto real del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el checkpoint ocupa 31,7 GB en disco; para inferencia se recomienda al menos 48 GB de memoria unificada, y 64 GB para margen de contexto y cache KV.
- Hardware objetivo: Apple Silicon (M1/M2/M3/M4 Pro, Max o Ultra) con MLX. No es compatible de forma nativa con CUDA.
- GPU dedicadas (A100, H100, RTX 4090): no aplican directamente porque el formato es MLX; seria necesario reconvertir los pesos a otro formato, algo no documentado en la informacion disponible.
- Cabe en consumer GPU: no en el sentido habitual; esta pensado para memoria unificada de Mac, no para GPUs de consumo con 24 GB.
- Opciones de despliegue: MLX (libreria declarada) y oMLX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ3h-fp16-mtp (este) | 28,149B (aprox. 3B activos) | no disponible | Apache 2.0 | safetensors MLX, cuantizacion mixta | Requiere Trust Remote Code |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales (aprox. 3B activos) | no disponible | Apache 2.0 | safetensors | Pesos completos en precision original, mayor huella de memoria |
| Cuantizaciones uniformes 4-bit del mismo base | 35B nominales | no disponible | Apache 2.0 | GGUF o MLX | Menor calidad en capas sensibles frente a la mezcla de precisiones de este checkpoint |

## Limitaciones y advertencias

- Requiere Trust Remote Code: el tokenizer y el renderizado de chat ejecutan codigo Python incluido en el repositorio. Solo debe cargarse si se confia en el autor; en produccion conviene auditar el codigo antes de habilitarlo.
- Es una cuantizacion de terceros, no oficial de Qwen; la calidad puede diferir del modelo base y no hay garantias de soporte.
- La cuantizacion mixta introduce perdida de precision en capas de 4 bits, especialmente en la tabla N-gram, lo que puede afectar a tareas de recuperacion exacta o razonamiento fino.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; conviene validar el rendimiento en castellano antes de usarlo en produccion.
- Longitud de contexto: no disponible, lo que impide planificar cargas de contexto largo con garantias.
- Compatibilidad limitada a MLX y Apple Silicon; no hay soporte documentado para CUDA, vLLM o llama.cpp.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar tambien las condiciones del modelo base y del codigo de tokenizer incluido.

## Enlaces

- Repositorio del modelo: https://huggingface.co/chimpanzeetaxidriver/Qwen4-35B-A3B-oQ3h-fp16-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
