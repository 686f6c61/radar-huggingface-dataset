# moonbox-dev/FLUX.2-klein-4B-TensorRT

## Resumen

FLUX.2-klein-4B-TensorRT es una distribución de motores TensorRT precompilados para el modelo de difusión FLUX.2 Klein 4B, desarrollado originalmente por Black Forest Labs y empaquetado por moonbox-dev. El repositorio no contiene los pesos originales del modelo, sino los *engines* optimizados para GPUs NVIDIA RTX, junto con un runner en numpy que usa TensorRT y Polygraphy sin dependencia de PyTorch. Su propósito es acelerar la inferencia de generación y edición de imágenes en hardware de consumo.

El modelo base es FLUX.2 Klein 4B, un modelo de difusión texto-a-imagen de aproximadamente 4.000 millones de parámetros. La versión de moonbox-dev ofrece una compilación *hardware compatible* (Ampere y posteriores: RTX 30, 40 y 50) y *version compatible* (cualquier TensorRT 10.x desde 10.13), lo que evita recompilar los engines para cada GPU concreta a cambio de una ligera pérdida de velocidad frente a una compilación específica.

La relevancia de este paquete radica en que permite ejecutar un modelo de difusión de última generación en GPUs de consumo con latencias de aproximadamente 0,93 s por paso a 512 px, sin necesidad de instalar PyTorch ni de recompilar. La licencia Apache 2.0 facilita su integración en productos comerciales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión (FLUX.2 Klein 4B) compilado a TensorRT |
| Parámetros totales | Aproximadamente 4.000 millones (modelo base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | fp16 (única precisión publicada en el repositorio) |
| Idiomas soportados | No disponible (el modelo base es multimodal texto-imagen; los idiomas del texto de entrada no se detallan) |
| Licencia | Apache 2.0 |
| Formato de pesos | Engines TensorRT (`.engine`) + scripts Python; no incluye safetensors ni GGUF |
| Tamaño del repositorio | 15,5 GB |
| Compatibilidad de hardware | Ampere y posteriores (RTX 30, 40, 50) |
| Compatibilidad de versión | TensorRT 10.x desde 10.13 en adelante (runtime lean) |
| Pipeline | text-to-image, image-editing |

## Arquitectura y entrenamiento

El repositorio distribuye motores TensorRT compilados a partir de FLUX.2 Klein 4B, un modelo de difusión para generación y edición de imágenes. La arquitectura subyacente es la del modelo base de Black Forest Labs, del cual no se detallan en la información disponible los datos de entrenamiento, el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica de esta distribución es la compilación *hardware compatible* y *version compatible*: los engines funcionan en cualquier GPU Ampere o posterior y en cualquier TensorRT 10.x desde 10.13, usando el runtime lean. Esto sacrifica algo de velocidad frente a una compilación específica por GPU, pero elimina la necesidad de recompilar. El pipeline se reparte en múltiples engines: un *text encoder* dividido en 9 fragmentos (`text_encoder_0` a `text_encoder_8`) y un *transformer* dividido en 13 fragmentos (`transformer_0` a `transformer_12`), más un script `pipeline_trt.py` que orquesta el resto del pipeline. El runner `trt_runner.py` usa numpy, TensorRT y Polygraphy, sin PyTorch.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) mediante el pipeline FLUX.2 Klein 4B.
- Edición de imágenes (image-editing), según la etiqueta del repositorio y la benchmark que menciona "one edit".
- Ejecución sin PyTorch: el runner usa numpy, TensorRT y Polygraphy.
- Compatibilidad con GPUs Ampere y posteriores (RTX 30, 40 y 50) sin recompilación.
- Compatibilidad con TensorRT 10.x desde 10.13 mediante el runtime lean.
- Precisión fp16 como única precisión publicada.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso ni soporte multilingüe explícito.

## Casos de uso

