# moonbox-dev/starvector-1b-im2svg-TensorRT

## Resumen

StarVector 1B TensorRT es una compilación de motores TensorRT del modelo StarVector 1B (im2svg), desarrollado originalmente por ServiceNow Research y empaquetado por Moonbox para GPUs NVIDIA RTX. El modelo resuelve la tarea de vectorización imagen-a-SVG: recibe una imagen raster (por ejemplo, un icono PNG) y genera el código SVG correspondiente. La relevancia de esta variante radica en que elimina la dependencia de PyTorch y ONNX Runtime en inferencia, ofreciendo un pipeline ligero basado en TensorRT y Polygraphy con motores compatibles con hardware Ampere y posteriores (RTX 30, 40 y 50).

Arquitectónicamente, StarVector combina un codificador de imagen CLIP ViT con un adaptador que alimenta un modelo de lenguaje de código StarCoderBase-1B (24 capas, atención multi-query) afinado para escribir SVG. El contexto operativo del decodificador es de 259 posiciones de prefill (257 del prefijo visual más el token inicial) y hasta 2.046 tokens nuevos, con una caché de clave-valor de hasta 2.304 posiciones.

Esta compilación concreta está pensada para despliegue en producción sobre GPUs de consumo y profesionales, con motores construidos de forma "hardware compatible" y "version compatible" (cualquier TensorRT 10.x desde 10.13). El repositorio ocupa 3,7 GB y se distribuye bajo licencia Apache-2.0, aunque el modelo base StarCoderBase-1B arrastra las restricciones de uso de BigCode OpenRAIL-M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT (codificador de imagen) + adaptador + StarCoderBase-1B (decodificador transformer, 24 capas, multi-query attention) |
| Parametros totales | 1B (decodificador); el codificador de imagen y el adaptador se suman aparte |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 259 posiciones de prefill (257 prefijo visual + token inicial) y hasta 2.046 tokens nuevos; caché KV de hasta 2.304 posiciones |
| Tipos de cuantizacion | fp16 (motores TensorRT); no se distribuyen otras precisiones |
| Idiomas soportados | no disponible (la tarea es generación de SVG, no texto libre) |
| Licencia | apache-2.0 (el modelo base StarCoderBase-1B está sujeto a BigCode OpenRAIL-M) |
| Formato de pesos | motores TensorRT (`.engine`) y JSON de partición; tokenizer en JSON; no se incluyen safetensors ni GGUF |

## Arquitectura y entrenamiento

StarVector 1B es un modelo imagen-a-texto especializado en generar SVG. El pipeline encadena un codificador de imagen CLIP ViT que procesa entradas de 224x224 normalizadas y produce un prefijo visual de 257 tokens con dimensión 2048; un adaptador proyecta esa representación al espacio de embeddings del decodificador; y un StarCoderBase-1B afinado genera el SVG token a token en modo greedy. El decodificador tiene 24 capas con atención multi-query y un vocabulario de 49.156 tokens.

Esta variante TensorRT no reentrena el modelo: recompila los grafos ONNX fp16 del repositorio original en motores TensorRT. Los motores se dividen en piezas (`image_0..1`, `embed`, `decoder_0..3`) para que cada una se construya dentro de la memoria de la máquina de compilación; el codificador de imagen se corta en piezas de como máximo 0,35 GB de pesos y el decodificador en piezas de como máximo 0,7 GB. La única desviación respecto a los grafos ONNX es el tratamiento del softmax, según indica la model card. No se documentan en la información disponible detalles sobre el dataset de entrenamiento original, número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de SVG a partir de imágenes raster (iconos, ilustraciones, diagramas).
- Vectorización de imágenes con salida en código SVG editable.
- Codificación visual mediante CLIP ViT con entrada fija de 224x224 píxeles.
- Generación autoregresiva greedy sobre un vocabulario de 49.156 tokens.
- Inferencia sin PyTorch ni ONNX Runtime: solo TensorRT, Polygraphy, numpy, tokenizers y Pillow.
- Compatibilidad de hardware con GPUs Ampere y posteriores (RTX 30, 40 y 50) y de versión con TensorRT 10.x desde 10.13.
- No soporta tool calling, function calling, agentes, visión general, audio ni modo de razonamiento extendido; su alcance es la conversión imagen-a-SVG.

## Casos de uso

