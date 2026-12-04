# moonbox-dev/MinerU2.5-Pro-2605-1.2B-TensorRT

## Resumen

MinerU2.5-Pro TensorRT es una compilación de motores TensorRT del modelo MinerU2.5-Pro, un VLM de 1.2B parámetros especializado en parsing de documentos (texto, tablas y fórmulas), desarrollado originalmente por OpenDataLab. Esta versión concreta la publica moonbox-dev (Moonbox) y está orientada a GPUs NVIDIA RTX, empaquetando los grafos ONNX fp16 del modelo base en motores TensorRT con compatibilidad hardware (Ampere y posteriores: RTX 30, 40 y 50) y de versión (cualquier TensorRT 10.x desde 10.13).

La arquitectura del modelo base combina el encoder visual de Qwen2-VL (675M parámetros) con un decoder Qwen2 de 0.5B, y opera en dos pasos con una pasada de layout previa. El objetivo es convertir páginas de documentos en Markdown estructurado, incluyendo reconocimiento de texto, tablas y fórmulas matemáticas, con un pipeline ligero que no requiere PyTorch ni ONNX en tiempo de inferencia.

La relevancia de esta ficha radica en que ofrece una ruta de despliegue de muy baja fricción para OCR de documentos en hardware de consumo: motores precompilados, runner en numpy más Polygraphy, y un rendimiento de 0.82 s por página con CER del 0.0 % en la benchmark declarada. Es, por tanto, una opción interesante para pipelines de digitalización de documentos en producción sobre GPUs RTX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM basada en Qwen2-VL (encoder visual de 675M) + decoder Qwen2 de 0.5B, pipeline de dos pasos con pasada de layout |
| Parametros totales | 1.2B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (motores TensorRT); no se listan otras precisiones en el repo |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | motores TensorRT (`.engine`), más tokenizer, configs y scripts; no incluye safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un VLM de 1.2B parámetros que empareja el encoder visual de Qwen2-VL (675M) con un decoder Qwen2 de 0.5B. El pipeline es de dos pasos: una pasada de layout que localiza regiones del documento y, después, tareas de reconocimiento específicas (texto, tabla o fórmula) invocadas mediante prompts como `"\nText Recognition:"`, `"\nTable Recognition:"` o `"\nFormula Recognition:"`. La generación es greedy (sin muestreo), lo que aporta determinismo y reproducibilidad en la salida.

Esta versión TensorRT se construye a partir de los grafos ONNX fp16 del modelo base. Los motores se compilan con compatibilidad hardware (Ampere y posteriores) y de versión (TensorRT 10.x desde 10.13, mediante el runtime lean), lo que implica una pequeña pérdida de velocidad frente a un motor compilado para una GPU concreta, pero evita tener que recompilar. El runner `trt_runner.py` usa únicamente numpy y Polygraphy, sin PyTorch ni ONNX en inferencia. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Reconocimiento de texto (OCR) en páginas de documentos, con salida en Markdown.
- Reconocimiento de tablas, preservando la estructura tabular en la salida.
- Reconocimiento de fórmulas matemáticas.
- Parsing de documentos en dos pasos con pasada de layout previa.
- Procesamiento de imagen a texto (pipeline `image-text-to-text`).
- Generación greedy determinista, adecuada para pipelines reproducibles.
- Ejecución sin PyTorch ni ONNX en tiempo de inferencia (solo numpy, tokenizers, Pillow, TensorRT y Polygraphy).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, visión general, audio: no disponible (el modelo está especializado en documentos).

## Casos de uso

- Digitalización masiva de documentos: el modelo convierte páginas escaneadas en Markdown estructurado a 0.82 s por página en fp16, lo que permite procesar lotes grandes en GPUs RTX de consumo.
- Extracción de tablas de informes financieros: usando el prompt de reconocimiento de tablas, se obtiene la estructura tabular directamente en Markdown para su posterior carga en bases de datos o hojas de cálculo.
- Conversión de artículos científicos a Markdown: el reconocimiento de fórmulas permite preservar expresiones matemáticas junto con el texto, útil para repositorios de papers.
- Pipelines de RAG sobre documentos: al generar Markdown limpio y estructurado, el resultado se puede trocear e indexar directamente en sistemas de recuperación aumentada.
- Procesamiento en el borde o en estaciones de trabajo: al no requerir PyTorch y caber en GPUs RTX 30/40/50, se puede desplegar en equipos de sobremesa sin infraestructura de servidor.
- Automatización de ingesta documental en back office: integrado como paso previo a sistemas de gestión documental, con motores precompilados que evitan recompilaciones al cambiar de GPU dentro de la familia Ampere o posterior.

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---|
| CER (fp16) | 0.0 % / 0.0 % |
| Comparación con ONNX fp16 | texto idéntico en 12 / 12 páginas; CER 0.0 / 0.0 |
| Latencia por página (fp16) | 0.82 s (ONNX fp16: 0.82 s) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible; los datos anteriores son los declarados por el autor para la tarea de parsing de documentos.

## Requisitos de hardware

- VRAM estimada: los motores suman aproximadamente 2.9 GB en fp16 (decoder 1.06 GB, encoder visual 761 MB + 705 MB, embeddings 316.6 MB), por lo que se estima un uso de VRAM en torno a 3-4 GB incluyendo activaciones y buffers de TensorRT.
- GPU compatibles: arquitectura Ampere o posterior, es decir, RTX 30, 40 y 50 series; también A100, H100 y GPUs de datacenter con TensorRT 10.x.
- Cabe en GPU de consumo: sí, en cualquier RTX 30/40/50 con al menos 4 GB de VRAM.
- Despliegue: TensorRT 10.13 o superior (`tensorrt-cu12` o `tensorrt-lean-cu12`), Polygraphy, numpy, tokenizers y Pillow; no requiere PyTorch ni ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 0.82 s por página en fp16 según el autor; el throughput agregado no está disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MinerU2.5-Pro TensorRT (esta ficha) | 1.2B | no disponible | apache-2.0 | TensorRT engines | Optimizado para RTX, sin PyTorch |
| MinerU2.5-Pro (base) | 1.2B | no disponible | apache-2.0 | safetensors (formato del repo base) | Requiere transformers/PyTorch |
| MinerU2.5-Pro ONNX fp16 | 1.2B | no disponible | apache-2.0 | ONNX | Mismo CER y latencia que esta versión |

No se dispone de datos de benchmarks comparativos con otros modelos de OCR o parsing de documentos en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en parsing de documentos; no es un modelo de propósito general para conversación, código o razonamiento abierto.
- La generación es greedy, lo que limita la variedad de salidas y puede no ser óptima para casos ambiguos.
- Los motores están compilados para Ampere y posteriores; no funcionan en GPUs anteriores (Turing, Pascal) ni con versiones de TensorRT inferiores a 10.13.
- La compatibilidad hardware y de versión implica una pequeña pérdida de velocidad frente a motores compilados para una GPU concreta.
- No se dispone de información sobre sesgos, idiomas soportados ni tasas de alucinación; conviene validar la salida en dominios específicos.
- Licencia apache-2.0, permisiva para uso comercial, pero debe verificarse la licencia del modelo base y de los datos de entrenamiento originales.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria.
- Es una cuantización/compilación del modelo base; cualquier limitación del modelo original se hereda.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/moonbox-dev/MinerU2.5-Pro-2605-1.2B-TensorRT
- Modelo base: https://huggingface.co/opendatalab/MinerU2.5-Pro-2605-1.2B
- Paper de referencia: https://arxiv.org/abs/2604.04771