- Generación de imágenes en estaciones de trabajo con RTX: el paquete permite ejecutar FLUX.2 Klein 4B en GPUs de consumo Ampere o posteriores sin instalar PyTorch, usando el runner numpy + TensorRT, lo que simplifica el despliegue en entornos con dependencias mínimas.
- Edición de imágenes interactiva: la capacidad de image-editing del modelo base, junto con la latencia de aproximadamente 0,93 s por paso a 512 px, permite flujos de edición con retroalimentación rápida en aplicaciones de escritorio.
- Prototipado rápido de pipelines texto-a-imagen: al ser *version compatible* con TensorRT 10.x, un equipo puede distribuir los engines y actualizar el runtime sin recompilar, útil en entornos de investigación con hardware heterogéneo.
- Integración en aplicaciones de escritorio para artistas digitales: el tamaño del repositorio (15,5 GB) y la licencia Apache 2.0 permiten empaquetar los engines en instaladores comerciales sin restricciones de licencia del modelo base.
- Servicios de generación de imágenes de baja latencia en GPUs RTX 40/50: la compilación hardware compatible evita recompilar por modelo de GPU, lo que reduce el coste operativo en flotas mixtas.
- Evaluación comparativa de backends: el repositorio incluye una benchmark frente a una build ONNX fp16 (PSNR 41,0 dB de media, 35,8 dB en el peor caso en 5 casos de 512-768 px), lo que lo hace útil para comparar TensorRT frente a ONNX Runtime en tareas de difusión.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan la build TensorRT fp16 con una build ONNX fp16:

| Métrica | TensorRT fp16 | ONNX Runtime fp16 |
|---|---|---|
| PSNR medio (5 casos, 512-768 px, una edición) | 41,0 dB | Referencia |
| PSNR peor caso | 35,8 dB | Referencia |
| Transformer, s/paso a 512 px | 0,93 s | 0,95 s |
| Transformer, s/paso a 768 px | 1,33 s | 1,84 s |
| Calidad a 1024 px | Verificada visualmente | No disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que se trata de un modelo de difusión y no de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 15,5 GB en disco y los engines fp16 suman aproximadamente 15 GB, por lo que se requiere una GPU con VRAM suficiente para cargar los fragmentos activos del pipeline.
- GPU recomendadas: NVIDIA Ampere y posteriores, es decir, RTX 30, 40 y 50 series; también arquitecturas de datacenter Ampere o superior.
- Cabe en GPU de consumo: sí, según la model card, en RTX 30, 40 y 50 series.
- Opciones de despliegue: TensorRT 10.x (desde 10.13) con el runtime lean, Polygraphy y numpy; el repositorio incluye `trt_runner.py` y `pipeline_trt.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Instalación del runtime: `pip install "tensorrt-cu12>=10.13,<11" "tensorrt-lean-cu12>=10.13,<11" polygraphy numpy`.
- Latencia y throughput: 0,93 s por paso del transformer a 512 px y 1,33 s a 768 px en la build de referencia; no se especifica la GPU exacta usada en la medición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FLUX.2-klein-4B-TensorRT (este) | ~4.000 M | No disponible | Engines TensorRT fp16 | Apache 2.0 | Hugging Face (moonbox-dev) |
| FLUX.2 Klein 4B (base) | ~4.000 M | No disponible | Pesos originales (no detallado) | No disponible en la información | Hugging Face (black-forest-labs) |
| Build ONNX fp16 (referencia de la benchmark) | ~4.000 M | No disponible | ONNX fp16 | No disponible | No disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada; los datos de la comparativa se limitan al modelo base y a la build ONNX usada como referencia en la benchmark del autor.

## Limitaciones y advertencias

- Solo se publica precisión fp16; no hay variantes fp8, int8 ni otras cuantizaciones en el repositorio.
- La compilación *hardware compatible* y *version compatible* implica una ligera pérdida de velocidad frente a un engine compilado para una GPU concreta.
- El repositorio no incluye los pesos originales en safetensors ni GGUF; solo contiene engines TensorRT y scripts, por lo que no es utilizable fuera del ecosistema TensorRT.
- No se documentan sesgos conocidos, riesgo de alucinación visual ni limitaciones de idioma en la información disponible.
- La licencia Apache 2.0 se aplica a esta distribución; no se detalla en la información disponible la licencia del modelo base FLUX.2 Klein 4B, que conviene verificar antes de un uso comercial.
- La benchmark de calidad se limita a 5 casos de 512-768 px con una edición; la verificación a 1024 px fue visual, no numérica.
- No se especifican los requisitos exactos de VRAM ni la GPU empleada en las mediciones de latencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria aún inexistente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/moonbox-dev/FLUX.2-klein-4B-TensorRT
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Script de pipeline fp16: https://huggingface.co/moonbox-dev/FLUX.2-klein-4B-TensorRT/blob/main/fp16/pipeline_trt.py
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