- Vectorización de iconos en pipelines de diseño: el modelo convierte PNG de iconos en SVG editable, adecuado para equipos que necesitan assets vectoriales a partir de capturas o exports raster.
- Migración de bibliotecas de assets: procesar lotes de imágenes raster y generar SVG normalizados para sustituir recursos bitmap en aplicaciones web.
- Generación de SVG en herramientas de edición gráfica: integrar el pipeline en un plugin que permita al usuario importar una imagen y obtener un trazado vectorial.
- Automatización de documentación técnica: convertir diagramas e iconos raster embebidos en documentación a SVG escalable para publicación web.
- Prototipado rápido de interfaces: generar iconos vectoriales a partir de bocetos o capturas para maquetas y wireframes.
- Despliegue en entornos sin PyTorch: al requerir solo TensorRT y Polygraphy, encaja en contenedores ligeros o sistemas donde instalar PyTorch no es viable.
- Procesamiento por lotes en GPUs de consumo: con motores fp16 de 669-722 MB por pieza del decodificador, puede ejecutarse en estaciones RTX 30/40/50 para tareas de vectorización a pequeña escala.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los de la model card para la compilación fp16, comparados con la build ONNX fp16 y el modelo original:

| Metrica | TensorRT fp16 | ONNX fp16 | Original |
|---|---|---|---|
| PSNR de renderizado vs icono | 14,4 dB | 13,9 dB | 14,4 dB |
| SVGs idénticos a la build ONNX fp16 | 1/8 | referencia | no disponible |
| Similitud de texto | 0,82 | no disponible | no disponible |
| Tiempo por icono | 13,8 s | 31,8 s | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, dado que el modelo no está orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los motores suman aproximadamente 3,7 GB de pesos en fp16 (decodificador 669-722 MB por pieza, codificador de imagen 306-392 MB, embeddings 245 MB), más la caché KV de hasta 2.304 posiciones y buffers de ejecución.
- GPUs recomendadas: NVIDIA RTX 30, 40 y 50 series (Ampere y posteriores); también compatible con A100 y H100 por ser Ampere/Hopper.
- Cabe en GPU de consumo: sí, en RTX 30/40/50 con VRAM suficiente para los motores y la caché.
- Opciones de despliegue: TensorRT 10.13 o superior (`tensorrt-cu12` o `tensorrt-lean-cu12`), Polygraphy, numpy, tokenizers y Pillow; no requiere PyTorch ni ONNX Runtime.
- Latencia y throughput: 13,8 s por icono en la build fp16 según la model card (frente a 31,8 s de ONNX fp16); throughput no disponible.
- Instalación: `pip install "tensorrt-cu12>=10.13,<11" "tensorrt-lean-cu12>=10.13,<11" polygraphy numpy`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StarVector 1B TensorRT (esta ficha) | 1B (decodificador) | 259 prefill + 2.046 nuevos | imagen-a-SVG | apache-2.0 (base OpenRAIL-M) | Hugging Face, motores TensorRT |
| StarVector 1B (original) | 1B (decodificador) | mismo esquema | imagen-a-SVG | apache-2.0 | Hugging Face, pesos PyTorch |
| StarVector 1B ONNX fp16 | 1B (decodificador) | mismo esquema | imagen-a-SVG | apache-2.0 | Hugging Face, grafos ONNX |

No se dispone en la información proporcionada de comparativas con otros modelos de vectorización imagen-a-SVG; los datos de rendimiento solo permiten comparar la build TensorRT con la build ONNX fp16 del mismo modelo.

## Limitaciones y advertencias

- El alcance es exclusivamente imagen-a-SVG; no es un modelo de propósito general ni admite instrucciones en lenguaje natural.
- La licencia Apache-2.0 declarada convive con las restricciones de uso de BigCode OpenRAIL-M del modelo base StarCoderBase-1B (Anexo A), que deben revisarse antes de uso comercial.
- Los motores están compilados para Ampere y posteriores; GPUs anteriores no son compatibles.
- La compatibilidad de versión exige TensorRT 10.x desde 10.13; versiones anteriores no funcionan.
- La model card indica que la única desviación respecto a los grafos ONNX es el softmax, lo que puede introducir diferencias numéricas menores.
- Solo se distribuye fp16; no hay cuantizaciones de menor precisión para reducir VRAM.
- Riesgo de alucinación y de SVG mal formados en imágenes complejas o fuera del dominio de iconos.
- No se documentan sesgos conocidos ni composición del dataset de entrenamiento original en la información disponible.
- El tiempo de inferencia de 13,8 s por icono limita su uso en escenarios de tiempo real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moonbox-dev/starvector-1b-im2svg-TensorRT
- Modelo base: https://huggingface.co/starvector/starvector-1b-im2svg
- Paper de referencia (arXiv:2312.11556): https://arxiv.org/abs/2312.11556
- Modelo StarCoderBase-1B: https://huggingface.co/bigcode/starcoderbase-1b
- Repositorio StarVector (ServiceNow): no disponible en la información proporcionada
